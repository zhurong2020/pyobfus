# Distribution Channels State

## Recorded channel status

The [current plan](CURRENT_PLAN_ZH.md) owns the published package baseline.
This table records channel-specific evidence and the next channel action. Check
the evidence date for each row. Earlier observations remain in [History](#history).

| Channel | Status / deployed packages | Channel label | Required maintainer action | Latest recorded evidence |
|---|---|---|---|---|
| PyPI Core | Published: `pyobfus` 0.17.0 (2026-12-11) | Core tag `v0.17.0` | None until the next Core release | [0.17.0 release verification](CORE_0_17_0_RELEASE_2026-12-11.md) |
| PyPI MCP | Published: `pyobfus-mcp` 0.3.18 (2026-12-11); nine tools | MCP tag `mcp-v0.3.18` | Update registry and Glama pins on the next MCP release | [0.17.0 release verification](CORE_0_17_0_RELEASE_2026-12-11.md) |
| PyPI runtime | Published: `pyobfus-runtime` 0.1.1 | Runtime version, independent of Core | Keep artifact runtime requirement compatible | [Runtime rollout](Y1_RUNTIME_DISTRIBUTION_DESIGN.md) |
| GitHub Releases / Zenodo | Core 0.17.0, version DOI `10.5281/zenodo.25076576` | Core release archive | Verify the new archive after the next Core release | [0.17.0 release verification](CORE_0_17_0_RELEASE_2026-12-11.md) |
| GitHub Action / Marketplace | Listed as **pyobfus scan and build**; v1.1.0 | Moving `v1` → `3237e16`; independent of Core | None; use an exact Core version pin when reproducibility matters | [Channel acceptance](archive/releases/CORE_012_CHANNEL_FOLLOWUP_2026-11-04.md) |
| VS Code Marketplace / Open VSX | Published: extension 0.4.3 in both registries | Extension version | Publish to both registries on the next extension release | [0.15.0 component versions](archive/releases/CORE_0_15_0_RELEASE_2026-11-15.md) and retained September publication records below |
| Official MCP Registry | Listed: MCP 0.3.18 (latest) | Registry server version follows MCP | Publish manually on the next MCP release; a PyPI tag alone does not update it. The maintainer runs the device-flow login first | [0.17.0 release verification](CORE_0_17_0_RELEASE_2026-12-11.md) |
| Glama | Installs Core 0.17.0 / MCP 0.3.18; nine tools | **0.16.2**, Glama's independent release counter | After the next PyPI publication, update Build steps, run Build & Release, then check installed versions and tools | [0.17.0 release verification](CORE_0_17_0_RELEASE_2026-12-11.md) |
| mcp.so | Listed | Directory listing, not a package version | Routine observation only | Existing 2026-11-16 audit fact baseline; no fresh lookup |
| Smithery | Offline; merged into Arcade; skill page 404 since 2026-11-07 | Retired channel | Do not present it as a live install route | [November 7 handoff](archive/sessions/SESSION_CLOSEOUT_2026-11-07.md) |
| Claude plugin directory | Blocked by an orphan repository/path lock | No approved public listing | Wait for directory-team release of the lock; do not bypass it with another path | Retained [directory lock record](#history) and 2026-11-16 audit fact baseline |
| Search / IndexNow | Pages serves the new-domain sitemap and IndexNow accepted its URLs | Indexing tracked through Search Console | Recheck sitemap processing | [2026-12-08 site verification](CORE_0_17_0_RELEASE_PREPARATION.md#validation) |

## Action metadata and CI validation

Action CI checks the Marketplace description length (at most 125 characters),
a non-empty name and the branding icon. Marketplace account-name collision
validation happens **at publish time**, not in CI. The current listing name is
`pyobfus scan and build`.

The workflow expands to **11 jobs**, including three OS-specific CI-licensing
consumers on Ubuntu, macOS and Windows. Coverage includes both modes and
findings gates, tool errors, version pinning, explicit/inherited licence
forwarding and denied-build gating. See the [11-job acceptance record](archive/releases/CORE_012_CHANNEL_FOLLOWUP_2026-11-04.md).

## Search engine notification (IndexNow)

CI sends public page URLs, the host, and a public verification key to
[IndexNow](https://www.indexnow.org/documentation). `pages.yml` submits
`landing/sitemap.xml` after deployment. `indexnow-docs.yml` submits changed
Markdown URLs on main after a fixed 240-second Read the Docs build window;
manual runs can submit all local navigation pages. Excluded maintainer documents
are skipped. A zero before-SHA or a manual run with the all-pages option disabled
submits nothing. Notifications are best effort, not a required check; the fixed
wait does not guarantee that RTD has finished building.

The public key files are `landing/0f5fb35e631b28ef475c62df09d73cdd.txt`
(served at `https://pyobfus.dev/` since 2026-12-06; the old `https://zhurong2020.github.io/pyobfus/` URLs redirect there with 301) and
`docs/0f5fb35e631b28ef475c62df09d73cdd.txt`
(served under `https://pyobfus.readthedocs.io/en/latest/`). Each key location
limits submissions to its host and directory. This notification is CI-only:
it adds no package network behavior or telemetry.

## History

The following observations and earlier channel reference are preserved
as dated evidence. Their package versions, metrics and pending actions
are historical; use the current status table above for present state.

**2026-11-07 Glama（Core 0.13.0）**：Build steps 改为 `pyobfus==0.13.0`；test `01a1b56b-40fd-7b04-9e65-eb349b7314a8` 成功，安装 Core 0.13.0 / MCP 0.3.17 / runtime 0.1.1，握手与九工具发现通过。自动渠道 release 标签为 **0.12.1**（Glama 自身递增，非 Core 版本号）。

**2026-11-07 搜索引擎登记**：Google Search Console 已有 `https://zhurong2020.github.io/pyobfus/`（自动验证，sitemap 已提交、待首次读取）与 `https://pyobfus.readthedocs.io/en/latest/`（HTML 文件验证，`docs/google03878b382b498ff9.html` 须保留；sitemap 读取成功，146 页）；Bing Webmaster Tools 已从 GSC 导入两个站点：文档站 sitemap 146 网址、落地页 `https://zhurong2020.github.io/pyobfus/sitemap.xml` 2 网址，均 11-07 处理成功、无错误（Bing 后台按站点分开，用左上角站点选择器切换）。Bing 的「AI Performance（beta）」可作为月度 AI 观测的官方数据源。IndexNow 见下文。

**2026-11-06 Glama 渠道 0.12.0**：维护者 11-05 新建渠道 release 0.12.0，关联成功构建
`01a1ac58-1a8f-7c1c-a73f-fb09f5a9a1e5`，固定 checkout `9c87645`，安装命令不变
（MCP 0.3.17 / Core 0.12.0）。证据为后台 Dockerfile 页面与 Glama 通知邮件，未取构建日志；
见[接续验收](archive/releases/CORE_012_CHANNEL_FOLLOWUP_2026-11-04.md)。

**2026-11-04 渠道与内容观察更新**：Action v1.1.0 / `v1`、Marketplace 最新版本已核实；
Glama 成功构建 `01a1a435-fda7-7745-ab9b-f6be9267c82a` 已关联渠道 release 0.11.3，
实际安装 Core 0.12.0 / MCP 0.3.17 / runtime 0.1.1，握手和九工具发现通过。
DEV 一周复盘已完成：SARIF 阅读 <25、反应/评论 0/0、followers 28；LinkedIn 仍待约 11-05 晚复盘。
完整证据及 Python/checkout 限制见[接续验收](archive/releases/CORE_012_CHANNEL_FOLLOWUP_2026-11-04.md)。

**2026-10-29 DEV 首日观察已补齐**：维护者提供 Dashboard 文本，
本次记录于 17:37 CST，距 10-28 09:43 发布约 32 小时，非精确 24 小时采样。
SARIF 文章阅读 **<25**、反应 **0**、评论 **0**；区间不能转换为精确阅读数。
同屏旧文阅读：Cloudflare 54、多文件混淆介绍 62、MCP 指南 72；
账号共 4 篇、总反应 4、总评论 1、总阅读 <500、followers 28。
这些是维护者提供的后台快照，未独立登录复核。旧文阅读增量不构成新文章
导流证据，现有样本不足以判断标题、封面或渠道效果。首日观察完成，
一周复查仍为 11-04 09:43 CST 后；不据此重发文章或改写标题。

Living reference of where `pyobfus` has a foothold, what each account looks like, and what's pending. Updated when a channel's state changes.

For the **why** behind the channel mix, see [AI_INTEGRATION_STRATEGY.md](AI_INTEGRATION_STRATEGY.md).
For **historical deltas** per session, see [V0.4_EXECUTION_LOG.md](archive/progress/V0.4_EXECUTION_LOG.md).
For the frozen post-release evidence and recheck checklist from 2026-08-24, see
[EXTERNAL_CHANNEL_SNAPSHOT_2026-08-24.md](archive/research/EXTERNAL_CHANNEL_SNAPSHOT_2026-08-24.md).

**Latest channel update: 2026-11-04.** Core 0.12.0 is published and verified;
[release evidence](archive/releases/CORE_0_12_0_RELEASE_2026-11-04.md) records PyPI provenance,
GitHub Release, Zenodo record 23934493 and RTD build 35630172. The concept DOI
now identifies the Core 0.12.0 archive. Action v1.1.0 and Glama channel 0.11.3
are verified in the follow-up above; the October 30 image below is historical.

**Zenodo release records verified 2026-10-30:** Core v0.11.1 is archived as
[record 23796579](https://doi.org/10.5281/zenodo.23796579); MCP 0.3.17 is
archived as [record 23796634](https://doi.org/10.5281/zenodo.23796634). The
concept DOI resolves to the newer MCP record. `CITATION.cff` tracks Core
0.11.1 and retains the concept DOI.

**2026-10-30 Glama build 已确认成功**：维护者提供的 admin 页面与完整日志显示
test `01a18bca-f442-7a9f-8ffa-f5725c4dbb99` 状态 `success`，用时 59.4 秒。
Build steps 已固定为 MCP `0.3.17` + Core `0.11.1`；uv 安装日志确认实际安装
Core `0.11.1`、MCP `0.3.17`、runtime `0.1.1`。MCP initialize 返回
`serverInfo.version=0.3.17` / protocol `2025-11-25`，`tools/list` 返回九个工具，
prompts/resources 查询正常。故此次证据覆盖镜像构建、包版本、握手和工具发现；
没有逐一调用九个工具。Build Spec 配置为 Python 3.12，但 uv 日志显示
`Python 3.13.5 environment at /usr`，因此不将其作为 Python 3.12 运行时证据。
镜像 checkout 仍为旧提交 `5a79d2c3a149bc45a83c30486bc6e4abf99246c6`，但 Build steps
从 PyPI 安装了上述新包；这次核验不代表 Glama checkout 已同步到最新 Git 提交。
页面 Recent Releases 显示渠道标签 `0.11.0`（2026-10-30）；这是 Glama 自己的
渠道/发布标签，不应当作 MCP 包版本（MCP 仍为 0.3.17）。

**2026-10-29 Glama 更新已确认**：维护者提供的管理员日志显示 build
`01a186f7-6173-7520-92bf-877374e4b37f` 于 17:22 CST 成功（10.4 秒），
安装 Core 0.11.0 / MCP 0.3.16 / runtime 0.1.1；MCP 初始化返回
0.3.16，九个工具发现成功。渠道 release **0.10.2** 已发布，渠道号与
Core 包版本独立。Build Spec 标记 Python 3.12，但 uv 安装日志显示
`Python 3.13.5 environment at /usr`；未获取服务进程解释器路径，不能
将该构建当作 Python 3.12 验证。checkout 为旧提交 `b05e29e`，安装步骤
明确从 PyPI 固定版本安装；旧 checkout 不等于运行旧 Core。当前成功证据
覆盖构建、握手和工具发现，未代表九个工具均执行过业务调用。

**October 28 snapshot (historical)**: Core 0.10.0's October 27 release day recorded
208 non-mirror downloads; this predates the October 28 DEV SARIF article and
does not measure its effect. The next quiet-day and referral review is pending.
The fourth DEV post is live with a custom cover, and the maintainer shared it
on [X](https://x.com/zhurong0525/status/2115269885244944746). Full current
status: [October 28 closeout](archive/sessions/SESSION_CLOSEOUT_2026-10-28.md).

**October 27 channel snapshot (historical):**
Core's 30-day quiet-day median is `40` across 11 quiet days. The latest seven
days have only two quiet days (median `58`), so that window cannot establish
growth. MCP quiet-day medians are `13 / 12` (7 / 30 days; 2 / 23 samples).
Marketplace reports `15 installs`; Open VSX reports `776 downloads` (fetches,
not unique installs). Action attribution is `0` visible repositories.
GitHub rolling 14-day traffic is `110 views / 65 unique visitors`; DEV/Reddit
are absent from referrers. The Core 0.10.0 release day is not yet in the PyPI
series. Full context: [October 25 review](archive/progress/OPS_REVIEW_2026-10-25.md) and the
[October 27 check](CURRENT_PLAN_ZH.md).

**2026-10-26 MCP release update:** MCP 0.3.16 is live on PyPI (wheel/sdist
provenance verified) and in the official MCP Registry (`active`,
`isLatest=true`). Core remains 0.9.1; runtime remains 0.1.1. Clean Python
3.10/3.15 installations resolved MCP SDK 2.3.0 and passed the nine-tool
stdio contract. A maintainer-supplied Glama admin test on October 26 confirms
the new package pins, successful image build, 0.3.16 handshake and nine listed
tools; it does not exercise every tool inside that image.
See [release evidence](archive/releases/MCP_SDK_2X_RELEASE_PREP_2026-10-26.md).

**2026-10-27 Core release update:** Core 0.10.0 is live on PyPI with the
opt-in cross-file L3 preview and follow-up fixes. PR #139 merged as
`886b8c9`; merged-main CI, CodeQL and Packaging passed. The tagged OIDC
workflow succeeded. Both PyPI files passed PEP 740 cryptographic verification,
SHA-256 and Integrity API checks. Clean Python 3.10/3.15 installs and generated
code execution passed. The GitHub Release is live; Zenodo's concept DOI now
points to record `23687523`, version `v0.10.0`. MCP/runtime remain
0.3.16/0.1.1. See [release evidence](RELEASE_PROVENANCE_VERIFICATION.md).

**2026-10-27 Glama update:** the maintainer synced the repository and changed
the image install pins to MCP `0.3.16` and Core `0.10.0`. Admin test
`01a17db0-eadf-78a5-b035-9f6c279cfd3d` succeeded; the resulting Glama
channel release is `0.10.1`. The Glama release number is independent of the
PyPI package versions. See the build evidence below.

October 25 snapshot: Core `0.9.1`, MCP `0.3.15`, runtime `0.1.1`,
VS Code/Open VSX `0.4.3`. The official MCP Registry then reported 0.3.15
as `active` / `isLatest=true`; this was superseded on October 26. This
snapshot predates the Core 0.10.0 release.

Glama's October 24 21:32 UTC build notification points to test
`01a16fd2-181a-7208-aab8-d84753dfec0e`; its 21:35 notification labels the
channel release `0.9.2`. These emails do not establish a changed package pin or
handshake, and the label is not the PyPI Core/MCP version. No rebuild or release
was triggered during this review.

#### Historical channel snapshots (dates below are not current package versions)

Glama's October 12 notifications confirm a successful build at 22:14 UTC
(test `01a1322c-b3ff-7825-86c1-f27005b90423`) and a channel release labelled
`0.7.0` at 22:15 UTC. The channel label is not the PyPI MCP version.
The October 19 retry of the earlier 502 is no longer needed. The October 14 maintainer-supplied test
`01a138af-a110-78b1-a230-a403c2b9b63c` succeeds in 8.6s: Core 0.7.1,
MCP 0.3.13 and runtime 0.1.1 installed; handshake 0.3.13 and 9 tools
confirmed. The maintainer supplied explicit Release Created / version 0.7.1 /
published October 14 at 12:33 (Asia/Shanghai). A second test at 13:08,
`01a138cf-75c7-7438-9379-3a10be59dc47`, succeeds in 7.8s but still checks
out d2d5703 with pinnedCommit=null. Glama rejects the release SHA as Commit
not found although GitHub independently confirms it exists. Repository Sync
was requested and completed: the maintainer-supplied Repository page shows last sync
attempt October 14 13:51 (Asia/Shanghai) and last known commit `22ecd62`. The
Dockerfile page now pins `22ecd62`, and the generated Dockerfile runs
`git checkout 22ecd6200e6a2ea57ad254997f5244a3a692aec0` before installing the
pinned PyPI packages. `22ecd62` descends from release commit `37c3c41` and
differs only in documentation and `CITATION.cff`; the server itself is the
PyPI-installed package, so this pin is accepted instead of the release SHA,
which Glama apparently cannot select because it only records synced heads
(inference, not confirmed). At the next MCP release, update both the Build
steps package pins and this commit pin (or clear it). Package/handshake
evidence does not establish execution of every tool in the image.
2026-10-17: Glama sent "Build succeeded" plus channel releases labelled
`0.7.3` (October 15 14:30 UTC) and `0.7.4` (October 16 19:35 UTC). These are
channel labels, not PyPI versions; PyPI is Core 0.7.3 and MCP 0.3.13. The
maintainer-supplied Dockerfile page (October 17) shows both came from manual
"Make Release" runs (October 15 19:38 and October 17 01:46, Asia/Shanghai;
tests `01a13ff5-55db-7738-831f-d19a48df63e0` and
`01a14631-5c66-7c76-bce8-6acd4586533b`) **without a package change**: Build
steps still read `pyobfus-mcp==0.3.13 pyobfus==0.7.1`, so the Glama image
still lacks the 0.7.2/0.7.3 directory-build fixes. The pinned commit is now
`964b248` (synced head, a documentation-only descendant of release commit
`ef28178`); it does not affect the installed server. Next step: maintainer
changes Build steps to `pyobfus==0.7.3`, runs one test and checks the install
log shows Core 0.7.3 and 9 tools.
**Closed 2026-10-17 05:00 (Asia/Shanghai):** the maintainer changed Build
steps to `pyobfus-mcp==0.3.13 pyobfus==0.7.3`. Test
`01a14684-4953-7c29-839d-3d2567142a33` succeeded in 12.1s: the install log
shows `pyobfus==0.7.3`, `pyobfus-mcp==0.3.13` and `pyobfus-runtime==0.1.1`;
the handshake reports server version 0.3.13 and `ListToolsRequest` returns all
9 tools. Glama created channel release `0.7.5` from this build (05:01). The
build spec shows `pinnedCommit: null`, yet the build still checked out
`964b248` (the synced head at the time), and uv reported the system Python
3.13.5 environment although the spec says 3.12; neither affects the
PyPI-installed server. At the next MCP or Core release, update the Build
steps package pins again.
**2026-10-21 00:07 (Asia/Shanghai), after MCP 0.3.14 / Core 0.8.0:** the
maintainer changed Build steps to `pyobfus-mcp==0.3.14 pyobfus==0.8.0`. Test
`01a15a11-855f-7c40-ad0e-7e8c11261da3` succeeded in 8.5s: the install log shows
`pyobfus==0.8.0`, `pyobfus-mcp==0.3.14`, `pyobfus-runtime==0.1.1` and
`mcp==1.30.0`; the handshake reports server version 0.3.14 and protocol
`2025-11-25`, and `ListToolsRequest` returns all 9 tools. Glama created
channel release `0.7.7` from this build (a channel label, not a PyPI version).
The build checked out `e167182` (#107, an ancestor of the 0.8.0 release
commit) with `pinnedCommit: null`, and uv again used system Python 3.13.5;
neither affects the PyPI-installed server. At the next MCP or Core release,
update the Build steps package pins again.
**2026-10-23 11:31 (Asia/Shanghai), after Core 0.9.0:** the maintainer changed
Build steps to `pyobfus-mcp==0.3.14 pyobfus==0.9.0`. Test
`01a166d0-c013-76ae-a4fd-e0202ac577a3` succeeded in 10.6s: the install log shows
`pyobfus==0.9.0`, `pyobfus-mcp==0.3.14` and `pyobfus-runtime==0.1.1`; the
handshake reports 0.3.14 and `ListToolsRequest` returns all 9 tools. The build
still checked out `e167182` with `pinnedCommit: null`. MCP 0.3.15 follows the
same day; at 12:00 the maintainer changed Build steps to
`pyobfus-mcp==0.3.15 pyobfus==0.9.0`. Test `01a166ea-e2c4-7dcd-b266-b888265f6b52`
succeeded in 8.4s: the install log shows `pyobfus-mcp==0.3.15`, `pyobfus==0.9.0`
and `pyobfus-runtime==0.1.1`; the handshake reports 0.3.15 and all 9 tools are
listed. The checkout is still `e167182` (`pinnedCommit: null`), which does not
affect the PyPI-installed server.
**2026-10-24 11:02 (Asia/Shanghai), after Core 0.9.1:** the maintainer changed
Build steps to `pyobfus-mcp==0.3.15 pyobfus==0.9.1`. Test
`01a16bdc-2497-76f8-a656-f310ed1e1e51` succeeded in 40.5s: the pinned install
resolved 33 packages (the log lines are interleaved, so the pins are taken from
the build step), the handshake reports 0.3.15 with protocol `2025-11-25`, and
`ListToolsRequest` returns all 9 tools. The build checked out `5dc956e`
(`pinnedCommit: null`, docs-only), which does not affect the PyPI-installed server.

**2026-10-26 17:34 (Asia/Shanghai), after MCP 0.3.16:** the maintainer supplied
Glama admin test `01a17790-1545-7aef-8966-dcbb65b5c39b`, status `success`
in 1m31.6s. Build steps pin `pyobfus-mcp==0.3.16 pyobfus==0.9.1`.
The install log lists MCP SDK `2.3.0`, MCP `0.3.16`, Core `0.9.1` and runtime
`0.1.1`. Instance logs report protocol `2025-11-25`, server version `0.3.16`,
and all nine tools in `ListToolsRequest`. This proves startup and discovery,
not individual tool execution. The build spec says Python 3.12, but uv installed
into `/usr` Python 3.13.5; the log also shows checkout `7cf8302` despite
`pinnedCommit: null`. The server is installed from pinned PyPI packages.

**2026-10-27 22:08 (Asia/Shanghai), after Core 0.10.0:** the maintainer
supplied Glama admin test `01a17db0-eadf-78a5-b035-9f6c279cfd3d`, status
`success` in 9.6s. Build steps pin `pyobfus-mcp==0.3.16 pyobfus==0.10.0`;
the install log confirms MCP 0.3.16, Core 0.10.0 and runtime 0.1.1. With
`pinnedCommit: null`, the build checked out synchronized main `b05e29e`.
The instance reports protocol `2025-11-25`, server version `0.3.16` and all
nine tools in its list response. Glama reports a release created from this
build as channel version `0.10.1`. This verifies startup and tool discovery,
not each tool's execution. The build spec says Python 3.12, while
`uv pip --system` reports installing into `/usr` Python 3.13.5; do not claim
this test exercised Python 3.12.

Periodic checks retain only decision summaries, not full stdout or separate
CSV/JSON snapshots. During the quiet-period experiment, retain the Core/MCP
quiet-day medians, Marketplace installs, trial count, GitHub traffic/referrers,
and the conclusion; after the 10-25 review, switch to monthly summaries unless
a release, content campaign, or anomaly warrants an extra checkpoint. The
re-runnable source of truth for the calculation is
`scripts/download_snapshot.py`.

> **Note (2026-05-09)**: most of the per-channel facts below are now current as of Session 23. Outside of the launch wave (HN 5-11 / Reddit 5-12 / CN trio 5-8/9), the live state is reflected here. Consult `docs/archive/progress/POST_V0.4_TODO.md` for forward TODO and `docs/archive/progress/V0.4_EXECUTION_LOG.md` for session-by-session deltas.

---

### 🟢 Live and owned

#### PyPI — `pyobfus`
- URL: https://pypi.org/project/pyobfus/
- Current version: **0.11.1** (released 2026-10-30) · ships with PEP 740 attestations via OIDC trusted publishing
- Current headline (0.10.0): opt-in Pro cross-file L3 preview with application key provider, staged multi-module builds, local name-only traceback restoration and delivery checks; see [validation and limits](CROSSFILE_OPACITY_VALIDATION.md).
- Prior headline (0.9.1): `--unmap --trace-encoding` for legacy-encoded traces (exit 2 with guidance on decode errors); Pro opacity keeps module docstring/`__future__` prologue.
- Prior headline (0.9.0): `--unmap` restores tracebacks from independent (`--no-cross-file`) directory builds via file-scoped mapping format 2; v1 mappings still supported.
- Prior headline (0.8.0): Python 3.15 support — lazy imports stay lazy (PY315-1), comprehension unpacking builds (PY315-2), new builtins reserved; Core CI 3.9–3.15 on three platforms.
- Prior headline (0.7.5): starred tuple subscripts keep their parentheses so 3.9/3.10 source stays 3.9/3.10 output (defect O); `sys.modules` mutator calls close module attribute proofs (defect P).
- Prior headline (0.7.3): directory builds keep `enum.global_enum` member names and support project-internal `from x import *` forwarding modules (defects C and M).
- Prior headline: Pro artifacts can warn before a hard expiry with `--expire-warn-days`, and L3 builds can obtain application-authorized key material through `--bind-key-env`; the separately redistributable `pyobfus-runtime` introduced in 0.5.29 remains a declared dependency.
- Prior headline (0.5.24): `--build-report` writes one versioned, privacy-safe fact model of a completed build — selection/config, transform and cache counters, verification evidence, output digests, artifact roles, marker state, and provenance linkage. Digests are evidence, not signatures; an unrequested syntax check is never reported as passed.
- Prior headline (0.5.23): generated Community output carries a versioned, transparent build marker; generated output no longer embeds the input file's absolute path. Marker policy is configurable and recorded in dry-run/provenance facts.
- Prior headline (0.5.19): `--dry-run --json` emits a versioned `plan` object (effective config, selected/excluded files with reasons, artifacts tagged ship/retain-internal/optional; relative labels only, not applyable); opt-in `--verify-syntax` compiles generated output in memory post-build (no import/execute, no `__pycache__`) and reports `syntax_valid` with no runtime-correctness claim.
- Prior headline (0.5.18): config-aware `--check` reports the effective project configuration and findings already mitigated by it, while preserving high-risk findings and exit-code semantics.
- Pre-v0.4 baseline: ~324 downloads / month, ~30% real users (rest is mirror noise)
- 2026-08-24 pypistats snapshot (data through 08-23, known mirrors excluded):
  day/week/month `27 / 502 / 2,059`. Weekly growth is dominated by release-day
  spikes (08-17 `124`, 08-20 `119`, 08-22 `151`); 08-23 returned to `27`, so
  this is not yet evidence of a higher organic baseline.
- 2026-08-26 recheck (data through 08-25): 08-24 release-day downloads were
  `137`, then returned to `27` on 08-25; latest day/week/month is
  `27 / 512 / 2,178`. No organic-baseline uplift established.
- 2026-09-02 recheck (data through 08-31): latest day/week/month is
  `31 / 376 / 2,338`; non-release days average `26.4`, median `27`, unchanged
  from the quiet baseline. Data does not yet include the 09-01 release.
- 2026-09-08 recheck (data through 09-07, known mirrors excluded): latest
  day/week/month is `65 / 595 / 1,840`. August total was `2,426` (31 days;
  mean `78.3`, median `38`); 09-01 through 09-07 totals `595` (mean `85.0`,
  median `65`). The available `overall` series totals `6,418` from 2026-03-11
  through 09-07; this is not a lifetime count. 09-07 is the first full
  non-release day after 0.5.22 and its `65` exceeds the earlier 20–40 quiet-day
  range, but one clean observation is not enough to establish organic uplift.
  Continue collecting 7–14 non-release days and label release/CI verification
  traffic separately.
- 2026-09-10 recheck (data through 09-09, known mirrors excluded): latest
  day/week/month is `31 / 509 / 1,874` (trailing 7- and 30-day sums computed
  from the `overall` series; the 7-day figure matches the `recent` endpoint). **This closes the baseline question the
  09-08 entry left open.** 0.5.22 shipped 09-06 (`158`); the three following
  clean non-release days run `65` (09-07), `48` (09-08), `31` (09-09) — a
  monotonic decay landing back inside the 20–40 quiet band, which is the same
  shape as every prior release tail (09-01 `146`, 09-04 `137`, 08-28 `127`,
  08-30 `117`). The elevated `65` read as a possible uplift with one data point
  and does not survive two more. September so far totals `674` over 9 days
  (mean `74.9`, median `52`), against August's `2,426` over 31 days (mean
  `78.3`, median `38`) — flat month over month once release spikes are
  discounted. The `overall` series totals `6,491` from 2026-03-13 through
  09-09; this is not a lifetime count.
- 2026-09-12 recheck (data through 09-10): latest day/week/month is
  `123 / 614 / 1,947`. The 09-10 value coincides with the 0.5.23 release,
  fresh-install verification and channel checks, so it is release-contaminated
  and does not reopen the already-closed organic-baseline question.
- 2026-09-15 recheck (data through 09-14, known mirrors excluded): 09-12 through
  09-14 recorded `225 / 122 / 41`. The first two days overlap the 0.5.24/0.5.25
  and 0.5.26 release/verification activity respectively; the first clean day,
  09-14, is back at `41`. The trailing seven-day sum is `627`, but `470` (75%)
  comes from the three release-contaminated days 09-10, 09-12 and 09-13. This
  does not establish an organic-baseline uplift.
- 2026-09-16 recheck (data through 09-15, known mirrors excluded): trailing
  seven days (09-09 through 09-15) recorded `31 / 123 / 37 / 225 / 122 / 41 /
  99`; latest day/week/month is `99 / 678 / 2,336`. The 0.5.27 release day
  (09-16) is not yet in pypistats (≈1-day lag). 09-15's `99` sits above the
  historical 20–40 quiet band — the first reading after the 0.5.26 tail — so
  wait for 2–3 clean days from 09-17 before judging organic uplift. This does
  not yet establish a baseline change.
- Tracker: `gh api repos/zhurong2020/pyobfus` + PePy

#### PyPI — `pyobfus-runtime` 🟢 LIVE
- URL: https://pypi.org/project/pyobfus-runtime/
- Current version: **0.1.1** · OIDC trusted publishing with PEP 740 attestations
- The wheel and sdist use the custom `LicenseRef-pyobfus-Runtime-1.0` licence.
  A clean PyPI installation was verified with `pyobfus_pro` absent.
- Historical 0.1.0 release evidence: [workflow 35931605485](https://github.com/zhurong2020/pyobfus/actions/runs/35931605485). The current 0.1.1 release is recorded in [the current plan](CURRENT_PLAN_ZH.md).

#### PyPI — `pyobfus-mcp`
- URL: https://pypi.org/project/pyobfus-mcp/
- Current version: **0.3.17** (released 2026-10-30; supports MCP SDK 1.27+ and released 2.x versions below 3.0) · ships with PEP 740 attestations via OIDC trusted publishing. See [release verification](RELEASE_PROVENANCE_VERIFICATION.md).
- Prior version 0.3.15 (2026-10-23) added `unmap_stack_trace` guidance for independent-file mappings.
- 0.3.12 contents: fixes a startup-crash regression introduced hours earlier in
  0.3.11. That release resolved its version through a module-level
  `from pyobfus_mcp import __version__`, which raises `ImportError` when the cwd
  holds a `pyobfus_mcp/` directory with no `__init__.py` — the two merge into a
  namespace package and `__init__.py` never runs. **Impact was
  development-scoped, measured not assumed**: a regular `pip install` is fine
  even from a shadowing cwd (the site-packages package outranks the namespace
  portion — verified against 0.3.11 and 0.3.12 side by side); the crash needs
  an *editable* install, whose `__editable__` finder resolves submodules while
  the directory captures the top-level name. That is the CI smoke job's layout,
  which is what caught it. Version lookup is now fully guarded and falls through to
  skipping the stamp. Same-day release despite the 1-2 day spacing rule, on the
  precedent of vscode-extension 0.2.1: a genuine crash fix jumps the gate.
- 0.3.11 contents: two fixes, no schema change. (1) The `initialize` handshake
  advertised the mcp SDK's version instead of this package's, so clients saw a
  version pyobfus-mcp never had — found in a Glama build's instance logs. (2)
  Replaced the retired `modelcontextprotocol/servers` directory URL in package
  metadata with the live Registry endpoint. Released once (1) gave the version
  real content; the metadata fix alone had not justified the manual Glama
  Build-steps bump each MCP release costs.
- 0.3.10 contents: intent-oriented Registry description and expanded PyPI discovery keywords; tool behavior and schemas unchanged.
- 0.3.9 contents: `check_obfuscation_risks` adds default-on `use_project_config`, returns effective-config and excluded-finding context from Core, and moves the runtime dependency floor to `pyobfus>=0.5.18`.
- 2026-08-24 pypistats snapshot (data through 08-23, known mirrors excluded):
  day/week/month `11 / 242 / 772`. Release-day spikes (08-17 `95`, 08-22 `110`)
  dominate the weekly increase; 08-23 returned to `11`. CI/CD traffic remains
  included, so do not treat the increase as organic adoption yet.
- 2026-08-26 recheck (data through 08-25): 08-24 release-day downloads were
  `99`, then returned to `8` on 08-25; latest day/week/month is
  `8 / 245 / 874`. No organic-baseline uplift established.
- 2026-09-02 recheck (data through 08-31): latest day/week/month is
  `6 / 232 / 1,090`; non-release days average `13.5`, median `12`. The slight
  rise is too short and release-adjacent to classify as organic growth.
- 2026-09-08 recheck (data through 09-07, known mirrors excluded): 09-01
  through 09-07 totals `414` (mean `59.1`, median `19`); 09-07 alone is `235`.
  That day overlaps the 0.3.11/0.3.12 releases, fresh-install verification and
  Glama rebuilds, so it is explicitly classified as contaminated automation /
  release traffic, not organic adoption. The available `overall` series totals
  `2,686` from 2026-04-22 through 09-07; this is not a lifetime count.
- 2026-09-10 recheck (data through 09-09, known mirrors excluded): the 09-07
  spike of `235` was followed by `16` (09-08) and `23` (09-09), confirming it as
  release/rebuild automation rather than adoption — the package is back at its
  quiet level (August median `10`). September totals `453` over 9 days, but the
  median is `19`, so the mean of `50.3` is carried almost entirely by the three
  release days. The `overall` series totals `2,725` from 2026-04-22 through
  09-09; this is not a lifetime count.
- 2026-09-15 recheck (data through 09-14, known mirrors excluded): 09-13 and
  09-14 recorded `5 / 9`; the trailing seven-day sum is `77` (median `9`). The
  package remains in its quiet range with no adoption uplift signal.
- 2026-09-16 recheck (data through 09-15, known mirrors excluded): 09-13 and
  09-14 recorded `5 / 9`; the package remains in its quiet range with no
  adoption uplift signal. 09-15 still quiet (no separate spike).

#### GitHub — `zhurong2020/pyobfus`
- URL: https://github.com/zhurong2020/pyobfus
- Visibility: public
- Stars: 6 (2026-08-24 snapshot; historical v0.4 target was 100+)
- Topics (19, updated 2026-09-01): includes `python-obfuscator`, `ast-obfuscation`, `mcp-server`, `reverse-mapping`, `stack-trace-deobfuscation`, `debuggable-obfuscation`, `github-copilot`, `codebuddy`, `provenance`, and `apache-2-0` discovery surfaces.
- 2026-08-24 feedback snapshot: 6 stars, 2 forks, 0 open issues/PRs; six
  Discussions with no new external comment on the 0.5.x announcement or
  dependency advisory. 14-day Traffic: 155 views / 65 unique visitors and
  1,480 clones / 158 unique cloners. Release-day automation dominates clones;
  08-23 nevertheless recorded 10 unique cloners. Treat as interest, not proven
  retention or production adoption.
- 2026-08-26 feedback recheck: still 6 stars, 2 forks and no open issue/PR or
  new Discussion comment. 14-day Traffic is now 176 views / 72 unique and
  1,751 clones / 182 unique. Release day 08-24 produced 268 clones / 31 unique;
  08-25 returned to 10 / 6. README and CHANGELOG each had only 3 unique views,
  so there is still no attributable `dependency_advisory` usage signal.
- 2026-09-02 feedback recheck: 14-day traffic is 1,999 clones / 202 unique and
  214 views / 85 unique. Clone spikes remain release-aligned (08-28: 188/28;
  08-30: 414/29), followed by 08-29 `5/3` and 08-31 `20/9` quiet-day levels.
  Still 6 stars, 2 forks, 0 open issue/PR, and no new Discussion reply.
- 2026-09-08 public API snapshot: 7 stars, 2 forks, 0 open issues and 0
  subscribers. Across 48 GitHub Releases, explicitly attached assets have 40
  recorded downloads in total (the generated source archives use a different
  counter). This is far below PyPI traffic and confirms PyPI remains the main
  package-install channel.

#### GitHub Action — `zhurong2020/pyobfus-action`
- Repo: https://github.com/zhurong2020/pyobfus-action (public, Apache-2.0)
- Released **v1.0.0** on 2026-09-10, with a moving `v1` major tag per the
  Actions convention. A composite action wrapping `--check` (SARIF + JSON) and
  `build` (`--verify-syntax`, provenance manifest).
- **Deliberately a separate repo, not a directory in this one.** Marketplace
  requires `action.yml` at the repository *root* and one action per repo, this
  repo's root is the Python package, an action's moving `v1` tag would collide
  with Core's `v*` namespace and re-trigger `release.yml` (the 2026-08-04
  `vscode-v0.1.0` misfire, again), and `uses:` fetches the whole repo — 68 KB
  versus 3,773 KB.
- **Marketplace listing name is `pyobfus scan and build`, not `pyobfus`.**
  GitHub refuses a listing whose name matches an existing user or org, and
  `github.com/pyobfus` is a third-party account (created 2023-02-25, 0 public
  repos). Caught before publishing rather than at review. The repo name, the
  `uses:` path and the PyPI package are unaffected. GitHub does **not** release
  usernames for inactivity — trademark complaints are the only route — so this
  is settled, not a pending item.
- **Marketplace listing is discovery only.** Unlike a VS Code extension, the
  action works from `uses: zhurong2020/pyobfus-action@v1` whether or not it is
  ever listed. Publishing is a checkbox on a release, self-service, no review,
  no artifact upload; it needs 2FA and a one-time Developer Agreement.
- **Listed on Marketplace 2026-09-10**:
  https://github.com/marketplace/actions/pyobfus-scan-and-build (HTTP 200,
  categories Security + Continuous integration, showing v1.0.1 and
  `uses: zhurong2020/pyobfus-action@v1`).
- ⚠️ **A second limit only visible at the publish page: the description is
  capped at 125 characters.** The first attempt was 151 and was refused; every
  other field validated. Fixed in **v1.0.1** (111 chars), with `v1` moved to
  it. v1.0.0 was left untouched rather than force-moved — an exact version tag
  is only worth pinning if it is immutable. Action CI now asserts description
  length, a non-empty name and the branding icon. Account-name collisions are
  validated only at Marketplace publish time; CI does not check that rule.
- Verified from an external private repo: `@v1` resolved and returned
  `status=findings`, `findings-high=1`, `version=0.5.23`, SARIF written. That
  throwaway repo has since been deleted.
- 11-job CI covers Ubuntu/macOS/Windows, both modes, both gates, the
  tool-error path and version pinning. This includes three OS-specific
  CI-licensing consumers checking explicit/inherited licence forwarding and
  denied-build gating.
- **Attribution is the point, and this is the query that delivers it.** Unlike
  PyPI download counts, a public repo using this action commits
  `uses: zhurong2020/pyobfus-action` to a workflow file, which GitHub code
  search enumerates. Run this alongside the download numbers at each periodic
  review:

  <https://github.com/search?q=%22zhurong2020%2Fpyobfus-action%22+path%3A.github%2Fworkflows&type=code>

  Honest limit: this measures *visibility*, not adoption. A result of zero is a
  definite answer rather than the unattributable numbers it replaces, and that
  is the whole deliverable — do not read the listing itself as traction.

#### VS Code Marketplace — `zhurong2020.pyobfus`
- Current published version: **0.4.3** (2026-09-10). The same VSIX is also
  on Open VSX — see the dedicated section below.
- 2026-08-24 public Gallery API: version 0.4.1, 3 installs, 124 downloads.
- 2026-09-08 public Gallery API: version 0.4.2, **7 installs, 177 downloads**,
  no identifiable real review. `updateCount=13` is update activity, not an
  independent-user count.
- 2026-09-10 public Gallery API: version 0.4.2, **7 installs, 183 downloads**
  (`+6` downloads in two days, installs unchanged), still no identifiable real
  review. `lastUpdated` remains 2026-09-06.
- 2026-09-10 after the 0.4.3 upload: version **0.4.3**, `lastUpdated`
  11:26:26 GMT, 7 installs / 187 downloads / `updateCount=14`. Installs did not
  move on a release, which is the expected shape — an update reaches existing
  installs rather than creating new ones.
- 2026-09-12 recheck: still version **0.4.3**, 7 installs / 202 downloads /
  `updateCount=17`. Installs remain flat; download/update traffic is not an
  independent-user count.
- **Publishing is a two-registry job.** Marketplace is a manual `.vsix` upload
  by the maintainer (extension name → `⋯` → Update); Open VSX is
  `ovsx publish` with the Vaultwarden token. Shipping only one silently drifts
  the two listings apart. Runbook:
  [OPEN_VSX_PUBLISH_PLAN.md](OPEN_VSX_PUBLISH_PLAN.md).
- No identifiable user rating/review signal yet; the API's weighted-rating
  prior is not evidence of an actual review. Continue tracking installs and
  real reviews, not raw update/download count alone.
- Wiki: disabled · Discussions: enabled · Issues: open
- Releases: latest Core `v0.11.1`, runtime `runtime-v0.1.1`, MCP `mcp-v0.3.17`, and VS Code
  `vscode-v0.4.3`; MCP releases attach wheel+sdist.

#### Open VSX — `zhurong2020.pyobfus` 🟢 LIVE
- Public page: https://open-vsx.org/extension/zhurong2020/pyobfus
- API: https://open-vsx.org/api/zhurong2020/pyobfus
- Current version: **0.4.3**; the dated entries below retain the initial 0.4.2
  publication evidence and subsequent 0.4.3 update.
- **Initially published 2026-09-07**, version **0.4.2** (same VSIX as the Marketplace
  release, so the two registries are in sync). `ovsx` returned
  `Published zhurong2020.pyobfus v0.4.2`.
- **Independently re-checked 2026-09-07**: both URLs HTTP 200; API reports
  `version=0.4.2`, `license=Apache-2.0`, `timestamp=2026-09-07T00:59:01Z`,
  `allVersions=[latest, 0.4.2]`, `downloadCount=0`, `reviewCount=0`. The
  maintainer's browser view matches (Versions table `0.4.2 / Universal`,
  1-1 of 1).
- The immediate post-upload "Extension not found" from the CLI/API was **index
  propagation lag**, not a failed publish; it resolved on its own the same day.
  Record the lag, do not conclude failure from a first 404.
- `verified: false` in the API is Open VSX's **namespace ownership** flag, not
  a publish or content-review verdict — public namespaces default to false.
  Not a defect, and not something to chase unless we want the ownership badge.
- `downloadCount=0` is the day-one baseline; look for real installs at the next
  periodic channel recheck rather than reading zero as a problem.
- **2026-09-08 first post-publication recheck**: `downloadCount=220`,
  `reviewCount=0`, still version 0.4.2. Open VSX exposes a download counter, not
  a distinct install-user metric; indexing, automated clients and repeated
  downloads may contribute. Do not add this number to Marketplace installs or
  treat it as 220 users.
- **2026-09-10 recheck**: `downloadCount=228` (`+8` in two days),
  `reviewCount=0`, still version 0.4.2. The same caveat applies — this is a
  download counter, not distinct users, and it is not additive with Marketplace.
- **2026-09-10 publish of 0.4.3**: `ovsx publish` reported success immediately,
  but the API kept returning **HTTP 404 on the version endpoint for ~160
  seconds** before `0.4.3` appeared and `allVersions` grew to
  `[latest, 0.4.3, 0.4.2]`. This is the same index-propagation lag recorded at
  first publication on 09-07 — **a 404 straight after upload is not a failed
  publish, and must not trigger a retry.** Poll until it resolves.
- **2026-09-12 recheck**: version remains 0.4.3; `downloadCount=466`,
  `reviewCount=0`. The jump is registry download traffic, not evidence of 466
  distinct installs, and remains non-additive with Marketplace counters.
- Publish credential: Vaultwarden entry `Open VSX Access Token (pyobfus)`
  (folder `Publishing`). Sole copy — no local dotfile cache, never in the repo
  or CI. Rotated periodically by the maintainer; a rotation only changes that
  entry's password. Re-publish runbook and usage:
  [OPEN_VSX_PUBLISH_PLAN.md](OPEN_VSX_PUBLISH_PLAN.md).
- Why this channel: reaches VSCodium / Gitpod / Eclipse Theia / code-server
  users who cannot install from the Microsoft Marketplace.

#### 有心工坊 (personal blog)
- URL: https://www.arong.eu.org
- Content: CN-primary, cross-links to pyobfus in tech-empowerment (技术赋能) category
- Role in channel mix: long-form canonical CN article host; dev.to posts link here for the CN version

#### Stack Overflow — Rong Zhu
- URL: https://stackoverflow.com/users/... (11 rep · 4 bronze badges)
- **Status: ⏸️ SEEDING PAUSED** (see `docs/internal/drafts-archive-2026-11-07/stackoverflow-seeding-targets.md`（私有，2026-11-07 起不在公开仓库）)
- Rationale: SO's site-wide AI-content ban + low per-question traffic + low-rep account = bad risk/reward
- Re-evaluation trigger: pyobfus stars > 300 OR 6 months elapsed (whichever first)

#### dev.to — `@zhurong2020` 🟢 FOUR POSTS LIVE
- URL: https://dev.to/zhurong2020
- Created: 2026-04-22
- Profile: Rong Zhu · `#f59e08` brand color · bio + 4 "Coding" fields + Work + Pronouns filled
- **2026-10-28:** Fourth post, [*Stop writing || true before your SARIF upload*](https://dev.to/zhurong2020/stop-writing-true-before-your-sarif-upload-16ih), published at 01:43 UTC using Core 0.10.0 examples; AI disclosure set to `some_ai`. The maintainer added a [custom cover](assets/dev-sarif-workflow-cover.png) at 02:53 UTC and shared the post on [X](https://x.com/zhurong0525/status/2115269885244944746). See [publishing checklist](DEV_PUBLISHING_CHECKLIST.md) and [closeout](archive/sessions/SESSION_CLOSEOUT_2026-10-28.md). Audience results await the 24-hour and seven-day reviews.
- Current metrics (start of 2026-05-07 evening · post-publish baseline):
  - **Posts: 1** · Comments: 0 · Followers: 0
  - Following users: 28 (dev.to auto-suggestions from signup flow)
  - Following tags: 6
- Warm-up plan (executed pre-launch):
  - [x] Follow 10-15 deliberately-chosen MCP / python-obfuscation / claude-code authors
  - [x] Leave 3-5 substantive comments on related posts
  - [x] Post #1 scheduled 2026-04-24 evening → slipped to **2026-05-07 evening** (article went through v1 → v2 → v3 voice rewrite → v4 GPTZero-diagnostic-driven rewrite before final publish)
- **First post (LIVE 2026-05-07)**: *"Let Claude Code Debug Your Obfuscated Python: A Guide to the pyobfus MCP Integration"*
  - URL: <https://dev.to/zhurong2020/let-claude-code-debug-your-obfuscated-python-a-guide-to-the-pyobfus-mcp-integration-3epm>
  - Source-of-truth file: `docs/internal/drafts-archive-2026-11-07/article-01-claude-code-mcp-integration.md`（私有，2026-11-07 起不在公开仓库） (kept post-publish for revision history)
  - Tags: `ai`, `python`, `claudecode`, `mcp`
  - Cover: `pyobfus-legal/software_copyright/screenshots/03_obfuscate_demo.png` (BEFORE/AFTER side-by-side)
  - 2 inline images: `04_json_output.png` (after Preflight check section) + `03_obfuscate_demo.png` (after Obfuscate-with-mapping section)
  - Body: 1,603 prose words · 9 fenced code blocks · disclosure line up-front

##### Auto-followed users after signup (2026-04-22)
Recording for provenance — these are dev.to's recommendations, not deliberate picks. Curated follow-ups happen during warm-up.

euromoscow · kevinmel2000 · bnlucas · hejhdiss · whoffagents · andreap · saqibjamil7866 · prashant_patil_9e62d3fa8a · luckypipewrench · shatru123 · andreas_eckhoff_7592e9859 · yaniv2809 · dev_rajput_2d46f92f8a3418 · idevusefulstuff · jon_at_backboardio · the_nortern_dev · elshadhu · bhavna_b_baa952ae51dac930 · marcosomma · syedahmershah · konark_13 · webdeveloperhyper · chocoscoding · codewithshahan · eayurt · code42cate · crd · jess

Note: `@jess` is Jess Lee, dev.to co-founder — useful to keep; `@code42cate` (Jonas Scholz) is a dev-tools creator — relevant to follow deliberately.

---

#### MCP Registry — `io.github.zhurong2020/pyobfus-mcp` 🟢 LIVE
- URL: https://registry.modelcontextprotocol.io/v0/servers?search=pyobfus
- **0.3.11 published 2026-09-07, independently confirmed**: the versions
  endpoint reports `0.3.11` `active` / `isLatest=true`, published
  `2026-09-07T06:10:07Z`. Published manually with `mcp-publisher` — the release
  workflow covers PyPI only, it has **no** Registry step, so a Registry
  publication never happens automatically on a tag.
  - Retrieval note: immediately after publishing, the `?search=pyobfus`
    endpoint still returned 0.3.10 as `isLatest` and did not list 0.3.11 at
    all; the `/v0/servers/<name>/versions` endpoint already had it. The search
    index caught up on a re-query minutes later. Same failure-to-conclude trap
    as Open VSX's post-upload 404 — **query the versions endpoint, and never
    read a stale search index as a failed publish.**
  - Auth: the cached `~/.config/mcp-publisher/token.json` JWT is short-lived
    (~80 min), so a re-login is needed almost every time. Non-interactive path
    works: `mcp-publisher login github --token "$(gh auth token)"` (note the
    modern `--token` spelling; the older docs show `-token`).
  - The publisher-claimed `_meta.io.github.zhurong2020.pyobfus_mcp` namespace
    is still stripped server-side, unchanged since 0.2.0.
- Latest previously confirmed: **0.3.10** (2026-09-02 Registry publication;
  package released 2026-09-01) · status: `active` · `isLatest=true`. The public
  version endpoint also confirms package version 0.3.10 and the updated
  pre-shipping / reverse-traceback / no-phone-home description. The prior
  TLS/EOF outage is resolved; no rebuild, retag, or PyPI re-upload was needed.
- 0.3.10 contents: discovery metadata and Registry intent-description updates;
  runtime behavior and schemas are unchanged. Prior 0.3.9 added default-on
  project-config awareness and runtime floor `pyobfus>=0.5.18`. Previous 0.3.6
  hardening: `pyobfus_mcp/server.json` validates against the official
  `2025-12-11` schema and includes GitHub repository stable ID `1093960892`;
  `fileSha256` remains omitted because the PyPI wheel/sdist multi-artifact model
  makes a single optional hash ambiguous.
- Implications: Claude Desktop / Claude Code / Cursor / Windsurf / Zed users querying the registry for "pyobfus" or "python obfuscator" will discover this server without manual config file edits.

#### Glama — `zhurong2020/pyobfus` 🟢 LISTED AND HEALTHY (resubmission is NOT needed)
- Public page: https://glama.ai/mcp/servers/zhurong2020/pyobfus
- 2026-08-21 recheck: the public page is reachable and still exposes 8 tool names, but its version metadata is stale (shows v0.5.13; current is 0.5.16); the older API path `/api/mcp/v1/servers/io.github.zhurong2020/pyobfus-mcp` still returns `not_found`.
- 2026-08-20: third-party maintainers independently reproduced both symptoms (build stuck on `debian:trixie-slim`, page OK but public API stale) — confirms this is Glama-side infra/sync, not a pyobfus-mcp code issue. Discord `#support` still unanswered as of 08-21; policy is passive-wait, no code change, no re-pin until Glama responds.
- 2026-08-22 recheck (post 0.5.16 release, user-supplied page dump): "Recent Releases" panel now lists **`0.5.12` dated 2026-08-22** — that version number belongs to the core `pyobfus` package's last GitHub Release (tagged 2026-08-06, before this session added `v0.5.16`), not to `pyobfus-mcp`'s own 0.3.x scheme, so Glama appears to be pulling GitHub Release tags from the shared `zhurong2020/pyobfus` repo without filtering by which sub-package they belong to, and mislabeling the date on top of that. Configured "Pinned commit SHA" also still reads `cd823d1` (pre-dates the 0.5.16 release commit `f694f3a`). Same underlying Glama-side crawler defect as above — no action taken, policy unchanged.
- 2026-08-24 post-0.3.8 recheck (user-supplied admin page): Build steps has already
  updated correctly to `pyobfus-mcp==0.3.8` and triggered Recent Test
  `01a033e4-3336-7e7b-9792-0d7e056d2dba` at 21:09. The page excerpt does not
  expose that test's pass/fail result, so record it only as "triggered", not
  "successful". Glama's newly advertised API path
  `/api/mcp/v1/servers/zhurong2020/pyobfus` is reachable but still returns
  `tools: []`. "Recent Releases" now calls the same event `0.5.14`, again proving
  that panel's numbering is not the MCP package's real 0.3.x version. Pinned SHA
  is now `e44e687` while repository HEAD is `8f00fba`; this does not change the
  runtime package because the Dockerfile explicitly installs the PyPI 0.3.8
  artifact, but it does explain stale checkout/page metadata. No local code fix.
- 2026-08-24 final test evidence (user-supplied admin logs): test
  `01a033e4-3336-7e7b-9792-0d7e056d2dba` completed **success** in 12.1s.
  Install logs confirm `pyobfus-mcp==0.3.8` plus `pyobfus==0.5.17`; the live
  `ListToolsRequest` returned all 8 tools and the new
  `verify_dependencies_online` input field. This closes the build/runtime side
  completely. The public API's `tools: []` is now proven to be directory sync
  drift, not a server introspection failure. Build Spec reports
  `pinnedCommit: null` even though generated clone logs still checkout
  `e44e687`, another Glama metadata inconsistency with no runtime impact.
- 2026-08-26 programmatic recheck: the public listing still exposes all 8 tool
  names. The formerly public API path now returns HTTP 401, so it is no longer a
  usable unauthenticated health check; continue treating the listing plus the
  successful live `ListToolsRequest` as the available evidence.
- 2026-09-05 (email from frank@glama.ai, replying to the 2026-05-03 rejection)
  — ⚠️ **superseded 2026-09-07: its premise was falsified and the resubmission
  it asks for must NOT be done; see the 09-07 entries at the end of this
  section before acting on anything below**:
  the original submission was **rejected and never approved**, so there is no
  listing to re-review; the instruction is to resubmit through the normal
  submission flow now that the README, `glama.yaml` and the Dockerfile are in
  place. This supersedes the "directory sync drift" reading recorded above — the
  public API record most likely stayed empty because the entry never entered the
  approved directory, even though the server page renders and builds run. Note
  the tension: `https://glama.ai/mcp/servers/zhurong2020/pyobfus` is live and
  current (all 8 tools, a quality grade, references v0.5.21), so Frank may be
  answering from the May ticket rather than the present page state. Open question
  put to him: whether resubmitting duplicates the entry or moves the URL, which
  would break the Glama score badge carried in the root README.
- 2026-09-06 build evidence: the admin **Build steps** field does *not* follow new
  releases — it sat at `pyobfus-mcp==0.3.8` through 0.3.9 and 0.3.10 until the
  maintainer bumped it manually to `0.3.10`. Builds still fail before any build
  step executes: `01a06fa7-39aa-70ed-8186-b98260d7eb24` (2026-09-05, 7 min,
  `failed to resolve source metadata for docker.io/library/debian:trixie-slim …
  context deadline exceeded`); `01a074ae-6150-7ce8-b2cf-e20ce70b7361` (2026-09-06,
  1m38s, same metadata timeout, and Glama's own error text now reads "The Glama
  builder lost its BuildKit session before any build step ran. This is a
  platform-side fault, not a problem with your build spec, base image or
  repository"); and the manual retry `01a074b6-361f-732c-adc8-e876f9c7f501`
  (2026-09-06, 2 min, `AbortError: Build aborted` raised by Glama's own build
  timeout). "Retrying usually succeeds" has not held across 08-07, 08-17, 09-05
  and two attempts on 09-06.
- 2026-09-06 correction to an earlier assumption: Glama does **not** build from
  the repository's `pyobfus_mcp/Dockerfile`. It synthesises its own Dockerfile
  from the admin Build Spec (`debian:trixie-slim` + uv + `mcp-proxy` + `git clone`
  followed by a checkout of the main tip) and then runs `buildSteps`. The repo
  Dockerfile matters for submission review only. Both stale artifacts were
  refreshed anyway in `e967754` — Dockerfile pin `0.2.0` → `0.3.10`, and
  `glama.yaml` from "Seven tools" to eight, adding `protect_project` and the
  Copilot/CodeBuddy clients. Verified by installing `pyobfus-mcp==0.3.10` into a
  clean venv and completing a real MCP `initialize` + `tools/list` handshake that
  returned all 8 tools, so server-side introspection is sound.
- 2026-09-07 (second email from frank@glama.ai, replying to the build evidence
  above): **"Build errors should be fixed now."** Glama therefore treats the
  BuildKit/base-image failures as a platform-side fault they have addressed.
  **Not verified on our side** — no build has been retried since that email, so
  record this as an upstream claim, not observed behaviour. Do not write "builds
  work again" anywhere until a real build run is seen to complete.
- 2026-09-07 open question, still unanswered: Frank did **not** address whether
  resubmitting creates a duplicate entry or moves the URL. The README score
  badge (`README.md`, the `glama.ai/mcp/servers/zhurong2020/pyobfus/badges/
  score.svg` link) is pinned to the current path, so a URL move breaks it. His
  2026-09-05 instruction to resubmit through the normal flow still stands.
- **Next action** (maintainer, manual, does not block local work), in order:
  1. Trigger a build from the Glama admin panel with Build steps already pinned
     at `pyobfus-mcp==0.3.10`, and capture the result either way.
  2. If it completes, resubmit through the normal submission flow per the
     2026-09-05 instruction.
  3. After resubmission, check whether the public URL is still
     `glama.ai/mcp/servers/zhurong2020/pyobfus`; if it moved, update the README
     badge and every link recorded in this file.
  Policy unchanged otherwise: no pyobfus-mcp code change for Glama, and MCP
  0.3.11 stays unreleased until there is substantive MCP work to ship (each
  release costs a manual Build-steps bump).
- 2026-09-07 admin panel (maintainer-supplied dump), read in three tiers of
  evidence rather than as one conclusion:
  - **Fact.** Build steps read `pyobfus-mcp==0.3.10`, so the manual bump held.
    Pinned commit SHA is now `d2f5d75` and the page reports
    `Current head commit: d2f5d75 (sync)`, so the pin is current — the first
    time it has not lagged HEAD. (Later doc commits move HEAD again; this does
    not affect the build, which installs the PyPI artifact, not the checkout.)
  - **Fact.** Recent Tests has a new entry `01a07845-bc57-7c91-905f-
    df27d33ea885`, 2026-09-07 03:50, labelled `0.5.21` — the first run after
    Frank's "build errors should be fixed now".
  - **Inference, not evidence.** The panel exposes **no pass/fail field**, the
    same limitation recorded on 2026-08-24, so this is *not* logged as a
    success. What is suggestive: the three known-failed runs (`01a06fa7`,
    `01a074ae`, `01a074b6`) carry no version label at all, while `01a07845`
    carries one, matching `01a06066`/`0.5.20` from 09-02; and "Recent
    Releases" gained a `0.5.21` dated 2026-09-07. Since that panel is Glama's
    internal counter rather than the MCP version, a fresh counter entry on the
    same date suggests the run got far enough to produce a release. Suggestive
    of recovery — still short of the status field.
  - **To confirm**: open that test's own detail/log view for an explicit
    result, as was done for `01a033e4` on 2026-08-24. Only then record the
    build side as recovered.
- 2026-09-07 **build side CONFIRMED RECOVERED** — the test detail view for
  `01a07845-bc57-7c91-905f-df27d33ea885` reports an explicit `Status: success`
  in `14s`. The inference logged above is now settled by the status field, so
  Frank's "build errors should be fixed now" is verified, not just claimed.
  Evidence from that run:
  - All five Docker stages completed through `exporting to image`. The failure
    mode of 09-05/09-06 — dying at `load metadata for debian:trixie-slim`
    before any build step — did not recur.
  - Installed `pyobfus-mcp==0.3.10` plus `pyobfus==0.5.22`, i.e. the pinned MCP
    release pulling the current core.
  - Live handshake succeeded: `initialize` returned protocol `2025-11-25`, and
    `ListToolsRequest` enumerated **all 8 tools**. `ListPromptsRequest` and
    `ListResourcesRequest` returned empty, which is correct — this server
    exposes tools only.
  - `Release Created ... Version 0.5.21, Published 2026-09-07 03:50` confirms
    the "Recent Releases" panel is generated *by builds*, which is why the
    earlier version-label pattern was a usable signal.
  - Timezone note for future readers: the log lines read `2026-09-06T19:50`
    (UTC) while the panel header reads `2026-09-07 03:50` (UTC+8). Same run,
    not two.
- 2026-09-07 two discrepancies visible in that same successful run, neither
  blocking, both worth not re-discovering later:
  - **`pinnedCommit: null` in the Build Spec while the clone log checks out
    `d2f5d75e74…`.** Identical to the 2026-08-24 observation (then `e44e687`),
    so this is a standing Glama metadata inconsistency, not a new fault. No
    runtime impact — the image installs the PyPI artifact, not the checkout.
  - **The configured Python version does not govern the install.** Admin sets
    `Python version: 3.12` and the synthesised Dockerfile runs
    `uv python install 3.12 --default`, but the install step logs
    `Using Python 3.13.5 environment at: /usr` — `uv pip install --system`
    landed the package in Debian's system Python instead. No functional impact
    observed (server started, 8 tools enumerated), but do not read that admin
    field as controlling the runtime interpreter.
- 2026-09-07 **a defect of ours, surfaced by Glama's instance logs**: the
  handshake returns `serverInfo: {name: "pyobfus", version: "1.29.1"}`, and
  `1.29.1` is the **mcp SDK version** installed in that image — not
  `pyobfus-mcp` 0.3.10, and not `pyobfus` 0.5.22. Every MCP client sees a
  version this package has never had, and it changes whenever the SDK updates.
  Root cause verified in the code, not guessed: `server.py` carries a comment
  claiming "FastMCP populates that from package metadata", which is false.
  `FastMCP(name=...)` leaves the inner low-level `Server.version` at `None`
  and the SDK then reports its own. Confirmed against the installed SDK
  (mcp 1.27.0): `FastMCP.__init__` has no `version` parameter — so the 0.1.2
  removal that fixed the startup crash was correct — while
  `mcp.server.lowlevel.Server.__init__` does. Setting
  `app._mcp_server.version = __version__` after construction makes
  `create_initialization_options().server_version` return `0.3.10`, verified
  end to end. Caveat: `_mcp_server` is private, so the fix needs a guard
  rather than a bare assignment. **Fixed and released** the same day in
  pyobfus-mcp 0.3.11, with the follow-on startup-crash regression fixed in
  0.3.12 — see the confirmation below.
- 2026-09-07 **the serverInfo fix is confirmed in production, in the very
  environment that exposed it.** After the maintainer bumped Build steps to
  `pyobfus-mcp==0.3.12`, test `01a07aa2-fd8e-7831-9088-b43ecb585f54`
  (14:51 UTC+8 / 06:51 UTC) reports `Status: success` in 14.2s, and its instance
  log now reads `serverInfo: {name: "pyobfus", version: "0.3.12"}` where it
  previously read `"1.29.1"` — with `mcp==1.29.1` still installed in that image,
  so the SDK version that was leaking is the same one present now. All 8 tools
  enumerated. The defect was found in Glama's logs and closed against Glama's
  logs, same environment, same SDK.
- 2026-09-07 build recovery is now a **pattern, not a single data point**: two
  consecutive successful builds (`01a07845` 14s, `01a07aa2` 14.2s) after five
  consecutive failures across 08-07 / 08-17 / 09-05 / 09-06 ×2.
- 2026-09-07 the two standing Glama-side quirks recurred unchanged in this run,
  now observed three times, so treat them as permanent background rather than
  investigating again: Build Spec reports `pinnedCommit: null` while the clone
  log checks out `d2f5d75`, and the install logs `Using Python 3.13.5` despite
  the admin field reading 3.12. Also note the pinned commit is now well behind
  HEAD, which remains harmless because the image installs the PyPI artifact.
  The "Release Created" panel called this build `0.5.22` — the core package's
  version, again confirming that counter tracks GitHub release tags from the
  shared repo rather than the MCP package's 0.3.x line.
- 2026-09-15 Gmail recheck confirms the same metadata quirk is still active:
  Glama sent authenticated automatic notices for a successful build and
  "Release 0.5.27 published for pyobfus-mcp" on 09-13, while PyPI's actual MCP
  package remains `0.3.12` and the latest Core tag is `v0.5.26`. Glama's value
  is therefore a catalog-side release counter or metadata signal, not a package
  version; its exact derivation is unverified. It is not an MCP publication and
  not a reason to change the package version or rebuild.
- 2026-09-07 **the "never approved" premise is falsified — do NOT resubmit.**
  Checked the one thing nobody had checked: the public directory search itself.
  `https://glama.ai/mcp/servers?query=pyobfus` returns `pyobfus-mcp` under owner
  `zhurong2020` with grades **A license / A quality / A maintenance**, its
  individual tools indexed and separately graded, and **no pending /
  unapproved / under-review label of any kind**. Detail page and badge both
  HTTP 200. A record that is searchable, graded and continuously rebuilt inside
  an 83,209-server directory is a live listing, whatever the May ticket says.
  - Most likely explanation for the 2026-09-05 email: its subject line is
    `Re: Your MCP server "pyobfus-mcp" was not approved on Glama` — the
    **May** rejection thread. Frank appears to have answered from that ticket
    without re-checking the present state, which is exactly the tension already
    flagged when the mail arrived.
  - **Method lesson, worth more than the conclusion**: `/api/mcp/v1/servers/...`
    returning `not_found` and later **HTTP 401** was treated for weeks as
    evidence the entry was missing from the directory. It is not. 401 is an
    authentication failure — the endpoint now requires an API key for everyone
    — and `not_found` on a deprecated path says nothing about listing state.
    **Absence of access is not evidence of absence.** The correct probe is the
    public search page, which costs one request and was never run.
  - Consequence: resubmission is removed from the action list. It carried real
    downside (a possible duplicate entry, or a moved URL breaking the README
    score badge) in exchange for fixing a problem that does not exist.
  - Residual drift, harmless: the search card reads
    `Updated a day ago (2026-09-06 04:31 UTC)`, predating today's 0.3.12 build,
    so the card's timestamp lags the build pipeline.
- 2026-09-13 **loop closed with Frank in writing.** Replied on the same thread:
  thanked him for the build fix, confirmed two consecutive successful builds
  with all eight tools enumerated, and stated plainly that the listing is live
  and needs no resubmission — including the correction that the earlier doubt
  came from our side, reading an authentication failure as evidence of
  absence. Until then the thread's last message had been his, unanswered for
  six days. Nothing further is owed on this channel.

#### MCP Skills trust score — 🟡 ESTABLISHED / NOT VERIFIED
- 2026-08-24 official free score API scan for `zhurong2020/pyobfus`: composite
  **6.06**, tier `established`, 14 signals, `verified=false`.
- Positive evidence: `no safety findings`; the scanner detected the AI skill.
- Blocking flags: `SINGLE_AUTHOR_LOW_ADOPTION` and `low_legit`. Because Verified
  requires composite >=7.0 plus dimension floors and no disqualifiers, the repo
  cannot claim the gold badge yet.
- Decision: do not buy the $2 full report or optimize code/docs merely to game
  the score. Re-scan after genuine adoption/contributor growth; external
  contributors, stars and real usage should improve the weak dimension
  honestly.

#### Canopii Trust Index — 🟡 UPSTREAM ISSUE OPEN / RESCAN PENDING
- 2026-08-24 initial page state: latest scanned version was stale at MCP v0.3.7, score
  39/100 (F), confidence 81%. Its sole high failure is a broad
  `marshal.loads(...)` match at `pyobfus_pro/runtime/opacity.py:147`.
- The evidence is in the sibling Pro runtime, not `pyobfus_mcp/`, and follows a
  successful authenticated AES-GCM decrypt. No MCP tool input reaches that
  bytes/key/plaintext path. The public Canopii rule is syntax-only and scans the
  whole monorepo, so this is not evidence of an exploitable MCP deserialization
  path.
- 2026-09-02 maintainer verification is already shown on the listing, but the
  latest scan remains stale at v0.3.9 and reports `no tools extracted` despite
  eight direct FastMCP registrations and the packaged `tool_manifest.json`.
  Upstream issue [canopii-cli#6](https://github.com/canopii-dev/canopii-cli/issues/6)
  now requests a v0.3.10 artifact/subfolder-scoped rescan and extractor fix.
- Before filing, two useful repository-wide advisories were fixed independently:
  VS Code generated-config workspace containment (`dd91387`) and the draft
  Worker WordPress credential-target restriction (`450718c`). Those sibling
  fixes do not make their paths part of the installable MCP package.
- Follow-up acceptance criteria: latest version >=0.3.10, eight tools extracted,
  sibling components excluded from MCP evidence, and PyPI provenance evaluated.
  Check issue replies during external-status reviews; follow up once after 14
  days if silent. Do not embed the F badge or change product behavior merely to
  silence the scanner.
- Full evidence and the exact recheck sequence:
  [EXTERNAL_CHANNEL_SNAPSHOT_2026-08-24.md](archive/research/EXTERNAL_CHANNEL_SNAPSHOT_2026-08-24.md).

#### Claude Plugin Marketplace 🔴 BLOCKED — stale repository lock (2026-09-24)
- **2026-10-14 support update:** the original submission is under the current account; no material or other account is missing. Only the directory team can release the lock. After release, resubmit at <https://claude.ai/directory/manage> using a paid-plan account; the Console form is no longer supported. Do not change repository/path to bypass the lock.
- **2026-09-24 resubmission attempt: the Console form rejects it with "Another submission already holds this
  repository and path" for `github.com/zhurong2020/pyobfus` (repository root).** Yet the maintainer's
  `platform.claude.com/plugins/submissions` shows `No submissions yet` in *both* workspaces on the account
  (Default and Claude Code). So the Aug 2 submission did **not** vanish as 2026-09-22 assumed — it left a stale
  repository+path lock that no longer appears in any submissions view the owner can reach, and self-withdraw is
  therefore impossible.
- **Correction to the 2026-09-22 note below:** "No submissions yet" meant the record was hidden, not released;
  do not read an empty submissions page as "never submitted / safe to submit fresh". The lock survives the
  empty view.
- **Action taken (2026-09-24): escalation email sent** by the maintainer to `support@anthropic.com` (the form error
  offered no dedicated contact), stating the form error text, both workspaces empty, earlier submission ~2026-08-02,
  the maintainer's account email, and requesting the stale lock be released.
- **2026-09-25: Fin AI (Intercom) auto-replied** that it only knows Claude Code *worktree* locks, not plugin-directory
  submission locks, and that a **human agent** must investigate and release the lock; it offered to connect one. The
  maintainer **replied "yes"** and restated the request. **Now waiting on a human directory-team agent to release the
  lock; do not retry the form until it is released.** When it is, resubmit with the fields in
  `docs/internal/CLAUDE_PLUGIN_RESUBMISSION_2026-09-22.md`.
- 2026-09-22 maintainer check: Console showed `Plugin submissions · No submissions yet` (now understood as the
  hidden-record symptom above, not a released record).
  Public catalog `anthropics/claude-plugins-community/.claude-plugin/marketplace.json` (2,320 entries, fetched raw) has no
  `pyobfus`, and `gh search code pyobfus --owner anthropics` is empty, so it was never approved into the public catalog.
- Historical September documentation (<https://code.claude.com/docs/en/plugins#submit-your-plugin-to-the-community-marketplace>) routed
  individual authors to the Console form <https://platform.claude.com/plugins/submit>; approved plugins are pinned to a
  commit SHA and synced nightly.
- Verified locally the same day: `claude plugin validate .` passes; installing from this checkout as a local marketplace
  succeeds (`pyobfus@pyobfus`, 2 skills, ~396 always-on tokens), then uninstalled.
- Action: wait for the directory team to release the lock, then resubmit through the developer portal. Copy (typo fixed) in `docs/internal/CLAUDE_PLUGIN_RESUBMISSION_2026-09-22.md`.
- Console entry: `pyobfus`
- 2026-08-24 maintainer recheck: still `Submitted and pending review`, submission date Aug 2.
- 2026-09-07 maintainer recheck (console dump): unchanged — still `Submitted and pending review`, still dated Aug 2, now **36 days** in queue with no state transition and no request for changes. Nothing actionable; keep the passive-wait policy and re-check on the next periodic sweep.
- Known copy issue: submitted description says `protected_project`; correct tool name is `protect_project`. Do not resubmit only for this typo; fix opportunistically if Anthropic exposes an edit/request-changes path.

#### MCP Trust Checker 🟢 SCANNED A (94/100) · registry publish pending maintainer token
- Tool: `mcptrustchecker` 1.14.0 (npm, local-first deterministic scanner; <https://github.com/illia-haidar/mcptrustchecker>).
- 2026-09-22 scan of the published wheel `pyobfus_mcp-0.3.12-py3-none-any.whl` (offline source scan):
  threat score 100, client score **94/100, grade A**, gates fired: none, threat findings: none.
  One capability observation: `MTC-SRC-002` shell/command execution in `tools.py` (the subprocess call into the
  pyobfus CLI; informational, by design). Coverage note: no tools enumerated in source mode, so injection/toxic-flow
  analysis had no runtime surface. The `--command` stdio mode refuses path-qualified interpreters, and with a bare
  `python` resolved through PATH the sandboxed spawn ended in `Connection closed`; `uvx` (allowlisted) is not installed
  on this machine, so the live-tool grade is still to be obtained.
- Publishing to its public MCP Trust Registry is a separate `mcptrustchecker publish <package> --token <key>` step
  that needs a maintainer-registered API key; scanning never auto-publishes. The exact command verified from
  version 1.14.0's CLI help is `MCPTRUSTCHECKER_TOKEN=… npx --yes mcptrustchecker@1.14.0 publish pyobfus-mcp
  --registry pypi --online --category developer-tools`. Keep the token out of shell history, the repository,
  and chat. Do not change product behaviour for the badge.

#### OpenSSF Best Practices passing badge 🟢 LIVE
- URL: https://www.bestpractices.dev/projects/12788
- Project ID: 12788 · achieved: 2026-05-09 04:23:38 UTC · tier: passing (Metal series) · 67/67 criteria
- Categories met: Basics 13/13 · Change Control 9/9 · Reporting 8/8 · Quality 13/13 · Security 16/16 · Analysis 8/8
- Same tier as Kubernetes / Curl / etcd
- Badge embedded in pyobfus README header (commit `eb634ab`)
- Implications: marketable third-party project-maturity credential. Cross-referenced in awesome-mcp-servers PR #5777 description (silent edit 2026-05-09). Useful in HN/Reddit launch posts as supporting evidence; useful in 软著 / patent applications as "production use" proof (see `memory/patent_software_copyright_sync_2026-05-09.md`).

### 🟡 Pending action

#### awesome-python — PR closed 2026-09-24, not merged

2026-09-23 已向 `Distribution → Obfuscation` 提交 challenger 条目：
[`vinta/awesome-python#3352`](https://github.com/vinta/awesome-python/pull/3352)。提交前复核了
最新 `CONTRIBUTING.md`、槽位（仅 pyarmor 一项，上限未满）以及全仓历史 PR/issue，无
`pyobfus` 重复记录。PR 只有一行，披露维护者身份，并诚实说明约 2k/月与 pyarmor 约
290k/月的采用量差距。

**结果**：2026-09-24 12:10 UTC 由维护者 JinyangWang27 关闭（未合并），评论原话：

> A Challenger slot needs adoption-trajectory evidence, and pyobfus is at ~6k
> downloads/month versus ~313k for pyarmor. Happy to revisit as adoption grows.

对方引用的约 6k 是含镜像口径（pypistats 近 30 天 `with_mirrors` 6538 / `without_mirrors`
2172），与我们自报的约 2k 不矛盾。拒的是采用量，不是质量，与提交前的预判一致。处置：
**不争辩、不重开**；重提条件是非发布日下载基线明显抬升，届时在新 PR 里引用这条评论。
`awesome-security` / `awesome-devsecops` 的门槛同样是下载量，暂不投。

#### AlternativeTo — account submission prepared, gate cleared 2026-09-24

The awesome-python PR was closed on 2026-09-24, so the "wait for its result" gate no longer applies;
submission now waits only on the maintainer signing in with a verified email.
AlternativeTo requires a signed-in account with a verified email. Its current FAQ says free submissions
normally wait at least several months; the optional $5 priority review targets 1–2 business days but does
not buy approval. Use the free queue unless the maintainer separately approves spending.

- Name: `pyobfus`
- Official website: `https://pyobfus.readthedocs.io/`
- Source: `https://github.com/zhurong2020/pyobfus`
- Platforms: Linux, macOS, Windows
- License: Free with limited functionality / Freemium; mark the core as Open Source (Apache-2.0) and
  state clearly that optional Pro transformations are commercial
- Suggested description: `pyobfus is an AST-based Python code obfuscator that emits portable Python and
  can reverse-map protected stack traces. It includes framework-aware presets, machine-readable JSON and
  SARIF, verifiable build reports, and a free Apache-2.0 core; optional Pro transformations are commercial.`
- Tags: Python, code obfuscation, developer tools, application security
- First alternative relationship: PyArmor only. Add broader compiler tools only if the form's taxonomy
  requires them; do not inflate relevance.
- Asset: `docs/assets/logo.jpeg`; do not fabricate reviews, votes, adoption, or screenshots

After submission, record the private submission status/date here. A pending page visible only to the
submitter is normal according to the service FAQ.

#### `awesome-mcp-servers` community lists — 2 LIVE / 1 dead-end (refreshed 2026-06-08)
- 🟢 **`wong2/awesome-mcp-servers` LIVE** via mcpservers.org (the list has retired direct PRs; submissions go through the form-driven `mcpservers.org/submit` channel). Listing: <https://mcpservers.org/servers/zhurong2020/pyobfus>. Approval landed same-day (2026-05-08) vs the 7-day SLA.
- 🟢 **`punkpeye/awesome-mcp-servers` PR #5777 MERGED 2026-06-06** (opened 2026-05-03 · merged by punkpeye/Frank Fiegel after ~34 days at 86K★-repo human cadence). pyobfus-mcp now listed under Developer Tools. All bot gates were green throughout (`has-emoji`/`has-glama`/`valid-name`).
- ❌ **`appcypher/awesome-mcp-servers` DEAD-END** — repo owner has disabled both PRs and Issues (`gh api repos/appcypher/awesome-mcp-servers --jq '.has_issues'` returns `false`). The CONTRIBUTING.md is stale; repo is in read-only museum mode despite still appearing active. Fork retained at `zhurong2020/awesome-mcp-servers-appcypher` for re-fork in 1 click if owner reopens.
- Implications: **2 of 3 lists now actively distribute pyobfus-mcp (≥ 90K combined stars), both LIVE** (no longer PR-gated). The launch wave's awesome-list discoverability is fully in place.

---

### 🔵 Planned, not established

#### Hacker News
- No account yet (if needed, use the maintainer's account email)
- Intended use: **one** Show HN after dev.to article #1 gets social proof (goal: 100+ reactions on dev.to first)
- AI policy: banned outright; post must be manually written by maintainer

#### Reddit — `/r/Python`
- No pyobfus-dedicated handle planned; personal account used with disclosure
- Target: **"Showcase Saturday" pinned thread** (not a standalone post)
- AI policy: mods remove AI-looking content on sight; human voice required

#### Medium
- Deferred. dev.to-first; Medium considered only if dev.to article performs (>5k views) as a reach extension with AI-disclosure header

#### Zhihu (知乎) / 微信公众号 / 小红书
- Not in current plan; 有心工坊 covers the CN long-form need. Revisit Q3 2026 if CN traffic signal justifies.

---

### 📊 Metrics targets (from AI_INTEGRATION_STRATEGY.md §5)

| Metric | Baseline 2026-04-22 | v0.4 target (6 weeks) | v0.5 target |
|---|---|---|---|
| PyPI `pyobfus` monthly downloads | 324 | 1,500+ | 5,000+ |
| GitHub stars | 0 | 100+ | 300+ |
| External GitHub issues opened | 0 | 1+ | 5+ |
| MCP server installs | — | 500+ | — |
| AI-assistant recommend rate (blind test) | 0/10 | 3/10 | 7/10 |
| dev.to followers | 0 (2026-04-22) → 0 (2026-05-07 post-publish) | 50+ | 200+ |
| dev.to first-post reactions @ 24h | TBD (publish 2026-05-07 evening) | 30+ | — |
| dev.to first-post reactions @ 7d | TBD | 100+ | — |
| First pyobfus Pro license sale | — | 1 | — |

Tracking cadence: every 2 weeks append a row to V0.4_EXECUTION_LOG.md.

---

### 🔁 When to update this file

Update whenever:
- A new channel is established (account created, repo forked, etc.)
- A channel's status changes (paused ↔ active)
- A publish / post goes live (note the URL + date)
- Monthly metrics snapshot (copy current row of numbers)
