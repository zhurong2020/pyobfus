# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.18.0] - 2026-12-30

### Added

- Pro cross-file L3 preview accepts TOML-selected synchronous instance methods,
  verified class/static methods and self-contained nested functions. Unstable
  targets, closure cells and ambiguous traceback identities fail the build.
  Requires the existing application key and runtime 0.1.1 or later within 0.x.

## [0.17.0] - 2026-12-11

### Added

- Restore a marked traceback with --mapping-dir DIR. Selection requires one
  marker ID and one matching saved mapping in the specified directory. An
  explicit --mapping FILE remains available.
- The Core wheel has a maintained CPython 3.15t smoke on Linux and macOS for
  Community build, execution and traceback restoration with the GIL disabled.
  Cross-file L3 continues to reject free-threaded builds.

- Community CLI and MCP delivery checks accept a private sensitive-assets manifest. Use `--check-delivery dist/ --sensitive-assets-manifest private-assets.json` to flag exact byte copies of declared assets. Keep the manifest private and outside the release tree. Low-entropy files can be guessed from their hashes. Opaque payloads remain unknown. Use gitleaks or TruffleHog for credentials.

### Fixed

- Detect stateless GitHub App installation tokens in the maintainer commit
  hook and the hardcoded-secret preflight scan. Both report locations and leave
  token values out of the output.

## [0.16.0] - 2026-12-02

### Security

- Add server-side licence Worker retention: remove device audit entries older
  than 90 days, replace optional email trial records with deduplication-only
  tombstones 180 days after trial expiry, and minimise legacy CI telemetry to
  `last_used`. Cleanup runs on writes/trial reads and a weekly sweep. This
  takes effect when the Worker is deployed (maintainer gate); no client change.

### Changed

- Directory `--check-delivery` scans now inspect detected top-level PyInstaller
  executables using the same bounded CArchive member checks as direct executable
  scans. Embedded findings use `<executable relative path>!<member path>` paths.
  JSON `inspection.frozen_executables` reports real `found` / `inspected` counts
  and, when any archive is inspected, aggregate `format`, `members_total`,
  `members_checked` and `unknown_members`. The expanded-member byte budget is
  shared across executables; at most 32 executable readers are attempted per
  scan. Uninspected executables and unknown members still warn with counts;
  malformed or oversized recognised archives exit 2. Wheels are unchanged.

### Fixed

- `--check-delivery` no longer reports an embedded PyInstaller member as an
  original-source leak when the build report records a byte-identical output
  (for example, a file left unchanged by the build). Directory files already
  had this exemption; executable members now share the same rule.
- A directory `--check-delivery` with an L3 (crossfile opacity) build report no
  longer reports a high `delivery.l3_build_mismatch` for a frozen delivery whose
  L3 release lives inside executable payloads. It reports the new medium
  finding `delivery.l3_unverified_frozen` instead (result stays `warn`, never
  clean). Source directories missing the L3 release manifest, or frozen
  directories that also contain L3-marked source files, still fail as before.

## [0.15.0] - 2026-11-15

### Changed

- `--check-delivery` recognizes PyInstaller CArchive executables and performs
  bounded checks of ordinary top-level members for mappings, private keys and
  byte-identical original sources. Embedded PYZ and marshalled code remain
  explicitly uninspected/warn, as do unrecognised member types. JSON separates
  `members_total`, `members_checked` and `unknown_members`; Windows member paths
  use forward slashes. Malformed or oversized archives exit 2. No
  PyInstaller dependency is required and no payload is executed or unmarshalled.
- Signed CI admission also trusts a standby issuer public key (`ci-2026-11b`),
  not yet used by the license server, so a future signer switch does not lock
  out clients from this release onward.

### Fixed

- `--check-delivery` compares bounded canonical marshal bytes when reference
  encoding varies between processes, avoiding false unknown-origin `.pyc` warnings
  without unmarshalling delivered data or relaxing source filename matching.
- Signed CI admission reports an upgrade hint when the issuer key is unknown
  to this client, while continuing to deny the build without exposing key IDs.

### Security

- Configure Worker CI admission limits per licence and per client IP, checking
  the IP limit before KV reads. Limiter outages fail open to preserve licensing
  availability. This server-side change is already deployed; no client change
  is included.

## [0.14.0] - 2026-11-11

### Security

- CI environment-key builds require request-bound, issuer-signed Ed25519
  admission instead of accepting an unsigned verification response. Proofs
  expire after at most five minutes (with one minute of clock tolerance) and
  are verified only at build admission; a running build may finish normally.
  Workstation registration and offline caches are unchanged. The license
  server serves the signed endpoint; clients older than 0.14.0 keep using
  the legacy endpoint. There is no unsigned fallback.
- Signed CI endpoint denials also disable caching, and inactive-state errors
  use fixed diagnostics rather than echoing stored status values.

### Changed

- Add the runtime dependency `PyJWT>=2.15.1,<3`.

### Fixed

- Restore the development mypy upper bound below 2.0 and keep automated
  version updates within it. Mypy 2.x reports the configured Python 3.9 target
  as unsupported while still returning success, weakening the type-check gate.

## [0.13.0] - 2026-11-07

### Added

- Community pre-commit hooks block pyobfus mapping and private-key files from
  commits and inspect built output before pushing; the filename checker supports
  versioned JSON results without printing private contents.

### Documentation

- README and the product pages state that selected Professional Edition
  mechanisms are patent pending (CN 202610712171X, not yet granted).

## [0.12.0] - 2026-11-04

### Security

- Enforce Pro build entitlement consistently across CLI flags, presets, YAML
  configurations, JSON CLI, MCP builds and direct library transforms. An active
  trial or valid license is required; registered cached/offline operation remains supported.
- Remove license keys and buyer email addresses from Worker issuance logs
  (license server deployed 2026-11-02 together with CI activation support).

### Added

- Device-free CI activation through the secret `PYOBFUS_LICENSE_KEY` environment
  variable, verified online once per build without persisting the key.

### Changed

- Pro builds in CI now need PYOBFUS_LICENSE_KEY or a registered runner.

### Fixed

- Keep development mypy below 2.0 so fresh development installations retain
  the configured Python 3.9 checking target.
- Correct Fernet string-encryption claims to AES-128-CBC with HMAC-SHA256
  (Fernet). Cryptography and generated artifact/runtime formats are unchanged;
  AES-256-GCM descriptions for other Pro mechanisms remain accurate.

## [0.11.1] - 2026-10-30

### Fixed

- Delivery inspection now rejects unsafe/duplicate wheel paths, external or
  directory symlinks, special files, oversized inputs and malformed evidence
  shapes with a structured error instead of reading without bounds or reporting
  a clean result. In-root regular-file symlinks remain supported. Limits are
  100,000 entries, 256 MiB per entry, 1 GiB total and 20 MiB per evidence JSON.
  Incomplete inspection exits 2; existing finding and warning exit codes remain.

## [0.11.0] - 2026-10-29

### Added

- `--check-delivery` now reports bounded `.pyc` origin evidence by comparing
  delivered bytecode bodies with adjacent source and, when supplied, the build
  report. Unconfirmed bytecode origin produces a `warn` finding. It also
  recognizes PE, ELF and Mach-O executable containers and warns that embedded
  frozen payloads were not inspected. Delivered bytecode is never unmarshalled;
  warning results retain the existing CLI exit-code-0 contract.

### Fixed

- Directory input that unambiguously imports itself as a Python package now
  retains its package name during cross-file planning. Absolute imports within it are included
  in module-attribute compatibility diagnostics instead of being mistaken for
  external imports. The new opt-in `--preserve-unproved-module-attributes` mode
  retains project export spellings at these sites instead of emitting a known
  mismatched access; it can reduce name obfuscation. The default build warning
  now calls out the runtime risk.

## [0.10.0] - 2026-10-27

### Added

- Preview `--crossfile-opacity` (Pro): opt-in multi-module L3 + application-key
  mode. Its Core preflight validates the supported
  envelope (Pro level, cross-file directory input, TOML-only selection via
  `--opacity-config`, an application key source via `--bind-key-env`, `--jobs 1`,
  all other build-fusion fields at defaults, CPython build interpreter) and a
  stable top-level-function binding plan. See docs/CROSSFILE_OPACITY_DESIGN.md.
- Crossfile-opacity planning (slice B): a Core correspondence table mapping each
  original top-level-function binding id to the final name Core emitted for it,
  derived from the finished cross-file name mapping (not AST node identity) and
  scoped to each definition module, so same-named functions in different modules
  and re-exports resolve correctly. Preview-only planning metadata; no build
  output or protection yet.
- Crossfile-opacity Pro adapter (slice C): encrypts an explicit set of final
  (renamed) top-level functions and rewrites each into an L3 stub keyed by the
  application-provided runtime key. The runtime key is referenced directly as
  `provided_key("<ENV>")` -- the raw key is used only in-process for build-time
  encryption and never appears as a module constant. Helper, cipher-constant and
  import-alias names are allocated to avoid collisions; the module docstring and
  `__future__` prologue stay ahead of injected code; every target is round-trip
  verified in the build process and the emitted source is scanned for key leaks.
  Compile-only (never executes the user module).
- Crossfile-opacity debugging + report (slice D): each encrypted function's
  code is stamped with a dedicated `<pyobfus-l3:<build-id>:<file>>` frame
  identity (no source line is shown for it), and a Community name-only restorer
  resolves those frames to the original function name via a private
  `encrypted_code` table -- matched exactly, with no reconstructed original line
  and no guessing for unknown build ids/names. Adds a counts-only shareable
  report (mode, eligible/encrypted/rejected counts, reason histogram, runtime
  and interpreter requirements, key-source type + env name, non-secret build id)
  that carries no original names. Preview-only planning/debug metadata.

- Crossfile-opacity end-to-end preview (slice E): explicit TOML-selected
  top-level functions run through Core rename and the Pro adapter; a stdlib-only
  interpreter/magic/GIL guard precedes runtime/provider initialization. The
  private v1 mapping persists encrypted frame names and selection metadata;
  Community `--unmap` restores names only for exact L3 frame identities.
  Private staging publishes metadata before a no-clobber completed directory,
  with inode-based interrupted-build recovery. Delivery checking detects
  incomplete, modified and mixed builds via completion identity and digests.
  Requires fresh destinations, existing parents on the same filesystem,
  `--save-mapping`, `--jobs 1`, and a valid Pro license/trial. Unproved project
  module attributes and unsupported auxiliary writers are rejected. The
  existing runtime 0.1.1 contract is sufficient; no runtime API changes.

### Fixed

- L3 delivery checks require the completion manifest whenever artifact files
  declare an L3 build, even when no private build report was supplied.

- Selective opacity now binds runtime dispatch before the first encrypted
  decorator even when an existing runtime import appears later in the module
  or imports dispatch only under an alias. Module docstrings/future imports
  remain ahead of injected helpers.
- v1 mapping restoration uses Python Unicode identifier tokens and NFKC
  normalization, with ambiguous normalized aliases left unchanged. Non-ASCII
  name prefixes now restore in real generated traceback frames.
- `--unmap --json` preserves Unicode via ASCII JSON escapes on narrow output
  streams. Plain text that cannot be encoded fails with exit 2 and guidance
  before writing the trace, instead of crashing with UnicodeEncodeError.

## [0.9.1] - 2026-10-24

### Added

- `--trace-encoding` selects the encoding of traceback files and piped stdin
  for `--unmap`; the default UTF-8 reader also accepts a UTF-8 BOM.
  Piped stdin now defaults to UTF-8 rather than the Python stream's encoding;
  use `--trace-encoding` explicitly for locale-encoded pipes. Interactive
  console input remains decoded by Python.

### Fixed

- `--unmap` reports unreadable or incorrectly encoded trace input with exit 2
  and encoding guidance instead of an uncaught decoding exception. Legacy
  Windows logs can be restored with `--trace-encoding cp1252`.
- Pro selective opacity preserves module docstrings and keeps injected helpers
  after future imports, so docstring-plus-future modules compile correctly
  through the pure transformer API.

## [0.9.0] - 2026-10-23

### Added

- Community file-scoped mapping for `--no-cross-file` directory builds.
  Version-2 mappings restore per-frame names and available statement locations
  without conflating short names reused by different files. Supports Windows
  paths and ExceptionGroup frame headers; ambiguous roots/names, external frames,
  and out-of-range lines remain unresolved. Excerpts and unframed messages stay
  artifact text. Explicit marker mismatch disables restoration; absent markers
  leave build identity unverified. Version-1 readers/writers remain supported
  for existing build modes. Independent builds requesting mapping rebuild even
  with `--incremental`, retaining only current successful outputs in the mapping
  and trace-marker target list.

### Fixed

- Target repository formatting at the minimum Python 3.9 syntax and keep mypy
  below 2.0, preserving its Python 3.9 checking target without version warnings.

## [0.8.0] - 2026-10-20

### Added

- Python 3.15 support, including native lazy imports and comprehension
  unpacking, with three-platform Core/runtime CI and 3.15 CLI/MCP checks.
  Preserve the four new builtins and verify clean Core/runtime/MCP installs.
  See [validation scope](docs/PYTHON315_VALIDATION.md) for target restrictions.

