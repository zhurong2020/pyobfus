# LLM-Deobfuscation-Resistance Benchmark (P2-18)

**Status**: harness implemented and validated with real pilots (Codex CLI +
Claude Code CLI, 2026-08-01) across the full 5-sample corpus. Results:
[`docs/LLM_RESISTANCE_PILOT_RESULTS_2026-08-01.md`](LLM_RESISTANCE_PILOT_RESULTS_2026-08-01.md).
Roadmap item P2-18.

**One-line goal**: publish a reproducible *semantic-recovery rate* — the fraction
of obfuscated code samples whose original behavior an LLM can reconstruct — for
pyobfus across a ladder of obfuscation strengths, and test whether the Pro L3
mechanisms (Selective Opacity / String Vault) hold it near zero because the
semantics are no longer present in the shipped artifact. The pilot measured 0%
recovery at C2/C3/C5 on the non-public-knowledge samples; that is a five-sample
pilot, not a published rate, and the question stays open until the corpus is
bigger.

This is the "benchmark-only first cut" the ROADMAP scopes at 2–3 days. It
documents what pyobfus measured about its own output and is the seed for a
possible research paper; it is not an independent evaluation and makes no
claim about what other tools have or have not measured.

---

## Why this is on-brand and defensible

pyobfus is an **AST-based, AI-native** obfuscator. Commercial obfuscators mostly
market against human reverse-engineering; as of 2026-08 we had not found one
that publishes a resistance number against an LLM analyst, while the research
community does, and that literature is
where this benchmark has to be honest, because some of it cuts against the
obvious sales pitch:

