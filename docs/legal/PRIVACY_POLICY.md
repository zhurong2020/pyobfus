# Privacy Policy

**Draft for maintainer review**

**Effective Date: [to be set — at least 30 days after existing customers are notified]**
**Last Updated**: 2026-12-01

pyobfus Professional Edition is provided by Rong Zhu, who is responsible for the processing described here. This Privacy Policy describes how pyobfus ("we", "us", or "our") collects, uses, and shares your personal information when you purchase and use pyobfus Professional Edition or register an optional email trial.

## What Information We Collect

### 1. Information You Provide

**During Purchase:**
- Email address (for license delivery)
- Payment information (processed by Stripe; we do not store card details)
- Billing details requested by Stripe Checkout: billing address and, if you provide them, name, business name, and tax ID

**During License Activation:**
- Device identifier (used to enforce the 3-device limit): normally a random value saved in `~/.pyobfus/device_id`; if it cannot be saved, a hash of local hardware and system information is used
- License key
- Latest verification timestamp

**During Optional Email Trial Registration:**
- Email address, normalised by trimming surrounding whitespace and converting it to lowercase
- Trial device identifier: the first 16 hexadecimal characters of a SHA-256 hash of the MAC-address value and hostname, generated locally; the raw values are not sent
- Trial start and end times, an email hash, and a trial token

Without an email address, the trial is recorded locally and no trial registration data is sent to us.

### 2. Information Automatically Collected

**License Verification:**
- Device identifier (as described above)
- Number of currently registered devices
- Latest verification timestamps
- Latest license activity time, including use of the legacy CI verification endpoint

**We do NOT collect:**
- Your source code, obfuscated code, build contents, or usage telemetry from obfuscation
- Browsing history or cookies
- Location data other than the billing details you provide at checkout

## How We Use Your Information

We use your information solely for the following purposes:

### License Delivery
- Send your license key via email after purchase
- Provide activation instructions and support documentation

### License Verification
- Verify that your license is valid and active
- Enforce the 3-device limit per license
- Prevent license abuse and unauthorized sharing

### Optional Email Trial
- Issue one trial per email address and prevent repeat trials
- Answer questions you send about your trial and handle requests about your data
- We do not use trial email addresses for marketing

### Customer Support
- Respond to your support requests
- Troubleshoot activation issues
- Process refund requests

### Legal Compliance
- Comply with applicable laws and regulations
- Keep transaction records for tax and accounting obligations
- Respond to legal requests if required

## How We Store Your Information

### Storage Locations

**Cloudflare Workers KV** (License and trial records):
- License keys, purchaser email addresses, activation status, license creation times, and Stripe payment references
- Device identifiers (stored as received, without additional server-side hashing)
- Latest verification/activity times and device release, eviction, and support-reset records
- Optional email trial records: normalised email, email hash, trial device identifier, start and end times, and token
- Location: Cloudflare global network