### Fixed

- PY315-1: retain lazy import fields when rewriting imported symbols. Pro
  import obfuscation preserves lazy imports and modules using
  `__lazy_modules__`; injected runtime helpers do not merge into lazy imports.
- PY315-2: accept missing dictionary-comprehension values throughout import,
  module-attribute and lexical binding analysis for PEP 798 unpacking.
- Match Python 3.15's `<lambda>` and `<genexpr>` symbol-table names in both
  lexical planners, preserving local and imported references.


## [0.7.5] - 2026-10-18

### Fixed

- Preserve parentheses around starred tuple subscripts on every builder, so
  Python 3.9-compatible source does not acquire a Python 3.11 requirement
  (defect O). Builds reject newly introduced PEP 646 starred subscript syntax
  with the existing compatibility error and file/line diagnostics. Mixed slice
  subscripts such as `a[1:2, *xs]` retain their valid Python 3.11+ syntax.
- Detect `sys.modules` mutator calls and `|=` through supported import and
  assignment aliases before proving cross-file module attribute rewrites.
  Registry mutations now produce the existing `module_attribute.modules_store`
  check reason and unproved-access build warning; ordinary objects and read-only
  registry calls retain their existing behavior. Incremental builds invalidate
  cached module attribute analysis from earlier versions.

## [0.7.4] - 2026-10-18

### Fixed

- Preserve pre-3.12 f-string syntax when building on CPython 3.12.0–3.12.8
  (defect N), including nested expressions and format specifications. Core and
  Pro source generation share the CPython 3.13 quote selector on these builders.
  Other builders retain their existing output bytes. Builds reject newly
  introduced PEP 701 syntax with `FStringCompatibilityError` and a file/line.
- Ordinary object and local `.modules[...]` writes/deletes no longer disable
  module attribute rewriting for an entire project. Resolved `sys.modules`
  stores (including import aliases and from-imports) and uncertain imported or
  possible-sys receivers retain the conservative project-wide guard.

### Added

- Community `--check` reports "output requires Python >= 3.12" for source
  using PEP 701 f-string syntax. The advisory is medium when the declared
  minimum or project `requires-python` lower bound is below 3.12, otherwise
  informational; check exit-code rules are unchanged.
- Module attribute compatibility advisories include stable `reason` codes and
  readable refusal explanations. Cross-file build stats and build reports expose
  `module_attribute_accesses_unproved`; positive counts produce a stderr warning
  and an AI hint to run `--check`, including on incremental cache hits. Package
  initializer and import-cycle proof rules remain unchanged.

## [0.7.3] - 2026-10-15

### Fixed

- Preserve statically assigned `enum.global_enum` member names automatically in
  single-file and directory builds, including references, `__all__`, imports,
  and module attribute access. Modules with a module-level `__getattr__` retain
  their binding names too, keeping standard-library `calendar` exports usable.
  Non-static enums conservatively preserve all module names and import bindings
  with a planning warning and `--check` advisory instead of refusing the build.
  Package initializers with non-static enum injection preserve their package
  dependencies too, keeping the standard-library `re` package usable; `exclude_names`
  remains effective. Consumer binding spellings are reserved against generated
  name collisions even when function-local renaming is disabled.
