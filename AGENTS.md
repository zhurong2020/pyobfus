# AGENTS.md — pyobfus

当前工作见 [TODO](docs/TODO.md)，最新发版证据见 [0.17.0 发布核验](docs/CORE_0_17_0_RELEASE_2026-12-11.md)。有本地接续记录时，冷启动先查看 `docs/internal/SESSION_STATUS.txt` 和 Git 状态。

Canonical, tool-agnostic guide for AI coding agents (and humans) working **on**
the pyobfus codebase. Tool-specific files defer here: `CLAUDE.md` imports this
file; Cursor / Windsurf / Aider / Codex read `AGENTS.md` natively.

> Looking to *use* pyobfus to protect your own code, not develop it? See the
> [`pyobfus-review`](skills/pyobfus-review/SKILL.md) skill (read-only: should
> we obfuscate this, and what breaks?), the
> [`pyobfus-protect`](skills/pyobfus-protect/SKILL.md) skill (do it, and verify
> the result), and the [`templates/ai-integration/`](templates/ai-integration)
> rule files instead.

## What this project is

pyobfus is an **AST-based Python code obfuscator** — framework-aware presets,
reverse stack-trace mapping for AI-assisted debugging, and a machine-readable
JSON CLI. A transparent, open-source alternative to PyArmor. The repo ships
**three Python distributions**:

- `pyobfus/` — the obfuscator (CLI + library). Published as `pyobfus`.
- `pyobfus_mcp/` — an MCP server exposing the tools to AI agents. Published as
  `pyobfus-mcp`.
- `pyobfus_runtime/` — the minimal redistributable runtime used by generated
  Pro artifacts. Published separately as `pyobfus-runtime`; it is not part of
  the Apache-2.0 core.

Plus `pyobfus_pro/` (commercial, license-gated features) kept source-separated
from the Apache-2.0 core.

## Setup

Use the repository-local **`venv/`** on WSL/Linux. If a `.venv/` directory
shows up, it is a Windows-side legacy environment (the checkout moved from a
Windows-synced folder into WSL on 2026-09-21 and did not carry it over); WSL
cannot reliably run its executables, so don't use it. Either activate `venv/`
first, or call tools through `venv/bin/...` directly.

**Operational boundary:** perform all local development, testing, builds,
release preparation, and maintainer commands for pyobfus Core, MCP, runtime,
and `pyobfus-action` from their WSL checkouts under `~/projects/`.
OneDrive copies are migration remnants or backups only: do not edit, execute,
build, commit, tag, or publish from them. Hosted GitHub Actions CI/release jobs
remain the expected remote exception to this local WSL-only rule.

```bash
python -m venv venv && source venv/bin/activate
pip install -e ".[dev]"
git config core.hooksPath .githooks   # once per clone — pre-commit (PII + credentials) and pre-push (scripts/check.sh)
```

## Build / test / lint — run before every commit

```bash
scripts/check.sh                       # black, ruff, mypy, README links, mkdocs --strict (~10 s)
venv/bin/pytest tests/                 # core suite (run each test root separately)
venv/bin/pytest pyobfus_mcp/tests/     # MCP server suite
venv/bin/pytest integration_tests/     # end-to-end CLI
venv/bin/pytest pyobfus_runtime/tests/  # redistributable runtime boundary
venv/bin/pytest benchmarks/llm_resistance/test_smoke.py benchmarks/llm_resistance/test_key_exposure.py
```

`scripts/check.sh` is the only list of lint/type/docs paths: CI's lint and
docs jobs call the same script, and the `pre-push` hook runs it before every
push. Do not replace it with a shorter hand-typed command such as
`black pyobfus/`; CI checks ten paths, and a file that only CI looked at
turned main red for nine pushes on 2026-09-20. To fix formatting, run
`venv/bin/black` on the paths the script reports.

Note: the core and MCP test roots are collected as **separate** pytest
invocations (CI runs them as separate jobs) — don't point one `pytest` at both
roots at once.

Tests must never read, write, or delete a developer's real pyobfus state under
`~/.pyobfus` (notably `trial.json` and `license.json`) or place generated run
counters in the real home directory. Bind module-level state paths and any
generated-code `HOME` / `USERPROFILE` lookup to pytest's per-test `tmp_path`.
The standard commands above must pass with the caller's normal HOME; requiring
`HOME=/tmp/...` is a test-isolation regression, not an accepted prerequisite.

**Independent Node/VS Code test root — `vscode-extension/`** (Node/npm,
not pytest; independent package, see `docs/VSCODE_EXTENSION_PLAN.md`):

Use Node.js 22.13 or later on the Node 22 line (the ESLint v10 development
toolchain requires it; CI uses Node 22).

