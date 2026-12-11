/**
 * pyobfus License Server - Cloudflare Worker
 * Handles license verification and Stripe webhook processing
 */

// DRAFT: 嵘说 content membership webhook (not yet enabled in production)
import { handleContentWebhook, verifyStripeSignature } from './content_webhook.js';
import { readCiRequest, issueCiLease, ciResponse } from './ci_lease.js';
import { retainTrialData, sweepRetainedData, writeLicenseRecord } from './retention.js';

// Error text from storage or mail providers can echo request values.
function redactLicenseKeys(value) {
  return String(value).replace(/PYOB-[A-Z0-9]{4}(?:-[A-Z0-9]{4}){3}/gi, '[REDACTED-LICENSE]');
}

export default {
  async scheduled(controller, env, ctx) {
    await sweepRetainedData(env);
  },

  async fetch(request, env, ctx) {
    const url = new URL(request.url);

    // CORS headers for client requests
    const corsHeaders = {
      'Access-Control-Allow-Origin': '*',
      'Access-Control-Allow-Methods': 'GET, POST, OPTIONS',
      'Access-Control-Allow-Headers': 'Content-Type, Authorization',
    };

    // Handle CORS preflight
    if (request.method === 'OPTIONS') {
      return new Response(null, { headers: corsHeaders });
    }

    // Route handler
    try {
      if (url.pathname === '/api/ci/lease' && request.method === 'POST') {
        // Keep issuer failures and all request values out of the generic logger.
        try {
          return await handleVerify(request, env, corsHeaders, true);
        } catch {
          return ciResponse({ valid: false, code: 'unavailable', error: 'CI verification unavailable' }, corsHeaders, 503);
        }
      }
      if (url.pathname === '/api/verify' && request.method === 'POST') {
        return await handleVerify(request, env, corsHeaders);
      }

      if (url.pathname === '/api/deactivate' && request.method === 'POST') {
        return await handleDeactivate(request, env, corsHeaders);
      }

      if (url.pathname === '/api/trial/request' && request.method === 'POST') {
        return await handleTrialRequest(request, env, corsHeaders);
      }

      if (url.pathname === '/api/admin/reset-devices' && request.method === 'POST') {
        return await handleAdminResetDevices(request, env, corsHeaders);
      }

      if (url.pathname === '/api/webhook/stripe' && request.method === 'POST') {
        return await handleStripeWebhook(request, env, corsHeaders);
      }

      // DRAFT route — 嵘说 content membership. Activate by:
      //   1. wrangler secret put STRIPE_WEBHOOK_SECRET_CONTENT / WP_BASE_URL / WP_ADMIN_USERNAME / WP_ADMIN_APP_PASSWORD / WP_JWT_AUTH_KEY
      //   2. Add Stripe webhook endpoint pointing to /api/webhook/stripe-content with this whsec_
      //   3. Test with Stripe CLI: stripe trigger checkout.session.completed --add 'metadata[product_kind]=rongshuo_membership' --add 'metadata[tier]=member'
      if (url.pathname === '/api/webhook/stripe-content' && request.method === 'POST') {
        return await handleContentWebhook(request, env, corsHeaders);
      }

      if (url.pathname === '/api/health') {
        return new Response(JSON.stringify({
          status: 'ok',
          service: 'pyobfus-license-server',
          version: '1.0.0',
          timestamp: new Date().toISOString()
        }), {
          headers: { ...corsHeaders, 'Content-Type': 'application/json' }
        });
      }

      return new Response('Not Found', { status: 404 });

    } catch (error) {
      console.error('Error:', redactLicenseKeys(error.stack || error));
      return new Response(JSON.stringify({
        error: 'Internal Server Error',
        message: redactLicenseKeys(error.message || error)
      }), {
        status: 500,
        headers: { ...corsHeaders, 'Content-Type': 'application/json' }
      });
    }
  }
};

/**
 * Maximum devices kept per licence. Reaching it is no longer an error.
 */
export const MAX_DEVICES = 3;

/** Stripe events that may carry a completed, paid purchase. */
export const LICENCE_EVENTS = new Set([
  'checkout.session.completed',
  'checkout.session.async_payment_succeeded',
]);