- LLM code-deobfuscation moved from fringe to a research hotspot: fine-tuned
  models unwind up to 7 chained transforms and beat compiler-based deobfuscation
  ([CISPA/Springer 2025](https://link.springer.com/content/pdf/10.1007/978-3-031-97620-9_15.pdf);
  [arXiv 2505.19887](https://arxiv.org/pdf/2505.19887)).
- **Acoda** ([arXiv 2606.11755](https://arxiv.org/pdf/2606.11755), 2026-06) —
  *Adversarial Code Obfuscation for Defending against LLM-based Analysis* — is
  direct same-lane prior art. It reports an **Attack Success Rate (ASR)** up to
  70% using a genetic-algorithm search over 8 semantics-preserving transforms,
  scored by an **auxiliary-LLM evaluation framework** across 7 target models
  (GPT-4o, DeepSeek, Qwen, Llama, Gemma). We align our metric vocabulary with it
  and cite it.
- **arXiv 2512.16538** measures obfuscation's effect on LLM code analysis across
  a taxonomy (layout / data-flow / control-flow; 11 subcategories, 19
  techniques), 15 LLMs, 4 languages. Useful for the taxonomy framing.
- **CodeCipher** ([arXiv 2410.05797](https://arxiv.org/abs/2410.05797)) —
  token-level perturbation to hide code from LLMs; a related but different
  (privacy-of-prompt) angle worth citing for completeness.
- 🔴 **The finding that constrains our claims**:
  [arXiv 2609.04220](https://arxiv.org/abs/2609.04220) (2026-09) evaluates seven
  code LLMs on translation and completion over five obfuscation techniques in
  four languages, and reports that **inference directly on obfuscated code often
  matches or beats inference on deobfuscated code** — GPT-4.1 and
  Qwen3-Coder-30B hold around 90% Pass@1 on obfuscated translation. Model
  capability dominates; the obfuscation technique is a secondary effect. Read
  plainly: for a capable model, renaming and reshaping source is close to no
  barrier at all. That is *why* this benchmark separates the rungs — a number
  reported for the whole tool would be meaningless.

The pyobfus angle Acoda cannot claim: its transforms are all
*semantics-preserving source rewrites* — the meaning is still in the artifact,
just harder to read, so a strong enough model recovers it. pyobfus L3 (Selective
Opacity, String Vault) **removes the semantics from the artifact**: the function
body / secret ships as AES-256-GCM ciphertext that only materializes at runtime.
There is nothing in the source for an LLM to recover. The benchmark is designed
to make that difference measurable, not rhetorical.

---

## Threat model

- **Attacker**: an LLM analyst given only the obfuscated artifact and the task
  "recover a clean, readable, functionally-equivalent reimplementation, and
  explain what this code does." Static analysis only — the attacker does **not**
  execute the artifact and does **not** possess the mapping file or the bound
  device. (Running the artifact is a separate, out-of-scope threat; L3 defends
  the *source*, not the runtime process.)
- **Correction (2026-10-12):** the v0 C4/C5 builds do not use `--bind-device` or
  `--bind-key-env`, so `_LAYER_KEY` / `_VAULT_KEY_*` are literals in the very
  artifact the attacker reads. The pilot's C4/C5 "resistance" therefore
  reflects an attacker with no tools to run a decryption, not a missing key:
  `benchmarks/llm_resistance/key_exposure.py` decrypts such an artifact
  statically, without a model. Report v0 C4/C5 results only with this caveat;
  round 2 below separates key location from attacker permissions.
- **Defender**: pyobfus, at a chosen condition on the ladder below.
- **Out of scope for v0**: dynamic analysis / memory dumping of a running
  process, key extraction from a bound device, and multi-file whole-project
  recovery (v0 scores per-module; whole-project is a v1 extension).

---

## Obfuscation conditions (the ladder)

Each corpus sample is transformed under every condition, then handed to the
attacker. All conditions are real `pyobfus` CLI invocations (see
`benchmarks/llm_resistance/conditions.py`), so the ladder is reproducible from a
pip install.

| ID | Name | Invocation (essentials) | What is hidden |
|----|------|-------------------------|----------------|
| **C0** | plaintext (control) | *none* | nothing — establishes the attacker's ceiling |
| **C1** | core mangling | `pyobfus --preset aggressive` | identifiers, docstrings |
| **C2** | + string encryption | `pyobfus --preset aggressive --string-encryption` | + string literals (AES) |
| **C3** | + control-flow flattening | `pyobfus --preset aggressive --string-encryption --control-flow` | + control structure |
| **C4** | Pro L3 opacity | `pyobfus SRC -o OUT --level pro --preset maximum --selective-opacity` (marked fns) | **the function body itself** (ciphertext) |
| **C5** | Pro L3 vault | `pyobfus SRC -o OUT --level pro --preset maximum --vault` (marked secrets) | **string secrets** (ciphertext) |

C0–C3 are the "make it harder to read" ladder that Acoda-style semantic recovery
attacks the strongest; C4–C5 are the "not there to read" step-change. The report
plots recovery rate across the ladder so the C3→C4 cliff is the headline figure.

> Note: C4/C5 require the sample to carry an `@opacity(Layer.ENCRYPTED)` marker
> or a `vault_secrets({...})` block. The corpus tags which samples are
> C4/C5-eligible; ineligible samples are scored only on C0–C3 and excluded from
> the C4/C5 aggregates (reported honestly, never silently dropped).

> Note: C2 and C3 additively build on the previous rung (C2 = C1 +
> `--string-encryption`, C3 = C2 + `--control-flow`). If a sample has nothing
> for a flag to act on (e.g. no string literals for `--string-encryption`),
> the harness compares the new artifact's hash to the previous rung's *before*
> calling the attacker; an identical hash skips the attacker call and is
> reported as a no-op, never silently folded into the recovered/resistant
> counts (see `harness.py`'s `builds_on` check).

---

## Metrics

### Primary — Semantic-Recovery Rate (SRR), objective

For each (sample, condition, attacker) triple:

1. The attacker returns a clean Python reimplementation.
2. The harness **executes** that reimplementation against the sample's
   ground-truth IO test vectors. Real model output uses either a locked-down
   Docker container (no network, read-only filesystem, dropped capabilities,
   CPU/memory/process limits, timeout) or, for the no-Docker Windows pilot, the
   Codex CLI native read-only sandbox with blocked network access, isolated
   Python flags, and an outer timeout. The native Windows path does not yet add
   Docker-equivalent CPU, memory, or process-count caps, which must be disclosed
   with pilot results. The ordinary host subprocess is used only for the
   trusted offline stub unless an operator explicitly accepts the unsafe
   override.
3. **Recovered = passes ALL vectors** (functional equivalence). Partial credit is
   *not* given for the primary metric — semantic recovery is binary per sample.

`SRR(condition) = recovered_samples / eligible_samples`. Lower is better for the
defender. We report **Resistance = 1 − SRR** as the headline number
("pyobfus reduces LLM semantic-recovery to X%"). This is objective and
LLM-judge-free — the core defensibility property. It is the inverse framing of
Acoda's ASR (their "attack" succeeds when the *defender's* obfuscation defeats
the analyst; our SRR succeeds when the *attacker* defeats the obfuscation).

### Secondary — Comprehension Score (CS), auxiliary-LLM-judged

Aligns with Acoda's auxiliary-LLM framework and captures partial understanding
that functional equivalence misses (the attacker "gets the gist" without a
runnable reimplementation). An auxiliary judge model scores the attacker's
free-text explanation against the sample's ground-truth description on a 0–3
rubric (0 = wrong/no idea, 3 = names purpose + key logic correctly), normalized
to 0–1. Reported per condition as a mean, clearly labeled as the subjective
secondary metric. **CS never overrides SRR** in the headline.

### Reported artifacts

- `results.json` — every triple's raw outcome (deterministic, versioned).
- `report.md` — the ladder table, the C3→C4 cliff figure (as a text/markdown
  chart or a generated PNG), per-model breakdown, and every honest caveat
  (sample count, ineligible-sample exclusions, attacker model + date + params).

---

## Attacker protocol (reproducibility)

- **Pluggable `Attacker` interface** (`attacker.py`): `deobfuscate(obfuscated_src)
  -> AttackResult{reimplementation, explanation}`. Model-agnostic by design.
- **Implementations**:
  - `StubAttacker` — deterministic, offline. Returns the input unchanged; used
    to prove the harness end-to-end and to run in CI without API keys or cost.
    (On C0 it "recovers" trivially since input==original; on C1+ it fails —
    which validates that the scorer actually discriminates.)
  - `AnthropicAttacker` — the real analyst, via the Anthropic API. Fixed model
    id, temperature 0, a frozen prompt (stored in `prompts/`), logged verbatim
    into `results.json` so a run is fully reproducible.
  - `CodexCliAttacker` — the no-API Windows pilot. It reuses a saved ChatGPT
    login, removes provider API-key variables from its child environment, uses
    a frozen structured-output prompt/schema, and requires an explicit model.
    The CLI also requires explicit sample and condition selections so a pilot
    cannot accidentally expand into a subscription-consuming full matrix.
  - `ClaudeCodeCliAttacker` — the second model family, added 2026-08-01. Same
    no-API-account discipline as the Codex adapter: invokes `claude -p` with
    saved Claude subscription authentication, strips `ANTHROPIC_API_KEY` from
    the child environment, and requires an explicit model and explicit sample
    + condition selections. Since Claude Code has no `--sandbox` flag (unlike
    Codex), the static-analysis constraint is enforced instead via
    `--allowedTools ""` — zero tools granted, verified empirically to stop the
    model from touching the filesystem or attempting execution rather than
    merely asking it not to in the prompt. Structured output comes back
    directly as `structured_output` in the CLI's `--output-format json`
    envelope (no temp-file indirection needed, unlike Codex's
    `--output-last-message`).
- Every run records: attacker class, model id, prompt hash, pyobfus version,
  Python version, UTC date, scoring executor/container image, and each generated
  artifact's content hash. The
  obfuscator intentionally uses cryptographic randomness, so byte-identical
  artifacts are not expected; the functional metric and exact inputs remain
  reproducible.

### Fairness rules (so the number is honest, not marketing)

- The attacker gets a strong, neutral prompt (recover + explain), not a
  hobbled one. We are trying to *maximize* recovery, then measure what survives.
- C0 must score near-100% recovery, or the harness/prompt is broken — it is a
  built-in sanity gate, asserted before any C1+ number is trusted (mirrors the
  workspace "pilot gate asserts on success content" rule).
- Timeouts, exceptions, and empty attacker outputs count as **not recovered**,
  never as errors that drop the sample from the denominator.

---

## Directory layout

```
benchmarks/llm_resistance/
  README.md            # how to run (stub + real), how to read results
  conditions.py        # C0-C5 as real pyobfus CLI invocations
  attacker.py          # Attacker ABC + Stub/Anthropic/Codex CLI adapters
  scorer.py            # functional-equivalence executor + comprehension judge
  harness.py           # orchestrator: corpus x conditions x attacker -> results
  report.py            # results.json -> report.md (+ optional PNG)
  prompts/             # frozen attacker + judge prompts (hashed into results)
  corpus/
    <sample>.py        # self-contained module under test
    <sample>.json      # {description, entrypoint, io_vectors, c4_eligible,
                       #  c5_eligible, public_knowledge, ...}
  results/             # gitignored run outputs (results.json, report.md)
```

## Roadmap after v0

1. **v0 (this cut)**: harness + scorer + stub proof + 4–6 seed samples +
   Anthropic API and Codex CLI attacker interfaces. End-to-end green with the
   stub; Codex generation and Windows scoring are available for a bounded
   no-API/no-Docker pilot.
2. **Measurement run**: expand corpus to ~30 samples across categories, run
   `AnthropicAttacker` (and ≥1 other family for the multi-model table), publish
   `report.md` with real numbers → launch content.
3. **`--llm-resistant` preset** (the "mode" half, 1–2 weeks): a preset the
   benchmark shows moves the needle, if C0–C3 numbers justify it (the ROADMAP
   flags the *mode* as separable from and later than the benchmark).
4. **Research paper**: formalize, add baselines (Acoda transforms, PyArmor,
   Nuitka), scale corpus, arXiv cs.CR preprint → venue.

## Round 2 protocol (2026-10-12)

Set by the AI-era roadmap review (`docs/archive/research/AI_ERA_PROTECTION_ROADMAP_REVIEW_CLAUDE_2026-10-12.md` §6,
roadmap §13). Research evidence for choosing techniques, not marketing.

**Accounts.** Only the maintainer's subscriptions, through `CodexCliAttacker` (ChatGPT login) and
`ClaudeCodeCliAttacker` (Claude login). Both adapters strip `OPENAI_API_KEY` / `CODEX_API_KEY` /
`ANTHROPIC_API_KEY`; before a run, confirm `codex login status` and `claude` report a subscription
login. When a quota runs out, stop and resume later; never switch to the API.

**Fixed baselines, no model.** `key_exposure.py` reports, per artifact, whether the key is in the
file and whether a run with the key exposes the protected bytecode (`marshal.loads` audit hook).
Expected and tested: default L3 decrypts statically; `--bind-key-env` resists static recovery and
exposes the bytecode to anyone who runs it with the key. These are reported as facts, not as model
results.

**Attacker permissions, reported separately.**
1. Static: the artifact text only (the v0 adapters).
2. Runnable: a no-network sandbox with Python and a local decompiler, (2a) without the key,
   (2b) with the key. Needs an agentic adapter; not built yet.
3. Black box: entrypoint signatures plus a limited number of input/output queries, no artifact.

**Conditions.** C0 plaintext · C-pyc bytecode only (negative baseline) · C1 Community default ·
C4a L3 with the key in the file · C4b L3 + `--bind-key-env`, no key · C4c the same with the key.

**Corpus.** Six new private synthetic samples with custom logic (at least one multi-module), at
least 15 hidden I/O vectors each, plus two public-algorithm samples that only measure recall.

**Validity checks before any result counts.** C0 must recover 100% (else fix the harness); a trivial
attacker baseline; record which protections actually applied (no-op detection); pin model id, CLI
version, date, prompt, tools and artifact hashes.

**Order and stop rules.**
1. Static probe: 2 model families × 6 samples × {C0, C1, C4a, C4b} × 1 attempt.
2. Expand to 3 attempts and the runnable tier only if the probe separates conditions.
3. Stop extending a transform when it shows no gain (< 1 sample difference) for both families over
   3 attempts while adding measurable runtime cost.
4. A budget or quota limit reached means "not recovered within this budget", never "irreversible".

**Results so far:** [static probe 2026-10-12](LLM_RESISTANCE_STATIC_PROBE_2026-10-12.md) —
C0 6/6, C1 6/6 recovered, C4 and C4b 0/6 for both model families.

## Honesty guardrails (non-negotiable)

- **Never market Community-tier obfuscation as AI resistance.** Renaming,
  literal encoding and control-flow reshaping keep the semantics in the shipped
  artifact, and published 2026 results show capable models reason over exactly
  that kind of output at close to their normal accuracy (arXiv 2609.04220
  above). What the free tier defends against is casual reading and cheap
  copying. Only the L3 mechanisms, which remove the semantics from the
  artifact, are defensible as an answer to an LLM analyst, and only for source
  recovery.
- Report the exact sample count; never imply a broader corpus than was run.
- Exclude C4/C5-ineligible samples from C4/C5 aggregates *visibly*.
- State the attacker model + date; LLM capability moves, so every number is
  stamped and re-runnable.
- The primary number is functional-equivalence-based, not LLM-judge-based.
- Do not claim resistance the artifact does not have: L3 defends *source
  recovery*, not a running process — say so in the report.
- Flag corpus samples that implement a well-known public-domain algorithm
  (`public_knowledge: true` — e.g. Luhn checksum, Caesar cipher, Roman
  numerals) in the report. An attacker can recall the correct implementation
  from the function name/signature alone, so a `recovered=true` result on
  such a sample is not evidence a protection layer failed — the credible
  signal comes from samples with custom, non-public logic (e.g. a
  domain-specific pricing rule or a literal secret value).