```bash
cd vscode-extension
npm ci
npm run lint          # eslint
npm run typecheck     # tsc --noEmit
npm run pretest       # esbuild + compile tests to out/
PYOBFUS_PYTHON_PATH="$(cd .. && pwd)/venv/bin/python3" npm test
```

`npm test` needs a **resolvable interpreter with pyobfus actually
installed** for the real-contract integration tests
(`vscode-extension/test/suite/integration.test.ts`) — without `PYOBFUS_PYTHON_PATH` set, interpreter
resolution falls back to a bare `python3`/`python` on PATH (the
`ms-python.python` extension isn't active inside the plain
`@vscode/test-electron` test profile), which on a fresh machine likely
doesn't have pyobfus installed and fails 4 of the tests with a "no module
named pyobfus" error — not a real bug, just a missing env var. WSLg (or
any real X server) is required for `@vscode/test-electron` to launch;
`xvfb-run -a npm test` works too if there's no display available.

The test host defaults to the latest VS Code `stable` release because
`vscode-extension/.vscode-test.mjs` does not pin `version`. A new stable
release therefore downloads a new host into `vscode-extension/.vscode-test/`,
alongside older version caches. This is separate from the Python `venv/`;
an existing older host does not mean the latest host is already cached.
Keep this compatibility check current; do not pin an old host merely to avoid
a download or delete caches as part of a routine status check.

CI runs this as a separate, path-filtered workflow
(`.github/workflows/vscode-extension-ci.yml`, sets the same env var to
`${{ env.pythonLocation }}/bin/python`), not as part of the Python
`ci.yml` jobs above.

**Python 3.15 compatibility** shipped in Core 0.8.0 (2026-10-20, PR #108):
lazy imports (PEP 810) and comprehension unpacking (PEP 798) are preserved,
and CI runs 3.15 on all three platforms. See
[`docs/PYTHON315_SUPPORT_PLAN.md`](docs/PYTHON315_SUPPORT_PLAN.md) and
[`docs/PYTHON315_VALIDATION.md`](docs/PYTHON315_VALIDATION.md) for scope,
validation evidence and known limitations.

Core CI (`.github/workflows/ci.yml`) runs Ubuntu 3.9–3.15 and Windows/macOS
3.9, 3.14 and 3.15 on ordinary code pushes/PRs (13 cells). Scheduled and
manual runs cover all 21 OS/version cells. Core and CLI integration use
`pytest-xdist -n auto`; serial local pytest commands remain supported. Only
Ubuntu 3.11 collects coverage (printed in the job log; no external upload). Non-hidden `docs/**/*.md` prose changes skip
heavy jobs; lint and docs always run, and unknown paths trigger full CI.
`CI result` aggregates all CI jobs, accepting success/skipped and rejecting
failure/cancellation; the `protect-main` ruleset requires only `CI result` and
`CodeQL` (since 2026-10-21). Agents must not edit rulesets. Multi-command test
steps run under bash so the first failing pytest fails the job.
Core jobs time out after 30 minutes, CLI integration and L3 delivery after 15,
others after 10; `.github/workflows/ci.yml` defines the job limits.
New PR pushes cancel superseded runs; main runs are never cancelled by this policy.

Release validation must cover every maintained workflow pytest command, not
only the four local roots. Verify MCP SDK compatibility and Python 3.15 jobs
through their maintained hosted workflows, and run the complete manual 21-cell
matrix on the final release revision.

A release that changes agent-visible behavior (flags, exit codes, JSON fields,
licensing requirements, MCP tools) updates the agent-facing docs in the same
PR: `llms.txt` and `llms-full.txt` (plus their `docs/` mirrors),
`templates/ai-integration/AGENTS.md`, `skills/*/SKILL.md` and
`docs/.well-known/ai-catalog.json`. Keep `llms-full.txt` to current behavior
and feature minimum versions; history stays in `CHANGELOG.md`.

Every release also checks the patent boundary: mechanisms covered by the
pending patent application live only in `pyobfus_pro/` or `pyobfus_runtime/`,
never in the Apache-2.0 core (Apache-2.0 §3 would grant the patent rights for
core code). Public wording is "patent pending (CN 202610712171X, not yet
granted)", never "patented".

Targets: Python **3.9–3.15** must all pass. (Python 3.8 was dropped in 0.5.0 —
EOL 2024-10 — which removed the old `astunparse`/`@requires_py39` flakiness;
`docs/PYTHON38_COMPATIBILITY.md` is retained only as historical record.)

## Self-dogfooding boundary