/**
 * Decide the device list for a verification.
 *
 * This used to refuse the request once three devices were registered, which
 * made lockout inevitable rather than merely possible: nothing ever removed a
 * device, so every reinstall, replacement machine or drifting fingerprint
 * permanently consumed a slot the customer could not reclaim. A customer hit
 * exactly that in 2026-06.
 *
 * Now the oldest device makes way for the newest, so a paying customer is
 * never blocked, while a single key still cannot be used across an unbounded
 * number of machines at once. Legacy records stored bare id strings; those are
 * normalised here and treated as never-seen, so they are evicted first.
 *
 * @param {Array<string|{id: string, last_seen: ?string}>} existing
 * @param {string} deviceId - the device making this request
 * @param {string} nowIso - timestamp to record for it
 * @param {number} maxDevices
 * @returns {{devices: Array<{id: string, last_seen: ?string}>, evicted: string[]}}
 */
export function normalizeDevices(existing) {
  const seen = new Set();
  const devices = [];
  for (const entry of Array.isArray(existing) ? existing : []) {
    const id = typeof entry === 'string' ? entry : entry && entry.id;
    if (typeof id !== 'string' || id.length === 0 || seen.has(id)) continue;
    seen.add(id);
    const lastSeen = typeof entry === 'string' ? null : (entry.last_seen ?? null);
    devices.push({ id, last_seen: lastSeen });
  }
  return devices;
}

/**
 * Compare two strings without leaking where they differ.
 *
 * Lengths are compared first, so this reveals length but not content, which
 * is the same trade the Stripe signature check already makes.
 */
export function constantTimeEqual(a, b) {
  if (typeof a !== 'string' || typeof b !== 'string') return false;
  if (a.length !== b.length) return false;
  let mismatch = 0;
  for (let i = 0; i < a.length; i++) {
    mismatch |= a.charCodeAt(i) ^ b.charCodeAt(i);
  }
  return mismatch === 0;
}

export function reconcileDevices(existing, deviceId, nowIso, maxDevices = MAX_DEVICES) {
  const devices = normalizeDevices(existing);

  const known = devices.find((d) => d.id === deviceId);
  if (known) {
    known.last_seen = nowIso;
    return { devices, evicted: [] };
  }

  devices.push({ id: deviceId, last_seen: nowIso });
  if (devices.length <= maxDevices) {
    return { devices, evicted: [] };
  }

  // Oldest first. A device with no last_seen has not been used since the field
  // existed, so it goes before any dated one.
  const rank = (d) => (d.last_seen ? Date.parse(d.last_seen) || 0 : 0);
  const byAge = [...devices].sort((a, b) => rank(a) - rank(b));
  const doomed = new Set(byAge.slice(0, devices.length - maxDevices).map((d) => d.id));
  doomed.delete(deviceId); // never evict the device we are answering right now

  return {
    devices: devices.filter((d) => !doomed.has(d.id)),
    evicted: [...doomed],
  };
}

/**
 * Length of a server-issued trial, in days. Mirrors the client default in
 * pyobfus/trial.py (TRIAL_DURATION). Keep the two in sync.
 */
export const TRIAL_DURATION_DAYS = 5;

/**
 * Cheap email shape check. Deliberately permissive: this gates obvious junk
 * and keeps a KV key well-formed, it is not an identity proof. The trial is a
 * growth/lead-capture control, not a security boundary — a determined user can
 * supply any address, exactly as they can already edit the local trial file.
 */
export function isValidEmail(email) {
  return typeof email === 'string' && /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email) && email.length <= 254;
}

/** Lower-case + trim, so Foo@Bar.com and foo@bar.com dedupe to one trial. */
export function normalizeEmail(email) {
  return String(email).trim().toLowerCase();
}

async function sha256Hex(text) {
  const data = new TextEncoder().encode(text);
  const digest = await crypto.subtle.digest('SHA-256', data);
  return [...new Uint8Array(digest)].map((b) => b.toString(16).padStart(2, '0')).join('');
}

