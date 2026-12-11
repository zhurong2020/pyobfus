# Python Obfuscation Tools Comparison

A comparison of Python code obfuscation tools, written to help you choose rather
than to win an argument. Where a competitor is genuinely stronger, it says so.

> **Comparison snapshot and scope — partial refresh checked 2026-11-15.**
> The PyArmor version/environment/mode overview, PyLocket protection/platform/
> pricing model, Nuitka stable version/Commercial offering, and SOURCEdefender
> encryption/pricing/licensing facts were rechecked against official documentation
> and public metadata in the [2026-11-15 research record](https://github.com/zhurong2020/pyobfus/blob/main/docs/archive/research/COMPETITIVE_ROADMAP_RESEARCH_2026-11-15.md).
> Other competitor claims retain the 2026-10-02 review date, including PyArmor
> prices and the feature matrices, unless a dedicated page gives another date.
> This refresh adds no hands-on competitor tests. Product features,
> prices and licence terms change. This overview uses vendors' public pages and
> the specific hands-on tests identified on the dedicated comparison pages;
> an observation about one version, tier or platform must not be read as a
> claim about every configuration. Verify current vendor documentation and run
> your own representative test before purchasing or shipping. Product names
> and trademarks belong to their respective owners. This independent
> comparison is informational, is not endorsed by those vendors, and is not a
> warranty, security guarantee or legal advice.

## Quick Summary

| Tool | Price | Approach | Best For |
|------|-------|----------|----------|
| **pyobfus** | Free / $45 Pro | AST transformation of whole multi-file projects | Cross-platform Python distribution |
| **PyArmor** | Free trial / $89 Pro (price checked 2026-10-02) | Native runtime + encryption; 9.3 docs list `rft`/`mini`/`vmc`/`ecc` | Native/virtualised protection and runtime control |
| **Oxyry** | Online service | Name mangling | Quick one-off obfuscation |
| **Cython** | Free / open source | Compile to C | Performance + obfuscation |
| **Nuitka** | Free / Commercial from EUR 250/year ([official download page](https://nuitka.net/doc/download.html)) | Compile to binary; Commercial adds code/constant protection, data-file embedding and traceback encryption | Standalone executables |
| **PyLocket** | Account subscription + $4/production licence ([official pricing](https://pylocket.com/pricing.html)) | Function/method/class-body/module encryption + licensing, delivery, checkout and updates | Selling and delivering a licensed desktop app |
| **CodeEnigma** | Free | AES-GCM encrypted bytecode + Cython loader | Loader-based protected applications |
| **python-obfuscator** | Free | Toggleable AST transformations | Small scripts and experimentation |
| **SOURCEdefender** | GBP 15/month or 150/year per developer system; Enterprise GBP 1500/year ([official site](https://www.sourcedefender.co.uk/)) | AES-256 encryption + dedicated import path | Encrypting selected modules at rest |
| **Online obfuscators** | Free / freemium | Browser-hosted transformation | Non-sensitive, one-off scripts |

The refreshed facts in the PyArmor, Nuitka, PyLocket and SOURCEdefender rows
above are **checked 2026-11-15**; retained facts keep the dates stated in the
scope note. PyArmor pricing remains **checked 2026-10-02**. PyLocket's
[pricing page](https://pylocket.com/pricing.html) says issued licences do not
expire, while its [billing terms](https://docs.pylocket.com/part-4-topics/billing/)
say issued licences keep working for 30 days after paid access ends and stop
activating if the account is not resubscribed (both rechecked 2026-11-16).

## PyInstaller, Nuitka and obfuscators: which problem each solves

These tools are often compared as if they were alternatives. They do
different jobs and are usually combined.

| Tool | Main job | Does it hide your source? |
|---|---|---|
| **PyInstaller** | Bundles your code and a Python interpreter into one executable | No. The bundled bytecode can be extracted and decompiled with original names ([details](PYINSTALLER_COOKBOOK.md#does-pyinstaller-protect-your-source-code)). |
| **Nuitka / Cython** | Compiles Python to C and native code | Partly. Python code is no longer stored as bytecode, but function and class names and string literals remain in the binary ([measurement](COMPILED_PACKAGING_COOKBOOK.md#should-i-obfuscate-before-compiling-with-nuitka)). |
| **Obfuscator** (pyobfus, PyArmor, …) | Makes the code itself harder to understand | Partly. pyobfus renames identifiers across the project, and the output is still Python. PyArmor encrypts bytecode and needs its runtime. |

A common setup is to obfuscate first and then package with PyInstaller or
compile with Nuitka. None of these tools makes an embedded API key safe; keep
secrets on a server.

## Head-to-head

Each tool gets its own page, so a page answers exactly the question you arrived
with instead of burying it in a document about ten other tools.

| Comparison | The short version |
|---|---|
| [pyobfus vs PyArmor](compare/pyarmor.md) | A long-running commercial option with stronger native/virtualized modes; deployment and reverse-mapping trade-offs depend on the selected tier and mode. |
| [pyobfus vs Nuitka](compare/nuitka.md) | Compiles to a platform-specific native binary; Commercial also offers code/constant protection, data-file embedding and traceback encryption (checked 2026-11-15). |
| [pyobfus vs Cython](compare/cython.md) | Compiles to C for speed. Obfuscation comes along for the ride rather than being the goal. |
| [pyobfus vs PyLocket](compare/pylocket.md) | Function/method/class-body/module encryption with licensing, delivery, checkout and updates: a platform for the whole sell-and-deliver job (checked 2026-11-15). |
| [pyobfus vs Oxyry](compare/oxyry.md) | A browser-hosted name mangler. Fastest path for one file; wrong shape for a codebase you ship repeatedly. |
| [pyobfus vs browser-based obfuscators](compare/browser-based.md) | Free and instant, and they require pasting your source into someone else's web page. |
| [Open-source obfuscators on a multi-module project](compare/open-source-obfuscators.md) | Opy, pyminifier, python-minifier and python-obfuscator run on the same project (2026-10-11), including where pyobfus failed. |
| [Other AST, loader, and online tools](compare/other-tools.md) | CodeEnigma, `python-obfuscator`, SOURCEdefender and friends. |

The rest of this page covers what does not belong to any single rivalry: the
feature matrix, what each tool costs over three years, and why the honest answer
is often to layer two tools rather than pick one.

---

## Feature Matrix

### Obfuscation Techniques

| Technique | pyobfus Free | pyobfus Pro | PyArmor | Cython |
|-----------|-------------|-------------|---------|--------|
| Name mangling | Yes | Yes | Yes | Yes (binary) |
| String encoding (Base64) | Yes | Yes | No | No |
| String encryption (AES) | No | **Yes** | Yes | No |
| Docstring removal | Yes | Yes | Yes | No |
| Comment removal | Yes | Yes | Yes | Yes |
| Anti-debugging | No | **Yes** | Yes | No |
| Control flow flattening | No | **Yes** | Yes | No |
| Dead code injection | No | **Yes** | No | No |
| Import obfuscation | No | **Yes** | Yes | No |
| License embedding | No | **Yes** | Yes | No |
| Community/framework presets | Yes | Yes | No | No |
| Commercial distribution presets | No | **Yes** | No | No |

### Developer Experience

| Feature | pyobfus | PyArmor | Oxyry | Cython |
|---------|---------|---------|-------|--------|
| CLI tool | Yes | Yes | No | Yes |
| YAML configuration | Yes | Yes | No | setup.py |
| Dry-run preview | Yes | No | No | No |
| Cross-file support | Yes | Yes | Limited | Yes |
| CI/CD friendly | Yes | Yes | No | Yes |
| Pre-build preview | Structured dry-run | Different workflow; verify current CLI | N/A | Build output |

---

## Pricing Snapshot

The pyobfus and PyArmor prices in the tables below retain their **2026-10-02**
review date; the 2026-11-15 record does not recheck them. Updated Nuitka,
PyLocket and SOURCEdefender pricing appears in the Quick Summary above
(**checked 2026-11-15**). Prices use the linked public vendor pages. They exclude taxes, currency conversion, support and any licence-scope
differences; they are not a total-cost-of-ownership estimate.

### One-Time Purchase

| Tool | Free Tier | Pro/Commercial |
|------|-----------|----------------|
| **pyobfus** | Unlimited (5-day Pro trial) | **$45** |
| **PyArmor Basic** | Free trial with documented feature restrictions | [$52](https://jondy.github.io/paypal/index.html) |
| **PyArmor Pro** | Free trial with documented feature restrictions | [$89](https://jondy.github.io/paypal/index.html) |
| **PyArmor Group** | Free trial with documented feature restrictions | [$158](https://jondy.github.io/paypal/index.html) |

### Annual Subscription

| Tool | Price/Year |
|------|------------|
| **pyobfus** | $0 (one-time Pro) |
| **PyArmor CI** | [$90/year](https://jondy.github.io/paypal/index.html) |

The rows are not equivalent bundles: PyArmor tiers differ in irreversible
obfuscation, offline building, device and CI rights, while pyobfus uses a
different AST-based protection model. Price alone should not decide the tool.

---

## Layered Deployment Strategy

Most production Python projects don't need a single obfuscation tool — they need the right tool for each layer of the codebase.

A layered approach that fits the 2026 ecosystem:

| Stage | Recommended | Why |
|---|---|---|
| **Development / testing** | No obfuscation | Faster iteration; full debug visibility |
| **Pre-release / staging** | pyobfus (Community or Pro) | AST mangling + mapping preserved → AI assistants can still debug; cross-platform `.py` output; no native deps |
| **Production / customer delivery** | pyobfus + optional PyArmor Pro or Nuitka Commercial on highest-value modules | pyobfus protects the entire codebase consistently; PyArmor adds bytecode-level protection on the few modules that genuinely need it; Nuitka adds compile-to-native for performance-critical sections |

**Why pyobfus can be an always-on layer**: its documented `--save-mapping` +
`--unmap` workflow is purpose-built for AI-assisted production debugging. The
obfuscated artifact ships to customers, the mapping stays in your secure
storage, and you can hand a restored trace to an AI coding assistant without
sharing the original source. As of the 2026-10-02 review, the compared PyArmor and Nuitka
workflows did not document an equivalent identifier reverse-mapping workflow;
that narrower statement should not be read as a claim that they cannot produce
or customize tracebacks.

The chosen pyobfus workflow is local-first, with ordinary Python Community
output, private mapping/traceback restore and verifiable build evidence
([2026-11-15 research record](https://github.com/zhurong2020/pyobfus/blob/main/docs/archive/research/COMPETITIVE_ROADMAP_RESEARCH_2026-11-15.md));
these are workflow differences, not a protection-strength benchmark.

**Why pyobfus alone may not be enough for the crown jewels**: pyobfus's protection is AST-level, which means a determined attacker with time can reverse most of the structure. If a single algorithm module is the company's crown jewel, stacking PyArmor Pro's bytecode encryption or Nuitka's native compilation on top of that one module is rational. We don't pretend otherwise.

**Why bytecode encryption alone may not be enough either**: public static-unpack
tools for PyArmor 8.0-9.2.x show that "encrypted bytecode" should be treated as
a speed bump, not a guarantee that client-side Python cannot be inspected.
Stacking tools can make sense, but it does not remove the need for server-side
boundaries around truly secret algorithms, credentials, or licensing decisions.

This framing is part of why pyobfus uses a $45 single tier instead of mirroring
PyArmor's licence tiers. Depending on the threat model, pyobfus may be the first
layer rather than the only tool in the toolbox.

---

## Conclusion

**Choose pyobfus if you want:**
- Transparent, single-tier pricing (at this snapshot, $45 versus PyArmor Pro's $89)
- Open-source trust and auditability
- Pure Python output without native dependencies
- Cross-platform compatibility from a single build
- Modern Python 3.9-3.15 support

**Get started:**
```bash
pip install pyobfus
pyobfus --help
```

**Questions?** Open an issue on [GitHub](https://github.com/zhurong2020/pyobfus/issues) or join our [Discussions](https://github.com/zhurong2020/pyobfus/discussions).