Use pyobfus itself for read-only analysis/reporting and exercise obfuscation on
maintained canary fixtures or freshly built wheels; do not replace the public
package sources with a self-obfuscated tree. A current checkout must not be the
only verifier of artifacts it produced: pair it with the latest public release,
normal Python tooling, independent schema validation, hosted attestations, and
fresh-environment install tests as appropriate.

Self-scan findings are initially audit evidence, not an automatic blocking
gate. Do not exclude the whole `pyobfus/` tree or weaken a general detection
merely to make the repository's own report green. Suppress intentional patterns
only through a reviewed, precise rule with a technical reason; claim SARIF
`baselineState` only after a complete comparison. See
[`docs/SELF_DOGFOODING_BEST_PRACTICES.md`](docs/SELF_DOGFOODING_BEST_PRACTICES.md)
for the staged policy and current baseline.

## Repository layout

```
pyobfus/            # core obfuscator: cli.py, config.py, core/, transformers/
pyobfus_mcp/        # MCP server (FastMCP): pyobfus_mcp/{server,tools,_security}.py
pyobfus_pro/        # Pro edition (commercial license) — kept separate from core
skills/             # agent skills (pyobfus-review, pyobfus-protect) + plugin marketplace
templates/          # copy-in AI rule files + python-baseline bootstrap
tests/ · pyobfus_mcp/tests/ · integration_tests/
docs/               # CURRENT_PLAN_ZH.md / TODO.md / ROADMAP.md (active planning), threat model
cloudflare-worker/  # Pro license verification Worker
```

## Conventions

- **Public claims and legal commitments.** Describe protection and compatibility
  only within verified scope; do not imply guaranteed irrecoverability, security,
  compliance certification, or fitness for a customer's deployment. Avoid adding
  voluntary response/deletion deadlines, SLAs, indemnities, or expanded liability
  without explicit maintainer approval. Separate documented behavior, non-binding
  service targets, and applicable legal duties. Preserve mandatory rights and
  assess existing commitments before changing terms; notice alone does not make
  every change retroactive. Legal wording cannot substitute for operational controls.
  Apply [`docs/PUBLIC_COMMITMENTS_POLICY.md`](docs/PUBLIC_COMMITMENTS_POLICY.md).
  The 2026-11-25 legal drafts were independently reviewed and the maintainer
  decisions were synchronized in #252, merged 2026-12-02; the stated effective
  date is 2027-01-01. Continue monitoring replies without storing customer
  details in this public repository. The private review is
  `docs/internal/retention-acceptance-2026-11-25/CLAUDE_REVIEW_2026-11-25.md`.
- **Stable JSON contracts are mode-specific.** With `--json`, build/dry-run,
  `--init`, `--validate-config`, `--verify-provenance-manifest` and `--check-delivery`
  return `status` and `ai_hint`. Completed `--check` reports have `ai_hint` and
  `exit_code`, without `status`; completed `--unmap` reports have `ai_hint`,
  without `status`. `--list-presets` and `--init-config` emit text even with
  `--json`. MCP tool responses contain `status`, `ai_hint` and a machine-readable
  `next_tool`. Preserve each mode's fields and exit semantics; don't break
  these shapes without a version bump.
- **Dual license, separated source.** Never move Pro logic into the Apache-2.0
  core or vice-versa. Never commit Pro license keys or the Stripe webhook secret
  to this public repo.
- **Public repo.** This is `zhurong2020/pyobfus`, public. The pre-commit hook
  runs three independent scans: local personal-identifier patterns stored
  outside tracked files (see `.githooks/README.md`), credential shapes
  (Open VSX / PyPI / GitHub / GitLab / npm / Anthropic /
  OpenAI / AWS / Slack / Google tokens, PEM private keys), and — in added
  lines only — Stripe object IDs and e-mail addresses outside an allowlist;
  a `commit-msg` hook applies the last scan to commit messages. Keep all of
  them out of code, commits, and docs. Each scan has its own bypass
  (`PYOBFUS_ALLOW_PII=1` / `PYOBFUS_ALLOW_SECRET=1` /
  `PYOBFUS_ALLOW_CUSTOMER_DATA=1`) — waving through a documented PII string
  does not wave through a token. Credential hits print
  `file:line` only, never the value. If a blocked credential was ever real,
  **rotate it**; deleting it from the file is not a rotation. Details:
  `.githooks/README.md`.
- **Competitor comparisons are dated evidence, not evergreen claims.** State
  the review date, exact version/tier/platform and whether evidence is official
  documentation, public metadata or our own reproducible test. Do not
  generalize one tested configuration, use unsupported superlatives, or turn a
  historical price into a current claim. Link the central scope/disclaimer in
  `docs/COMPARISON.md`, acknowledge genuine competitor strengths, and recheck
  changeable facts before publishing.
