# Maintainer archive

Finished, dated maintainer records. They stay public on GitHub for
transparency but are not product documentation: `mkdocs.yml` excludes
`archive/`, so none of this is on the documentation site or its sitemap.

| Folder | Contents |
|---|---|
| [`sessions/`](sessions/) | Session closeouts, cold-start prompts, resume plans |
| [`progress/`](progress/) | Execution progress, operations reviews, plan/TODO/roadmap history, CLAUDE.md and AGENTS.md history |
| [`releases/`](releases/) | Release evidence for Core 0.16 and earlier, release checklists and readiness reviews |
| [`research/`](research/) | Feature, distribution, competitive and adoption research; doc-sync audits; dated validation records |

Current records stay in `docs/`: [TODO](../TODO.md), [ROADMAP](../ROADMAP.md),
[current plan](../CURRENT_PLAN_ZH.md), the latest release record and the
product documentation. When a dated record is finished, move it here with
`git mv` into the matching folder and update links in the same commit.
Private material (customer, payment or account-review details) never comes
here; it belongs in git-ignored `docs/internal/`.