- Add artifact execution regressions for global rebinding of imported names by
  assignment and re-import (already fixed in 0.7.2, PR #99).
- Project-internal wildcard forwarding modules now register importable bindings
  consistently with their source modules (defect M). Statically enumerable
  wildcard imports expand into explicit imports, including relative imports,
  chains, literal `__all__`, and same-name overrides. Proved module attribute
  access follows the existing cross-file rules. Dynamic, conditional or cyclic
  wildcard namespaces preserve project global spellings with a build warning;
  external wildcard imports retain their behavior. `--verify-names` checks
  statically expanded internal wildcard modules instead of skipping them.

## [0.7.2] - 2026-10-14

### Fixed

- Cross-file import references now resolve their lexical bindings instead of
  sharing one module-wide import map. Function, nested-function and async
  aliases no longer overwrite module imports with the same name (defect I).
  Definition-time expressions, closures, global/nonlocal declarations, class
  boundaries and comprehension scopes retain their Python binding rules.
  Imported globals are coordinated with local renaming, and module-attribute
  rewriting can handle aliases that share a spelling with a direct import in
  another scope. Ambiguous bindings preserve local import aliases; dynamic
  module rebinding that cannot be synchronized safely rejects the build with
  an `exclude_names` hint. PEP 695 defaults and type-alias values, and Python
  3.14 deferred variable annotations, now follow their compiler scopes.
  Unrecognized import scopes preserve module names and report the reason.
  Exception and pattern capture bindings stay synchronized with their uses;
  module `exec`/`eval` and namespace writes retain conservative handling while
  read-only `globals()` and standalone deletion keep normal rewriting.

## [0.7.1] - 2026-10-14

### Added

- `--verify-names` (Community) fails the build (exit 1) when a generated
  module has a newly unbound global name absent from its source baseline,
  the defect class that compiles cleanly and raises `NameError` only when the
  line runs (an aliased import renamed at the call site but not at the import,
  a decorator, a class-body reference). `--verify-syntax` cannot see these.
  The source baseline is taken before anything is written, so an in-place
  build (`-o` equal to the input) is still compared with its real source.
  Static analysis with the standard library (`ast`, `symtable`); nothing is
  imported or executed. Missing, unreadable or unparsable output fails the
  check. Star-import modules are listed as skipped with partial-coverage
  warnings. Successful JSON and build reports retain a separate
  `name_verification` result, including on incremental cache hits. Python
  encoding declarations and UTF-8 BOMs are respected; bare `global`
  declarations are not bindings and class-only names are scoped correctly.
  Findings are possible NameErrors; dynamic bindings and control flow are
  not proved. Motivated by a downstream directory build that passed
  `--verify-syntax` on 0.5.28 and then failed every run with
  `name 'I72' is not defined` (defect G, fixed in 0.6.1); the check flags that
  build in about a second, and on current `main` it reports the known
  `calendar.py` limitation (C) while passing `json`, `email` and a 71-module
  application build. PR [#98](https://github.com/zhurong2020/pyobfus/pull/98)
  ships in 0.7.1; see [name verification](docs/NAME_VERIFICATION.md)
  for coverage and limitations.

- `--check-delivery PATH` (Community) checks what you are about to ship, an
  output directory or a `.whl`, after packaging. It fails (exit 1) on a pyobfus
  mapping file (recognised by content), a private key such as the
  `--scrub-traceback` key, or a file byte-identical to an original source
  (with `--provenance-manifest`), and warns about Python files the build
  report does not list as outputs and Pro options the report says were skipped
  or only partly applied (with `--build-report`). It reads and hashes files
  only; nothing is imported or executed and no file content is printed. An
  empty result is not a security guarantee: use credential scanners and wheel
  linters alongside it.

### Fixed

- `--check` no longer reports a dotted settings key or code assigned to a
  credential-like name (`PRIVATE_KEY = "app.private_key"`) as a possible
  hardcoded secret. Known credential shapes are still reported regardless of
  the name.

- **Pro:** builds with `--selective-opacity` or `--opacity-config` now warn when
  opacity rules matched methods or nested functions, which the pass does not
  encrypt (previously they were skipped silently), and `--build-report`
  records `l3_functions_encrypted`, `l3_skipped_methods` and
  `l3_skipped_nested` (counts only, no names). Builds without an L3 pass keep
  their report shape.

## [0.7.0] - 2026-10-12

### Changed

- Directory builds now enable `crossfile_module_attributes` by default, across
  Community/Pro presets and CLI/MCP entry points. Existing users with eligible
  module-object reads/calls receive changed artifact bytes and mappings.
  **After upgrading, rebuild the complete project and regenerate both artifacts
  and mapping. Old mappings cannot restore the new artifacts.** Incremental
  cache signatures include the effective switch value and reject old-default
  output. Use `--no-crossfile-module-attributes` or YAML
  `obfuscation.crossfile_module_attributes: false` to restore legacy output.
  Unsupported uses still require `exclude_names`; run directory `--check`
  before distributing the rebuilt project.

- Directory discovery now prunes virtual environments identified by `pyvenv.cfg`
  or `conda-meta/`, plus `site-packages`, `dist-packages`, `node_modules`,
  `__pycache__`, `.git`, `.hg`, `.svn`, `.tox`, `.nox`, `.mypy_cache`,
  `.pytest_cache` and `.ruff_cache`. This avoids scanning or obfuscating bundled
  dependencies and tool state. Checks report skipped directory paths and counts;
  verbose builds show a summary. Set `obfuscation.skip_environment_dirs: false`
  in YAML to restore legacy discovery. Explicit input roots and single files
  remain processable; ordinary `build`, `dist`, `env` and `venv` source directories
  remain included unless they contain an environment marker. Configurations
  generated by `--init` still exclude `venv`, `build` and `dist` explicitly and
  now also set `skip_environment_dirs: true`.

### Added

- Proved module-attribute reads/calls now use the defining export's emitted
  identifier, including unconditional absolute, dotted, relative and
  function-local imports and static package re-exports. Explicit aliases retain
  their spelling. Directory `--check` suppresses H advice for scheduled edits
  and reports retained unsafe project-module accesses, competing stores/deletes,
  literal dynamic-import results, imported module member chains (including
  aliases and package re-exports), escapes, reflection and mutation with medium
  `compatibility_advisory` preservation advice. Already preserved hazard names
  receive informational mitigation; single-file checks do not add H advice.
  Conditional/ambiguous bindings, assignment aliases, dynamic access, executable
  initializers, namespace packages and cycles still need `exclude_names` or
  direct symbol imports. Detected hazards invalidate the affected module's
  proofs; unknown dynamic targets require an explicit API preservation boundary.
  Importer namespace exposure (`globals`, module-level `locals`/`vars`,
  `sys.modules`, function/frame global dictionaries) now rejects its module
  import bindings and retains medium advice at affected accesses. Function-local
  imports remain eligible unless their own namespace is exposed by `locals`/`vars`;
  existing conservative exec/eval guards still apply.

- `--check` reports `enum.global_enum` module-name injection as a medium
  `compatibility_advisory`; preserve injected names with `exclude_names`.

- `--unmap` restores original relative file paths and statement-level line numbers
  in standard CPython traceback frames, retaining output locations for comparison.
  JSON adds `frames` and `line_map`. Rebuild and save a mapping with a release
  containing line-map support (after 0.6.1); old mappings still restore names.
  Code excerpts restore names as in 0.6.1; caret columns still follow artifact text.
  Deployment-root votes require complete mapping-key path suffixes and resolvable
  locations; known obfuscated function names take priority over ordinary frames.
  Frames outside the selected root stay verbatim, without source locations or
  generated labels; tied root scores remain unresolved with an explanatory hint.

- Saved Community mapping files can include relative file paths and statement-level
  output-to-source line tables, queried through `ObfuscationMapping.resolve_location`.
  Mapping format v1 and marker IDs remain compatible with older readers. Generated
  statements are distinguished from source code; Pro fusion text passes omit line
  tables with a reason.

- Community `--check` now flags potential hardcoded secrets by common credential
  shapes or sensitive literal contexts (`hardcoded_secret`). Reports locations
  without values; medium/info findings do not change exit codes. Obfuscation
  does not hide string values. This is a coarse screen: use gitleaks or
  detect-secrets for a full scan, and rotate credentials previously shipped or
  committed.

### Fixed

- **Pro artifacts built with `--bind-key-env` or `--expire-warn-days` (0.5.30
  and later) failed on the published `pyobfus-runtime` 0.1.0** with
  `ImportError: cannot import name 'provided_key'` or `TypeError: ... 'warn_days'`:
  the runtime functions they call were added to the runtime source after 0.1.0
  was released. `pyobfus-runtime` 0.1.1 contains them and the builder now
  requires `pyobfus-runtime>=0.1.1,<1`. **If you shipped such an artifact,
  install runtime 0.1.1 on the target.** Every repository test had imported
  the runtime from source; a new integration test installs the runtime wheel
  into a fresh environment with `pip install --no-index` and runs the
  artifacts there, and CI now fails when the runtime source changes without a
  version bump (`scripts/check_runtime_version.py`). The runtime's build
  requirement is now `setuptools>=77` (its PEP 639 licence expression did not
  build with the declared `>=61`, for example in offline builds without build
  isolation).

- Build-fusion option checks now run on the merged configuration, so YAML
  `vault: true` with `bind_key_env` is rejected like the CLI flags were
  (previously the vault key was baked into the artifact while the build
  appeared to use the application-provided key). `--fingerprint` now warns
  when it has no effect: without an L3 layer, or together with
  `--bind-device` / `--bind-key-env`, which replace the per-buyer key.

- Directory builds now name every requested Pro build-fusion option that
  does not run in cross-file mode (previously the note listed five and
  omitted key binding, expiry, run limits, platform policy and embedded
  data), and `disabled_transforms` in `--dry-run --json` / `--build-report`
  lists them all.

- Builds warn when `--save-mapping` points inside the output directory, and
  `--scrub-traceback` builds warn that the private key file written next to
  each output (`<output>.scrub.key.pem`) must be moved out before shipping.

- Directory (cross-file) builds dropped PEP 695 type parameters from renamed
  top-level definitions: `def first[T](items: list[T]) -> T` was emitted as
  `def I1(items: list[T]) -> T`, and the module failed with `NameError` on
  import (Python 3.12+; 0.6.1 and earlier). Renamed functions, async functions
  and classes now keep every field, including their source-line entry in the
  mapping. Single-file builds were not affected.

- Single-file and directory outputs preserve the original shebang and UTF-8
  encoding declaration and copy POSIX executable bits. Non-UTF-8 declarations
  are dropped because generated files are written as UTF-8; verbose builds
  explain the omission. Source decoding follows PEP 263, including UTF-8 BOMs.
  Line maps include the restored prologue and subsequent trace markers.

- Directory builds combining `--save-mapping` with `--no-cross-file` now warn
  that no mapping is written, instead of silently omitting it. Independent
  per-file renaming can collide and needs file-specific name tables.

## [0.6.1] - 2026-10-10

Fixes two bugs where a build reported success but the output failed at run
time. Both affect 0.6.0 and earlier: rebuild from the original source, keep the
new mapping with the new build, and rerun your application tests. Parameter
names are now kept by default, so mapping numbers change and old mappings
cannot decode new builds.

### Fixed

- Single-file builds preserve parameter names by default. In 0.5.32 and
  0.6.0, keyword calls could raise `TypeError`, and mixed signatures with
  `**kwargs` could silently bind arguments incorrectly. Explicit false still
  renames parameters and emits a warning in text and JSON `stats.warnings`.
  `--check` reports a medium compatibility advisory for syntactic same-file
  keyword calls or `**` forwarding when parameter renaming is enabled.

- Directory builds now keep explicit import aliases and their references in sync,
  including relative imports and chained re-exports. This fixes a runtime
  `NameError` affecting 0.6.0 and earlier releases, with function-local renaming
  both enabled and disabled. Rebuild affected output from the original source
  and retain the matching new mapping.

### Changed

- `preserve_param_names` defaults to true for unpreset, safe, balanced and
  aggressive builds (including inherited presets); framework/library presets
  retain true. `--init` templates also use true. Explicit YAML false or
  `--no-preserve-param-names` retains the unverified legacy behavior. Restore
  preservation with YAML true or `--preserve-param-names`. Rebuilding removes
  parameter mapping entries and can shift other mapping numbers: keep each
  artifact paired with its own mapping; old mappings cannot decode new builds.
  Cross-file directory builds (the default) still preserve parameters
  regardless of this option; legacy `--no-cross-file` directory builds follow it.

## [0.6.0] - 2026-10-08

Directory builds now rename function-local variables by default, so their
output differs from 0.5.32: rebuild from the original source, keep the new
mapping with the build, and rerun your application tests. Use
`--no-crossfile-local-names` to keep the 0.5.32 naming. This release also fixes
three renaming bugs that 0.5.32 already had (see Fixed).

### Added

- Community cross-file builds rename function-local bindings with deterministic,
  build-wide unique names, closure-aware references, and private reverse mappings.
  Parameters, methods, attributes, lambda/comprehension bindings, class bodies
  and the names of functions/classes defined inside functions remain preserved
  (their `__name__` drives Flask endpoints, Click commands and name-keyed
  registries). Reflection-sensitive functions and their enclosing scopes
  are skipped and counted; unaliased dotted imports and generic type parameter
  files are also conservatively skipped. Names required by string/future
  annotations and private class name mangling are preserved. Enabled by default in all presets;
  disable with `--no-crossfile-local-names` or YAML `crossfile_local_names: false`.
  Explicit global declarations follow the module mapping, including inside closures.
  Local reverse mappings use an optional `locals` section in mapping v1;
  `modules` retains its module-level original-to-obfuscated contract. If lexical
  planning fails (including compile-time errors such as a late `global`
  declaration), only that file skips local renaming, with a warning and
  `local_files_skipped` / `local_functions_skipped` counts; the `--json`
  `ai_hint` says how many files kept their local names. Frame-based reflection
  (`inspect.currentframe().f_locals`, `sys._getframe().f_locals`) is not detected;
  disable local renaming for code that reads locals by their original spelling.

### Fixed

- Single-file builds in 0.5.32 renamed class annotation fields, breaking even
  same-file dataclass keyword construction and changing repr, `asdict()` and
  JSON keys. All class-body annotated Name targets are now preserved, covering
  annotation-driven dataclasses, NamedTuple, TypedDict, pydantic and attrs,
  including same-file inheritance. The file-wide map preserves these spellings
  elsewhere too; unrelated renaming and directory mode keep their policy.
  Unannotated/dynamic fields and class/qualname identity changes remain outside
  this fix; see the support matrix.

- Single-file builds in 0.5.32 renamed functions and classes defined inside
  functions, changing `__name__` and breaking Flask factory endpoints, Click
  commands and name-keyed registries. These definition spellings are now
  preserved in every preset, including async function scopes. The single-file
  map is file-wide, so same-named definitions/references elsewhere in that file
  are also preserved. Other module definitions, methods and attributes retain
  their existing policy. Dataclass fields and enclosing `__qualname__` prefixes
  are outside this fix; see the support matrix.

- Directory builds in 0.5.32 and earlier could rewrite class-body references
  to already bound methods or attributes as same-named module functions or
  imports, breaking patterns such as `calendar.py`'s
  `firstweekday = property(getfirstweekday, setfirstweekday)`. Cross-file
  builds now preserve class bindings in execution order, while still renaming
  earlier global references and globals in methods, lambdas and comprehension
  bodies. Conditional class bindings use a conservative may-bind policy;
  see the support matrix for its limits. Class-local imports retain their
  attribute names and class/function `__all__` lists are no longer rewritten
  as module exports. Applies with `crossfile_local_names` enabled or disabled.

## [0.5.32] - 2026-10-07

### Fixed

- **Directory builds no longer break same-module decorators, base classes,
  metaclasses and lambdas.** In the default cross-file mode, a module-level
  name used as a decorator (`@logged`), a base class (`class Child(Base)`), a
  `metaclass=` keyword, a lambda default or a bare lambda body kept its
  original spelling while its definition was renamed, so the obfuscated
  module raised `NameError` on import. Imported names used as function
  decorators had the same problem. The cross-file transformers visited these
  expressions but discarded the renamed node; the results are now assigned
  back. Reproduced on 0.5.10 through 0.5.31. If you shipped a directory build,
  rebuild and rerun your tests.

## [0.5.31] - 2026-10-07

### Changed

- **Community / Pro packaging now follows a durable buyer-value policy.**
  Community remains a complete workflow for reliable obfuscation, inspection,
  verification, and debugging; Pro is grouped by protection strength,
  protected assets, distribution control, and accountability. New features and
  tier changes must apply `docs/EDITION_BOUNDARY_POLICY.md` and keep all public
  surfaces in sync. The README now surfaces the resulting product advantages—
  unlimited Community projects, diagnosable protection, verifiable builds,
  local portable delivery, and explicit security claims—without duplicating
  its detailed feature inventory. GitHub Pages now follows the same hierarchy:
  free adoption first, task-oriented Protect/Check/Verify/Debug/Automate paths,
  and Pro value grouped by commercial outcome rather than a flag inventory.
  The repository README is now a concise project gateway with a maintained
  Simplified Chinese entry page; detailed manuals remain in Read the Docs.
  A shorter, public `llms.txt` is shared by the repository, RTD and Pages so
  Agents receive auditable guidance rather than hidden User-Agent content.
  A stable Chinese Pages entry now routes readers to the single Chinese
  overview and the canonical English example; RTD links to those same sources
  instead of maintaining translated or example copies. Product-page copy now
  explains source protection in the AI era without claiming irreversibility,
  and labels the public Agent guide as plain text. Competitor comparisons now
  carry a dated evidence baseline, narrower version/tier scope, current source
  links and a conservative independent-comparison disclaimer.

### Fixed

- **Community's convenience configuration no longer carries obsolete hidden
  limits.** `ObfuscationConfig.community_edition()` now agrees with the CLI,
  presets, schema, and documentation: there is no product-imposed file or line
  limit. `max_files` and `max_total_loc` remain available as optional,
  user-selected safety rails.
- **The comparison table no longer says configuration presets are Pro-only.**
  It now distinguishes free Community/framework presets from Pro commercial
  distribution presets.
- **`pyobfus --unmap trace.txt --mapping map.json` now works.** The positional
  path is read as the trace, as several docs pages and the product page
  already showed; previously it was ignored and the command read stdin, which
  either failed with "no trace input" or waited silently in a terminal. Giving
  both a positional path and `--trace` is an error, and `--unmap` with no trace
  on an interactive terminal now exits with a usage hint instead of blocking.
  The affected docs now use the explicit `--trace` form, which works on every
  released version.
- **Directory builds now remove docstrings, as configured.** Docstring
  removal lived only in the single-file transformer, so the default
  cross-file mode for directories kept every function, method and class
  docstring even though `remove_docstrings` defaults to on. Directory output
  now matches single-file output: those docstrings are dropped (a body left
  empty becomes `pass`) and module docstrings are kept. `--keep-docstrings`
  still keeps them.
- **`--unmap` warns when the mapping does not fit the trace.** A mapping from
  a different build used to be applied silently, leaving some names mangled
  and replacing others with the wrong originals. The trace is now checked for
  obfuscated-looking names (same prefix-and-number shape as the mapping's
  names) that the mapping does not contain; if any are found, a warning goes
  to stderr, and `--json` output gains `unmatched_names` plus a `warning`
  field. The unmapped text and exit code are unchanged.

## [0.5.30] - 2026-09-26

### Added

- **Self-dogfooding lanes (development infrastructure, not shipped in the
  wheel).** A canary fixture (`dogfood/canary/`), a four-lane driver
  (`scripts/dogfood/run.py`) and a non-blocking `Dogfood` workflow exercise
  pyobfus against its own source and a controlled canary: self-`--check`
  (Lane A), obfuscate-and-run outcome comparison with provenance validation
  (Lane B), release-candidate wheel build + fresh-venv install verification
  (Lane C), and a reproducibility probe under varied environment (Lane D).
  Observation mode: evidence only, not a required check. See
  `docs/SELF_DOGFOODING_BEST_PRACTICES.md`.
- **`--bind-key-env NAME` (Pro): bind the Selective Opacity L3 key to
  application-supplied key material instead of the machine fingerprint.**
  The build reads a base64 32-byte key from environment variable `NAME` and
  encrypts the L3 ciphertext with it; the generated artifact re-derives the
  key at import through the new `pyobfus_runtime.provided_key("NAME")`, which
  takes it from a provider registered via `pyobfus_runtime.set_key_provider`
  (verify your own auth, fetch a per-machine key from your server, return the
  bytes) or, failing that, from the same environment variable. The same
  artifact then runs on any machine the application authorizes, with no
  per-machine build, and the raw key never ships — only the variable name
  does. Requires an L3 layer; not combinable with `--vault` (rejected) or
  `--bind-device`. Contract: `docs/Y3_KEY_PROVIDER_DESIGN.md`.
- **`--expire-warn-days N` (Pro): a pre-expiry warning that does not stop
  the artifact.** Used with `--expire-hard`, it makes the generated module
  emit a `LicenseExpiryWarning` (a `UserWarning` subclass in
  `pyobfus-runtime`) when it runs within N days of the expiry date, while
  still running. The host application decides how to surface it through the
  standard `warnings` machinery (shown on stderr by default, or captured via
  `logging.captureWarnings` / a `warnings` filter). It requires
  `--expire-hard`; the runtime `expire_check` gains a backward-compatible
  keyword-only `warn_days`, so artifacts built before this release are
  unaffected.

## [0.5.29] - 2026-09-24

### Added

- **A separately distributable `pyobfus-runtime` package for Pro artifacts.**
  Generated L3, vault, seal, traceback-scrub, device/expiry/run-count policy,
  runtime-platform-policy, and embedded-data code now imports the minimal
  `pyobfus_runtime` namespace instead of requiring the complete proprietary
  builder on the target machine. The runtime contains no transformer, CLI,
  payment, or licence-verification code and needs no licence key to execute an
  artifact. Legacy `pyobfus_pro.runtime` imports remain module aliases for the
  0.5.x compatibility line. `pyobfus-runtime` 0.1.0 is now published through
  OIDC/PEP 740, and `pyobfus` declares `pyobfus-runtime>=0.1,<1` as a
  dependency: the `pyobfus_pro` package shipped in this wheel re-exports the
  runtime and cannot import without it, so a build machine must always have
  it. Its custom redistribution licence permits packaging-only
  transformations while keeping functional modification and build-time
  obfuscation-service use prohibited.

- **Provenance manifests name the runtime a Pro artifact must ship with.**
  `--provenance-manifest` output gains an additive `runtime_requirement`
  object (`package`, `import_name`, `specifier`, `requirement`) and a matching
  `pyobfus:runtime-requirement` property on the CycloneDX output component
  whenever the build ran a fusion pass. It is `null` for output that runs on a
  plain interpreter, and manifests written before the field existed still
  validate.

### Fixed

- **A broken Pro import is explained instead of looking like a missing
  licence.** `pyobfus_pro` ships inside the `pyobfus` wheel, so when it fails
  to import (typically because `pyobfus-runtime` was left out by
  `pip install --no-deps`) the Pro gates now say so and print the install
  command, rather than telling a licensed customer to start a trial.
- **Pro marker imports no longer leak into generated deliverables.** Once
  `opacity`, `Layer`, `seal_code`, or `vault_secrets` markers are consumed,
  their build-only `pyobfus_pro` imports are removed while unrelated imports
  are retained. This closes the legal and technical delivery gap where a
  protected artifact required redistribution of the complete Pro package.

## [0.5.28] - 2026-09-20


### Added

- **Stable reason codes for build decisions.** `--dry-run --json` (the plan) and
  `--build-report` now attach a versioned, catalogued reason code to each
  decision instead of free text, so tooling can branch on a stable token. New
  top-level `reason_codes_version` (currently 1) on both surfaces; file
  selection reasons are now `selected.included` / `excluded.pattern`; a new
  `disabled_transforms` list reports each requested-but-suppressed transform
  with a coded reason (`disabled.cross_file_mode` / `disabled.requires_pro`).
  The `preserved.*` symbol codes are defined and documented as reserved
  vocabulary but not yet emitted. Catalog: `pyobfus/core/reason_codes.py`;
  contract: [REASON_CODES.md](docs/REASON_CODES.md). Consumers must ignore
  unknown codes. **Note:** the file-selection `reason` values changed from
  `included` / `exclude_pattern` to the namespaced codes above.

- **`pyobfus-trial start --email <address>` (optional) registers the trial with
  the license server.** This enables one-trial-per-email deduplication and an
  expiry reminder; omitting `--email` keeps the previous purely-local 5-day
  trial with no network call. If the server is unreachable, an `--email`
  request falls back to a local trial so offline evaluators are never blocked.
  The trial remains a convenience control, not an enforcement boundary — moving
  *registration* server-side only blocks the cheap "delete the local file and
  re-trial" reset at the email layer. Requires the trial endpoint to be
  deployed server-side. Design: `docs/TRIAL_STRATEGY_DECISION_2026-09-20.md`.


### Changed

- **The provenance manifest's embedded CycloneDX section now declares
  `specVersion: "1.7"`.** The emitted field subset is unchanged and valid
  under both 1.6 and 1.7; the current spec version (ECMA-424 2nd edition) is
  simply declared honestly instead of pinning the superseded 1.6.
  `--verify-provenance-manifest` accepts both `"1.6"` and `"1.7"`, so
  manifests written by earlier releases remain valid. CycloneDX 1.7's new TLP
  distribution constraints are deliberately not used: TLP is a sharing label,
  not access control — see
  [PROVENANCE_MANIFEST.md](docs/PROVENANCE_MANIFEST.md).

## [0.5.27] - 2026-09-16

### Fixed

- **`pyobfus --help` renders on the default Windows console.** The help text
  no longer contains a Unicode arrow that raises `UnicodeEncodeError` when
  Click writes through a CP1252 console. Integration coverage now verifies the
  complete help is CP1252-safe.

- **Cross-file name mangling keeps eager runtime annotations executable.**
  Function annotations and default values are evaluated in the enclosing
  scope when a function is defined, but the cross-file transformers either
  skipped those expressions or treated parameter names as already shadowing
  them. References to renamed same-module or imported classes could therefore
  retain their old names and raise `NameError` at import time. Definition-time
  expressions are now rewritten before the function-local scope is pushed,
  including positional-only, keyword-only, variadic and Python 3.12+ generic
  signatures. An end-to-end package test covers same-module types, imported
  types, defaults, and a parameter that deliberately shares an imported type's
  name.

- **Control-flow flattening preserves Python's implicit `None` return on
  fallthrough paths.** When one branch returned explicitly but another
  reached the end of the function, the generated final
  `return _cff_return_N` could read an uninitialized slot and raise
  `UnboundLocalError`. The shared return slot is now initialized to `None`
  before the state machine starts. Regression coverage includes both a
  minimal conditional return and an early return inside `try/finally`.

- **Cross-file name mangling no longer rewrites a function-local variable that
  reuses a renamed module-level name.** `LocalNameTransformer` tracked only a
  function's *parameters* as local, so a local bound by assignment (or by
  `for` / `with` / `except` / walrus, a local import, or a nested def/class
  name) that happened to share the name of a renamed module-level symbol had
  its Load references rewritten to the module symbol's mangled name -- while
  its own binding kept the original name. The result was
  `NameError: name 'Ixx' is not defined` at runtime, e.g. a function with a
  local `result` in a module that also binds `result` at top level. The
  transformer now pushes the function's full local scope (parameters plus all
  names bound in its body, minus `global`/`nonlocal`-declared names, following
  Python function-scope semantics), and gives lambdas and comprehensions their
  own scopes too. Found running Pro cross-file obfuscation over a real
  multi-module scientific package. Regression tests:
  `TestLocalShadowingRenamedGlobal` (obfuscated output executes) and
  `TestFunctionScopeNames` (the binding collector) in
  `tests/test_crossfile_content_transforms.py`.