- **Public vs private records.** Plans, TODOs, changelogs and commit messages
  in this repo are public and permanent. Sort every fact before writing it:
  - *Personal data* (customer names, emails, addresses, tax IDs, card or bank
    details, the maintainer's identity checks) — never here.
  - *Business-confidential* (per-sale amounts, payouts, customer counts and
    purchase dates, Stripe object IDs such as `cs_live_`/`pi_`/`gcus_`,
    account review or fraud details, support-case narratives) — private by
    default: git-ignored `docs/internal/` (backed up daily) or private memory.
  - *Engineering facts* (a code path was verified by a real case, a
    configuration gap needs a decision) — public, written abstractly: what
    happened and what must be decided, not who, when or how much.

  In a public doc, leave one sentence plus a pointer to the private record.
  With few customers, a date plus country plus "company buyer" identifies
  someone even without a name. The pre-commit hook catches some identifiers
  and Stripe IDs, not judgment calls.
- **Where dated records live.** Session closeouts, cold-start prompts,
  progress logs, superseded release records and finished research go in
  `docs/archive/{sessions,progress,releases,research}/` (see
  `docs/archive/README.md`), not the `docs/` root. Keep only current records
  (TODO, ROADMAP, current plan, latest release record) and product docs at the
  top level.

## 🟢 Patent gate — CLEARED 2026-06-17 (v0.5 Pro mechanisms now releasable)

A subset of v0.5 Pro mechanisms was held back under an active patent application
(申请号 202610712171X, priority date 2026-05-22). The gate condition — *patent
formality correction resolved and application status clean* — **was met on
2026-06-17** when CNIPA issued the 初步审查合格通知书 (preliminary examination
passed). Priority is secured, so public disclosure of these mechanisms no longer
risks the application.

These mechanisms shipped publicly in **Core 0.5.0**, following the controlled
Phase 5 merge (deliberate, one-time public disclosure); see
`docs/archive/releases/V0.5_RELEASE_PLAN.md` and `CHANGELOG.md`. The pre-merge disclosure gate
is complete. The permanent rules remain: `pyobfus-legal/` never enters git
(PII), and Pro/Core source stays separated. See `docs/CURRENT_PLAN_ZH.md` for
current planning and `docs/archive/progress/POST_V0.4_TODO.md` for historical patent/release context.

## Where to look next

- **Current work**: [execution tracker](docs/ROADMAP_EXECUTION_2026-11-16.md) →
  [TODO](docs/TODO.md) (next-work order) → [current plan](docs/CURRENT_PLAN_ZH.md)
  (operational facts and open decisions). The [0.17.0 release record](docs/CORE_0_17_0_RELEASE_2026-12-11.md)
  tracks final validation, publication and channel releases.
- **Architecture / repository ownership**: [`docs/PROJECT_STRUCTURE.md`](docs/PROJECT_STRUCTURE.md).
- **Community / Pro product boundary**: [`docs/EDITION_BOUNDARY_POLICY.md`](docs/EDITION_BOUNDARY_POLICY.md).
- **Active 6–12 month roadmap**: [`docs/ROADMAP.md`](docs/ROADMAP.md).
- **Maintainer-only actions / external waits**: [`docs/MAINTAINER_ACTIONS.md`](docs/MAINTAINER_ACTIONS.md).
- **Historical detail**: [`docs/archive/progress/AGENTS_MD_HISTORY.md`](docs/archive/progress/AGENTS_MD_HISTORY.md),
  [`docs/archive/progress/ROADMAP_HISTORY_2026-11-16.md`](docs/archive/progress/ROADMAP_HISTORY_2026-11-16.md) and
  [`docs/archive/progress/POST_V0.4_TODO.md`](docs/archive/progress/POST_V0.4_TODO.md); these are historical evidence.
- **Contributing**: [`CONTRIBUTING.md`](CONTRIBUTING.md).
- **Security policy**: [`SECURITY.md`](SECURITY.md).

## Edition-boundary rules

- Never paywall correctness, security fixes, compatibility, or the basic local
  ability to inspect, verify, and debug output.
- Put features in Pro when their primary value is stronger protection, broader
  protected assets, runtime/distribution control, buyer accountability, or a
  managed organization service.
- Do not remove an existing Community capability solely to increase conversion.
- For a mixed feature, prefer a Community local primitive plus a Pro managed or
  organizational layer.
- Every new capability or tier change must apply
  `docs/EDITION_BOUNDARY_POLICY.md`, record the user/buyer/problem/evidence in
  the PR, and update the edition-facing docs, config/help, tests, and changelog.