**Stripe** (Payment data):
- Customer email and payment information
- Transaction records
- Location: Stripe servers (https://stripe.com/privacy)

**Resend** (Email delivery):
- Recipient email addresses, license keys and other transactional email contents, and delivery records
- Location: Resend servers (https://resend.com/legal/privacy-policy)

**Google (Gmail)** (Support email):
- Messages you send to our support address and our replies, including any details you include
- Location: Google servers (https://policies.google.com/privacy)

**Backups** (a maintainer-controlled computer and Google Drive):
- Daily exports of the license and trial records described above; the copy stored in Google Drive is encrypted before upload
- See "Backup Copies" below for how long they are kept

### Data Security

The published license and trial endpoints use HTTPS/TLS. These measures reduce risk but do not guarantee that data will never be accessed, lost, or disclosed without authorisation. Applicable security obligations continue to apply.
- License verification uses HTTPS endpoints
- No credit card data is stored on our systems (handled by Stripe)
- Device identifiers are stored as received, without additional server-side hashing

## How Long We Keep Your Information

**License Records**: Kept while the license exists and as needed for refunds, disputes, or legal obligations. Active device identifiers are kept to manage activation slots. Deactivation removes the active-device entry.

**Device History**: Device identifiers in the most recent release (`last_released`), eviction (`last_evicted`), and support-reset (`devices_reset`) records expire after 90 days. Expired records are removed on the next record update or weekly cleanup.

**Optional Email Trial Records**: We keep the normalised plaintext email, trial device identifier, and token until 180 days after the trial ends. After that, on the next trial-record access or weekly cleanup, we replace the record with a hash-only record to prevent repeat trials. It retains the email hash and minimal trial timing/status information, with no plaintext email, device identifier, or token.

The 90-day and 180-day limits apply from November 16, 2026, when the retention server update was deployed. Cleanup runs on record updates/access as described above and weekly, rather than at the exact expiry time. With that update, legacy CI usage records are reduced to the latest-use time on writes and weekly cleanup.

**Email Delivery and Payment Records**: Resend retains email delivery records under its policy. Stripe holds payment records under its privacy policy and legal requirements. Purchaser email addresses in our Cloudflare license records follow the license-record retention above; optional trial emails follow the trial-record retention above.

**Deletion Requests**: Contact zhurong0525@gmail.com to request deletion of your personal data, including optional email trial data or its deduplication record. We may request information reasonably necessary to verify your identity and locate the relevant records. We respond and act on requests without undue delay and within the deadlines required by applicable law, including any permitted extensions. Where deletion is required, we delete the relevant data; where applicable law permits or requires retention, we explain the reason for retaining it. This policy does not limit your statutory rights or extend any applicable legal deadline. If you purchased a license before [EFFECTIVE DATE], we will remove your personal data from our live records within 30 days after verifying your deletion request, subject to the legal retention exceptions above; backup copies are handled as described below.

**Backup Copies**: Daily exports of license and trial records are kept on a maintainer-controlled computer (the most recent 14 exports). An encrypted copy of each export is stored in Google Drive and deleted after 7 days. Backups are not edited individually; data deleted from live records leaves the backups as older copies roll off. If a backup is restored, we re-apply the deletion requests received since that backup was made. We do not promise that deleting a live record immediately erases every historical backup.

**Service Providers**: We handle requests concerning data processed on our behalf with the relevant provider where required by applicable law. Providers may also hold records for their own legal obligations; we cannot promise deletion of records they are independently required to retain.

## Sharing Your Information

We do NOT sell, rent, or trade your personal information to third parties.

### Third-Party Service Providers

We share minimal information with these trusted partners:

**Stripe** (Payment processing):
- Email address, payment information
- Purpose: Process payments and refunds, and keep transaction records
- Privacy Policy: https://stripe.com/privacy

**Resend** (Email delivery):
- Recipient email address, license key and other transactional email contents
- Purpose: Deliver license and transactional emails
- Privacy Policy: https://resend.com/legal/privacy-policy

**Google** (Support email):
- Support messages and replies
- Purpose: Receive and answer support, refund, and privacy requests
- Privacy Policy: https://policies.google.com/privacy

**Google Drive** (Backups):
- Encrypted backup copies of license and trial records
- Purpose: Recover license records if the primary store is damaged
- Privacy Policy: https://policies.google.com/privacy

**Cloudflare** (Infrastructure):
- License records including purchaser email, license keys, device identifiers, latest verification/activity times, and payment references; optional trial records including normalised email, email hash, trial device identifier, trial times, and token
- Purpose: Host license records and verification, manage devices, and register and deduplicate optional email trials
- Privacy Policy: https://www.cloudflare.com/privacypolicy/

### Legal Disclosure

We may disclose your information if required by law or in response to:
- Court orders or subpoenas
- Legal processes or government requests
- Protection of our rights or safety

## Your Rights

Depending on your location, you may have the following rights:

### Access and Portability
- Request a copy of your data
- Export your license information
- Contact: zhurong0525@gmail.com

### Correction
- Update your email address
- Correct inaccurate information
- Contact: zhurong0525@gmail.com

### Deletion (Right to be Forgotten)
- Request deletion of your personal data
- Request device deactivation separately from personal-data deletion
- Contact zhurong0525@gmail.com, including for deletion of optional trial data or its deduplication record
- Identity verification, response deadlines, retention exceptions, backups, and provider records are handled as described under "Deletion Requests" above
- We will explain if deleting records needed for license verification would affect activation; a device deactivation request does not itself erase all personal data

### Device Management
- View this machine's information and cached license status: `pyobfus-license status`
- Release this machine's server activation slot and remove its local license cache on success: `pyobfus-license deactivate`
- Remove only the local license cache, without releasing the server slot: `pyobfus-license remove`
- You can activate on up to three devices at a time; activating another device releases the least recently used one
- Device release retains a release record subject to the 90-day limit and deployment timing described above
- A verified device license uses the local cache for three days, then attempts online re-verification. If that fails, including while offline, it falls back to a matching, unexpired cached license. A server response identifying revocation or expiry prevents fallback. Automatic device replacement does not erase the released device's local cache; CI licensing requires online verification for each build

## Rights Where the GDPR Applies

Where the GDPR applies to our processing of your personal data, you have the rights it provides, subject to its conditions and exceptions:

### Legal Basis for Processing
- **Contract performance**: License delivery and verification
- **Legitimate interests**: Fraud prevention, customer support, issuing optional trials and preventing repeat trials, and keeping backups
- **Legal obligation**: Tax compliance, payment processing

### Your GDPR Rights
- Right to access your personal data
- Right to rectification of inaccurate data
- Right to erasure ("right to be forgotten")
- Right to restrict processing
- Right to data portability
- Right to object to processing
- Right to withdraw consent, where processing is based on consent

### Exercising Your Rights
Contact us at: zhurong0525@gmail.com
- We respond within the deadlines required by applicable data protection law, including its rules for identity verification and any permitted extensions
- You may file a complaint with your local data protection authority

## Children's Privacy

pyobfus is not intended for users under 13 years of age. We do not knowingly collect personal information from children. If you believe we have collected information from a child, contact us immediately for deletion.

## International Data Transfers

Your information may be transferred to and processed in:
- United States (Stripe, Resend, and Google headquarters)
- Countries in Cloudflare's global network
- China and the United States, where the maintainer works and accesses backups and support correspondence
- Other countries where our service providers operate

International transfers are subject to applicable data protection law. Where that law requires a valid transfer mechanism or safeguards, those requirements apply to our use of the relevant provider. Contact us for information about the mechanisms applicable to your data.

## Cookies and Tracking

### Our Website and Software

**The pyobfus landing page (https://zhurong2020.github.io/pyobfus/) does not use cookies or tracking scripts.** Documentation hosted by Read the Docs and repositories hosted by GitHub are subject to those services' own policies.

The pyobfus CLI does not collect your code, build contents, or usage telemetry from obfuscation. The license server records latest verification/activity times to enforce licenses. These are license administration records.

Outbound requests cover license verification, device release, dependency-name lookups on PyPI, and optional email trial registration; see [Network behavior](../NETWORK_BEHAVIOR.md).

### Third-Party Services

When you use Stripe Checkout or visit third-party websites (Stripe, Resend), their privacy policies and cookie policies apply.

## Changes to This Privacy Policy

We may update this Privacy Policy from time to time. Changes will be posted on this page with an updated "Last Updated" date.

**Significant changes** will be communicated via:
- Email to active license holders
- Notice on our GitHub repository
- Updated documentation

This policy describes our data practices; continued use of the Software does not substitute for consent where consent is required by law. Changes do not override applicable statutory rights or authorise retroactive uses of previously collected data that require additional consent or another lawful basis.

## Data Breach Notification

If a personal data breach occurs, we assess the incident and make notifications to affected individuals and competent authorities where required by applicable law. The recipients, timing, and contents of those notifications follow the applicable legal requirements. This policy does not impose a separate universal 72-hour customer-notification guarantee or reduce any statutory notification obligation.

## Contact Us

If you have questions or concerns about this Privacy Policy or our data practices:

**Email**: zhurong0525@gmail.com
**GitHub**: https://github.com/zhurong2020/pyobfus
General support is provided on a best-effort basis without a guaranteed response time. Statutory privacy-request and notification deadlines remain applicable.

To help us identify a privacy request, you may include "Privacy Request" in the subject line. This is optional; no special wording is required to exercise applicable rights.

## Transparency

We believe in transparency. If you have questions about:
- What data we have about you
- How we use your data
- How to exercise your rights

Please contact us. We're happy to explain our practices in detail.

---

**pyobfus Professional Edition**
Copyright (c) 2025 Rong Zhu

Last Updated: 2026-12-01

## Summary of changes

- Explained optional email trial data, its purposes, and how to request deletion.
- Replaced the fixed 30-day deletion statement, the 48-hour response time, and the 72-hour breach-notification statement with handling under applicable law; removed the general statement of GDPR compliance.
- Corrected an earlier statement: device identifiers are stored as received, not hashed before storage.
- Clarified identity verification, statutory deadlines and exceptions, backup handling, and the distinction between support targets and legal duties.
- Clarified what Cloudflare, Stripe, Resend, Google (support email and encrypted backups) process, including billing details collected at checkout.
- Added 90-day device-history and 180-day post-trial retention limits, applying from the server update's deployment, with weekly cleanup.
- Clarified license activity records, automatic device replacement, and local cache/offline behavior.