- **Links in the README no longer break on PyPI.** README.md is the package
  long_description, and PyPI resolves relative links against the project page
  rather than the repository, so `](pyobfus_mcp)` pointed at
  `https://pypi.org/project/pyobfus/pyobfus_mcp/`, which does not exist. All 46
  of them were affected and all now use absolute repository URLs. A CI check
  fails on the next one, since the GitHub rendering of the same file is
  flawless and that is the view maintainers look at.

- **PyPI's sidebar no longer promotes internal documents.** Two project links
  were written for the wrong audience: an April 2026 strategy memo that opens
  with our own download and star counts was labelled "AI Integration Guide",
  and a Chinese-language internal planning file was labelled "Current Plan".
  The first now points at `templates/ai-integration/`, which is the drop-in
  guide users actually want; the second is gone, since what people want from a
  plan link is the changelog, already listed. Links to the comparison and to
  the companion MCP server take their place.

## [0.5.26] - 2026-09-13

### Added

- **`pyobfus-license deactivate` releases this machine from your licence.**
  Nothing could free a device slot before, so retiring a machine meant writing
  to the maintainer, who then edited production data by hand. If the server
  cannot be reached the command changes nothing at all, local licence
  included: the slot would still be taken, so discarding the working local
  licence would leave you strictly worse off. `remove` is unchanged and still
  clears only the local cache; its help text now says so.

### Fixed

- **Pro licence verification works again.** Every `pyobfus-license register`
  had started failing with `License verification failed and no valid cache
  available: Access denied`, on every platform and every installed version.
  The licence itself was fine and the licence server was up: the request
  never reached it. `urllib` sends `User-Agent: Python-urllib/X.Y` by default,
  and the CDN in front of the licence server now rejects that signature with
  HTTP 403 and a plain-text `error code: 1010` body. Since that body is not
  the server's JSON, the client fell back to its hardcoded `"Access denied"`,
  which named neither the cause nor a way forward.

  Verification requests now identify themselves as
  `pyobfus-license/<version>`. Confirmed against the live endpoint: requests
  differing only in `User-Agent` get a 403 block (`Python-urllib`) versus the
  server's own response (anything else).

- **A 403 that did not come from the licence server now says so.** The client
  distinguishes the server's own 403s, which always carry a JSON `error`
  naming the reason (revoked, expired, device limit), from a 403 injected by
  anything in between. The latter now reports that the request was blocked
  before it arrived, states that the licence may still be valid, and gives
  the offline command (`pyobfus-license register <KEY> --no-verify`).

- The PyPI lookup behind `dependency_advisory` also sent the default
  `Python-urllib` User-Agent. It now identifies itself as `pyobfus/<version>`,
  which PyPI asks clients to do and which keeps this check clear of the same
  class of edge block.

- **An operating-system update no longer takes a registered licence away.**
  The cached licence was bound to a device fingerprint that hashes the OS
  release, so a macOS point update alone changed the machine's identity. The
  cache was then refused, the CLI reported `No license key found`, and
  re-registering consumed another of three device slots that nothing could
  free. A customer described exactly this in June 2026. A changed fingerprint
  is now recorded rather than punished; the cache's HMAC signature, which is
  what actually resists tampering, is unchanged and still rejects an edited
  cache. The device check had been standing in as an anti-copy measure that
  the documented `--no-verify` path already nullified.

- **Revocation now works.** A revoked licence kept working indefinitely. The
  server's rejection arrived as a generic verification error, the offline
  cache fallback swallowed it, and the client reported the licence as valid
  while printing the server's own word "revoked" in its message. Definitive
  answers (revoked, expired) are now distinguished from conditions that say
  nothing about the licence (an outage, a blocked request, a device limit),
  and only the former bypass the cache. Verification responses carry a stable
  `code` field for this; the client also reads the older text-only form, since
  a released client can reach a server that predates the field.

- **A machine keeps the same identity across operating-system updates.** The
  device identifier was derived from the MAC address, the hostname and the OS
  release, so a routine update changed it. `uuid.getnode()` made this worse:
  Python returns a *random* number when no hardware address is readable, and
  modern systems randomise MAC addresses anyway. A random identifier is now
  generated once and kept in `~/.pyobfus/device_id`, stable across OS
  upgrades, virtual environments and rebuilt containers. Nothing needs to be
  re-registered: an identifier that has changed no longer invalidates the
  local licence, and the server retires the oldest device rather than refusing
  a new one.

  That file can be copied to another machine. So could the licence cache
  beside it, and `register --no-verify` already registers a licence without
  contacting the server, so hardware guessing was resisting nobody while
  costing real customers their licences. Device limits keep one key from
  spreading across an organisation; revocation, which now works, handles
  abuse.

- **The licence server no longer refuses a fourth device.** Nothing ever
  removed a device, so every reinstall, replacement machine or drifting
  fingerprint permanently consumed one of three slots. Lockout was not a risk
  but a certainty, reachable only by asking the maintainer to edit production
  data by hand. The least recently used device now makes way for the newest.

## [0.5.25] - 2026-09-12

### Fixed

- **A package that re-exports through `__init__.py` now produces a package
  that imports.** Three inconsistencies came from the same root cause. A name
  a module re-exported (`from .core import run`, with `run` in `__all__`) was
  given a *fresh* obfuscated name, while the rewritten import statement used
  the name from the defining module, so the generated `__all__` advertised an
  identifier that existed nowhere and `from pkg import *` failed. A package's
  exports were registered under its `__init__` module name, so a consumer's
  `from pkg import run` resolved to nothing and was left untouched while its
  call sites were renamed, leaving one symbol with several identities. And a
  name re-exported from a third-party package (`from json import dumps`) was
  renamed too, breaking the import it came from.

  Export registration now runs in two passes: definitions are named first,
  then re-exports resolve to the defining module's name, following chains
  (`pkg` → `pkg.api` → `pkg.core`) until they settle. A source outside the
  project is deliberately left unregistered and therefore unrenamed. Packages
  are also reachable by their own name, not only by their `__init__` module
  name. The regression tests execute the generated package rather than
  inspecting it, because the old output looked plausible and did not run.

- **A module bound by `import x` is no longer renamed.** The same root cause
  one step over: in a module with no `__all__`, a plain `import json` made
  `json` a candidate export, so it was given an obfuscated name and every
  `json.dumps(...)` call was rewritten to use it while the import statement
  kept the real module name, raising `NameError` at runtime. Such a binding is
  now left alone, including its `as` alias.

- **The same input now produces the same output bytes.** In directory /
  cross-file mode the obfuscated names were handed out by iterating a `set` of
  detected exports, so the interpreter's per-process string hash seed decided
  which symbol became `I0`. Two builds of an unchanged project therefore
  differed, which made the output digests in `--build-report` and
  `--provenance-manifest` impossible for a recipient to re-derive, and weakened
  the incremental cache signature. Export registration now iterates in sorted
  order, and file discovery returns a sorted list instead of raw `rglob` order
  (that order varies by filesystem, so builds could also differ between
  machines). Single-file mode already sorted its names and is unchanged.

  The reproducibility claim is deliberately narrow: it covers name and
  structure selection. `--numeric-obfuscation` and AES string encryption draw
  from a CSPRNG on every build and are **expected** to differ between runs; the
  saved mapping carries a `created_at` timestamp for the same reason, though
  its `marker_id` and name map are stable. A regression test builds the same
  project under two different `PYTHONHASHSEED` values and compares every
  generated byte, the mapping content and the reported digests.

## [0.5.24] - 2026-09-12

### Added

