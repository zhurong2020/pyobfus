# Core 0.18.0 and MCP 0.3.19 release preparation

Both versions are unpublished. The public baseline is [Core 0.17.0 and MCP
0.3.18](CORE_0_17_0_RELEASE_2026-12-11.md). Runtime stays at 0.1.1.

## Merged changes

- [#297](https://github.com/zhurong2020/pyobfus/pull/297) adds opt-in
  [method and nested function selection](CROSSFILE_L3_METHODS_DESIGN.md).
  Core tracks source definitions and their final locations. Eligibility,
  encryption and dispatch remain in Pro. The runtime reader is unchanged.
  The preview requires the application key and a single build job. Captured
  variables and ambiguous traceback identities exclude requested targets.
- [#301](https://github.com/zhurong2020/pyobfus/pull/301) restores generated
  titles for manifest comparison when the SDK omits them. Nine tools retain
  the existing digest and interfaces.
- At main revision 1908c13, [CI](https://github.com/zhurong2020/pyobfus/actions/runs/52693469644)
  passed after retrying two unassigned macOS jobs.
  [CodeQL](https://github.com/zhurong2020/pyobfus/actions/runs/52693469766),
  [packaging](https://github.com/zhurong2020/pyobfus/actions/runs/52693469688)
  and [Dogfood](https://github.com/zhurong2020/pyobfus/actions/runs/52693469748) passed.

## Local candidate evidence

The five suites passed 5,889 tests with 68 skips. Both wheels and both
source archives passed strict Twine checks. A clean Python 3.15.2 environment
with SDK 2.4.1 reported Core 0.18.0 and MCP 0.3.19. Manifest verification
passed and both legacy and auto stdio sessions listed nine tools.
The Registry publisher validated server.json without publishing.

## Candidate checks

1. Run the repository checks and the five separate Python test roots.
2. Build wheels and source archives for both packages, check metadata and
   contents, then install the wheels in a clean environment. Confirm the
   Core version, manifest digest and nine tools over stdio.
3. Verify CI, CodeQL, packaging, the SDK matrix and the manual 21-cell CI
   matrix on the candidate. Include both free-threaded 3.15t wheel jobs.
4. Check the agent documentation, package boundaries and public metadata.
   Keep actual release dates and publication claims out of the preview.

## Publication requires separate approval

On approval, update both changelogs, README banners and the citation date.
Repeat full validation on the final revision before tagging. Recheck Git tags
and PyPI versions. Review the Glama pinned commit and MCP Registry login with
the maintainer. After publication verify artifacts, attestations, package
contact metadata, registry and Glama versions, tool discovery and Zenodo.
