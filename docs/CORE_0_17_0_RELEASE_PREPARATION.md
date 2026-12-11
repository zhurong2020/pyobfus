# Core 0.17.0 and MCP 0.3.18 release preparation

The release candidate includes private sensitive-asset fingerprints in delivery
inspection, marker-based mapping selection and the CPython 3.15t Community
wheel compatibility lane on Linux and macOS. Cross-file L3 retains its
free-threaded preflight rejection.

Core 0.17.0 and MCP 0.3.18 were published on 2026-12-11. The candidate evidence
and publication checklist below are retained for reference. See the
[release verification record](CORE_0_17_0_RELEASE_2026-12-11.md) for final checks,
publication evidence and the Glama channel release.

## Candidate evidence

- The [full P1 candidate CI](https://github.com/zhurong2020/pyobfus/actions/runs/48005633802)
  passed 49 jobs, including 21 standard interpreter and OS cells and both
  3.15t wheel jobs. The candidate tree merged in #277.
- The stateless GitHub App token detection follow-up in #278 merged as
  91508a4. Its [main CI](https://github.com/zhurong2020/pyobfus/actions/runs/48013595923)
  passed 41 jobs. Packaging, CodeQL and Dogfood also passed.
- Documentation PRs [#279](https://github.com/zhurong2020/pyobfus/pull/279),
  [#280](https://github.com/zhurong2020/pyobfus/pull/280) and
  [#281](https://github.com/zhurong2020/pyobfus/pull/281) merged. The
  [full matrix on main at 1937b32](https://github.com/zhurong2020/pyobfus/actions/runs/48060855418)
  passed all 49 jobs. The [push CI](https://github.com/zhurong2020/pyobfus/actions/runs/48060770437)
  passed all 41 jobs after retrying a macOS runner capacity cancellation.
  [CodeQL](https://github.com/zhurong2020/pyobfus/actions/runs/48060770748),
  [packaging](https://github.com/zhurong2020/pyobfus/actions/runs/48060856425)
  and [framework checks](https://github.com/zhurong2020/pyobfus/actions/runs/48061842743) passed.
- Local suites passed 5,829 tests. Both wheels and source distributions
  passed strict metadata checks. The installed MCP wheel exposed all nine
  tools in both SDK 2.3.0 stdio modes. The documentation build passed.

## Maintainer handoff

- Recheck main, target tags and PyPI versions when resuming. Run the full
  matrix on the final release commit after updating the release metadata.
- The credential-screening follow-up landed in #278. Historical privacy
  review remains a separate maintainer decision recorded locally. Continue
  reviewing dependency PRs manually under GitHub's default public-repository
  policy for the automatic workflow's `pull_request_target` trigger.

## Validation

- Run CI on the final revision, with all 21 standard interpreter and OS cells
  plus the Linux and macOS 3.15t wheel jobs. Confirm CodeQL and the packaging
  and MCP SDK compatibility jobs.
- Run the local check script and the separate Core, MCP, CLI integration,
  runtime and benchmark test roots.
- Build Core and MCP wheels and source distributions. Install the wheels in
  clean environments, run the Core version and MCP integrity commands and
  verify that the nine stdio tools are discoverable. On 3.15t, verify that
  cffi and the cryptography backend leave the GIL disabled.
- Product Pages deployed on [2026-12-08](https://github.com/zhurong2020/pyobfus/actions/runs/48003954323).
  The old homepage redirects to pyobfus.dev, robots links to the new sitemap,
  and both sitemap URLs use the new domain. IndexNow accepted the URLs with
  HTTP 202. Search Console sitemap processing is tracked separately.

## 2026-12-08 ecosystem check

- PyArmor's current PyPI package is 9.3.1. Its store lists Basic at USD 52,
  Pro at USD 89 and Group at USD 158, per the documented licence terms.
  [PyPI](https://pypi.org/project/pyarmor/) · [Official store](https://jondy.github.io/paypal/index.html)
- Nuitka lists stable 4.4.1 and Commercial at EUR 250/year. PyLocket lists
  a platform subscription plus USD 4 per production licence.
  [Nuitka](https://nuitka.net/doc/download.html) · [PyLocket](https://pylocket.com/pricing.html)
- The 2026-07-28 MCP specification and Python SDK support are available.
  This release retains stdio and checks the maintained SDK compatibility
  matrix. [MCP release announcement](https://blog.modelcontextprotocol.io/posts/2026-07-28/)
- pycdc-rs v0.8.4 remains the latest release and advertises CPython 3.15
  support. See the [owned-fixture results](REVERSE_ENGINEERING_CANARY_EVALUATION_RESULTS_2026-12-02.md)
  for the project's measured scope. [Upstream release](https://github.com/ejfkdev/pycdc/releases/tag/v0.8.4)

## Publication handoff

1. On the approved publication revision, record the actual release date in
   both changelogs and CITATION.cff, and update both README banners for a
   published release. Any final revision change requires CI on that revision.
2. After published PyPI versions resolve, publish the prepared MCP registry metadata
   and update Glama Build steps to install `pyobfus-mcp==0.3.18 pyobfus==0.17.0`.
   Run Build & Release in Glama, confirm both package versions and discover
   all nine tools.
3. Check the public artifacts and attestations. Verify the Zenodo concept DOI
   resolves to the v0.17.0 record and record the real record ID and timestamp.