- **Versioned verifiable build report.** `--build-report PATH` atomically writes
  a deterministic, privacy-safe JSON fact model after a successful build. It
  unifies the existing dry-run selection/config facts, transformation and cache
  counters, syntax-verification evidence, generated-file hashes, artifact
  roles, build-marker state, and provenance-manifest linkage. Paths are relative
  labels or basenames; source content, secrets, license/buyer/device data, and
  absolute home paths are excluded. The report makes evidence-scoped claims
  only: output hashes are not signatures, and an omitted syntax check is
  recorded as unrequested rather than passed. See
  [docs/VERIFIABLE_BUILD_REPORT.md](docs/VERIFIABLE_BUILD_REPORT.md).

## [0.5.23] - 2026-09-10

### Fixed

- **Generated output no longer embeds the absolute path of the input file.**
  The attribution header wrote `# Original: <absolute path>` verbatim, so every
  shipped file disclosed the build machine's directory layout — and, on a
  typical developer setup, the account name in it. The marker now carries only
  a project-relative POSIX path, falling back to a bare basename when the
  source sits outside the input root and omitting the field when neither is
  available. Reached output through the Pro build-fusion write path, which was
  the only path that emitted the header at all.

- **Community output now actually carries an attribution marker.** The
  single-file path built the header and then discarded it: the non-fusion
  branch regenerated the file from the AST, dropping the annotated string.
  Directory mode never requested one. Both paths now stamp the marker, so the
  free tier's transparent-attribution promise holds in practice rather than
  only in the source.

### Added

- **Versioned, machine-readable build marker.** Generated files begin with a
  `# pyobfus:generated format=1 edition=<community|pro>` block naming the tool
  version and the project-relative source. It is prologue-safe (a shebang stays
  first, a PEP 263 encoding cookie stays within the first two lines) and
  idempotent, so rebuilding never double-stamps. The prefix is deliberately
  distinct from `# pyobfus:obfuscated`, so tooling can tell "this file was
  generated by pyobfus" apart from "a mapping exists to reverse it".

  The marker is transparent attribution — a comment anyone can delete. It is
  not a license check, an authenticity proof, or an anti-piracy measure, and
  removing it is not gated behind Pro.

- **`--community-marker` / `--no-community-marker` and the `community_marker`
  config key** (`auto` | `on` | `off`) for environments that forbid generated
  banners. The CLI flag is tri-state, so it does not clobber a preset's or
  config file's choice when omitted. Marker policy never alters transformation
  semantics; it only decides whether the comment block is emitted. Because it
  changes output bytes it participates in the effective config hash.

- **`output_marker` in the `--dry-run --json` plan and the provenance
  manifest**, reporting `format`, `edition`, `mode` and `emitted`. Additive:
  manifests written before this release still validate. It records build
  provenance and must not be read as proof that an artifact is authentic.

## [0.5.22] - 2026-09-06

### Added

- **Python 3.14 remote-debug hardening advisory in `pyobfus --check`.** When a
  build both requests anti-debug protection (the `--anti-debug` Pro feature or a
  protection preset such as `commercial`/`maximum`/`trial`) and targets Python
  3.14+ (a declared `requires_python_min` of `3.14`+, otherwise the interpreter
  running the scan), `--check` now emits an informational
  `compatibility_advisory` explaining that Python 3.14's PEP 768 remote
  debugging interface can only be disabled at interpreter startup — with
  `-X disable_remote_debug`, `PYTHON_DISABLE_REMOTE_DEBUG=1`, or a CPython built
  `--without-remote-debug`. pyobfus's runtime anti-debug heuristics
  (`sys.gettrace`/TracerPid) cannot switch it off, and the advisory says so
  rather than implying otherwise. It is severity `info`, does not change the
  scan exit code, carries no source snippet/literal/secret, and is projected
  into SARIF as a `PYOBFUS/compatibility_advisory` note. The trigger is narrow
  and opt-in; a plain 3.14 target with no protection intent stays silent. See
  [docs/REMOTE_DEBUG_HARDENING.md](docs/REMOTE_DEBUG_HARDENING.md).

## [0.5.21] - 2026-09-04

### Added

- **`pyobfus --check --sarif PATH`**: export the pre-flight risk scan as a
  SARIF 2.1.0 report for GitHub Code Scanning and other SARIF consumers. It is
  a pure projection of the existing report — detection, severity, config
  handling, JSON output and exit codes are unchanged. Each stable preflight
  category becomes a `PYOBFUS/<category>` rule; severity maps to SARIF
  `error`/`warning`/`note`; config-excluded findings appear as suppressed
  results without affecting the exit code; parse failures become invocation
  notifications. The projection is privacy-preserving: no source snippets or
  literals, no absolute/`file://` paths (input-root-relative POSIX only), and
  no secrets, mappings or device IDs. `--sarif` is valid only with `--check`,
  the file is written atomically, and a write failure is reported through the
  standard structured error envelope. See
  [docs/SARIF_CODE_SCANNING.md](docs/SARIF_CODE_SCANNING.md).

### Fixed

- **Cross-file (default directory) mode no longer silently drops content-level
  transforms.** Running `pyobfus src/ -o dist/` previously applied only
  name/import mapping and quietly skipped string encoding, numeric
  obfuscation, AI-marker stripping, control-flow flattening, AES string
  encryption, anti-debug and dead-code injection — the build reported
  `status: success` with no warning, so `--string-encryption` and the
  `commercial`/`library`/`trial`/`maximum` presets became no-ops on
  directories. The per-file content pipeline is now shared between the
  single-file and cross-file paths via `pyobfus.core.content_transforms`, so
  the two modes cannot diverge, and directory-mode JSON stats report the same
  transform counts as single-file mode. Build-fusion mechanisms
  (`--selective-opacity`/`--seal-code`/`--vault`/`--scrub-traceback`/
  `--fingerprint`) remain single-file / `--no-cross-file` only, and the CLI
  note now says so accurately.
- **Pro presets no longer degrade to community output without an explicit
  `--level pro`.** `config.level` was overwritten unconditionally by the
  `--level` default, so `--preset commercial` (and every other Pro preset)
  produced only name-mangled output unless `--level pro` was also passed.
  `--level` is now tri-state (default = not passed), matching the issue #25
  fix for `--remove-docstrings`; a preset's or config file's level survives
  when `--level` is omitted, while passing it still forces the level.

## [0.5.20] - 2026-09-01

### Changed

- Expanded PyPI discovery keywords around reverse mapping, debuggable stack
  traces, build provenance, dependency-hallucination checks, and protecting
  Python before customer delivery.
- Reworked the README introduction and added focused FAQ entries for commercial
  delivery, AI-assisted production debugging, and the companion MCP server.
  Runtime behavior is unchanged in this discovery-focused release.

## [0.5.19] - 2026-08-30

### Added

- `--dry-run --json` now includes a versioned `plan` object describing the
  effective configuration, selected and excluded files with reasons, and
  planned artifacts classified as `ship`, `retain-internal`, or `optional`.
  Plans contain relative labels rather than source contents, secrets, device
  fingerprints, or absolute home paths, and are previews rather than saved
  apply files.
- Added opt-in `--verify-syntax` post-build verification. It compiles generated
  Python source in memory without importing or executing it and without writing
  `__pycache__`; JSON reports `syntax_valid`, checked-file count, and relative
  error locations, and deliberately makes no runtime-correctness claim.

## [0.5.18] - 2026-08-28

### Added

- `pyobfus --check` is now config-aware: it honors explicit or discovered
  `pyobfus.yaml` plus `--preset`, reports the effective config, and moves
  findings from excluded files into a separate `excluded_findings` bucket
  that does not affect the primary risk counts or exit code. `--no-config`
  preserves the previous unfiltered scan. Literal `getattr()` findings covered
  by `exclude_names`, and `__all__` under the `safe` preset, are annotated with
  `mitigated_by` and reduced from `medium` to `info`; mitigation never downgrades
  a `high` finding, and excluded-file risks cannot block the primary result.

## [0.5.17] - 2026-08-24

### Added

- `llms.txt` and `skills/pyobfus-protect/SKILL.md` now have an explicit
  "when to mention Pro" section for AI agents: only bring Pro up when a
  scan result actually carries a `pro_value`/`pro_action` signal (or the
  user asks directly), and ground the pitch in real numbers ($45 one-time,
  not a subscription; 5-day no-card trial; 30-day money-back) and the
  specific mechanism the scan flagged, not a generic feature list or
  project-size claim.
- `docs/COMPARISON.md` now covers PyArmor's VMC/ECC function-body
  virtualization modes (9.2.x, 2026) — an honest capability gap: pyobfus
  stays at the AST source-transformation layer and does not compile
  function bodies to a private VM instruction set (VMC) or native code
  (ECC).
- `--check` now runs a **dependency-hallucination advisory**
  (`dependency_advisory` category, severity `medium`/`info`, does not
  change `exit_code` semantics): flags declared dependencies in
  `requirements*.txt` / `pyproject.toml` that don't resolve on public
  PyPI — the signature of "slopsquatting" (an LLM hallucinates a
  plausible package name; if an attacker registers it, a routine
  `pip install` silently pulls in malicious code). Runs by default and
  needs network access (`https://pypi.org/pypi/<name>/json`); pass
  `--offline` to skip it. See
  `docs/DEPENDENCY_ADVISORY_COOKBOOK.md` for the honest scope (it can only
  prove a nonexistent name, not detect an already-squatted one) and the
  private-index false-positive caveat. New module:
  `pyobfus/core/dependency_advisory.py`.

### Fixed

- Removed a stale, self-contradicting claim that Community Edition caps
  projects at 5 files / 1,000 total LOC. README (trial feature list +
  the PyArmor comparison FAQ table), `pyobfus-trial features`, and
  `config_schema.py`'s `max_files`/`max_total_loc` descriptions all
  repeated this, while a separate README footnote already correctly said
  the opposite ("Community Edition has no file or line limits"). Verified
  directly: the `max_files=5`/`max_total_loc=1000` cap set by
  `ObfuscationConfig.community_edition()` is only checked by the legacy
  `--no-cross-file` directory path and single-file mode — the default
  cross-file directory path (and every named preset, including
  `safe`/`balanced`/`aggressive`) never enforced it. Rather than
  reintroducing the cap on the default path (a breaking behavior change
  for existing Free users, not attempted here), the docs now say what's
  actually true: **pyobfus has no file or line limit at any tier**, in
  contrast to PyArmor's free trial, independently measured at ~935-940
  lines/file (2026-05-09). `config_schema.py`'s field descriptions for
  `max_files`/`max_total_loc` now describe them accurately as an optional,
  self-imposed cap rather than an automatic Community-tier gate.

## [0.5.16] - 2026-08-22

### Added

- `docs/COMPARISON.md` now covers PyLocket (per-function bytecode encryption
  + device-bound licensing + built-in commerce platform), including an honest
  account of where its tamper-resistance is genuinely stronger and where it
  doesn't compete with pyobfus's AI-debuggable workflow at all.
- Verified and documented Python 3.14 free-threading (`python3.14t`, PEP 779)
  compatibility: full core test suite (1169 passed, 1 skipped) plus a real
  obfuscate → execute → crash → decrypt round trip with `--seal-code
  --scrub-traceback` against a free-threaded interpreter, with GIL-disabled
  status confirmed at each step. See `docs/PYTHON314_FREETHREADING.md` for
  the honest scope (single-process usage verified; concurrent multi-threaded
  access to Pro runtime state was not specifically stress-tested).

## [0.5.15] - 2026-08-20

### Added

- `--check` now reports a `compatibility_advisory` category (severity `low`/
  `info`, does not change `exit_code` semantics) for three real-world delivery
  combinations: the import-hook / encrypted-file ecosystem (`import
  sourcedefender`, `.pye` literals, `sys.meta_path` assignment, `importlib.abc`
  subclasses), compiled packaging (`import nuitka` / `import Cython`, `.pyx`
  literals), and model-serving (an `info`-level reminder to keep the mapping
  file when the `ml` preset is detected). VS Code diagnostics and the MCP
  `check_obfuscation_risks` tool inherit these advisories automatically
  through the existing `Risk` contract — no changes needed on either side.
- Three new cookbooks following the `PYINSTALLER_COOKBOOK.md` compose-not-
  compete pattern: `docs/IMPORT_HOOK_COOKBOOK.md`,
  `docs/COMPILED_PACKAGING_COOKBOOK.md`, `docs/MODEL_SERVING_COOKBOOK.md`.
- Two runnable end-to-end examples: `examples/import_hook/` (stdlib custom
  import hook, no paid dependency) and `examples/compiled_packaging/`
  (Cython).

## [0.5.14] - 2026-08-17

### Added

- `--provenance-manifest PATH` now includes richer obfuscated-output supply-chain
  metadata: per-input SHA-256 hashes, the containing Git commit when available,
  and a CycloneDX-compatible `cyclonedx` section with file components and
  input/output/mapping relationships. The existing manifest fields and local
  integrity digest remain unchanged.
- `pyobfus --verify-provenance-manifest FILE --json` validates the pyobfus
  provenance-manifest shape, embedded CycloneDX-compatible component
  relationships, and local integrity digest with a machine-readable
  `valid`/`errors`/`warnings` contract.
- Added a release-provenance verification runbook covering PyPI's Integrity API,
  `pypi-attestations verify pypi`, and the latest pyobfus / pyobfus-mcp
  artifact provenance snapshot.