async function hmacSha256Hex(secret, message) {
  const key = await crypto.subtle.importKey(
    'raw', new TextEncoder().encode(secret),
    { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']
  );
  const sig = await crypto.subtle.sign('HMAC', key, new TextEncoder().encode(message));
  return [...new Uint8Array(sig)].map((b) => b.toString(16).padStart(2, '0')).join('');
}

/**
 * Issue (or re-issue) a server-registered 5-day trial.
 * POST /api/trial/request  { email, device_id }
 *
 * What this endpoint IS: per-email deduplication (one trial per address, no
 * silent renewal) plus lead capture for follow-up. What it is NOT: an
 * enforcement boundary. Pro ships as readable source, so the local client
 * remains patchable; this only moves the *registration* somewhere the user
 * cannot silently multi-issue by deleting a local file. See
 * docs/TRIAL_STRATEGY_DECISION_2026-09-20.md.
 *
 * Fails closed if TRIAL_SIGNING_SECRET is unset, so a misconfigured deploy
 * never hands out unsigned tokens.
 */
async function handleTrialRequest(request, env, corsHeaders) {
  const json = (obj, status = 200) => new Response(JSON.stringify(obj), {
    status, headers: { ...corsHeaders, 'Content-Type': 'application/json' },
  });

  if (!env.TRIAL_SIGNING_SECRET) {
    return json({ status: 'error', code: 'not_configured',
      error: 'Trial issuance is not configured on this server' }, 500);
  }

  let body;
  try {
    body = await request.json();
  } catch {
    return json({ status: 'error', code: 'bad_request', error: 'Malformed JSON body' }, 400);
  }
  const { email, device_id } = body || {};

  if (!isValidEmail(email) || typeof device_id !== 'string' || device_id.length === 0) {
    return json({ status: 'error', code: 'bad_request',
      error: 'Provide a valid email and a device_id' }, 400);
  }

  const emailHash = await sha256Hex(normalizeEmail(email));
  const key = `trial:${emailHash}`;

  // Dedup: an email that already has a trial gets its existing record back,
  // never a fresh 5 days. This is the whole point — it blocks the cheap
  // "re-run with a different local file" reset at the identity layer.
  const record = await env.LICENSES.get(key, { type: 'json' });
  if (record) {
    const existing = retainTrialData(record, Date.now());
    if (existing !== record) {
      await env.LICENSES.put(key, JSON.stringify(existing));
    }
    const active = !existing.tombstone && new Date(existing.expires) > new Date();
    return json({
      status: 'already_issued',
      email_known: true,
      active,
      started: existing.started,
      expires: existing.expires,
      token: existing.token,
      message: active
        ? 'A trial was already issued for this email; returning the existing one.'
        : 'This email already used its trial. Purchase a license to continue.',
    });
  }

  const now = new Date();
  const expires = new Date(now.getTime() + TRIAL_DURATION_DAYS * 24 * 60 * 60 * 1000);
  const startedIso = now.toISOString();
  const expiresIso = expires.toISOString();
  const token = await hmacSha256Hex(
    env.TRIAL_SIGNING_SECRET, `${emailHash}:${device_id}:${expiresIso}`
  );

  const newRecord = {
    email: normalizeEmail(email), // plaintext for follow-up; same PII posture as license records
    email_hash: emailHash,
    first_device: device_id,
    started: startedIso,
    expires: expiresIso,
    token,
    v: 1,
  };
  await env.LICENSES.put(key, JSON.stringify(newRecord));

  return json({
    status: 'issued',
    email_known: false,
    active: true,
    started: startedIso,
    expires: expiresIso,
    days_remaining: TRIAL_DURATION_DAYS,
    token,
    message: 'Trial started. Pro features are enabled for 5 days.',
  });
}

// Preserve admission availability without logging provider details.
async function ciRateLimited(binding, key) {
  try {
    return binding ? (await binding.limit({ key })).success === false : false;
  } catch {
    return false;
  }
}

function ciRateLimitResponse(corsHeaders, signedCi) {
  const body = { valid: false, code: 'rate_limited', error: 'CI verification rate limited' };
  return signedCi ? ciResponse(body, corsHeaders, 429) : new Response(JSON.stringify(body), {
    status: 429, headers: { ...corsHeaders, 'Content-Type': 'application/json' }
  });
}

/**
 * Handle license verification request
 * POST /api/verify
 * Body: { license_key: string, device_id: string }
 */
async function handleVerify(request, env, corsHeaders, signedCi = false) {
  let body;
  try {
    body = signedCi ? await readCiRequest(request) : await request.json();
  } catch (error) {
    if (!signedCi) throw error;
    return ciResponse({ valid: false, code: 'bad_request', error: 'Invalid CI lease request' }, corsHeaders, 400);
  }
  const { license_key, device_id, activation } = body;

  // Validate input
  if (!license_key || (activation !== 'ci' && !device_id)) {
    return new Response(JSON.stringify({
      valid: false,
      code: 'bad_request',
      error: 'Missing license_key or device_id'
    }), {
      status: 400,
      headers: { ...corsHeaders, 'Content-Type': 'application/json' }
    });
  }

  if (signedCi || activation === 'ci') {
    const ip = request.headers.get('CF-Connecting-IP');
    if (await ciRateLimited(env.CI_IP_RATE_LIMITER, ip ? await sha256Hex(ip) : 'no-ip')) {
      return ciRateLimitResponse(corsHeaders, signedCi);
    }
  }

  // Fetch license from KV
  const licenseData = await env.LICENSES.get(license_key, { type: 'json' });

  if (!licenseData) {
    if (signedCi) {
      return ciResponse({ valid: false, code: 'invalid_key', error: 'Invalid license key' }, corsHeaders, 404);
    }
    return new Response(JSON.stringify({
      valid: false,
      code: 'invalid_key',
      error: 'Invalid license key'
    }), {
      status: 404,
      headers: { ...corsHeaders, 'Content-Type': 'application/json' }
    });
  }

  // Check if license is active
  if (licenseData.status !== 'active') {
    if (signedCi) {
      return ciResponse({ valid: false,
        code: licenseData.status === 'revoked' ? 'revoked' : 'inactive',
        error: 'CI license verification denied' }, corsHeaders, 403);
    }
    return new Response(JSON.stringify({
      valid: false,
      code: licenseData.status === 'revoked' ? 'revoked' : 'inactive',
      error: `License is ${licenseData.status}`
    }), {
      status: 403,
      headers: { ...corsHeaders, 'Content-Type': 'application/json' }
    });
  }

  // Check expiration (if applicable)
  if (licenseData.expires_at) {
    const expiresAt = new Date(licenseData.expires_at);
    if (expiresAt < new Date()) {
      if (signedCi) {
        return ciResponse({ valid: false, code: 'expired', error: 'License has expired' }, corsHeaders, 403);
      }
      return new Response(JSON.stringify({
        valid: false,
        code: 'expired',
        error: 'License has expired'
      }), {
        status: 403,
        headers: { ...corsHeaders, 'Content-Type': 'application/json' }
      });
    }
  }

  if (activation === 'ci') {
    if (await ciRateLimited(env.CI_RATE_LIMITER, await sha256Hex(license_key))) {
      return ciRateLimitResponse(corsHeaders, signedCi);
    }
    if (signedCi) {
      // Do not rewrite a licensing record for telemetry: doing so can overwrite
      // concurrent revocation/device changes. The legacy endpoint stays intact.
      const signed = await issueCiLease(env, license_key, body.nonce, licenseData.expires_at);
      return ciResponse(signed, corsHeaders);
    }
    const now = new Date().toISOString();
    const previous = licenseData.ci_usage;
    if (!previous || !Number.isFinite(Date.parse(previous.last_used)) ||
        Date.parse(now) - Date.parse(previous.last_used) >= 3600 * 1000) {
      licenseData.ci_usage = { last_used: now };
      // Best-effort hourly telemetry, not a request counter. KV has no atomic
      // compare-and-set: a concurrent device registration or revocation can still
      // be overwritten in the get/put window (including stale reads). Throttling
      // reduces that window's frequency; strict serialization needs a separate
      // telemetry store or a Durable Object for all license mutations.
      try {
        await writeLicenseRecord(env, license_key, licenseData);
      } catch {
        // Never log the key or exception (which may contain private data).
        console.warn('CI usage telemetry write failed');
      }
    }
    return new Response(JSON.stringify({ valid: true, activation: 'ci',
      expires_at: licenseData.expires_at || null,
      features: { string_encryption: true, anti_debug: true, control_flow: false }
    }), { status: 200, headers: { ...corsHeaders, 'Content-Type': 'application/json' } });
  }

  // Record this device. Exceeding the cap retires the least recently used
  // device instead of refusing a paying customer (see reconcileDevices).
  const now = new Date().toISOString();
  const { devices, evicted } = reconcileDevices(licenseData.devices, device_id, now);
  licenseData.devices = devices;
  licenseData.last_verified = now;
  if (evicted.length > 0) {
    licenseData.last_evicted = { at: now, devices: evicted };
  }

  // One write, not two: the previous code stored the record twice per request.
  await writeLicenseRecord(env, license_key, licenseData);

  // Return success
  return new Response(JSON.stringify({
    valid: true,
    license_key: license_key,
    email: licenseData.email,
    created_at: licenseData.created_at,
    expires_at: licenseData.expires_at || null,
    features: {
      string_encryption: true,
      anti_debug: true,
      control_flow: false  // v0.3.0
    }
  }), {
    status: 200,
    headers: { ...corsHeaders, 'Content-Type': 'application/json' }
  });
}

/**
 * Handle Stripe webhook
 * POST /api/webhook/stripe
 */
async function handleStripeWebhook(request, env, corsHeaders) {
  const signature = request.headers.get('stripe-signature');
  const body = await request.text();

  // Verify the webhook actually came from Stripe (HMAC-SHA256 over the raw
  // body using STRIPE_WEBHOOK_SECRET, configured via `wrangler secret put`
  // since 2025-11-12 -- this had never actually been checked before,
  // meaning anyone who knew this URL could POST a fake
  // checkout.session.completed payload and mint a free license. Reuses the
  // same verifyStripeSignature() already proven in content_webhook.js
  // (constant-time compare, 5-minute replay window, no Stripe SDK needed).
  const event = await verifyStripeSignature(body, signature, env.STRIPE_WEBHOOK_SECRET);
  if (!event) {
    console.error('Rejected webhook: invalid or missing Stripe signature');
    return new Response(JSON.stringify({ error: 'Invalid signature' }), {
      status: 400,
      headers: { ...corsHeaders, 'Content-Type': 'application/json' }
    });
  }

  // Issue a licence only for money that has actually arrived. Card, wallet and
  // redirect methods arrive as checkout.session.completed with payment_status
  // 'paid'. A delayed method (bank debit, transfer, voucher) arrives first as
  // completed + 'unpaid' and later as async_payment_succeeded; issuing on the
  // first event would hand out a key for a payment that may still fail.
  if (LICENCE_EVENTS.has(event.type)) {
    const session = event.data.object;

    if (session.payment_status !== 'paid') {
      console.log('Checkout session not paid yet, no licence issued:', session.id, session.payment_status);
      return new Response(JSON.stringify({ received: true, issued: false }), {
        status: 200,
        headers: { ...corsHeaders, 'Content-Type': 'application/json' }
      });
    }

    // The key is derived from the session id, so a redelivered event (Stripe
    // retries on any non-2xx or timeout) finds the record it already wrote
    // instead of minting a second key and sending a second email.
    const licenseKey = await deriveLicenseKey(session.id, env.STRIPE_WEBHOOK_SECRET);
    const existing = await env.LICENSES.get(licenseKey, { type: 'json' });
    if (existing) {
      if (existing.stripe_session_id === session.id) {
        console.log('Licence already issued for session, skipping:', session.id);
        return new Response(JSON.stringify({ received: true, issued: false, duplicate: true }), {
          status: 200,
          headers: { ...corsHeaders, 'Content-Type': 'application/json' }
        });
      }
      // 64-bit collision with an unrelated licence. Never overwrite a customer
      // record; fail so Stripe retries and the error is visible in its logs.
      console.error('Derived licence key collides with another record:', session.id);
      return new Response(JSON.stringify({ error: 'Licence key collision' }), {
        status: 500,
        headers: { ...corsHeaders, 'Content-Type': 'application/json' }
      });
    }

    const licenseData = {
      license_key: licenseKey,
      email: session.customer_details?.email || session.customer_email,
      status: 'active',
      created_at: new Date().toISOString(),
      stripe_session_id: session.id,
      stripe_customer_id: session.customer,
      devices: [],
      expires_at: null  // Lifetime license
    };

    await writeLicenseRecord(env, licenseKey, licenseData);

    const emailSent = await sendLicenseEmail(
      env.RESEND_API_KEY,
      licenseData.email,
      licenseKey
    );

    console.log('License created; email sent:', emailSent);
  }

  return new Response(JSON.stringify({ received: true }), {
    status: 200,
    headers: { ...corsHeaders, 'Content-Type': 'application/json' }
  });
}

/**
 * Release one device from a licence.
 * POST /api/deactivate
 * Body: { license_key: string, device_id: string }
 *
 * Exists so that retiring a machine is something a customer does, not
 * something they email about. Until this shipped the only way to free a slot
 * was for the maintainer to widen an API token and edit the production record
 * by hand, which is unrepeatable, unlogged, and one typo away from corrupting
 * a paying customer's licence.
 *
 * Knowing both the licence key and a device id is the same bar /api/verify
 * already sets, and the damage an attacker could do is bounded: a device that
 * is removed is simply re-added the next time that machine verifies.
 */
async function handleDeactivate(request, env, corsHeaders) {
  const body = await request.json();
  const { license_key, device_id } = body;

  if (!license_key || !device_id) {
    return new Response(JSON.stringify({
      released: false,
      code: 'bad_request',
      error: 'Missing license_key or device_id'
    }), {
      status: 400,
      headers: { ...corsHeaders, 'Content-Type': 'application/json' }
    });
  }

  const licenseData = await env.LICENSES.get(license_key, { type: 'json' });
  if (!licenseData) {
    return new Response(JSON.stringify({
      released: false,
      code: 'invalid_key',
      error: 'Invalid license key'
    }), {
      status: 404,
      headers: { ...corsHeaders, 'Content-Type': 'application/json' }
    });
  }

  const before = normalizeDevices(licenseData.devices);
  const remaining = before.filter((d) => d.id !== device_id);
  const released = remaining.length !== before.length;

  if (released) {
    licenseData.devices = remaining;
    licenseData.last_released = { at: new Date().toISOString(), device: device_id };
    await writeLicenseRecord(env, license_key, licenseData);
  }

  return new Response(JSON.stringify({
    released,
    devices_registered: remaining.length,
    devices_allowed: MAX_DEVICES
  }), {
    status: 200,
    headers: { ...corsHeaders, 'Content-Type': 'application/json' }
  });
}

/**
 * Set a licence's device list.
 * POST /api/admin/reset-devices
 * Header: Authorization: Bearer <ADMIN_TOKEN>
 * Body: { license_key: string, devices?: string[], reason?: string }
 *
 * The maintainer-facing counterpart to /api/deactivate, for when the customer
 * cannot reach the machine they need to release. Authentication is checked
 * before storage is touched, so an unauthenticated caller cannot use response
 * codes to discover whether a licence key exists.
 *
 * ADMIN_TOKEN is a Worker secret (`wrangler secret put ADMIN_TOKEN`) and is
 * deliberately not a Cloudflare API token: that one can also read every
 * customer record and deploy code, and an application endpoint has no
 * business holding infrastructure credentials. With no secret configured this
 * endpoint answers 401 to everything, which is the right resting state.
 */
async function handleAdminResetDevices(request, env, corsHeaders) {
  const presented = (request.headers.get('authorization') || '').replace(/^Bearer\s+/i, '');
  if (!env.ADMIN_TOKEN || !constantTimeEqual(presented, env.ADMIN_TOKEN)) {
    return new Response(JSON.stringify({
      code: 'unauthorized',
      error: 'Unauthorized'
    }), {
      status: 401,
      headers: { ...corsHeaders, 'Content-Type': 'application/json' }
    });
  }

  const body = await request.json();
  const { license_key, devices, reason } = body;

  if (!license_key) {
    return new Response(JSON.stringify({
      code: 'bad_request',
      error: 'Missing license_key'
    }), {
      status: 400,
      headers: { ...corsHeaders, 'Content-Type': 'application/json' }
    });
  }

  const licenseData = await env.LICENSES.get(license_key, { type: 'json' });
  if (!licenseData) {
    return new Response(JSON.stringify({
      code: 'invalid_key',
      error: 'Invalid license key'
    }), {
      status: 404,
      headers: { ...corsHeaders, 'Content-Type': 'application/json' }
    });
  }

  const previous = normalizeDevices(licenseData.devices).map((d) => d.id);
  licenseData.devices = normalizeDevices(devices);
  // Leave a trail. A reset is a change to a paying customer's record, and
  // "who changed this and why" should not live only in someone's memory.
  licenseData.devices_reset = {
    at: new Date().toISOString(),
    reason: typeof reason === 'string' ? reason.slice(0, 200) : null,
    previous
  };
  await writeLicenseRecord(env, license_key, licenseData);

  return new Response(JSON.stringify({
    license_key,
    devices: licenseData.devices.map((d) => d.id),
    previous,
    devices_allowed: MAX_DEVICES
  }), {
    status: 200,
    headers: { ...corsHeaders, 'Content-Type': 'application/json' }
  });
}

/**
 * Generate a unique license key
 * Format: PYOB-XXXX-XXXX-XXXX-XXXX (hex characters only)
 */
/**
 * Derive the licence key for a Checkout Session.
 *
 * HMAC-SHA256 over the session id, keyed with the webhook secret and a
 * domain-separation prefix, so the key is stable across webhook redeliveries
 * (idempotency) yet unpredictable to anyone without the secret. Replaces a
 * Math.random() generator, which was neither. Format is unchanged:
 * PYOB- followed by four groups of four upper-case hex digits, as the CLI
 * validates.
 */
export async function deriveLicenseKey(sessionId, secret) {
  if (!sessionId || !secret) {
    throw new Error('deriveLicenseKey needs a session id and a secret');
  }
  const key = await crypto.subtle.importKey(
    'raw',
    new TextEncoder().encode(`pyobfus-license-key-v1:${secret}`),
    { name: 'HMAC', hash: 'SHA-256' },
    false,
    ['sign']
  );
  const mac = new Uint8Array(
    await crypto.subtle.sign('HMAC', key, new TextEncoder().encode(sessionId))
  );
  const hex = Array.from(mac.slice(0, 8))
    .map((b) => b.toString(16).padStart(2, '0'))
    .join('')
    .toUpperCase();
  return `PYOB-${hex.slice(0, 4)}-${hex.slice(4, 8)}-${hex.slice(8, 12)}-${hex.slice(12, 16)}`;
}

/**
 * Send license key email to customer using Resend
 * @param {string} apiKey - Resend API key
 * @param {string} toEmail - Customer email address
 * @param {string} licenseKey - Generated license key
 * @returns {boolean} - True if email sent successfully
 */
/**
 * Plain-text body of the licence email. Kept in step with
 * docs/LICENSE_ACTIVATION_GUIDE.md, which is also the post-payment page.
 */
export function buildLicenseEmailBody(licenseKey) {
  return `Hello,

Thank you for purchasing pyobfus Professional Edition!

════════════════════════════════════════════
YOUR LICENSE KEY
════════════════════════════════════════════

${licenseKey}

════════════════════════════════════════════

Please keep this email. If you lose the key, reply from this address and we will resend it.

To activate your license:

1. Install or upgrade pyobfus (0.5.26 or later):
   pip install --upgrade pyobfus

2. Register your license:
   pyobfus-license register ${licenseKey}

3. Check it:
   pyobfus-license status

4. Start using Pro features:
   pyobfus input.py -o output.py --level pro

Your license includes:
- Stronger protection: AES string encryption, control-flow flattening, anti-debugging
- Runtime string vault, device binding and expiry controls, buyer watermarking
- All future Pro updates; the license never expires
- Up to 3 devices at a time. Moving to a new machine? Run "pyobfus-license deactivate"
  on the old one to free its slot.

Activation guide and troubleshooting:
https://github.com/zhurong2020/pyobfus/blob/main/docs/LICENSE_ACTIVATION_GUIDE.md

License or billing questions (including invoices): reply to this email or write to license@arong.eu.org
Bugs and feature requests: https://github.com/zhurong2020/pyobfus/issues

Thank you for supporting pyobfus!

Best regards,
Rong Zhu
pyobfus

---
If you found this email in your spam/junk folder, please mark it as "Not Spam".`;
}

async function sendLicenseEmail(apiKey, toEmail, licenseKey) {
  if (!apiKey) {
    console.error('Resend API key not configured');
    return false;
  }

  if (!toEmail) {
    console.error('No recipient email address');
    return false;
  }

  const emailBody = buildLicenseEmailBody(licenseKey);

  try {
    const response = await fetch('https://api.resend.com/emails', {
      method: 'POST',
      headers: {
        'Authorization': `Bearer ${apiKey}`,
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        from: 'pyobfus <license@arong.eu.org>',
        reply_to: 'license@arong.eu.org',  // the email invites replies; the address forwards to the monitored inbox
        to: [toEmail],
        subject: 'Your pyobfus Professional License Key',
        text: emailBody
      })
    });

    if (response.ok) {
      const data = await response.json();
      console.log('Email sent successfully:', data.id);
      return true;
    } else {
      const error = await response.text();
      console.error('Failed to send email:', response.status, redactLicenseKeys(error));
      return false;
    }
  } catch (error) {
    console.error('Error sending email:', redactLicenseKeys(error.stack || error));
    return false;
  }
}
