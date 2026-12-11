# Repo-local git hooks

This directory contains git hooks tracked alongside the repo. They are not
active by default in a fresh clone — git looks at `.git/hooks/` unless you
point it elsewhere.

## One-time setup per clone

```bash
git config core.hooksPath .githooks
```

After that, every clone-local git operation will pick up the hooks here.

## Hooks

### `pre-commit`

Three independent scans, each with its own bypass; scans 2 and 3 have allowlists.

#### Scan 1 — PII

Scans staged content using a local list of personal identifiers kept outside
the repository's tracked files. Hits print **`file:line` only**, never the
matched content or pattern list. No tracked files are exempt from this scan.

Create `docs/internal/pii-patterns.txt` in the **main checkout**, with one
extended-regex alternative per line; blank lines and lines starting with `#`
(optionally preceded by whitespace) are ignored. Keep the real patterns only
in this git-ignored, backed-up file. Do not copy them into public examples.

The hook resolves the main checkout via `git rev-parse --git-common-dir`, so
linked worktrees share the same private list. Set `PYOBFUS_PII_PATTERNS_FILE`
to use another local file (for example, a temporary synthetic list in tests).
When the file is missing, empty, or contains only comments/blank lines, the
hook prints a one-line notice to stderr and leaves the PII scan inactive;
the credential and customer-data scans still run.

Origin: the 2026-05-03 privacy cleanup; see `docs/archive/progress/V0.4_EXECUTION_LOG.md`
Sessions 13–16 for the engineering history.

**Bypass once** (for unusual cases):

```bash
PYOBFUS_ALLOW_PII=1 git commit ...
```

#### Scan 2 — credential material

Added 2026-09-07. The PII scan had no token coverage, so a credential pasted
into a file would have committed cleanly to this **public** repo.

Recognised shapes (high-signal prefixes only): Open VSX (`ovsxat_`), PyPI,
GitHub PATs and GitHub App installation tokens in legacy and stateless
formats, GitLab, npm, Anthropic, OpenAI, AWS
(`AKIA…`), Slack, Google API keys, and PEM private-key headers.

Deliberately **not** generic entropy matching. This repo ships a secret
*detector*, so broad heuristics would fight its own source and fixtures. The
pattern set was verified against every tracked file when added: zero
pre-existing matches.

On a hit the hook prints **`file:line` only, never the matched content** —
printing it would put the credential into the terminal and the shell history,
which is the thing the hook exists to prevent.

**Allowlisted files**: `.githooks/pre-commit` and `.githooks/README.md` — the
two files that enumerate the patterns themselves. To extend, edit
`SECRET_ALLOWLIST_RE`.

**Bypass once** — separate from the PII bypass on purpose, so waving through a
documented PII string does not silently also wave through a token:

```bash
PYOBFUS_ALLOW_SECRET=1 git commit ...
```

If a blocked credential was ever real, **rotate it**. Removing it from the
file is not a rotation.

#### Scan 3 — customer and business data

Added 2026-10-29, after a plan entry nearly published a customer's payment
and invoice details: scans 1 and 2 only know fixed personal words and
credential prefixes, so a customer e-mail or a Stripe object ID passed both.

Checks **newly added lines only** (existing tracked content does not block
unrelated edits) for:

- Stripe object IDs: `cs_live_`, `pi_`, `ch_`, `gcus_`, `cus_`, `po_`,
  `plink_`, `in_`, `we_` and similar prefixes followed by 14+ alphanumerics.
  Identifiers such as `pi_value` or `in_place_ops` do not match.
- E-mail addresses not on `CUSTOMER_EMAIL_ALLOW_RE` (documentation/test
  domains, the maintainer's public addresses, project and vendor support
  addresses). Source files (`.py`, `.ts`, `.js` …) and lock files are skipped
  for this check only: decorator syntax can resemble
  addresses.

Patterns live in `.githooks/customer-data-patterns.sh`, shared with the
`commit-msg` hook. Hits print `file:line` and the kind only. When added, a
replay of every tracked line found one real Stripe ID (removed separately)
and three false positives, which the allowlists now cover.

This is a backstop, not the rule. What belongs in public docs is decided by
the "Public vs private records" convention in `AGENTS.md`: amounts, dates
and "company buyer" can identify a customer without any e-mail or ID.

**Allowlisted files**: `.githooks/*` and `docs/archive/progress/V0.4_EXECUTION_LOG.md`
(`CUSTOMER_ALLOWLIST_RE` in `pre-commit`). A legitimate public address goes
into `CUSTOMER_EMAIL_ALLOW_RE`.

**Bypass once**, for a reviewed false positive:

```bash
PYOBFUS_ALLOW_CUSTOMER_DATA=1 git commit ...
```

### `commit-msg`

Added 2026-10-29. Applies scan 3 to the commit message (comment lines and
the scissors section excluded): commit messages are as public and permanent
as file content. Same bypass variable.

### `pre-push`

Added 2026-09-29. Runs `scripts/check.sh` (black, ruff, mypy, discovery
metadata, README links, `mkdocs build --strict`; about 10 seconds) before a
push leaves the machine. CI's lint and docs jobs call the same script, so a
push that passes this hook passes those two jobs.

Why: the documented local commands had drifted to a subset of CI
(`black pyobfus/` against ten paths in CI; no docs build at all). On
2026-09-20 one unformatted file under `tests/` turned main red for nine
consecutive pushes, and every open pull request with it; on 2026-09-29 a
broken docs link failed `mkdocs --strict`. Both would have stopped here.

Tests are not run by this hook: the four pytest roots and the Python/OS
matrix stay in CI and in the commands listed in `AGENTS.md`.

**Bypass once**, for a push that genuinely cannot pass locally:

```bash
PYOBFUS_SKIP_PREPUSH=1 git push ...
```