- `pyobfus --validate-config FILE --json` now emits a stable machine-readable
  validation contract (`status`, `valid`, `errors`, `warnings`, `suggestions`,
  `summary`, `ai_hint`, `exit_code`) while preserving the existing text output
  when `--json` is not passed. This gives IDE/MCP callers a real config
  validation surface without scraping human text.

### Fixed

- `_handle_verify_provenance_manifest`'s `result` variable typed as
  `Dict[str, object]` under mypy (inferred from its first assignment, an
  except-branch dict literal), making `result["errors"]`/`result["warnings"]`
  untyped for the text-output `for` loops. Caught by CI on this feature's
  first real push; fixed with an explicit `Dict[str, Any]` annotation.

## [0.5.13] - 2026-08-07

**Bugfix, found while scoping the VS Code extension's M3 (`pyobfus.yaml`
IntelliSense).** `--validate-config` false-warned on `preset` -- the key
`pyobfus --init` itself writes into every config it generates -- and every
Pro field added since v0.5.0, because `config_validator.py`'s `VALID_SCHEMA`
was a hand-maintained dict that had silently drifted stale. New
`pyobfus/config_schema.py` derives the schema from `ObfuscationConfig`'s
actual dataclass fields instead (computed live, not a cached artifact that
can itself go stale) -- both `VALID_SCHEMA` and the Pro-feature-requires-
`level: pro` check (which used to hand-check only 3 fields) now cover every
field automatically. 23 new tests. `pyobfus-mcp` unchanged, no Glama
Build-steps re-pin needed.

**Content, no code changes (P2-23).** `docs/COMPARISON.md`'s Nuitka section
gains a traceback-protection comparison: Nuitka Commercial's "Traceback
Encryption" is symmetric-only per its own docs (asymmetric still "planned"),
while `--scrub-traceback` (Pro) already uses a hybrid RSA-2048-OAEP +
AES-256-GCM scheme reversible only via the separate `pyobfus-unscrub` CLI.
Found via a 2026-08-06 competitive scan, see `docs/ROADMAP.md`'s "Additions
from 2026-08-06" section.

## [0.5.12] - 2026-08-06

**Feature release — VS Code extension M0 prerequisite.** `pyobfus-trial status`
and `pyobfus-license status` now support `--json`, returning
`get_trial_status()` / `get_license_status(masked=True)` as structured JSON
(same pattern as `pyobfus --check --json` / `pyobfus --unmap --json`), plus
`--verify` results and structured error envelopes for the license command.
Previously text-only (ANSI-colored `click.echo`), which meant any editor/IDE
integration would have had to scrape colored text — the VS Code extension's
status bar needs a real contract. Text-mode output is unchanged. 12 new
tests. `pyobfus-mcp` unchanged, no Glama Build-steps re-pin needed.

## [0.5.11] - 2026-08-04

**Feature release.** Extends `--anti-debug` (P2-15, Pro) with three new
detection methods beyond the original `sys.gettrace()`-only check: TracerPid
(reads `/proc/self/status` — catches native debuggers like gdb/strace on
Linux, which `sys.gettrace()` can't see since it only observes the CPython
trace hook, not OS-level ptrace attachment), WinAPI `IsDebuggerPresent()`
via `ctypes` (Windows native debuggers), and a timing-skew check (times a
trivial tight loop — a debugger single-stepping or evaluating breakpoints
per line adds overhead orders of magnitude above normal execution; the
threshold is deliberately generous to avoid false-positive-killing a
legitimate customer process under CPU throttling or heavy load). Default
stays OFF, opt-in via `--anti-debug`, same as before. Heuristic, not a
security boundary — documented as such, matching this project's existing
license/trial mechanism disclosures. Also fixed a pre-existing README
overclaim ("sys.gettrace, sys.settrace" as two detection methods —
`sys.settrace` sets a trace function, it was never actually a detection
check the code performed). 6 new tests, each exercising the real injected
runtime logic via mocks (TracerPid nonzero/zero, IsDebuggerPresent
true/false, simulated timing slowdown), not just checking the generated
source text looks right. `pyobfus-mcp` unchanged, no Glama re-pin needed.

## [0.5.10] - 2026-08-04

**Feature release.** Adds `--embed-data <path>` (P2-14, Pro) — AES-256-GCM
encrypts a resource file at build time (same cipher construction as the
Runtime String Vault: 12-byte random nonce, 32-byte key, GCM tag) and
embeds it base85-encoded as a module constant, plus a generated
`get_embedded_data()` accessor that decrypts on call, not at import.
Closes the Nuitka Commercial "Protect Data Files" / PyArmor `--bind-data`
gap in pure Python. Not part of the patent-gated combination claims —
reuses the Runtime String Vault's AES-256-GCM primitive for an arbitrary
binary blob rather than a named string KV store. New module
`pyobfus_pro/runtime/embedded_data.py`, 11 new tests (9 unit + 2
build-fusion integration, one of which loads the obfuscated module and
calls the generated accessor to confirm it returns the exact original
file bytes). `pyobfus-mcp` released 0.3.4 the same day for an unrelated
change (P2-12 PII-shape detection, see `pyobfus_mcp/CHANGELOG.md`) — no
Glama Build-steps re-pin needed on the pyobfus side.

## [0.5.9] - 2026-08-04

**Feature release.** Adds `--requires-os` / `--requires-python-min` /
`--requires-arch` (P2-16, Pro) — a pure-Python generalization of PyArmor
BCC's platform-restriction mode. Each flag injects a module-top
`requires_runtime(...)` guard call (same POST-pass shape as
`--expire-hard`/`--period`) that raises `RuntimePolicyError` at import time
if the running OS, Python version, or CPU architecture don't satisfy the
build-time constraint. Not part of the patent-gated combination claims —
a standalone environment check, no cryptographic binding involved. New
module `pyobfus_pro/runtime_policy.py`, 15 new tests (13 unit + 2
build-fusion integration, one of which runs the injected check against the
real interpreter, not a mock). `pyobfus-mcp` is unchanged (no tool-surface
change), so no MCP Registry publish or Glama Build-steps re-pin is needed
for this release.

## [0.5.8] - 2026-08-04

**Content release, no code changes.** Adds a PyInstaller integration
cookbook (P2-13 from the roadmap) for teams that want a single-file
executable but don't need Nuitka Commercial's price or compile times:
obfuscate first, then bundle the obfuscated output with the free,
MIT-licensed PyInstaller. `examples/pyinstaller/` is a verified end-to-end
reproduction (not just described) — including confirming the original
identifier names never reach the compiled binary, and that `pyobfus
--unmap` still reverses a traceback captured from the bundled executable.
New RTD page `docs/PYINSTALLER_COOKBOOK.md`, cross-linked from
`docs/COMPARISON.md`'s Nuitka section and a new README FAQ entry.
`pyobfus-mcp` is unchanged (no tool-surface change), so no MCP Registry
publish or Glama Build-steps re-pin is needed for this release.

## [0.5.7] - 2026-08-02

**Feature + positioning release.** Adds Pro import obfuscation and the matching
comparison copy for the PyArmor-alternative story. `pyobfus-mcp` is unchanged at
0.3.2 (no MCP tool-surface change), so no MCP Registry publish or Glama
Build-steps re-pin is needed for this release.

### Added

- **`--import-obfuscation` (Pro, P2-4)** — rewrites top-level
  `import ...` and absolute `from ... import ...` statements into runtime
  `importlib` / `__import__` calls, then automatically enables AES string
  encryption so module and imported-symbol names do not remain as plaintext
  string literals in the generated output. Relative imports, `from __future__`
  imports, and star imports are deliberately left unchanged in this first pass.
- **P2-22 honest comparison content** — expands `docs/COMPARISON.md` with the
  pure-Python AST vs bytecode-encryption tradeoff, including why public
  static-unpack tooling means client-side bytecode protection should be treated
  as a stronger speed bump rather than irreversible cryptography. The README FAQ
  now points readers to that framing.

## [0.5.6] - 2026-08-02

**Bugfix release.** Closes issue #25, which turned out bigger than
originally filed — a one-line CLI bug was silently overriding preset and
config-file choices for three fields, including `preset_safe`'s docstring
preservation. `pyobfus-mcp` is unchanged at 0.3.1 (no tool-surface change),
so no Glama Build-steps re-pin is needed for this release.

### Fixed

- **`preserve_param_names`/`remove_docstrings`/`remove_comments` no longer
  silently clobber preset/config choices (issue #25).** `cli.py`'s
  "Override config with CLI options" block ran unconditionally after preset
  or config-file loading, so any preset field these three CLI options also
  control got reset to the CLI's own default the moment a user ran the
  normal, documented invocation (`--preset fastapi`, no extra flags) — not
  just for `--preset ml`/`--preset fastapi`'s `preserve_param_names=True`
  as originally filed, but also for `--preset safe` (and all six framework
  presets built on it)'s `remove_docstrings=False`, silently deleting
  docstrings despite `preset_safe`'s entire reason to exist being to keep
  them. `--preserve-param-names`, `--remove-docstrings/--keep-docstrings`,
  and `--remove-comments/--keep-comments` are now tri-state (`None` when
  the user passes neither flag), so the CLI only overrides a preset's or
  config file's choice when the user explicitly asks it to. Fixes the
  `--preset ml` caveat noted in 0.5.5 below — `preserve_param_names=True`
  now actually preserves parameter identifiers end-to-end for every preset
  that sets it.

## [0.5.5] - 2026-08-02

**Feature release.** Two new capabilities implemented by Codex CLI and
reviewed/finished by Claude Code, plus one honesty fix and one new bug report
surfaced along the way. `pyobfus-mcp` is unchanged at 0.3.1 (no tool-surface
change), so no Glama Build-steps re-pin is needed for this release.

### Added

- **`--preset ml`** — community-tier model-serving preset for inference
  wrappers. Preserves the framework-dispatched method names external code
  actually calls by exact name (`predict`/`predict_proba`/`fit`/`transform`/
  `forward`/`generate`/`encode` — sklearn, PyTorch's `nn.Module.__call__`,
  HuggingFace conventions), excludes model/checkpoint/weight artifact
  paths, and pairs with new `--check` guidance for unsafe pickle/
  `torch.load`/model loading plus Runtime String Vault routing hints for
  model-path literals. Sets `preserve_param_names=True` for consistency
  with every other framework preset, though that flag does not currently
  preserve parameter identifiers end-to-end for any preset (issue #25).
- **`--provenance-manifest PATH`** — writes a local JSON provenance manifest
  for obfuscation runs: obfuscated files, effective config hash, pyobfus
  version, mapping digest when `--save-mapping` is used, and a canonical
  SHA-256 integrity digest (self-consistency check, not a cryptographic
  signature — real signing via sigstore is future work). No new dependency
  or phone-home service is required.

## [0.5.4] - 2026-07-19

**Feature + honesty release.** Closes the last device-binding scope boundary
(String Vault keys), makes CI enforce the three test roots that `AGENTS.md`
documents, and corrects several places where the documentation promised more
than the implementation delivers. Published to PyPI via OIDC Trusted Publishing
with PEP 740 attestations. `pyobfus-mcp` is unchanged at 0.3.1 (no tool-surface
change), so no Glama Build-steps re-pin is needed for this release.

### Added

- **`--bind-device` now also device-locks String Vault keys (Pro).** Previously
  `--vault --bind-device` derived a device key but never used it for the vault:
  only the Selective-Opacity L3 `_LAYER_KEY` was bound, while each
  `_VAULT_KEY_<name>` shipped as a baked at-rest literal — so vault secrets
  decrypted on *any* machine. Now each vault is encrypted at build with its own
  device-derived key `bind_device_key(target_id, salt)` and the emitted literal
  is rewritten into a runtime
  `bind_device_key(current_machine_id(), _pyobfus_vault_salt_<name>)`
  re-derivation. The raw key never ships; a wrong device raises `VaultError` on
  first `.get()`. Per-vault salts keep vaults mutually independent.
  `--bind-device-id <id>` binds to the supplied customer machine instead of the
  build machine. No-op (not a crash) on a `--vault` module with no
  `vault_secrets({...})`. Implemented in the vault PRE-pass, since Core
  preserves the constant names and imported symbols through mangling.
  (`pyobfus_pro/build_fusion.py`, `transformers/vault.py::collect_vault_names`.)
- `tests/test_trial.py::TestTrialTrustBoundary` — four tests that pin the
  trial's documented limitation by asserting tampering *succeeds*, so a future
  change that adds signing fails loudly instead of silently contradicting the
  docs.

### Changed

- **The Pro trial is now documented as a convenience control, not a security
  boundary** (reported in [#20](https://github.com/zhurong2020/pyobfus/issues/20)
  and [#21](https://github.com/zhurong2020/pyobfus/issues/21) — thanks to
  @CoderWhoUsesPython and @zcveo5). Trial state is an unsigned JSON file and
  `TRIAL_DURATION` is a plain constant in readable Apache-2.0 source, so a user
  who controls the machine can extend the trial. This was always true; the
  defect was that `pyobfus/trial.py` claimed the trial was "device-bound and
  one-time only," which promised enforcement the implementation cannot deliver.
  No client-side check inside an open-source package can be tamper-proof, so
  rather than add signing that only raises the bar for editing data while
  leaving the verifier equally patchable, the boundary is now stated honestly
  in `trial.py`, `SECURITY.md`, `README.md` and the docs site. Trial bypass is
  explicitly out of scope for the security policy. The Community Edition
  remains fully Apache-2.0 with no file or line limits and needs no trial.
- `SECURITY.md` supported-versions table updated from the stale 0.4.x line to
  0.5.x.
- **CI now enforces all three documented test roots.** `pyobfus_mcp/tests/`
  (73 tests) was never run in CI — only `_build_server()` was called — and
  `integration_tests/` was an empty directory, so the documented
  `pytest integration_tests/` root collected zero tests. Both are now real
  jobs, and the former inline CLI smoke steps became collectible end-to-end
  tests that execute the obfuscated output and compare its stdout against the
  original. `black`/`ruff` coverage extended to `pyobfus_pro/`, the MCP package
  and `integration_tests/`. The mypy baseline (8 errors) is tracked in #22.
- Removed `--ignore=tests/test_pro_features.py` from pytest `addopts`; its
  rationale ("pyobfus_pro is not in the public repo") stopped being true in
  0.5.0 and the test passes.

### Fixed

- **Documented command syntax that does not exist.** Release notes and docs
  described the build-fusion flags as `pyobfus build --<flag>`, but there is no
  `build` subcommand — `pyobfus` is a single command, so copying the documented
  form produced `Error: Invalid value for '[INPUT_PATH]': Path 'build' does not
  exist`. This affected the headline Pro flags for 0.5.1 through 0.5.3. The
  correct form is `pyobfus SRC -o OUT --level pro --<flag>`.

- Docs site showed `pyobfus-trial start --email your@email.com`; the CLI has no
  `--email` option.
- Removed a stale `Raises: TrialAlreadyUsedError` from `start_trial()`'s
  docstring — no such exception exists; the function returns
  `success: False` instead.

### Added

- `tests/test_trial.py::TestTrialTrustBoundary` — four tests that pin the
  documented limitation by asserting tampering *succeeds*. If a future change
  adds signing or server-issued entitlements these fail deliberately, forcing
  the documented boundary to be updated with the implementation.

## [0.5.3] - 2026-07-07

**Feature release.** Completes the three build-fusion Pro flags deferred from
0.5.1 (0.5.2 was a Python 3.9/3.10 patch). Published to PyPI via OIDC Trusted
Publishing with PEP 740 attestations. `pyobfus-mcp` is unchanged at 0.3.1 (no
tool-surface change; its `pyobfus>=0.5.1` floor resolves to 0.5.3).

### Added

- **`--bind-device` / `--bind-device-id <id>` (build fusion) — device-locked L3
  encryption (Pro, 0.5.3).** Encrypts the Selective-Opacity L3 layer key with a
  device fingerprint at build time (`bind_device_key(machine_id, salt)`), then
  rewrites the emitted `_LAYER_KEY = b"..."` literal into a runtime
  `bind_device_key(current_machine_id(), _pyobfus_build_salt)` re-derivation — so
  the raw key never ships and decryption only succeeds on the bound device
  (wrong device → derived key differs → AES-GCM tag fails → `OpacityRuntimeError`
  when the L3 function is first called). Two modes: `--bind-device` binds to the
  build machine (build-on-target); `--bind-device-id <machine-id>` binds to a
  supplied customer device id (implies `--bind-device`). Needs an active L3 layer
  (`--selective-opacity` / `--opacity-config`) to have a key to bind. This is the
  build-fusion, patent-lane counterpart to the older license-embed
  `--bind-machine` (P2-8 device axis).
- **`--opacity-config opacity.toml` (build fusion) — pattern-driven Selective
  Opacity (Pro, 0.5.3).** Assign the ENCRYPTED (L3) layer to functions by glob
  patterns over their **original** qualnames (e.g. `pattern = "*.secret_*"`),
  without hand-annotating each with `@opacity(...)`. Rules are resolved in a
  pre-mangle pass and applied by injecting `@opacity(Layer.ENCRYPTED)` on
  matches, so patterns match original names while the existing (post-mangle)
  opacity encryption pass does the work — no mangled→original name-map coupling
  needed. Reuses the already-shipped `OpacityConfig`/`Resolver` TOML
  infrastructure; implies `--selective-opacity`. Hand-written `@opacity(...)`
  decorators still win over config rules. (In this fusion ordering only the
  ENCRYPTED layer is materialized; transparent/ai-readable/obfuscated layers
  fall through to Core's default mangling.)
- **`--period N` (build fusion) — crypto-bound run-counter limit (Pro, 0.5.3).**
  Injects a module-top `period_check(default_counter_path(<artifact-id>), N)`
  guard that refuses to import once the artifact's run counter exceeds `N`,
  raising `LicenseExpired`. The counter path is resolved at **runtime** on the
  end-user's machine (never baked in at build time) via the new
  `default_counter_path` helper, which honors `$PYOBFUS_COUNTER_DIR` and
  otherwise defaults to `~/.cache/pyobfus/<artifact-id>/runs`; each module keeps
  an independent counter keyed by a truncated sha256 of its qualname. This is
  the build-fusion, patent-lane counterpart to the older license-embed
  `--max-runs` (P2-8 run-counter subset). Composes with the other 0.5.1 fusion
  flags. (`--bind-device` and `--opacity-config` remain the outstanding 0.5.3
  items.)
- **Citable DOI.** The project is archived on Zenodo with concept DOI
  [10.5281/zenodo.20846053](https://doi.org/10.5281/zenodo.20846053) (resolves to
  the latest version). Added `CITATION.cff` (powers GitHub's "Cite this
  repository" widget), a README Citation section + DOI badge, a "How to cite"
  docs page, and a `Citation` project URL on both `pyobfus` and `pyobfus-mcp`.

## [0.5.2] - 2026-06-22

**Patch release.** Fixes two Python-version-specific bugs in the 0.5.1
build-fusion Pro passes that broke `--seal-code` and `--vault` on Python
3.9/3.10. (Published to PyPI via OIDC Trusted Publishing with PEP 740
attestations.)

### Fixed

- **`--seal-code` spurious `IntegrityError` on Python 3.9/3.10.** The integrity
  seal hashed the function's code object with `marshal.dumps` at the default
  version (>= 3), which encodes each string's *interned* status and shares
  object references. The build-time code object (compiled from an in-memory
  AST) and the runtime one (compiled by the import machinery) can differ in
  those identity-level details — on Python 3.9/3.10 they did — so a sealed
  function's runtime hash diverged from its build-time seal and raised a false
  `IntegrityError`, most visibly when `--seal-code` was combined with the other
  build-fusion passes. The seal is now pinned to marshal version 2, which
  serializes by value only. No behavior change on 3.11+. Regression guard:
  `tests/test_seal_runtime.py::TestMarshalVersionStability` plus the existing
  end-to-end `test_build_fusion` suite running on the full 3.9–3.14 CI matrix.
- **`--vault` `TypeError: zip() takes no keyword arguments` on Python 3.9.** The
  vault build transformer used `zip(..., strict=True)`, but the `strict`
  keyword was only added to `zip()` in Python 3.10, so every vault-dependent
  path (the vault transformer, the combined build-fusion passes, device
  binding, and the six-feature integration round-trip) raised on 3.9 — a
  supported floor. Dropped to a plain `zip()`; the `strict` check was redundant
  because an `ast.Dict` always has equal-length `keys`/`values` and the only
  exception (`**`-unpacking) is already rejected upstream.

## [0.5.1] - 2026-06-22

**Build-fusion release.** (Built 2026-06-18; published to PyPI 2026-06-22 via OIDC Trusted Publishing with PEP 740 attestations.) The v0.5 Pro mechanisms are now wired into the main
`pyobfus` CLI as opt-in flags, composing correctly with Core name-mangling and
string-encoding (the interleave validated by the 2026-06-18 design probe: vault
runs as a PRE-pass; opacity and seal as POST-passes over the final mangled
bytecode).

### Added — Pro build flags (single-file / `--no-cross-file`, like existing Pro features)

- **`--selective-opacity`** (P2-1) — AES-256-GCM-encrypt functions marked
  `@opacity(Layer.ENCRYPTED)`; lazy `__code__` materialization at runtime.
- **`--seal-code`** (P2-9) — bytecode integrity seal for `@seal_code` functions,
  hashed against the final obfuscated bytecode (ciphertext for L3 functions).
- **`--vault`** (P2-11) — rewrite `vault_secrets({...})` into an encrypted
  runtime `Vault` (secrets never appear as plaintext in the output).
- **`--scrub-traceback`** (P2-10) — install a production traceback-encrypting
  excepthook; the RSA private key is written to a `<output>.scrub.key.pem`
  sidecar for reversing error IDs with `pyobfus-unscrub`.
- **`--fingerprint <buyer-id>`** (P2-7) — derive a per-buyer deterministic L3
  key for forensic watermarking / piracy traceback.
- **`--expire-hard <ISO-date>`** (P2-8 subset) — inject a module-top expiry
  check that refuses to import past the date.

Note: like the existing Pro AST features (CFF, string-AES, …), these run in
single-file / `--no-cross-file` mode, not cross-file directory mode.

### Deferred to 0.5.3 (renumbered — 0.5.2 became a Python 3.9/3.10 patch)

- `--bind-device` (runtime device-key substitution) and `--period` (run-count
  counter file) — the P2-8 device/period subset needs careful runtime-key AST
  rewriting.
- `--opacity-config` TOML pattern rules — needs name-map coupling so config
  patterns match pre-mangle qualnames; the decorator channel ships now.

### Changed

- README long-description refreshed (the 0.5.0 PyPI page kept the pre-3.8-drop
  text; this release surfaces the corrected Python ≥3.9 / 1016-test copy).

### Testing

- Test suite **1016 → 1024** (+8 end-to-end build-fusion CLI tests). Zero regressions.

## [0.5.0] - 2026-06-18

**Patent milestone release.** The six v0.5 Pro mechanisms that were held back
under an active Chinese invention-patent application (CN 202610712171X, priority
date 2026-05-22) are now public: the application passed preliminary examination
(初步审查合格) on 2026-06-17, securing the priority date, so disclosure no longer
risks the filing.

### Added — Pro Edition mechanisms (patent-targeted)

These ship as the `pyobfus_pro` API, the `pyobfus-unscrub` developer CLI, and
standalone build passes. Fusing them into a single `pyobfus build --flag`
combined run (alongside Core name-mangling) needs additional Core
parameterization and lands in **0.5.1**.

- **Selective Opacity (P2-1)** — per-symbol protection layers (transparent /
  ai-readable / obfuscated / encrypted); L3 functions are AES-256-GCM encrypted
  with lazy `__code__` materialization. `pyobfus_pro.opacity` + `transformers.opacity`.
- **Forensic watermarking (P2-7)** — per-buyer deterministic key derivation
  (`forensic_seed` / `WatermarkRNG` / `derive_layer_key`) for piracy traceback.
- **License binding combo (P2-8)** — device / expiry / run-count binding woven
  into the AES-GCM decryption path (`pyobfus_pro.license_binding`); the license
  gate is the GCM tag check itself, with no separate patchable check.
- **`@seal_code` integrity decorator (P2-9)** — build-time bytecode hash baked
  in; runtime detection of in-memory patching, with layer-aware sealing for L3.
- **`--scrub-traceback` (P2-10)** — production traceback encryption (hybrid
  RSA-2048-OAEP + AES-256-GCM); developer reverses error IDs with the new
  **`pyobfus-unscrub`** CLI.
- **Runtime String Vault (P2-11)** — encrypted KV namespace for runtime secrets
  with lazy per-entry decryption and schema-without-key queries.

### Changed

- **BREAKING: dropped Python 3.8** (EOL 2024-10). `requires-python` is now
  `>=3.9`, removing the recurring `astunparse` CI flakes documented in
  `docs/PYTHON38_COMPATIBILITY.md`.
- Development Status classifier promoted **Beta → Production/Stable**.
- `cryptography>=42.0`; added `tomli` backport for Python < 3.11 (opacity-config
  TOML parser).

### Testing

- Test suite **727 → 1016** (+290 Pro-mechanism tests, 1 skip). Zero regressions.

## [0.4.1] - 2026-06-11

### Added — Core Features

- **Numeric / constant obfuscation (`--numeric-obfuscation`)** — Community-tier AST transformer that replaces integer and float literals with value-preserving opaque expressions, so the original constants no longer appear in shipped source (ROADMAP P2-5). Integers become random XOR / add / sub identities (exact in Python's arbitrary-precision arithmetic, any sign); floats become `float.fromhex(...)` calls (bit-exact round-trip, unlike a naive `a + b` split). Booleans, `None`, strings, bytes, and complex literals are left untouched, as are numeric literals inside `match`/`case` patterns (which must stay literal). Runs after name mangling and string encoding so the emitted `float` builtin reference is never renamed and the hex strings are not re-encoded. 37 new tests covering int/float round-trip exactness, skip rules, and match-case preservation.
- **AI artifact stripping (`--strip-ai-artifacts`)** — Community-tier AST transformer that removes AI-generation *provenance markers* (e.g. `Generated by Claude`, `Co-Authored-By: Claude`, `🤖 Generated with Claude Code`) so code authored with an AI assistant doesn't ship with "this was AI-generated" fingerprints (ROADMAP P2-3). Deliberately conservative for near-zero false positives: only **docstrings** (module/function/class) and **attribution dunders** (`__author__`, `__copyright__`, `__credits__`, `__maintainer__`) whose text matches an unambiguous attribution marker are removed; arbitrary string literals (program data) and conversational AI-tell phrasing are left untouched. Regular comments need no handling — the AST round-trip already drops them. Emptied function/class bodies are backfilled with `pass`. 27 new tests.
- **`python -m pyobfus` module entry point** — Added `pyobfus/__main__.py` so the CLI is invocable as a module via the current interpreter, not only through the `pyobfus` console script on `PATH`. Makes subprocess invocation reliable for tooling (used by the pyobfus-mcp `protect_project` orchestration tool).
- **`--trace-marker` auto-unmap convention** — Opt-in flag (requires `--save-mapping`) that prepends a stable `# pyobfus:obfuscated id=<id> mapping=<file>` header — plus the exact `--unmap` command — to each obfuscated file. An AI agent that lands in an obfuscated file from a traceback immediately knows the artifact is pyobfus output and how to reverse the names. The mapping file gains a deterministic `marker_id` (stable across runs with the same name map) that cross-references the header. Shebang and PEP 263 encoding cookies are preserved; stamping is idempotent. The `--json` obfuscate output gains a `trace_marker_id` field. Comment-only — does not affect execution. 7 new tests.

### Testing

- Test suite **655 → 727** (+37 numeric obfuscation, +27 AI artifact stripping, +7 trace marker, +1 misc). Zero regressions.

## [0.4.0] - 2026-04-22

**AI-native release.** Ten features shipped in one day around a single theme: making pyobfus the Python obfuscator that AI coding agents (Claude Code, Cursor, Windsurf, Zed) can actually use. Reshape v0.4 goals toward adoption + AI-native integration (see `docs/ROADMAP.md`, `docs/AI_INTEGRATION_STRATEGY.md`, `docs/archive/progress/V0.4_EXECUTION_LOG.md`).

### Added — P0 Core Features

- **`pyobfus --check` pre-flight risk scanner** — Detects `eval`/`exec`/`compile`, dynamic `getattr`/`setattr` with non-literal names, `__import__` / `importlib.import_module`, `vars`/`locals`/`globals`/`dir`/`inspect.*`, `.__name__`/`.__qualname__`/`.__class__` string references, `__all__` exports, and `__main__` entry-point guards. Auto-detects imports of FastAPI, Django, Flask, Pydantic, Click, SQLAlchemy and suggests a matching preset. Exit codes: `0` safe / `1` high-risk / `2` parse errors.
- **`pyobfus --unmap` reverse mapping** — Reverses obfuscated identifiers in a production stack trace using a `mapping.json`. Identifier-boundary-aware (no false replacements inside longer names). Solves the "I can't debug obfuscated code with my AI assistant" dead end.
- **`pyobfus --save-mapping PATH`** — Writes a versioned JSON mapping during obfuscation (both single-file and cross-file modes). Format v1 includes pyobfus version, scan root, mode, per-module forward map, and a precomputed reverse index.
- **Framework-aware presets** — `--preset fastapi | django | flask | pydantic | click | sqlalchemy`. All community-tier (free), built on `preset_safe`, with `preserve_param_names=True` and framework-specific `exclude_names` + `exclude_patterns` bundled in.
- **AI-friendly global `--json`** — Every CLI mode (obfuscate, `--check`, `--init`, `--unmap`) emits a stable JSON schema with `version`, `status`, `ai_hint`, and `exit_code` fields. Errors follow `{error_type, message, suggestion, ai_hint, exit_code}`. `ai_hint` contains the single next command for an AI agent to run.
- **`pyobfus --init`** — Zero-config onboarding. Scans project → detects framework → writes `pyobfus.yaml` with the matching preset, auto-assembled `exclude_patterns`, and explanatory comments aimed at both humans and AI assistants.
- **`preset:` YAML key support** — `ObfuscationConfig.from_file()` now accepts a top-level `preset:` that's applied first; other fields override individual settings. `exclude_patterns` and `exclude_names` merge additively. Unknown keys raise a clear `ValueError`.

### Added — P1 AI Ecosystem

- **`pyobfus-mcp` (new sibling package)** — Model Context Protocol server exposing five tools (`check_obfuscation_risks`, `generate_pyobfus_config`, `unmap_stack_trace`, `list_presets`, `explain_preset`) to Claude Desktop, Claude Code, Cursor, Windsurf, Zed, and any MCP-capable agent. See `pyobfus_mcp/README.md`.
- **`llms.txt` + `llms-full.txt`** (llmstxt.org standard) — Concise project overview + full JSON schema reference at the repo root and docs site.
- **AI integration templates** — `templates/ai-integration/` contains drop-in rule files for Claude Code (`CLAUDE.md`), Cursor (`cursor-rules.mdc`, `.cursorrules`), Windsurf, GitHub Copilot, and a generic `AGENTS.md`.
- **`--incremental` flag** — Project-level skip-if-unchanged cache at `<output>/.pyobfus-cache/manifest.json`. Unchanged rebuilds become O(scan) instead of O(transform).

### Changed

- **Package description + keywords** — PyPI description rewritten for keyword density; adds `python-obfuscator`, `py-obfuscator`, `pyobfuscator`, all 6 framework names, `mcp`, `claude-code`, `cursor`, `llm-tools`, `ai-native`. README headline now reads **"pyobfus — the Python obfuscator"** with a pronunciation line to build AI training-corpus association.
- **Development Status classifier** — `3 - Alpha` → `4 - Beta` (consistent with 655 tests / 91% coverage).
- **GitHub repo topics** — 12 new topics including `python-obfuscator`, `mcp-server`, `claude-code`, `cursor`, `pyarmor-alternative`.

### Testing

- Test suite grew **561 → 655** (+94 tests in main package). New test files: `test_preflight.py`, `test_mapping.py`, `test_unmap_cli.py`, `test_framework_presets.py`, `test_json_cli.py`, `test_init_config.py`, `test_incremental.py`. Plus 16 tests in `pyobfus_mcp/tests/test_tools.py`.
- Coverage **90% → 91%**.
- Zero regressions.

### Documentation

- New: `docs/AI_INTEGRATION_STRATEGY.md`, `docs/archive/progress/V0.4_EXECUTION_LOG.md`.
- Updated: `docs/ROADMAP.md` fully reshaped around P0/P1 priorities with effort estimates.
- Updated: `README.md` AI-native features section, `CHANGELOG.md` (this entry).

## [0.3.3] - 2026-03-24

### Added
- **Parallel File Processing**: New `-j/--jobs` CLI option for multi-process obfuscation
  - `-j 0` (default): auto-detect CPU cores
  - `-j 1`: sequential processing
  - `-j N`: use N worker processes
  - Phase 1 (scan) remains sequential; Phase 2 (transform) runs in parallel
  - Real-time progress display with percentage
- **`max_workers`** config option in `ObfuscationConfig` for programmatic control

### Changed
- **Test Coverage**: 56% -> 90% (410 -> 561 tests)
  - Comprehensive CLI tests (single file, directory, cross-file, Pro features, presets)
  - Pro feature path tests using mock (control flow, dead code, string encryption, anti-debug, license embedding)
  - Trial CLI tests (start, status, features commands)
  - Extended analyzer, transformer, plugin, and exception tests

## [0.3.2] - 2025-12-27

### Added
- **Python 3.14 Support**: Full support for Python 3.14 (latest stable release)
  - CI testing on Python 3.8-3.14 across all platforms
  - Updated documentation and SEO keywords
- **Statistics Summary**: New `--stats` CLI flag to display obfuscation statistics
  - Files processed, names obfuscated, strings encoded/encrypted
  - Pro feature counts (control flow, dead code, anti-debug)
- **PyPI Badges**: Version and download count badges in README
- **Dual Licensing Documentation**: Synced Open Core license model across all docs

### Changed
- **Version Management**: Refactored to Single Source of Truth pattern
  - `pyproject.toml` is now the only place version is defined
  - `pyobfus.__version__` reads from package metadata via `importlib.metadata`
  - Removed hardcoded versions from README.md, ROADMAP.md, and other docs
- Improved documentation consistency for Apache 2.0 (core) + Proprietary (Pro) licensing

## [0.3.1] - 2025-12-25

### Fixed
- Fixed mypy type errors in control flow, dead code, and license embedding modules
- Synced `__version__` across all modules

## [0.3.0] - 2025-12-25

### Added
- **License Embedding** (Pro): Embed restrictions directly into obfuscated code
  - `--expire YYYY-MM-DD`: Set expiration date
  - `--bind-machine`: Bind to specific machine
  - `--max-runs N`: Limit executions

- **Configuration Presets**: Simplified setup with pre-built presets
  - `--preset trial/commercial/library/maximum`
  - `--list-presets`: View all presets

- **Control Flow Flattening** (Pro): Transform control flow into state machines
  - Supports if/else, for loops, while loops
  - CLI: `--control-flow`

- **Dead Code Injection** (Pro): Inject unreachable code
  - Four strategies: After Return, False Branches, Opaque Predicates, Decoy Functions
  - CLI: `--dead-code`

### Example
```bash
# Create a 30-day trial version
pyobfus src/ -o dist/ --preset trial

# Commercial distribution with machine binding
pyobfus src/ -o dist/ --preset commercial

# Custom restrictions
pyobfus src/ -o dist/ --expire 2025-12-31 --bind-machine
```

## [0.2.4] - 2025-12-22

### Added
- **5-Day Pro Trial**: Try Pro features FREE without registration
  - `pyobfus-trial start` - Start trial
  - `pyobfus-trial status` - Check status
  - Works seamlessly with main CLI

## [0.2.3] - 2025-12-11

### Fixed
- **[P0] Python 3.6-3.11 Compatibility**: F-string quote handling now works on ALL Python versions

### Added
- `--upgrade` CLI command: Display Pro features and purchase info
- FAQ section in README
- Comparison documentation (`docs/COMPARISON.md`)

## [0.2.2] - 2025-12-11

### Fixed
- **[P0] F-String Quote Bug**: Fixed syntax errors with dictionary subscripts in f-strings

## [0.2.1] - 2025-12-10

### Added
- **Configuration Templates**: `pyobfus --init-config django/flask/library/general`
- **Configuration Validation**: `pyobfus --validate-config`
- **Auto-Discovery**: Automatically find `pyobfus.yaml` without `-c` flag

## [0.2.0] - 2025-11-19

### Added
- **Cross-File Obfuscation**: Consistent name obfuscation across multiple files
  - Automatic import statement rewriting
  - `__all__` list updates
  - Global symbol table with collision detection

- **CLI Enhancements**:
  - `--cross-file/--no-cross-file` flag (default: enabled)
  - `--dry-run` for preview without writing

### Fixed
- **[CRITICAL]** Local name references now updated after export renaming

### Breaking Changes
- Cross-file mode now default (use `--no-cross-file` for legacy behavior)

## [0.1.6] - 2025-11-12

### Added
- **String Encoding (Base64)**: Community Edition feature
- **Pro Features** (require license):
  - AES-128-CBC with HMAC-SHA256 (Fernet) String Encryption
  - Anti-Debugging Checks
- **Parameter Preservation**: `--preserve-param-names` for keyword argument support
- Self-service purchase flow with Stripe

### Fixed
- **[CRITICAL]** StringEncoder F-string bug (Issue #10)

## [0.1.5] - 2025-11-12

### Fixed
- **[CRITICAL]** Class attribute renaming inconsistency (Issue #7)

### Added
- Class attribute tracking and consistent renaming

## [0.1.4] - 2025-11-12

### Added
- Device fingerprint for license validation
- Enhanced cache security

## [0.1.3] - 2025-11-11

### Fixed
- Added `cryptography` to required dependencies
- Fixed `__version__` attribute

## [0.1.2] - 2025-11-11

### Added
- **License Verification System** for Pro Edition
- Pro Edition features: AES-128-CBC with HMAC-SHA256 (Fernet) encryption, Anti-debugging

### Breaking Changes
- Pro edition now requires license registration

## [0.1.1] - 2025-11-11

### Fixed
- **[CRITICAL]** Method name obfuscation now updates all call sites (Issue #4)

### Added
- Configuration presets: `preset_safe()`, `preset_balanced()`, `preset_aggressive()`
- Auto-detection of public APIs

## [0.1.0] - 2025-11-11

### Added
- Core obfuscation engine with AST-based name mangling
- Multi-file obfuscation support
- YAML configuration system
- Command-line interface
- Python 3.8-3.12 support

## [0.0.1] - 2025-11-10

### Added
- Initial project structure
