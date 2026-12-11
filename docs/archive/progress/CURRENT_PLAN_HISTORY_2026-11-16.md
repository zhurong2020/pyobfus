# CURRENT_PLAN_ZH.md history — extracted 2026-11-16

Source: `git show 3171ef7f97bf9df68356b83ef1bda09fe5ffba59:docs/CURRENT_PLAN_ZH.md`.
The complete sanitized source below is preserved verbatim, including the early-session
November 16 status. All dated “current”, “next”, approvals and candidate checklists
are historical evidence, not operative instructions. Live obligations and rules remain
in [the current plan](../../CURRENT_PLAN_ZH.md), [TODO](../../TODO.md) and
[maintainer actions](../../MAINTAINER_ACTIONS.md); progress belongs to
[the execution tracker](../../ROADMAP_EXECUTION_2026-11-16.md).

Errata (outside the verbatim block):
- F07: the old statement “`--plan` 已随 0.5.19 发布” means the `plan` object
  under **`--dry-run --json`**, introduced in Core 0.5.19; no `--plan` flag exists.
- L02: “Planning refresh from 2026-08-20” is in
  [ROADMAP_HISTORY_2026-11-16.md](ROADMAP_HISTORY_2026-11-16.md), not active ROADMAP.md.
- C01: ROADMAP.md is now the active 6–12 month roadmap. Its archived descriptions
  below, older versions/tool counts, the closed KV-export gap and shipped
  config-aware-check implementation checklists describe their historical dates.

<!-- BEGIN VERBATIM CURRENT PLAN -->
# pyobfus 当前计划

**2026-11-16 发布后收口完成**：#242 已 squash merge 为 `e5e3cc2`，CITATION
已同步 Zenodo record `24248676`（v0.15.0 / 2026-11-15）；合并后 CI、CodeQL 与
IndexNow 均成功。#241 已 squash merge 为 `4204699`，合并后 CI、CodeQL、Dogfood
与 Draft PDF 均成功，本地 WSL main 已同步。升级通知义务已完成，发送核验与后续
支持记录仅存私有 `docs/internal/CUSTOMER_SUPPORT_LOG.md`。GSC 规范 `/pyobfus/zh-cn/`
已收录，sitemap 仍为旧状态；Bing IndexNow 后台未展示记录，不代表零提交或失败。
下一步按周期观察反馈、备份和搜索后台；12 月第一周搜索／AI 观察，约 12-04 做
Core 0.12.0 T+30d。详见[本日执行记录](EXECUTION_PROGRESS_2026-11-16.md)与
[会话收尾](../sessions/SESSION_CLOSEOUT_2026-11-16.md)。下方带日期段落保留历史状态。

**2026-11-15 本地资产审计与清理完成**：确认 6 个直接命名目录与 5 个运维／索引
目录；当前软件源仓只有 `pyobfus` 和 `pyobfus-action`。`pyobfus-legal` 保持 PII
隔离；`pyobfus-pro-dev` 保留 `.git`、源码、测试、设计与 `PATENT_NOTES.md` 专利
证据，只删除三个虚拟环境和两个缓存。空 `pyobfus-wt` 与已超过恢复窗口、可能含
重写前 PII 的 filter-repo 备份已删除；记录中的 OneDrive 父路径已不存在。路径、
核验、删除范围和保留边界见[本地目录审计](../research/LOCAL_ASSET_AUDIT_2026-11-15.md)。该操作
不改变版本、部署或发布状态。

**2026-11-15 晚 Core 0.15.0 已发布**：#235（PyInstaller CArchive 顶层交付检查）、#236（Python 3.15 `.pyc` 来源比对规范化，修复误报）、#237（Windows x64／CPython 3.12／Nuitka standalone 单格托管验收：D1–D8 pass、D9 unknown、Pro L3 blocked，总体 partial）经维护者指示合并；#238 发版准备经完整矩阵 47/47 后合并为 `3e76503`，tag `v0.15.0`，PyPI 带 provenance，3.12／3.15 全新安装通过，GitHub Release 已建。核验见[发布记录](../releases/CORE_0_15_0_RELEASE_2026-11-15.md)。Glama：Glama 渠道 release **0.14.1**（Glama 自动递增标签，2026-11-15 23:06 北京时间发布）：维护者改 Build steps 为 `uv pip install --system --break-system-packages pyobfus-mcp==0.3.17 pyobfus==0.15.0` 并点「Build & Release」；test `01a1dfbc-345a-79cf-95ba-581e06887151` success／27.9 s，`pinnedCommit: null`（实际 checkout Glama 同步 head `cde07eb`，落后于 main；安装来自 PyPI，不影响结果），uv 装于 /usr 的 Python 3.13.5，安装 Core 0.15.0／MCP 0.3.17／runtime 0.1.1，握手 serverInfo 0.3.17、协议 2025-11-25，`tools/list` 九个工具（七 community + 两 pro_funnel）。待：Zenodo 后同步 CITATION、Pro 客户通知（TODO 4a，待审）。

**2026-11-15 竞品与路线复核**：基于当前 Core 0.14.0 状态，重新核对 PyArmor
9.3.0、PyLocket 1.1.21、Nuitka 4.3.5／Commercial、SOURCEdefender 与开源进入者。
结论是不追原生 VM／云端保护平台，定位收敛为“面向持续交付的、可验证且可调试的
Python 代码保护工具”；下一产品主线建议为公开交付参考应用、Windows Nuitka
standalone 单组合验收、一个冻结格式的交付检查和有需求触发的资源保护边界。
本次仅记录调研，未授权实现、部署或发布；完整证据、边界与下一会话入口见
[竞品与路线复核](../research/COMPETITIVE_ROADMAP_RESEARCH_2026-11-15.md)。当前立即事项仍是
11-16 周检。

**2026-11-13 会话收尾**：#229／#230／#231／#233 已合并（`be06f30`／`dc47f26`／`d3ff339`／`aa57efa`；#233 为 Pro 客户通知待办，现在不群发，下次 Core 发版后发），无发版、无部署；入口见[收尾](../sessions/SESSION_CLOSEOUT_2026-11-13.md)。下次 11-16 周检。

**2026-11-13 Glama 渠道核对**：维护者 11-13 03:56（北京时间）在后台手工点「Build & Release」，test `01a1d155-5ae8-767a-816e-dc0d2966670a` success／15.5 s，渠道 release **0.14.0**（03:57 发布，release 说明即 GitHub v0.14.0 Release 正文）。维护者提供的 test 页面：Build Spec 与 0.13.1 相同（`pyobfus-mcp==0.3.17 pyobfus==0.14.0`，`pinnedCommit: null`，实际 checkout 当时 head `c448878`），uv 装于 /usr 的 Python 3.13.5，安装 Core 0.14.0／MCP 0.3.17／runtime 0.1.1／MCP SDK 2.3.0／PyJWT 2.15.1，握手 serverInfo 0.3.17、协议 2025-11-25，`tools/list` 九个工具（七 community + 两 pro_funnel）。后台 Releases 页显示已开启 Auto-Release（每个 GitHub Release 自动构建发布）；Dockerfile 配置页的 Pinned commit 显示同步 head `c448878`。本机访问 glama.ai 被 TLS 拒绝，核对依赖维护者转述页面。渠道最新为 0.14.0，安装内容与 0.13.1 相同。 同日 F2 轮换方案出私有草案（备用 key 预分发、90 天升级窗口、紧急泄漏与回滚），待维护者拍板；#230（无头 Codex 实现、Claude 审阅）让客户端遇到未信任签发 key 时提示升级，本地 Core 5090 passed／55 skipped、integration 368／10 skipped、check.sh 通过，托管 47 success／2 skipped，经维护者指示合并为 `dc47f26`（#229 为 `be06f30`），未发版。维护者随后定：现在生成备用签发 key `ci-2026-11b`（不配 Worker，公钥随下次自然 Core 发版预分发），正常轮换窗口为新 key 随版本发布满 180 天且提前 60 天通知 Pro 客户（换 key 会影响在 CI 锁定 ≥0.14.0 旧版本的现有客户）；本地配对与端到端签名验证通过，私钥已入 Vaultwarden 并与本地缓存逐字节校验一致；公钥见 #231。

**2026-11-12 #221 独立审阅与 Worker 限流上线**：无头 Codex 在隔离克隆中对 #221 做了独立只读审阅（未提供既往审阅结论），无严重／高危、无签名绕过或失败放行；本地 68 项准入、330 项许可回归、Worker 70 项通过，错误私钥同 kid 与全零签名均被拒。唯一低危：CI 限流仅在可选绑定存在时生效而 `wrangler.toml` 未声明，与 `CI_LICENSING.md`「已限流」不符（自 #174 起）。#227（`a522474`）声明每许可 30 次／60 秒、每客户端 IP 60 次／60 秒（IP 限流在 KV 读取前），限流器缺失或异常时放行，补测试与文档；Worker 78、Python 110、check.sh、wrangler dry-run、workerd 互通均通过。维护者批准后合并并部署 Worker 版本 `209eb969`（回滚 `13aaa4a8`）；线上：自有许可签名准入通过，伪造 key 404 且 no-store，旧 `/api/verify` 与 health 正常。无客户端变更、无 Core 发版。审阅原文在私有 `docs/internal/f2-ci-implementation-2026-11-11/independent-review-2026-11-12/`。同日 #226 修正文档站 canonical／sitemap（`site_url` 改用 `READTHEDOCS_CANONICAL_URL`，原指向无 `/en/latest/` 的地址），已重新提交 sitemap。

**2026-11-12 发布收尾完成**：#223（收尾文档）与 #224（`CITATION.cff` 同步 Zenodo record `24140234`）已合并。Glama：维护者 11-12 在后台 Admin → Dockerfile 把 Build steps 改为 `uv pip install --system --break-system-packages pyobfus-mcp==0.3.17 pyobfus==0.14.0`，点「Build & Release」成功，渠道 release **0.13.1**（Glama 自动递增标签）对应 test `01a1cd2b-9b11-7d91-a42a-325647cedf0f`（2026-11-12 08:32 北京时间）；维护者随后提供该 test 页面：status success／30 s，Build Spec `pinnedCommit: null`（实际 checkout Glama 同步 head `df58068`），uv 装于 /usr 的 Python 3.13.5，安装 Core 0.14.0／MCP 0.3.17／runtime 0.1.1／MCP SDK 2.3.0，握手 serverInfo 0.3.17、协议 2025-11-25，`tools/list` 返回九个工具（七 community + 两 pro_funnel）。页面底部只有「Build & Release」（构建并发布渠道 release）与「Build」（仅构建测试）两个按钮，无单独 Save。Pinned commit 显示为 `df58068`（Glama 同步的 head，落后于 main；安装来自 PyPI，不影响结果）。签发私钥已在 Vaultwarden（11-11 入库，11-12 复核与本机缓存一致），下方“待入 Vaultwarden”为当时状态。GSC「重定向错误」已取得示例：唯一受影响 URL 为无尾斜杠的 `https://zhurong2020.github.io/pyobfus/zh-cn`（上次抓取 11-07）。11-12 用 Googlebot UA 复核：该地址一次 301 到 `/zh-cn/`，后者 200；站内 canonical、hreflang、sitemap 与链接均已使用带斜杠地址，无循环或多跳，属 GitHub Pages 目录的正常重定向，无需改代码。维护者已对该示例请求编入索引；应以 `/zh-cn/` 的检查结果为准。剩：#221 独立外部审阅、11-16 周检。

**2026-11-11 夜 Core 0.14.0 已发布**：维护者批准后 #221 squash 合并为 `96e6340`，tag `v0.14.0`，release.yml 成功，PyPI 0.14.0（wheel/sdist 各 1 份 attestation），3.12／3.15 全新安装与线上签名 CI 准入通过，GitHub Release 已建。核验见[发布记录](../releases/CORE_0_14_0_RELEASE_2026-11-11.md)。待：Zenodo 归档后同步 `CITATION.cff`、Glama Build steps 手工更新、#221 独立外部审阅（发版后补）。

**2026-11-11 晚 生产 key 与 Worker 上线**：维护者批准后合并 #220（`2127c0c`）并同步进 #221；生成生产签发 key `ci-2026-11`（私钥仅在 Worker secret 与维护者本机私有目录，待入 Vaultwarden），公钥写入客户端信任表，发布 gate 检查通过。Worker 部署为版本 `13aaa4a8`（回滚版本 `d8588738`）；线上验证：伪造 key 返回 404 且 no-store，作者许可的签名准入通过，错误信任 key 被拒，旧 `/api/verify` CI 路径不变。#221 合并与 Core 发版仍须单独批准。

**2026-11-11 本次会话接续**：修订 `74769cd` 已推送至草稿 #221，统一签名端点拒绝响应的 no-store 与固定 inactive 文本。该 revision 托管检查 48 success／2 skipped，Core／Worker／CodeQL／Packaging／Dogfood 均通过。本地完整回归：Core 5073 passed／55 skipped、MCP 167、integration 368 passed／10 skipped、runtime 24、基准 8、Worker 70；完整检查脚本通过。#220 源码审阅未见阻塞问题，42 success／1 skipped，仍待明确合并决定。#221 的独立外部审阅、生产公钥、部署、最终发布验收尚未完成；轮换／回滚草案已准备。版本仍为 Core 0.13.0，本次未合并、部署或发版。详情见[会话收尾](../sessions/SESSION_CLOSEOUT_2026-11-11.md)；下方为此前阶段快照。

**2026-11-11 F2 首阶段实现候选**：维护者选择“先 CI，后工作站”。[草稿 #221](https://github.com/zhurong2020/pyobfus/pull/221) 依赖尚未合并的 #220，目标为 main 以运行现有 Core CI／CodeQL。新增独立 CI 签名入口、Pro 客户端严格验签与 workerd 互通检查；Worker CI 的 3.9／3.12 最低 cryptography 与 3.15 三格均通过。工作站／离线缓存、设备名额和已生成产物保持原行为。生产信任公钥表刻意留空，发布流程阻止未配置密钥的 Core 发布；生产 key、部署、迁移与发版均未执行。明细留私有 `docs/internal/f2-ci-implementation-2026-11-11/`；独立审阅和最终兼容性检查仍待完成。

**2026-11-11 后续维护与 F2 决策准备**：#217 已合并为 `702d465`，合并后 CI／CodeQL／Pages／IndexNow workflow 均成功。复查发现 mypy 2.4.1 报 Python 3.9 检查目标不受支持却返回成功；已在全新环境复现，维护分支恢复 `<2.0` 并阻止自动版本更新再次扩大该范围，尚未合并或发版。F2 继续非生产兼容性验证，建议先 CI 后工作站，等待范围决定；详见 [本轮巡检补充](OPERATIONS_REVIEW_2026-11-11.md)。

**2026-11-11 顺序接续**：本地已同步远端 `df58068`（#218／#219）；最新托管 CI、Packaging、Framework、Dogfood 与许可端点监控成功。Core 0.12.0 T+7d、下载／邮件巡检、11-09 搜索盘点与自然备份抽核见 [本轮记录](OPERATIONS_REVIEW_2026-11-11.md)。公开版本仍为 Core 0.13.0／MCP 0.3.17／runtime 0.1.1／扩展 0.4.3／Action v1.1.0。
当前优先：GSC 落地页“重定向错误”须取得示例 URL 再定位；公开请求未复现，不再断言只是 Google 处理延迟。下一周检 11-16，T+30d 约 12-04；F2 兼容性、专业许可审阅与渠道试验按独立范围推进。下方带日期段落为历史快照。

**2026-11-07 晚 Core 0.13.0 已发布**：Community pre-commit 钩子与专利申请标识；完整 21 组合矩阵、PEP 740、3.12／3.15 全新安装、GitHub Release 均已核实，见 [发布记录](../releases/CORE_0_13_0_RELEASE_2026-11-07.md)。Zenodo record `24031969`、`CITATION.cff` 与 Glama 渠道均已完成。

**2026-11-07 上午（无发版）**：T+24h／T+72h 观察已补齐（[观察表](../releases/CORE_012_POST_RELEASE_OBSERVATION.md)），未发现客户问题。
合并 #194（Community pre-commit 钩子，未发版）、#195（中文指南与报错还原指南开头）、#196（IndexNow 通知，仅 CI）。
11-07 月度搜索／AI 观测已做（私有记录 `docs/internal/geo-observations/2026-11-07-baseline.md`）。Search Console 已添加 `/pyobfus/` 资源。
**备份**：本机日备份 11-05 至 11-07 未运行（用户级 systemd 管理器开机超时）；维护者 11-07 重启该服务后定时器补跑，云端完成 10:39:41。11-04 发版证据与 11-06／11-07 新增私有记录已核对：本地快照与云端 `current/` 一致（仅 `__pycache__`／venv 按规则不备份）。

**2026-11-06 下午：渠道试验评估、FAQ 与 Agent 文档同步（无发版）**：
GitHub 14 天最大来源 aocr.org（53/53）经核为美国骨科放射学会站点，无 pyobfus 相关页面，流量集中于 11-05 单日且只访问仓库首页，
按机器流量排除（vuink.com 9/9 形态类似）；真实浏览量应扣除约 53。Stack Overflow 相关新问题流量低，且其政策禁止任何部分由 LLM
起草的内容（含改写），维护者若在 SO 作答须本人从零撰写。原 SO 稿转为站内
[FAQ](../../guides/protect-python-code-faq.md)（PR #191，两轮 Codex 审查）。Agent 文档此前停在 0.11.0：PR #192 补齐 0.11.1
（`--check-delivery` 退出码 2）与 0.12.0（Pro 授权、`PYOBFUS_LICENSE_KEY`、Action `license-key`），精简 `llms-full.txt`，
并把「发版同步 Agent 文档」写入 AGENTS.md／CLAUDE.md／TODO；pyobfus-action PR #4 重写其 AGENTS.md（命令与 CI 一致）。
三个 PR 的 CI 均通过后合并。小型渠道试验下一步待维护者选：本人在 SO 作答，或 Reddit（需先核社区 AI 规则与账号 karma 门槛）。

**2026-11-06 巡检与 CI 修复**：11-06 定时 CI 仅 `Test (ubuntu-latest, Python 3.9)` 失败，
原因是 `ubuntu-latest` 切到 Ubuntu 26.04 后 `setup-python` 无 3.9 构建（装环境即失败，未跑测试）；
PR #188 将该格固定到 `ubuntu-24.04`，其余矩阵不变，PR CI 41/41 与 CodeQL 通过后合并（`869e3ae`）。
维护者 11-06 确认**继续保留 Python 3.9 支持**，3.9 仍为最低测试版本；`ubuntu-24.04` 退役前需重新安排该格。Glama 渠道已于 11-05 更新为 **0.12.0**，见
[渠道接续](../releases/CORE_012_CHANNEL_FOLLOWUP_2026-11-04.md)。下载截至 11-05：Core 近 7 天 1161、
安静日中位数 149（30 天 108）；MCP 安静日中位数约 10；GitHub 14 天 views 193。
邮件无待回复客户来信。LinkedIn 一周复盘（维护者 11-06 提供页面）：SARIF 帖 1 周 43 次展示（13h 15、2d 23），
页面未显示反应或评论，无点击数据；GitHub 14 天来源未见 linkedin.com。按小成本试验看待，
可测导流可忽略，不据此判断选题优劣；细节在私有 `docs/internal/content-2026-10/social-review-2026-10-29.md`。
T+24h 结果尚未记录；T+72h 于 11-07 09:27 后执行。

**2026-11-04 晚间巡检**：[下载、邮件与部署复核](OPERATIONS_REVIEW_2026-11-04.md)。
PyPI 数据截至 11-03：Core/MCP 30 天无镜像下载 4044/915，安静日中位数 82/12
（样本 8/20 天）；尚不含 0.12.0 发布日，不能据此推断发布效果。当前 main `9c87645`
的 CI／CodeQL 及 RTD 构建 35630935 成功。邮件相关工程结论及私有记录入口见巡检；
T+24h／72h、LinkedIn 和自然备份包含性检查仍待执行。

**2026-11-04 会话最终收尾**：[收尾与下一次顺序](../sessions/SESSION_CLOSEOUT_2026-11-04.md) →
[冷启动 prompt](../sessions/COLD_START_PROMPT_2026-11-04.md)。Core 0.12.0、Action v1.1.0／v1、
Glama 渠道 0.11.3 与 DEV 复盘均已完成；当时接续 RTD 构建为 35630733／`68bc6d7`，晚间复核见上方。
11-04 自然备份已于 09:49:59 完成上云，但快照不含本次新发布证据；仍待下次自然快照核对。
本轮收尾只同步文档与本机记忆，下一步 T+24h、LinkedIn、T+72h 按下方日期执行。

**2026-11-04 渠道接续与 DEV 复盘完成**：Action #3 已合并为 `3237e16`，最终候选及
main 各 11 个 hosted 任务全通过；Action v1.1.0 已发布，`v1` 同步指向该版本，Marketplace
最新版本与 `license-key` 文档已核实。维护者提供 Glama 成功构建和刷新后的发布页面，
渠道 0.11.3 对应本次构建，安装 Core 0.12.0／MCP 0.3.17／runtime 0.1.1，握手和九工具发现通过。
DEV 一周窗口快照：SARIF 阅读 <25、反应/评论 0/0，followers 28；不据此推断导流或安装增长。
详见[渠道接续验收](../releases/CORE_012_CHANNEL_FOLLOWUP_2026-11-04.md)。当前自然备份快照早于发布，
新证据仍待下一次自然快照核对；后续 T+24h/72h 与约 11-05 晚 LinkedIn 观察按日期进行。
下方 Action／Glama／DEV“待接续”文字为此前历史状态。

**2026-11-04 Core 0.12.0 已发布并核验**：候选 #181 合并为 `73ff6a8`，最终完整矩阵
47/47（含 21 个 OS/Python 组合）、CodeQL、OIDC 发布、PyPI 双产物哈希与 PEP 740
密码学核验均通过；公开 wheel 的 Python 3.12/3.15 全新安装、Community canary、
无授权拒绝及真实线上自有授权构建通过。GitHub Release、Zenodo `23934493` 和
RTD 发布 revision 构建均已核实。见[发布核验](../releases/CORE_0_12_0_RELEASE_2026-11-04.md)。
MCP 0.3.17／runtime 0.1.1／扩展 0.4.3 不变；Action 与 Glama 已按上方接续记录完成。
T+24h/72h 和新证据备份包含性仍待后续检查。下方“待批准”文字为历史快照。

**2026-11-03 三项提前准备**：F2 设计草稿已保存在私有
`docs/internal/f2-signed-lease-2026-11-03/`，尚未实施；进入实现前仍须确认离线迁移、兼容与验收范围。
[下一项交付验证方案](../../NEXT_DELIVERY_VALIDATION_PLAN.md)默认选择 Windows Nuitka standalone，
等待明确目标与正式发布物后执行，不扩大支持承诺。
[Core 0.12.0 发布后观察表](../releases/CORE_012_POST_RELEASE_OBSERVATION.md)已备好时间点、现有基线、
问题分类及待填模板；发布后数据尚未采集。本轮只准备文档，不改变候选、版本或渠道。

**2026-11-03 发布准备接续**：当前源码 wheel／sdist 构建与 `twine check`、全新环境安装、
`pip check` 及 Community canary 均通过，并与公开 0.11.1 对照得到相同结果 `25`。
新产物无授权 Pro 构建被拒，隔离 CI 服务的成功／拒绝／限流／不可达路径通过，
维护者自有许可证的真实线上构建与产物执行也通过，未写本地注册状态。
版本仍为 0.11.1，演练产物不可上传；明日版本提交后重新构建。
已整理 [Core 0.12.0 发布清单](../releases/CORE_012_RELEASE_CHECKLIST.md)，仅发 Core，MCP／runtime／扩展暂不随发；
发布说明、支持答复及原始证据只留私有 `docs/internal/release-0.12.0-prep-2026-11-03/`。
Action 独立分支准备 `license-key` 与授权错误门禁修复；本地四项回归及实际 composite 步骤演练通过，
随后经授权提交 [Action 草稿 #3](https://github.com/zhurong2020/pyobfus-action/pull/3)，
11 个 hosted 消费者任务全通过，未合并或移动 `v1`。
Core 的版本文件、预定 11-04 日期和 mypy 开发依赖上界修复已准备为
[候选草稿 #181](https://github.com/zhurong2020/pyobfus/pull/181)；实际 0.12.0 wheel／sdist
安装演练与真实线上 CI 构建通过，[候选完整矩阵](https://github.com/zhurong2020/pyobfus/actions/runs/41562014384)
47 个 job（含 21 个 OS／Python 单元）全通过，Linux packaging lane 也通过。main 仍为 0.11.1。

**2026-11-03 项目巡检补核**：工程检查、下载、Gmail 与备份新鲜度已复核，见
[执行记录](EXECUTION_PROGRESS_2026-11-03.md)。本地四个 Python 测试根、基准测试与扩展
53 项测试均通过；11-02 自然定时 Guard 成功。随后按维护者授权修复扩展 minimatch
及复查发现的 glob 告警，迁移 ESLint v10，干净安装与完整 npm audit 为 0，扩展测试及打包通过。
依赖修复已随 [#178](https://github.com/zhurong2020/pyobfus/pull/178) 合并，PR 44 项检查成功、
1 项按配置跳过，Dependabot #45 自动标为 fixed；不要求单独发布扩展。证据见执行记录。
Core 0.12.0 仍待批准，DEV／LinkedIn 一周复盘仍按原日期；无产品发布。

**2026-11-02/03 Pro 授权检查修复 + CI 授权（已合并，未发版）**：Pro 功能此前在部分构建入口
未统一检查授权，现由 `pyobfus/_entitlement.py` 统一要求有效试用或授权（PR #175 `58b33a3`）；
同时新增 CI 用环境变量 `PYOBFUS_LICENSE_KEY`（仅环境变量、联网验证、不占设备名额、不落盘、失败即拒绝，
见 `docs/CI_LICENSING.md`），并更正字符串加密描述为 Fernet（AES-128-CBC + HMAC-SHA256）。
许可 Worker（PR #174 `2402ee9`）已先行部署，版本 `d8588738`（回滚目标 `16c89eeb`）；
维护者自有授权线上冒烟通过：CI 验证 200、设备列表不变、响应无邮箱，真实 CLI 构建不写本地状态。
实现经无头 Codex 六轮、Claude 审核；PR 检查全绿，全矩阵 21 组合在 `b87d2fa` 上均通过（macOS 3.9
在 PR 运行中通过，全矩阵中两次因 GitHub 未分配 runner 被取消）。现有 Pro 客户已于 11-02 收到 CI 变更通知。
**下一步**：约 11-04 起经维护者批准发 Core 0.12.0（版本号、README 横幅、CHANGELOG 同一提交，
Worker 条目已注明部署完成）；发版后 pyobfus-action 增加 `license-key` 输入、Glama 改装新版本。
后续设计：服务器签发的短期授权（F2）、可选 AES-256-GCM 字符串加密（F3）。审核记录在私有
`docs/internal/pro-gate-2026-11/`。扩展依赖告警 #45 的后续修复见上方 11-03 巡检接续。

**最新会话交接（11-01）**：[收尾与冷启动顺序](../sessions/SESSION_CLOSEOUT_2026-11-01.md)。
三个维护 PR 已审阅、修订并合并，RTD 部署与当日云端备份核验均已完成。
下一步为 11-02 定时 Guard、11-04 DEV 与约 11-05 LinkedIn 观察。

**2026-11-01 维护接续已完成**：cardiac-shared #60、llm-enrichment #1、pyobfus-action #2
均已合并；Action v1 tag 未移动。RTD 最新成功构建 `35553790` 对应 `d84b4a8`，
两个 llms 文件与源码 SHA-256 一致。日备已于 11:30 完成上云；详细验收与后续复核见
[执行记录](EXECUTION_PROGRESS_2026-11-01.md)。无产品发版或服务器部署。

**2026-11-01 邮件／下载补核**：未发现待回复客户支持请求，目录锁继续等待支持方。
下载数据至 10-31：Core 30 天安静日中位数 53（8 天），MCP 13（20 天）；
Core 近 7 天仅 1 个安静日，暂不认定持续增长。明细与限制见
[执行记录](EXECUTION_PROGRESS_2026-11-01.md)，原始资料保存在私有目录。

**2026-11-01 内容观察补记**：维护者提供 LinkedIn 帖子页及 DEV Dashboard，
已保存当前快照与证据限制（私有 `docs/internal/content-2026-10/social-review-2026-10-29.md`）；
不作为精确首日或一周数据，11-04／11-05 复查日期不变。

**2026-11-01 接续执行**：私有 Guard 重跑通过；fetch 后 workspace-meta、
cardiac-shared、vbca 均无积压提交。vbca 验收通过，cardiac-shared 四项依赖行为断言失败已登记；反馈观察、
日期与证据限制见 [本轮执行](EXECUTION_PROGRESS_2026-11-01.md)。

**2026-10-31 运营收尾（无发版）**：企业开票需求暴露了 Stripe 原生发票路径不适合 guest checkout 的限制；开票按私有 runbook 在 Stripe 外处理（细节见私有记录）。Pro 付款链接已经 API 原地修改（购买网址不变）：建正式 Customer，账单地址
必填，公司名与税号选填；付款后自动开票与自动计税保持关闭。详见 `docs/TODO.md`「Payment Link 开票设置」。
**下一笔真实购买时**按 TODO「核验新发号流程」复核，并确认 Customer 带有收集到的资料。其余日期事项不变：
11-01 后私有 CI 恢复与 Stripe 待付款项核对、11-04 DEV、11-05 LinkedIn 一周复盘。

**2026-10-30 发布完成**：Core 0.11.1 与 MCP 0.3.17 已发布并核验，runtime
0.1.1 未变。全量 CI 39/39、CodeQL、PyPI 两产物 PEP 740、fresh install、
MCP Registry `active` / `isLatest=true` 均通过。发布证据见
[当日执行记录](EXECUTION_PROGRESS_2026-10-30.md)及
[来源核验记录](../../RELEASE_PROVENANCE_VERIFICATION.md)。Zenodo 已归档 Core 0.11.1
（`10.5281/zenodo.23796579`）与 MCP 0.3.17（`10.5281/zenodo.23796634`）；概念 DOI
现指向最新 MCP 归档。Glama admin build `01a18bca-f442-7a9f-8ffa-f5725c4dbb99`
已用 MCP 0.3.17 / Core 0.11.1 成功构建、握手并发现九个工具；Python 实际环境为
3.13.5，checkout 仍是旧 commit，细节见[渠道记录](../../DISTRIBUTION_CHANNELS.md)。

**2026-10-30 六项工程任务已完成本地实现与有界验收**：导入语义差分、
Python 3.15 Community 打包、Python 3.12 L3 冻结交付、可复跑打包入口、
交付检查器资源／路径边界、CLI/MCP 响应契约。审阅记录和测试结果见
[工程验收](../research/ENGINEERING_VALIDATION_2026-10-30.md)及
[执行表](EXECUTION_PROGRESS_2026-10-30.md)。Core/MCP 修复已纳入 0.11.1 / 0.3.17
发布，并通过 GitHub CI / CodeQL 与发布后核验；未扩大跨文件 L3 free-threaded 支持。

**2026-10-30 顺序推进**：[本轮执行表](EXECUTION_PROGRESS_2026-10-30.md)
记录采用入口修订、问题取证与条件等待；采用入口文档已随本轮 0.11.1 / 0.3.17
发布准备提交推送，产品版本发布状态见上方。

**2026-10-30 路线与设计复核**：核对源码、发布记录与 CPython、PyInstaller、
Nuitka、GitHub SARIF、SLSA/PyPI 官方资料，清理独立目录 mapping、首屏措辞与
已验证打包组合的重复待办；补充正确性复现、打包及 3.15t 的验收设计。
见 [复核与可推进顺序](../research/ROADMAP_REVIEW_2026-10-30.md)。路线复核本身只改文档，
之后维护者另行授权发版。LinkedIn 永久链接与早期快照已收齐，
完整首日／一周观察仍按原日期执行；明细留在私有运营记录。

**最新会话交接**：[2026-10-29 收尾](../sessions/SESSION_CLOSEOUT_2026-10-29.md)。

**2026-10-29 DEV 首日观察已补齐**：维护者提供 Dashboard 文本，
本次记录于 17:37 CST，距 10-28 09:43 发布约 32 小时，非精确 24 小时采样。
SARIF 文章阅读 **<25**、反应 **0**、评论 **0**；区间不能转换为精确阅读数。
同屏旧文阅读：Cloudflare 54、多文件混淆介绍 62、MCP 指南 72；
账号共 4 篇、总反应 4、总评论 1、总阅读 <500、followers 28。
这些是维护者提供的后台快照，未独立登录复核。旧文阅读增量不构成新文章
导流证据，现有样本不足以判断标题、封面或渠道效果。首日观察完成，
一周复查仍为 11-04 09:43 CST 后；不据此重发文章或改写标题。

**2026-10-29 Glama 更新已确认**：维护者提供的管理员日志显示 build
`01a186f7-6173-7520-92bf-877374e4b37f` 于 17:22 CST 成功（10.4 秒），
安装 Core 0.11.0 / MCP 0.3.16 / runtime 0.1.1；MCP 初始化返回
0.3.16，九个工具发现成功。渠道 release **0.10.2** 已发布，渠道号与
Core 包版本独立。Build Spec 标记 Python 3.12，但 uv 安装日志显示
`Python 3.13.5 environment at /usr`；未获取服务进程解释器路径，不能
将该构建当作 Python 3.12 验证。checkout 为旧提交 `b05e29e`，安装步骤
明确从 PyPI 固定版本安装；旧 checkout 不等于运行旧 Core。当前成功证据
覆盖构建、握手和工具发现，未代表九个工具均执行过业务调用。

**当前执行入口**：[0.11.0 后续任务进度](POST_011_PROGRESS_2026-10-29.md)。
维护者已授权按序推进；每个里程碑及时记录状态与证据。

**2026-10-29 Core 0.11.0 已发布**：PR #162、PyPI/PEP 740 双产物、
全新 3.10/3.15 安装、GitHub Release 与 Zenodo `23752498` 均已核验。
P0/P2 已随本版发布，MCP 0.3.16 / runtime 0.1.1 不变。
见 [发布核验](../releases/CORE_0_11_0_RELEASE_2026-10-29.md)。下方 10-28 未发布
状态是历史快照；private 仓库仍等 11-01 后同步。

**2026-10-28 功能会话收尾**：P0→P2、3.15t 有界验证及下一版准备的
提交、验收、未发布边界和跨仓待办见
[本轮交接](../sessions/SESSION_FUNCTIONAL_CLOSEOUT_2026-10-28.md)。本页下面同日
各段按形成时间保留；先读最新交接再解读早先“待 PR”或“缺少 3.15t”
等当时状态。

**2026-10-28 下一版 Core 准备**：公开版本仍为 0.10.0；P0 #154 与 P2
#156 的变更已合并但未发布。根目录 `[Unreleased]` 已补 P2 诊断条目；
[下一版验收范围](../releases/CORE_NEXT_RELEASE_READINESS_2026-10-28.md)建议 0.11.0，
明确默认模块属性风险、冻结包内部未检及 3.15t/L3 边界。版本、时间和
对外发布仍需维护者单独批准；准备阶段不触发 private 仓库 CI。

**2026-10-28 Python 3.15t 有界验证**：重试下载后从 APT 校验并隔离解包
Python 3.15.2 no-GIL，确认 `Py_GIL_DISABLED=1`、运行中 GIL 关闭；
使用 3.15t 专用 cryptography/cffi wheels。当前 `main` 的 Community 多文件
构建/运行、三帧 traceback 还原、五个 `.pyc` 来源比对均通过；定向测试
44 + 68 项通过，双线程 key provider 400 次调用通过。**跨文件 L3
仍按产品现有 preflight 明确拒绝 free-threaded 构建**，未验证加密产物；
公开 wheel 的干净目标和其他 OS 也未验证。证据和边界见
[3.15t 记录](../../PYTHON315_FREETHREADING_VALIDATION_2026-10-28.md)。

**2026-10-28 P2 交付诊断已合并**：`--check-delivery` 增加有界 `.pyc` 来源比对与
冻结包外壳诊断；`unknown` 与未解析的可执行文件明确警告，不推断内部安全。
设计、样本与边界见 [P2 记录](../research/P2_DELIVERY_DIAGNOSTICS_2026-10-28.md)。
[PR #156](https://github.com/zhurong2020/pyobfus/pull/156) 的 CI/CodeQL
通过并以 `5b26085` 合并；Core 公开版本仍为 0.10.0，不能把此功能写成
已发布。后续条件覆盖和 3.15 free-threaded gate 见
[P2 决策](../research/P2_CONDITIONAL_COVERAGE_GATE_2026-10-28.md)：现有 P1 样本未出现
需扩大 L3/API 的新阻塞；当时尚缺 3.15t，随后已完成上文所述有界验证。

**2026-10-28 P0 合并、P1 最小验收完成**：P0 包根诊断与显式保守模式经
[PR #154](https://github.com/zhurong2020/pyobfus/pull/154) 合并；PR 的
47 项检查成功、2 项按配置跳过，`main` 已同步。该功能尚未发布新 Core
版本，公开包仍为 0.10.0。P1 用公开 0.10.0 wheel 在 Linux/Windows
完成小型多模块资源应用的 PyInstaller onedir/onefile，Linux 另完成
Nuitka onefile；异常 mapping 与独立运行均通过。受限 L3 在只装 runtime
的目标环境完成应用密钥、缺失/错误密钥及 `name_only` traceback 验证。
详细边界见 [P1 记录](../research/P1_PACKAGING_VALIDATION_2026-10-28.md)。
本阶段没有需实施的打包产品代码；后续按路线图进入 P2 交付诊断，
冻结包内部解析与 `.pyc` 来源判断尚无结论。

**2026-10-28 功能实施启动**：维护者授权依次推进 P0 及后续优先级。
P0 已复现包根目录漏判和默认产物运行失败，开发分支实现包名规划修正、
明确警告及显式保守模式；Python 3.15 `json`/`unittest` 冒烟通过，
发布边界及剩余风险见 [P0 验证](../research/P0_MODULE_ATTRIBUTE_COMPAT_2026-10-28.md)。
尚待 PR/CI、合并；后续按 [roadmap](../../ROADMAP.md) 进入 P1 打包验证。

**2026-10-28 功能扩展复核**：基于竞品官方资料和本仓已知缺口，已将
P0 正确性、P1 打包交付与 L3 预览可用性、P2 交付诊断与条件覆盖的
建议顺序补入 [roadmap](../../ROADMAP.md)；证据和验收见
[10-28 调研](../research/FEATURE_EXPANSION_RESEARCH_2026-10-28.md)。这是提案，
尚未替换下文已授权的运营事项，也未启动功能实现或高成本 CI。

**2026-10-28 会话收尾（北京时间 12:06 后）**：
[本次交接](../sessions/SESSION_CLOSEOUT_2026-10-28.md)汇总 DEV 第二篇、X 分享、
AI 封面、VS Code 开发依赖安全修复及封面 CI 分类修订。
PR #147–#150 已合并，`main` 最新 CI/CodeQL 均成功，Dependabot 当前
无开放告警。正式封面已入公开仓库，五张候选／对照图片在本地忽略目录；
当日备份快照已补入，Google Drive 当前镜像按校验和核对 19 个文件无差异。
维护者已手工清理 Downloads／Desktop 临时副本。`workspace-meta`
远端 Guard 暂不可用，相关提交保留本地，恢复前不推送或重跑。（私有记录：`docs/internal/archive/PUBLIC_DOCS_PRIVACY_MOVE_2026-11-16.md#m02`。）

**2026-10-28 09:54（北京时间）下载快照**：PyPI 非镜像数据已覆盖
10-27。Core 0.10.0 发版日为 208 次下载；近 30 天安静日中位数仍为
40（11 天），近 7 天为 58（仅 2 天），不足以判断自然增长。该日早于
10-28 的 DEV 第二篇发布，不能归因于文章。MCP 10-27 为 20（发版次日）；
runtime 下载受本仓 CI 安装影响。后续观察 10-28 起的安静日与来源。

**2026-10-28 09:43（北京时间）DEV 第二篇已发布**：维护者发布
[Stop writing || true before your SARIF upload](https://dev.to/zhurong2020/stop-writing-true-before-your-sarif-upload-16ih)。
公开 DEV API 记录 `id=4931489`、`published_at=2026-10-28T01:43:42Z`、
四个标签 `githubactions/security/python/devops`、阅读时间 6 分钟；
AI disclosure 为 `some_ai` / `AI-assisted`；正文保留本地验证边界，
未另写 AI 披露句。发布时没有自定义封面，公开互动数为 0，
不代表阅读数。维护者已在 X 分享：
[原帖](https://x.com/zhurong0525/status/2115269885244944746)。实际发布正文
已回存本地忽略目录。
**同日 10:53（北京时间）维护者补上封面**：公开 DEV API 的
`edited_at=2026-10-28T02:53:51Z`；封面为
[扫描 → SARIF 上传 → 最终 gate 示意图](../../assets/dev-sarif-workflow-cover.png)，
原图 2000 × 840，DEV 公开预览为 1000 × 420，已目视确认完整显示。
`cover_image` 与 `social_image` 已更新，具体 URL 留存在本地发布元数据。
另一张 AI 候选图和四张 PyPI 对照截图归档于本地忽略目录
`docs/internal/content-2026-10/02-cover-candidates/`；源图已归档，
下载目录和桌面临时副本可由维护者手动清理。
以后 DEV 文章复用 [发布清单](../../DEV_PUBLISHING_CHECKLIST.md)：封面、
相关互链、具体评论问题、AI 披露和发布后核验均在预览阶段检查。
后续于发布后约 24 小时、一周及月度复盘观察文章后台数据、项目
来源与下载安静日；不从单次波动推断因果。

**2026-10-28 09:05（北京时间）云端备份完成**：再次核查
`wsl-backup.service` 为 `inactive` / `Result=success`，日志记录当日
本地日备份、Google Drive `gdrive:backups/wsl/current` 与冷归档镜像成功，
云端完成标记为 `2026-10-28 09:05:35`。下文 08:21 的“正在运行”是
当时快照，不再是当前待办。

**2026-10-28 DEV 第二篇发稿前草稿更新**：维护者要求复核旧版本并允许无头
Claude 交叉审核。隔离环境用公开 Core 0.10.0 重跑 pyobfus 三例及
Ruff 0.17.1 / Bandit 1.9.4 四例，结果与既有证据一致；草稿与发布清单
已更新到 0.10.0，并按审核意见修正 GitHub Actions 表述、private 仓库
权限与复现输出。未执行 GitHub SARIF 上传，文章仍为私有草稿、未发布。
同日复核 DEV 编辑器说明：封面可选，推荐尺寸 1000 × 420；新 AI disclosure
字段应由维护者选 AI-Assisted，并保留正文披露。后台三篇旧文浏览数分别
44、62、62，不据此推断封面或互链的效果。草稿描述和发布清单已同步。

**2026-10-28 08:21（北京时间）恢复巡检**：`main` 与 `origin/main` 一致，
工作区干净，公开版本仍为 Core 0.10.0 / MCP 0.3.16 / runtime 0.1.1。
下载快照的数据仍只到 10-26，Core 近 30 天安静日中位数 40（11 天），
近 7 天为 58（仅 2 天）；尚不能观察 10-27 发版日及其后安静日。
本次 Gmail 查询未见新的客户求助或 Anthropic、Stripe、Resend 通知；
有一封针对仓库的泛营销邀约，无需作为产品需求处理。DEV 公开 API
仍只有三篇旧文，第二篇本地草稿保持 `published: false`，未确认维护者署名、
预览或发布。`workspace-meta` 远端 Guard 暂不可用，本地 `scripts/scan_credentials.sh` 已通过，恢复后再完成远端扫描。（私有记录：`docs/internal/archive/PUBLIC_DOCS_PRIVACY_MOVE_2026-11-16.md#m03`。）
今日 KV 导出已完成；日备份服务正在运行，
截至此时云端完整镜像标记仍为 10-27 07:59:51，不能称 10-28 云端已完成。
恢复远端扫描前，应检查 private 工作流的触发条件、push/PR 重复触发、并发、超时与测试规模。（私有记录：`docs/internal/archive/PUBLIC_DOCS_PRIVACY_MOVE_2026-11-16.md#m04`。）

最新冷启动交接见 [2026-10-27 session 收尾](../sessions/SESSION_CLOSEOUT_2026-10-27.md)；
下列更早日期段落保留当时状态，不作为当前版本或待办。

**2026-10-27 22:08（北京时间）Glama 已更新并发布**：维护者同步 Repository，
将 Build steps 固定为 `pyobfus-mcp==0.3.16 pyobfus==0.10.0`。
Glama 后台测试 `01a17db0-eadf-78a5-b035-9f6c279cfd3d` 在 9.6 秒内
成功，`pinnedCommit: null` 实际检出 main `b05e29e`。构建日志确认安装
MCP 0.3.16、Core 0.10.0、runtime 0.1.1；实例以协议 `2025-11-25`
握手并报告服务版本 0.3.16，列出九个工具。该构建随后以 Glama 渠道版本
`0.10.1` 发布；渠道编号不是 PyPI 包版本。日志未覆盖九工具逐个调用。
Build Spec 标为 Python 3.12，但 `uv pip --system` 显示安装目标为 `/usr`
Python 3.13.5，因此不能把本次视为 3.12 环境的实测。

**2026-10-27 18:36（北京时间）下载与邮件巡检**：运行
`scripts/download_snapshot.py`，PyPI 非镜像数据截至 10-26，尚不含今天的 Core
0.10.0 发版日。Core 30 天安静日中位数 40（11 天），近 7 天 58（仅 2 个安静日，
不足以判断增长）；MCP 分别为 12（23 天）和 13（2 天）。Marketplace
0.4.3 安装数 15，Open VSX 0.4.3 下载数 776（抓取次数，非独立用户），
Action 可见引用仓库 0；GitHub 近 14 天 110 次浏览／65 位独立访客。
本次所查 Gmail 中未见新的 pyobfus 客户直接来信或 Anthropic、Stripe／Resend
通知；Glama 于 15:31 报告构建成功，15:35 报告渠道版本 `0.9.4` 发布。
该标签不是 PyPI MCP 版本，邮件也未证明镜像安装的 Core 版本。
另有 `workspace-meta` 的 Guard 凭据扫描在
[本次运行](https://github.com/zhurong2020/workspace-meta/actions/runs/40471016501)
失败，需另行核查原因；不能从失败通知推定凭据已泄露。

**2026-10-27 Core 0.10.0 已发布**：PR #139 完成版本号、CHANGELOG、
README、用户指南、Agent 文件与相关项目说明文档巡检，合并到 main
`886b8c9`。合并后 [CI 39/39](https://github.com/zhurong2020/pyobfus/actions/runs/40482841143)、
CodeQL、Packaging 均成功；本地四测试根 Core 4637/MCP 153/integration
352/runtime 24 项通过。标签 `v0.10.0` 触发的
[OIDC 发布工作流](https://github.com/zhurong2020/pyobfus/actions/runs/40484190827)
成功，PyPI wheel/sdist 均通过仓库绑定的 PEP 740 密码学验证、下载
SHA-256 与 PyPI 元数据核对、Integrity API 查询。Python 3.10/3.15
从 PyPI 全新安装通过 `pip check`，并能运行生成代码。
[GitHub Release](https://github.com/zhurong2020/pyobfus/releases/tag/v0.10.0)
已建；Zenodo concept DOI 指向已核实的
[v0.10.0 记录](https://doi.org/10.5281/zenodo.23687523)。
Core 现为 0.10.0；MCP 0.3.16、runtime 0.1.1 不变。

上一份 [2026-10-26 session 收尾](../sessions/SESSION_CLOSEOUT_2026-10-26.md)
是 Core 0.10.0 发版前快照。

**2026-10-26 MCP 0.3.16 已发布**：PR #135 合并 main `04985d4`，合并后
39/39 CI 作业与 CodeQL 成功，标签 `mcp-v0.3.16` 的 Trusted Publishing
工作流成功。PyPI wheel/sdist 的 PEP 740 证明分别通过完整密码学验证；
Python 3.10、3.15 从 PyPI 全新安装均解析 Core 0.9.1 / SDK 2.3.0，
`pip check`、153 项 MCP 测试和 legacy/auto 两种 stdio 模式的九工具
真实调用通过。官方 MCP Registry 0.3.16 为 `active` / `isLatest=true`。
Glama 维护者提供的后台测试 `01a17790-1545-7aef-8966-dcbb65b5c39b`
于 17:34（北京时间）成功：Build steps 固定 MCP 0.3.16 / Core 0.9.1，
安装日志确认 SDK 2.3.0、MCP 0.3.16、Core 0.9.1、runtime 0.1.1；
实例握手报告 0.3.16，列出九个工具。此证据未覆盖九工具逐个调用。
发布证据与回退见
[MCP SDK 2 发布记录](../releases/MCP_SDK_2X_RELEASE_PREP_2026-10-26.md)。

**2026-10-26 MCP SDK 2.x 生产范围（以下为发版前阶段记录）**：PR #134 已合并（main `18b346b`），
源码依赖范围为 `mcp>=1.27.0,<3.0.0`，正式 wheel 的六格兼容矩阵、
总 CI 与 CodeQL 在 PR head 通过。已发布的 MCP 0.3.15 元数据仍限制 `<2`；
0.3.16 发版准备单独审核，不把源码合并视为已发版。范围、各 SDK 版本
本地验证和回退方案见 [发布准备](../releases/MCP_SDK_2X_RELEASE_PREP_2026-10-26.md)。

**2026-10-25 最新状态（Codex 独立推进，维护者授权，不调用无头 Claude）**：
- **已合并**：切片 D（PR #126 / `dd36c9e`）、切片 E（PR #127 / `db634c6`）。A–E 完整接线，Linux/Windows × Python 3.10/3.12/3.15 六格全部通过，CI result + CodeQL 成功；仍为未发布预览，公开 Core 仍 0.9.1。
- **PR #128 已合并（main `a0882a4`）**：晚 runtime import、v1 Unicode 名字、strict cp1252 输出三缺陷及 L3 manifest 缺失的交付检查补充。最后源码全量 Core 4637 / MCP153 / integration352 / runtime24 passed，64 skipped；后补 UTF-8/cp1252 日志参数化专项通过。最终 39 检查成功 / 2 跳过；未发布。
- **PR #129 已合并（main `d28ee31`）**：MCP 2.x 复审（验收 head `3fff016`，总 CI/CodeQL 通过）。正常解析候选 wheel + 公开 Core 0.9.1 + SDK 2.3.0，pip check/153 测试/legacy-auto 各九工具真实调用通过；Linux/Windows × 3.10/3.15 四格已绿。生产依赖上限未改，无新 MCP 发版。
- **运营**：10-25 复盘、现时巡检与 DEV 第二篇准备完成；固定公开版本七例重现。Core 30 天安静日中位数 40，7 天仅一个安静日；没有充分自然增长证据。新增邮件未见客户问题或目录解锁。许可端点健康。本机备份为 10-25，云端最后完整镜像为 10-24；正常 WSL user bus 当前不可访问，10-26 优先核实当天云端成功记录。DEV 仍私有草稿、未投稿。
- **文档（PR #130 已合并，main `9345de3`）**：已整理过期 TODO、分发渠道日期、旧“adapter 不存在/无未发布内容”等措辞；历史记录保留并明确日期。未改参数改名、L3 方法/资源 provider、下游应用、视频工具或 Affiliate 的延后范围。

关闭前交接与入口同步见 [Session 收尾](../sessions/SESSION_CLOSEOUT_2026-10-25.md)。恢复工作先看 [完整进度](PROGRESS_2026-10-25.md)、[L3 验证](../../CROSSFILE_OPACITY_VALIDATION.md)、[MCP 复审](../releases/MCP_SDK_2X_REVIEW_2026-10-25.md) 和 [运营复盘](OPS_REVIEW_2026-10-25.md)。下列 10-24 及更早条目是历史快照，不作为当前待办。

**2026-10-24 crossfile-opacity（多模块 L3 + 应用密钥）切片 A–D 进度（预览、未发版，维护者授权逐片推进）**：按设计 §11 五切片推进；维护者已确认首批限制（`--jobs 1` 串行、仅模块顶层同步普通函数、TOML-only 选择、全新输出路径、相同 CPython 实现/minor/GIL、加密函数不还原原始行号）。每片均经无头 Codex 只读复核、问题逐项修复、`check.sh` 绿、全量测试通过。
- **切片 A**（预检 + 稳定绑定计划，Community）：`pyobfus/core/crossfile_opacity.py`，`--crossfile-opacity` 开关启用后只跑预检即停、绝不回退普通构建。**已合并 PR #121**（含 Codex 查出的 6 项修复）。
- **切片 B**（Core 绑定对应表）：`resolve_correspondence()` 从已完成跨文件名映射求「原绑定→最终名」，文件级定位。**已合并 PR #122**（Codex NO BLOCKERS，另在内存驱动真实转换器核对 38 绑定）。
- **切片 C**（Pro 加密适配器）：`pyobfus_pro/crossfile_opacity_adapter.py`，只消费显式目标、直接 `provided_key("ENV")` key-expression（无 raw-key 常量）、往返+泄漏验证、仅编译不执行。**已合并 PR #123**（含 Codex 5 项修复）。
- **切片 D**（调试 + counts-only 报告）：`pyobfus/core/crossfile_opacity_debug.py` + 适配器 `code_filename` 专用帧身份 `<pyobfus-l3:…>`；名字级还原器、无原始行号、不猜未知帧。**PR #126 已开、CI 全绿（CI result+CodeQL SUCCESS，MERGEABLE/CLEAN）、尚未合并**（含 Codex 3 项修复）。
- **切片 E（未开始，下一步）**：把 `encrypted_code`/`opacity_plan` 落盘 mapping、接 CLI `--unmap`、运行期解释器 guard、私有 staging + 全新路径提交 + 失败恢复 + 混合构建交付检查、runtime-only 干净安装验证。这是端到端收尾，仍在 `--crossfile-opacity` 预览开关后。
- **发版**：A–E 全绿前整条链路对外不构成「保护已生效」，不发版；今日已发 0.9.1，本轮切片暂不随发。各片审核原文/解决记录在 gitignored `docs/internal/crossfile-opacity-2026-10-24/`；设计 SoT `docs/CROSSFILE_OPACITY_DESIGN.md`。**本次 session 在此暂停**：main 已含 A/B/C，slice D 在 PR #126 待合并，slice E 未动。

**2026-10-24 Core 0.9.1 已发布（维护者批准合并与发版）**：合并前无头 Codex 只读复核 PR #120 结论 NO BLOCKERS（另跑 20 项内存检查，原文 gitignored `docs/internal/release-0.9.1/`）。PR #120 rebase 合并（`73685ef`/`8fc0685`/`1449718`），main CI/CodeQL 通过；发布提交 `7bbd400`（版本号、CHANGELOG、README 中英/首页横幅、SUPPORT_MATRIX、DISTRIBUTION_CHANNELS），本地 Core 4491/54 skipped、MCP 153、integration 352/10、runtime 24、`scripts/check.sh` 通过；CI/CodeQL/Packaging 通过后打 `v0.9.1`，release.yml 成功。PyPI wheel/sdist PEP 740 publisher=release.yml；全新 venv 安装 0.9.1、`pip check` 通过，真实 cp1252 traceback 默认 exit 2、`--trace-encoding cp1252` 文件与管道均还原。GitHub Release「v0.9.1 — traceback encoding for --unmap」已建。MCP 0.3.15、runtime 0.1.1 不变。Zenodo `23608360`（v0.9.1）已归档，`CITATION.cff` 已同步并推送。Glama 由维护者改为 `pyobfus-mcp==0.3.15 pyobfus==0.9.1`，测试 `01a16bdc` 通过（40.5 s，握手 0.3.15、9 tools）。全 21 组合 CI 手动 run `40055228574` 36/36 作业通过。下载快照（数据至 10-23）安静日中位数 7 天 54、30 天 40，无异常。

**2026-10-24 审核与 PR（维护者要求继续）**：两轮 Claude 无工具独立静态审核均无阻断，编码/TTY/BOM/提示与实际 runtime import 测试反馈已落实；Core 4490、MCP 153、integration 352、runtime 24 passed，最终专项 142，静态/文档/钩子检查通过。分类提交推送至 `fix/trace-encoding-opacity-prologue`，已开 [PR #120](https://github.com/zhurong2020/pyobfus/pull/120)，仅七份修复相关文件。远端 33 项通过 / 2 项按配置跳过（CI result、CodeQL 成功），PR 无冲突；尚未合并或发布；视频/L3/计划文档仍本地未提交。详见 [本轮进度](PRIORITY_PROGRESS_2026-10-24.md)。

**2026-10-24 按优先级推进（本地，未发布）**：维护者授权依次推进。`--unmap` 编码处理与 Pro opacity prologue 已修并补回归（Core 4481 / MCP 153 / integration 352 / runtime 24 passed，最终专项 136；静态与严格文档检查通过）；L3 + 应用密钥范围已整理为五个实施切片，未接入新目录能力；DEV 第二篇已审订并重建固定版本复现环境。详细验收以 [本轮记录](PRIORITY_PROGRESS_2026-10-24.md) 为准；原有五份视频研究文档改动保留。

**2026-10-23 视频原创保护方向登记（维护者认可后续规划）**：需求限定为公开视频上传 YouTube／B 站后的防搬运。完成官方资料调研与讨论，结论是来源材料、水印／内容匹配和平台处置；不承诺搬运副本自动失效。维护者同意将「独立的视频原创保护辅助工具」列入团队后续候选，探索母版／发布记录、水印、疑似片段比对及人工审核材料。完整结论、竞品版本／证据限制和下一轮验收见 [调研记录](../research/VIDEO_ORIGINALITY_PROTECTION_RESEARCH_2026-10-23.md)，待办见 [TODO](../../TODO.md)。本次只改文档，未授权实现、采购或发布，不改变现有 Python 工作顺序。

**10-23 发版后交接快照**：[Session 收尾](../sessions/SESSION_CLOSEOUT_2026-10-23.md)。Core 0.9.0 / MCP 0.3.15 已发布并全渠道核实；该次交接时只剩 `main`、无未提交改动，后续文档登记见上段。

**2026-10-23 MCP 0.3.15 已发布（维护者批准）**：只含 `unmap_stack_trace` 独立构建 mapping 提示修订，依赖下限仍 `pyobfus>=0.5.18`。PR #116 → main `887026c`，CI/CodeQL 通过后打 `mcp-v0.3.15`；release.yml 成功，PyPI wheel/sdist PEP 740 publisher=release.yml（JSON 先更新、pip 约 1 分钟后才可装，属索引传播延迟）；全新 Python 3.15 venv 自动带 Core 0.9.0 / runtime 0.1.1 / mcp 1.30.0、pip check 通过，stdio 握手 0.3.15 / 协议 `2025-11-25` / 9 tools；`mcp-publisher` 发布后 Registry `active` / `isLatest=true`。Glama 同日测试 `01a166d0`（MCP 0.3.14 + Core 0.9.0，9 tools）通过；维护者 12:00 已改为 `pyobfus-mcp==0.3.15 pyobfus==0.9.0`，测试 `01a166ea` 通过（安装 MCP 0.3.15 / Core 0.9.0 / runtime 0.1.1，握手 0.3.15，9 tools）。

**2026-10-23 Core 0.9.0 已发布（维护者批准）**：独立目录构建（`--no-cross-file`）的文件级 mapping（格式 2），`--unmap` 逐帧还原同名短名（PR #112）。发版准备 PR #114 → main `a418d90`，CI/CodeQL/Packaging 通过后打 `v0.9.0`；release.yml 成功，PyPI wheel/sdist PEP 740 publisher=release.yml；Python 3.10 与 3.15 全新 PyPI 安装自动带 runtime 0.1.1、pip check 通过，独立构建冒烟还原 `calculate_total`/`parse_amount`；GitHub Release 手工创建（说明私有存 `docs/internal/release-0.9.0/`）；Zenodo `23585299` 已归档、`CITATION.cff` 同步。runtime 0.1.1 不变；MCP 随后发 0.3.15（见上段）。**同日维护者定发版节奏**：不再为观察下载设静默期，按功能扩展与错误修订的自然进度发版（每次仍需批准），见 `TODO.md`「节奏」。

**2026-10-23 PR #112 已合并（维护者批准，未发版）**：10-22 的分类提交推送为 PR #112。首轮 hosted CI 暴露两处仅测试问题——Python 3.9 只能用 Click 8.1，`CliRunner` 默认把 stderr 混进 stdout；Windows 子进程按 cp1252 输出 traceback——由 Codex 修测试（`5498330`，子进程 `-X utf8`、显式 UTF-8、`mix_stderr=False`），Claude 审核；33 项检查全绿后 rebase 合并进 main `b01c7ad`，合并后 main 的 CI/CodeQL/Packaging/Dogfood 均通过，工作分支已删除。同时登记 `--unmap` 读非 UTF-8 trace（文件与 stdin）未捕获 `UnicodeDecodeError` 的 TODO。main 现含未发布的独立目录 mapping v2；公开版本仍为 Core 0.8.0 / MCP 0.3.14 / runtime 0.1.1，发版另行授权。公开 CI 与私有 Guard 的可用性应分别核验。（私有记录：`docs/internal/archive/PUBLIC_DOCS_PRIVACY_MOVE_2026-11-16.md#m05`。）

**10-22 最终交接**：[Session 收尾](../sessions/SESSION_CLOSEOUT_2026-10-22.md)。（10-23 已合并，见上段。）

**2026-10-22 四阶段本地工作完成（已授权分类提交，未合并／发布）**：公开 0.8.0 干净环境用户流程审计完成；Community 独立文件目录 mapping 已实现并经多引擎反例修订，Core 4467 passed / 54 skipped、MCP 153、集成 352 / 10 skipped、runtime 24；Python 3.15 专项 157。隔离工作 wheel 的新 reader 接受旧 v1，旧公开 reader 对 v2 明确拒绝。L3 + 应用 key provider 限定设计经两路独立复核，只有设计，未修改 Pro/runtime；加密帧只恢复名字、同模块普通函数的恢复限制已写明。DEV 第二篇保留 SARIF 主题，公开 0.8.0 三类输入和 Ruff/Bandit 特例已复现，草稿、动态报告目录示例及采用观察已准备；未执行 GitHub 上传或投稿。结果入口见 [推进计划](../research/ADOPTION_WORKFLOW_PLAN_2026-10-22.md)、[mapping 验收](../../INDEPENDENT_DIRECTORY_MAPPING_VALIDATION.md)、[L3 设计](../../CROSSFILE_OPACITY_DESIGN.md)与 [文章验证](../research/ADOPTION_CONTENT_VALIDATION_2026-10-22.md)。独立发现 Pro opacity 纯转换 API 的 future prologue 问题已单独列 TODO，CLI 影响未验证。最终 `scripts/check.sh` 全部通过（296 文件格式检查、113 源文件类型检查及严格文档构建），`git diff --check` 通过。

**2026-10-22 AI / Agent 采用引导建议（维护者要求仅登记）**：后续在现有 llms 镜像、README／文档首页、Agent 集成模板和能力元数据说明直接采用已维护工具的价值，以迭代、兼容／验证／反向调试证据为主、代码规模为辅。入口、建议文案、统计口径及验收见 [采用引导计划](../../AGENT_ADOPTION_GUIDANCE_PLAN.md)。不改变当前四阶段顺序，本轮未修改对外入口／技能／元数据。

**2026-10-22 推进节奏调整（维护者批准）**：结束以等待为主要任务的阶段；按「干净环境完整用户流程 → 独立文件目录 mapping → 多模块 L3 + 应用 key provider 设计 → DEV 第二篇与可复现案例」依次推进。保留每周下载观察和 10-25 复盘，不阻塞本地工作；特殊设计与完成代码安排独立模型审核，默认现有订阅，不另开付费 API。合并、发布、对外投稿／邮件另行决定。当前执行与验收见 [推进计划](../research/ADOPTION_WORKFLOW_PLAN_2026-10-22.md)，旧静默期及需求等待记录以本次新授权为准。

**2026-10-22 配置修订与状态核查（本地修订，纳入本轮分类提交，未发布）**：维护者授权修订工具版本告警和 TODO 过期措辞，并查询下载／邮件。Black 只指定仓库源码最低语法目标 `py39`（3.15 新语法回归位于测试字符串中，支持范围仍为 3.9–3.15）；mypy 开发依赖收窄为 `>=1.19,<2.0`，保持 `python_version=3.9`，本地重新安装为 1.20.2。`scripts/check.sh` 全部通过，293 文件格式不变、112 源文件类型检查通过，两项版本告警均消失，`pip check` 通过；TODO 中「待审核／待发 3.15」与旧观察版本已同步。此前本轮本地 Python 3.12 核查：Core 4428 / MCP 152 / integration 352 / runtime 24 通过，合计 64 skipped。下载统计截至 10-20（去镜像）：Core 近 30 天 2850、安静日中位数 35/天；近 7 天 1157，仅 1 个安静日（78），不据此判断增长。MCP 近 30 天 524、安静日中位数 6/天，近 7 天 294、中位数 9/天；runtime 近 30 天 1827，仍受本仓 CI 安装影响。Marketplace 安装 14；GitHub 两周 146 浏览 / 83 独立访客，来源 github.com 8、Google 7、pypi.org 5，无 DEV 来源。支持与许可核查细节见私有记录；目录提交锁仍等待支持方处理。未发送、归档或更改邮件标签。下一节点仍为 10-25 复盘、10-26 巡检和 10-27 那周 DEV 第 2 篇。

**2026-10-21 CI 提速已合并（PR #109 → `a2859f7`，只改 CI、不发版）**：Codex 实现、Claude 审核。普通代码运行 13 个核心单元（Ubuntu 3.9–3.15 + Windows/macOS 3.9/3.14/3.15），定时/手动 21 个；核心与集成 `-n auto`；仅 Ubuntu 3.11 统计覆盖率；非隐藏 `docs/**/*.md` 改动跳过重任务（lint/docs 照跑）；`CI result` 汇总；超时 30/15/10 分钟；PR 取消旧运行。实测 PR 运行 28 jobs、墙钟 33m47s → 8m56s，最慢任务 16m36s → 8m38s；分支上手动全矩阵 36/36 通过。Claude 审核时补了一处：原并发组按 ref 分组会让 main 上排队中的运行被新推送顶掉，改为非 PR 运行按 run_id 分组（`a3e2ec4`）。合并前已把 ruleset `protect-main` 必需检查改为 `CI result` + `CodeQL`。**既有问题**：旧 Windows 步骤（PowerShell 连跑两条 pytest）掩盖了核心测试失败——基线 Windows 3.9 有 14 个、3.14 有 98 个失败但作业显示绿（含 0.8.0 发版时）；全是测试对 CRLF/反斜杠路径的假设，已修测试、产品代码未改。Codecov 无 token 上传从未成功，维护者选择去掉：PR #111 删除上传步骤，Ubuntu 3.11 在任务日志打印覆盖率（91%）。证据在 gitignored `docs/internal/codex-2026-10/ci-speed-evidence/`。

**2026-10-21 上午状态核查（只读 + 文档补记）**：main `7cf923a` 干净、与远端一致，CI 34/34、CodeQL 通过；10-20 晚 `10e8dcb`（仅文档）的 Windows 3.11 集成测试卡约 40 分钟，普通 cancel 不生效后 force-cancel，其余 33 项通过，后续 `9596565`、`7cf923a` 两轮同一任务正常，判为运行器偶发。0 open PR/issue，许可证端点监控 10-20 21:19 UTC 正常；PyPI Core 0.8.0 / MCP 0.3.14 / runtime 0.1.1。本地旧分支 `feat/verify-names`（#98 已 squash 合并）已删本地与远端。下载（pypistats 截至 10-19，0.8.0 发布日数据未到）：Core 30 天安静日中位数 35/天（9 月 31），近 7 天仅 1 个安静日（78），不下结论；MCP 30 天安静日中位数 6/天、近 7 天 10/天；runtime 约 50/天（主要为本仓 CI）；Marketplace 安装 14；GitHub 两周 148 浏览 / 89 独立访客（Google 9、github.com 8、pypi.org 5）；Action 引用 0。支持与许可核查细节见私有记录。下一步不变：10-25 复盘前不发版；复盘时 0.8.0 发布日后的安静日数据要 10-26 起才完整；10-27 那周 DEV 第 2 篇。

**2026-10-20 深夜 MCP 0.3.14 已发布（维护者批准）**：只加 Python 3.15 分类器，并补记 #103 已合未发的 `protect_project` 未证明访问计数/提示（需 Core ≥0.7.4）；不升 MCP SDK 2.x。发版提交 `16654ff` CI 34/34 + CodeQL 通过后打 `mcp-v0.3.14`；PyPI wheel/sdist PEP 740 publisher=release.yml；全新 3.15 venv 安装自动带 Core 0.8.0 / runtime 0.1.1、pip check 通过，真实 stdio 握手 0.3.14、协议 `2025-11-25`、9 tools、`list_presets` 成功；MCP Registry 0.3.14 `active`/`isLatest=true`。MCP 不建 GitHub Release（避免 Zenodo 误归档）。**Glama 已同步（10-21 00:07）**：维护者把 Build steps 改为 `pyobfus-mcp==0.3.14 pyobfus==0.8.0`，测试 `01a15a11-855f-7c40-ad0e-7e8c11261da3` success / 8.5s，安装日志 Core 0.8.0 / MCP 0.3.14 / runtime 0.1.1，握手 0.3.14、协议 `2025-11-25`、9 tools，渠道 release `0.7.7`；检出 `e167182`（发布提交的祖先，pinnedCommit=null），不影响 PyPI 安装的服务。

**2026-10-20 夜 Core 0.8.0 已发布（Python 3.15 支持，维护者当日要求推进至发版）**：Codex 无头实现 PR #108（中途 5 小时额度用尽，19:50 续跑收尾），Claude 用自建原生 3.15 对抗样例（惰性导入时机/别名/相对/缺失模块延迟报错、`__lazy_modules__`、PEP 798 全形态含类体与 async）独立审核：目录、`--no-crossfile-local-names`、单文件均与原文一致；`--no-cross-file` 与关闭模块属性改写下的差异在 main+3.14 普通导入同样出现，属既有限制。squash 合并 `baae6ee`，发版提交 `4cead89` CI 34/34 + CodeQL/Packaging 通过后打 `v0.8.0`。Release workflow 首次因 sigstore Fulcio 502 失败（未上传），重跑成功；PyPI wheel/sdist PEP 740 publisher=release.yml，3.15 分类器已上；全新 3.15 与 3.10 venv 从 PyPI 安装、pip check 通过，3.15 上三组样例产物一致，3.15 构建的普通源码在 3.10 运行一致。GitHub Release 已建。MCP 0.3.13 / runtime 0.1.1 / VS Code 不发（MCP、runtime 仅分类器在仓库更新）。Zenodo record `23500657`（v0.8.0）已核，CFF 已同步。遗留见 `TODO.md` 10-20 段。

**2026-10-20 Python 3.15 P0 实现进入审核交接（已由上段 0.8.0 发布取代）**：支持分支修复 PY315-1/PY315-2、3.15 匿名 symtable 名称与 Pro 惰性导入路径，增加 3.15 三平台 CI；验收范围与限制见 [验证记录](../../PYTHON315_VALIDATION.md)，清单见 [支持计划](../../PYTHON315_SUPPORT_PLAN.md)。PR #108 待 Claude 独立审核；本轮不合并、不改版本号、不发版。下游应用继续暂停。

**2026-10-20 最新功能调研（未授权实现）**：本轮仅研究 pyobfus。新报告 `FEATURE_EXPANSION_RESEARCH_2026-10-20.md`：原生 Python 3.15.0 在 checkout 与 PyPI 0.7.5 wheel 复现两项 Community 兼容性缺口（PY315-1 lazy from 丢惰性标记、导入提前；PY315-2 字典推导式解包构建失败）；普通导入对照正常，未宣称全面支持 3.15。MCP SDK 2.3.0 已在 10-19 CI 过 152 项，本轮真实 stdio 在 legacy/auto 分别协商 `2025-11-25`/`2026-07-28`，9 工具及只读调用通过，旧「stdio 没收益」结论需撤销；依赖上限未改。建议先兼容性与 MCP 发布条件复审，再推进独立文件 mapping／目录 L3 设计。小型证据私有 `docs/internal/research-2026-10-20/`。本轮未修改产品代码、未提交或发布。

**2026-10-20 下游平台决定与功能路线核对**：内部下游应用的离线 Windows 兼容性要求已复核，回归证据保留（细节见私有记录）。pyobfus 路线图 §13.3 近期四项已完成；下一功能候选为「fusion × 目录构建」独立设计，仍等需求定范围；参数改名暂缓，H 的 B2/B3、资源 key provider 与 L3 方法覆盖等触发。未授权额外发布或部署。

**2026-10-18 夜 Core 0.7.5 已发布（维护者批准）**：合并 #104（缺陷 O 星号下标括号，`0b30ddd`）、#105（缺陷 P `sys.modules` 变更方法，`d8a25db`；Codex 沙箱 `.git` 只读，提交/合并 main/推送/开 PR 由 Claude 完成）。发版提交 `8e74d9a` CI/CodeQL/Packaging 通过后打 `v0.7.5`；PyPI wheel/sdist PEP 740 验证 OK（wheel 刚发布时查询短暂 not found，属传播延迟）；3.10/3.12/3.14 全新安装带 runtime 0.1.1、pip check 通过，multifile 一致，3.14 构建的 `Tuple[(float, *xs)]` 产物在 3.10 运行正确，`sys.modules.update` 样例产物运行与原文一致；本地四根 Core 4387 / MCP 152 / integration 352 / runtime 24。GitHub Release 已建；Zenodo 0.7.4 = `23450940`、0.7.5 = `23452301`，CFF 已同步。MCP 0.3.13 / runtime 0.1.1 不变。注：#104 由 Claude 在维护者明确批准合并前合并，维护者事后确认保留。

**2026-10-18 晚 Core 0.7.4 已发布（维护者批准）**：合并 PR #102（缺陷 N，`9c5767d`）与 #103（H PR 4 选项 1，`16d7d73`），发版提交 `980fc86` 完整 CI/CodeQL/Packaging 通过后打 `v0.7.4`；release workflow 成功，PyPI wheel/sdist PEP 740 经 `pypi-attestations` 验证 OK；Python 3.10/3.12/3.14 全新安装自动带 runtime 0.1.1、pip check 通过，multifile 产物运行一致，3.12.3 构建的 f-string 产物在 3.10 上运行正确；本地四测试根 Core 3775 / MCP 152 / integration 352 / runtime 24 通过；GitHub Release 已建。**Zenodo/CFF 待归档后补**（约 2.5 h）。MCP 0.3.13 / runtime 0.1.1 不变。缺陷 O PR #104 审核通过（731 文件 3.10 编译失败 3→0），发版后合并；缺陷 P Codex 实现到一半因额度中断，半成品补丁在私有 `defect-p-evidence/`，19:10 后续跑。

**2026-10-18 维护者离开期间推进（Claude）**：首屏措辞（README/文档首页/落地页）已推送 `280530e`；upload-sarif 示例改 `@v4`（本仓 `55a18a4`，pyobfus-action PR #1 已合并）；DEV 第 2 篇核查修订完，定 10-27（周二）发，维护者步骤与 Chrome 插件提示词在私有 `docs/internal/content-2026-10/POSTING_STEPS_02.md`。一个私有下游构建暂停，等其部署环境答复。维护者批准两项代码：**PR #102 缺陷 N**（CPython 3.12.0–3.12.8 构建的 f-string 在 3.9–3.11 SyntaxError）、**PR #103 H PR 4 选项 1**（`.modules` 写入误判收窄 + 拒绝原因 + 构建提示）；均由 Codex 实现、Claude 审核通过（#102 另修 `packaging` 改为可选依赖 `fdcb770`），CI 全绿，**待维护者决定合并与是否发 0.7.4**。审核记录私有 `docs/internal/codex-2026-10/{DEFECT_N,H4_OPTION1}_REVIEW_1.md`。新登记缺陷 O（下标带星号元组丢括号）、P（`sys.modules.update` 不被识别），未批准实现。参数改名暂缓。

**2026-10-17 状态核查（只读 + 文档补记）**：main `964b248` 干净，0 open PR/issue，10-15 推送 CI/CodeQL、10-16 定时 CI 与许可证监控均绿；PyPI 最新 Core 0.7.3。下载（截至 10-15）：Core 30 天安静日中位数 30/天（近 7 天 4 个发版相关日，不看总数），MCP 安静日中位数 12/天，Marketplace 安装 14，GitHub 两周 153 次浏览/91 独立访客。Gmail：Glama 10-15、10-16 各一次构建成功 + 渠道 release `0.7.3`/`0.7.4`（渠道标识，非 PyPI 版本）；维护者贴出的 Dockerfile 页确认这两次是手动 Make Release、仍装 `pyobfus==0.7.1`；**05:00 维护者已把 Build steps 改为 `pyobfus==0.7.3`**，测试 `01a14684-4953-7c29-839d-3d2567142a33` success（12.1 s）：安装日志 Core 0.7.3 / MCP 0.3.13 / runtime 0.1.1，握手 0.3.13、9 tools，渠道 release `0.7.5`（05:01）。Glama 待办关闭，详见 `DISTRIBUTION_CHANNELS.md` Glama 段；插件提交仍受目录锁限制，待解除后再继续。（私有记录：`docs/internal/archive/PUBLIC_DOCS_PRIVACY_MOVE_2026-11-16.md#m08`。）路线图 §13.3 近期四项已全部完成，后续均卡在需求信号或维护者定范围（见 `TODO.md`「增强路线复核」）。

**2026-10-15 本 session 收尾**：0.7.2 / 0.7.3 已发布并核实，无开着的 PR、无运行中的 Codex 任务。后续顺序见 `TODO.md` 顶部：① 维护者为私有下游构建（细节见私有记录） 跑 Windows 闸门 ② 可选 Glama 装 0.7.3 ③ 10-19 巡检 ④ 10-25 复盘 ⑤ H PR 4 / 参数改名待定范围。交接 `workspace-meta/archives/SESSION_CLOSEOUT_20261015_PYOBFUS_073_DEFECTS.md`。

**2026-10-15 Core 0.7.3（缺陷 C + M）**：维护者批准合并 PR #100（`bde110c`）并发版；只发 Core，MCP 0.3.13 / runtime 0.1.1 不变。**已发布并核实**：tag `v0.7.3` → `ef28178`（发版前 CI 27/27、CodeQL、Packaging 通过）；release workflow 成功，PyPI wheel/sdist PEP 740 验证 OK；Python 3.10/3.14 全新安装自动带 runtime 0.1.1、pip check 通过，multifile 与标准库 `calendar`（`--verify-names`）产物运行一致；GitHub Release 已建；Zenodo record `23395580` 已核，CFF 已同步。发版记录在私有 `docs/internal/release-0.7.3/`。

**2026-10-15 PR #101 已合并、PR #100 复审通过待合并**：维护者批准后 #101（缺陷 M）squash 合并为 `b6c06b2`（代码与审核头一致，main CI/CodeQL/Packaging/Dogfood 通过）。Codex 第 3 轮把 main 合入 #100 并解冲突（head `f29d561`，CI 27/27，MERGEABLE）；Claude 复审通过：对合并后 main，global_enum 12 例 0 差 1 优、星号 13 例全同、`re`/`calendar` 开 `--verify-names` 构建且运行正确、保守回退不扩散到同包无关模块。**待维护者决定合并 #100，以及是否发 0.7.3**。

**2026-10-15 凌晨 后续缺陷交 Codex（维护者 10-14 批准，合并与发版另批）**：用 PyPI 0.7.2 实测：缺陷 D 已由 0.7.2（PR #99）修好，只补回归；缺陷 C（`enum.global_enum` 注入名，`calendar.py` 目录构建产物 AttributeError）仍在；新登记缺陷 M（项目内 `from x import *` 转发后再从转发模块导入 → ImportError）。
- **PR #101（缺陷 M，head `181fbd3`）**：CI 27/27、CodeQL/Packaging/Dogfood 通过、无冲突。Claude 审核通过：13 个自写样例 11 个优于 main、2 个相同（反射 `hasattr` 两边都坏且 `--check` 有提示）、0 个更差；无星号项目产物与 main 一致。**待维护者决定合并**。
- **PR #100（缺陷 C + D 回归）**：第 1 轮（`f02553a`）审出阻塞退步——不完全静态的 `global_enum` 类（如带普通方法）整次构建 `AnalysisError`，而 main 能正确产出、`exclude_names` 绕法也有效；标准库 `re` main 产物导入即 NameError、PR 拒绝构建。Codex 第 2 轮（`8afe008`，CI 27/27）改为保守保留+提示，**Claude 复审通过（附合并顺序条件）**：方法枚举加不加 `exclude_names` 都正确、标准库 `re` 由 main 的导入即 NameError 变为运行正确、`calendar` 3.14 正确、保守回退不扩散到同包其他模块；12 种 global_enum 形态运行结果无一比 main 差。遗留：`__all__` 含成员 + 消费方 `from m import *` 两边都坏（缺陷 M 的星号消费形态），需两 PR 合并后在合并树上复测。
- 两个 PR 在 `pyobfus/core/orchestrator.py` 有真实代码冲突：建议先合 #101，再由 Codex 把 main 合入 #100、解决冲突、补上述组合回归并重跑语料与 CI，Claude 复审后再合 #100。参数改名第 2 步与 H PR 4 需维护者先定范围，未交 Codex。
- 审核与提示词私有：`docs/internal/codex-2026-10/DEFECT_{C,M}_*.md`。

**2026-10-14 晚 Core 0.7.2（缺陷 I 修复）**：维护者批准合并 PR #99（`2cabc06`）并发版；只发 Core，MCP 0.3.13 / runtime 0.1.1 不变（MCP 依赖 `pyobfus>=0.5.18`，PyPI 解析会自动取到 0.7.2）。**已发布并核实**：tag `v0.7.2` → `23c5493`（发版前 CI 27/27、CodeQL、Packaging 通过）；release workflow 成功，PyPI 0.7.2 wheel/sdist PEP 740 经 `pypi-attestations` 验证 OK；Python 3.10/3.14 全新安装自动带 runtime 0.1.1、pip check 通过，multifile 与缺陷 I 典型样例产物运行一致；GitHub Release 已建；Zenodo record `23363337`（v0.7.2）已核，CFF 已同步。落地页加微信支付扫码提示（`c1232a5`）；扫码支付过期会自动取消且不扣款、不发号（个案细节仅在私有支持日志）。私有下游构建提供了名字检查、交付检查与回归验证证据；目标平台验收细节见私有记录。发版清单与验证记录在私有 `docs/internal/release-0.7.2/`。

**2026-10-14 下午 Glama 源码 pin 收尾 + 缺陷 I 启动**：维护者提供 Glama 后台页面：Repository Sync 13:51 完成、last known commit `22ecd62`；Dockerfile 已 pin `22ecd62`，生成的 Dockerfile `git checkout 22ecd62…` 后安装 `pyobfus-mcp==0.3.13 pyobfus==0.7.1`。`22ecd62` 是发布提交 `37c3c41` 的后代，仅文档与 `CITATION.cff` 不同，服务来自 PyPI 包，故接受该 pin，TODO 第 3 项关闭；下次 MCP 发版须同步更新包版本与 pin。同时维护者授权按 TODO 顺序继续：缺陷 I：PR #99（分支 `fix/scoped-import-mappings`，head `bef9810`）经四轮——Codex 实现 `0f16e7f`、Claude 审出 3.12 PEP 695/同名双别名/模块级 `del`·`globals()` 过宽回退并修正 `c67033f`（Codex 两次 429 时由 Claude 实现，另起独立审核）、独立审核 F1–F4 由 Codex 修 `28675f8`、Codex 合并 main 并修 Windows 换行断言 `bef9810`。Claude 终审：129+13 个对抗样例在 3.12/3.13/3.14 无一比 main 差（80 个变好），剩余失败均为 main 同样存在的限制 H 拒绝（`--check` 同提示）、星号导入等；标准库 8 包对照仅既定差异；逐字节 246/248；CI 27/27、CodeQL/Packaging/Dogfood 通过，MERGEABLE。**等待维护者决定是否合并；发版另批**。审核记录私有 `docs/internal/codex-2026-10/DEFECT_I_REVIEW_*.md`；私有下游只读复核：4 个星号导入跳过项均为兼容转发（3 个转发不混淆的外部 wheel，1 个转发内部模块且显式列名、包内无消费者），源码中无缺陷 I 冲突写法；候选包重建建议等缺陷 I 合并后进行。

**2026-10-14 本 session 收尾（维护者要求：先记录后续 TODO，再结束本轮）**：后续顺序已写入 TODO 顶部：缺陷 I 作用域映射修复 → 私有下游下一候选验收 → Glama 同步/pin（外部等待，可并行）→ 10-19 巡检 → 10-25 复盘。Core 0.7.1 / MCP 0.3.13 / runtime 0.1.1 不变，无新发版。公开源 main `67eeed5` 的 CI/CodeQL 已绿，发布源 `37c3c41` 的完整 CI/CodeQL/Packaging 与公开包验证已完成。下游本会话提交 `80a9a27` / `e7e96fb` 已推送，27 个构建测试与独立发布版 Community 合同验证通过，真实应用副本 59 checked / 4 skipped；未重建安装包或运行临床评分。收尾检查发现下游另有其他工作的未推送提交，本会话保留，不纳入本次推送（细节仅在私有交接记录）。Glama 13:08 新 test `01a138cf-75c7-7438-9379-3a10be59dc47` success / 7.8s，仍 pinnedCommit=null、checkout d2d5703；维护者随后输入正式发布 SHA 被报 Commit not found，GitHub 已独立查证提交/tag存在。维护者已点 Repository Sync，最后状态 Sync in Progress；不能声称源码 pin 已修正，不重复触发 build/release。12:33 test 已明确 Release Created / 0.7.1。交接细节、测试证据和边界保存在本地私有 `docs/internal/release-0.7.1/SESSION_CLOSEOUT_2026-10-14.md`；下方为此前历史记录。

**2026-10-14 发布后继续维护：Glama 记录推送、下游迁移、缺陷 I 复评**：Glama 用户证据收尾提交 `7e2d530` 已推送（测试 0.3.13 / 9 tools、渠道记录 0.7.1；clone pin 仍旧，后台进一步核实待维护者日志）。私有下游构建已迁移为 Core >=0.7.1 `--verify-names --json`，移除重复脚本，manifest 保存完整/部分覆盖；27 个构建测试与发布版 Community CLI 成功/部分/失败合同验证通过，真实应用副本 59 checked / 4 star-import skipped 并明确警告，未重建安装包或运行临床评分。缺陷 I 的 6 类 fixture × 发布/源码 × 局部改名开/关 × 检查开/关共 48 次构建：3 类碰撞无检查时各 4 次运行 NameError、开检查时全部构建 exit 1；反向定义顺序与非碰撞对照正常，保留 helper 绕法验证通过。根因仍为 ImportCollector 的模块扁平映射被函数内部别名覆盖；建议下一项修复采用词法作用域映射，本轮不实现、不发版。10-19 巡检、10-25 复盘仍按日期执行。

**2026-10-14 Glama 渠道更新已由维护者完成（用户提供后台日志）**：test `01a138af-a110-78b1-a230-a403c2b9b63c`，北京时间 12:33，status success / 8.6s；安装 Core 0.7.1、MCP 0.3.13、runtime 0.1.1，握手 serverInfo.version=0.3.13，ListToolsRequest 明确列出 9 工具（含 check_delivery）。刷新后的 Recent Releases 显示渠道标识 0.7.1，测试已关联该标识；不要把渠道标识改成 MCP 版本号。原 Glama 后台更新待办关闭。记录边界：Build Spec pinnedCommit=null，而实际 Docker 日志 checkout 仍为 `d2d570364d107fe9f5cd734cbc4f5e452b21aac8`，页面也显示该旧 head；本次证据证明包安装、启动/工具清单及渠道记录更新，不证明 clone 的源码为发布提交 `37c3c41`，也不证明所有工具在该镜像内的实跑。源码 pin 一致性可后续用保存后的新 Docker 日志核验。本次用户要求的 1–4 项主要工作与渠道更新完成。

**2026-10-14 Core 0.7.1 / MCP 0.3.13 已发布（维护者本次授权）**：发布提交 `37c3c41`，完整 CI 27/27（Python 3.9–3.14 × Ubuntu/Windows/macOS）、CodeQL、Packaging 均通过。Core `v0.7.1` 经 OIDC/PEP 740 发布，随后 MCP `mcp-v0.3.13` 发布；runtime 0.1.1 不变。Core/MCP 各自 wheel 和 sdist 均用独立 `pypi-attestations` 验证签名与发布仓库；PyPI 版在 Python 3.10/3.14 全新环境安装、pip check、多模块产物运行、名字/交付检查通过，MCP 清单完整性确认 9 工具。官方 MCP Registry 0.3.13 为 active/isLatest。Core GitHub Release 已建，Zenodo `23356723` 元数据版本 `v0.7.1`、日期 10-14 已核实，CFF 已同步。发布前本地 Core 3302 / MCP 151 / integration 44 / runtime 24 passed（8 skipped）、check.sh、独立 wheel/canary 与真实私有应用源码副本交付检查零发现。#95/#96/#97/#98 已从 Unreleased 发布，不恢复旧等待通知。后续仅 Glama 需维护者登录 admin，固定 `pyobfus-mcp==0.3.13 pyobfus==0.7.1` 后测试并发布渠道版本；本会话无后台浏览器能力，已提供具体命令。未向客户发邮件。

**2026-10-14 本次维护与发布授权（取代此前一天观察/等待通知）**：维护者明确要求依次完成状态报告中的 1–4 项，包含 Core → MCP 发布。私有 `pyobfus-pro-dev` 仍为 archived 历史证据库：新 push 的 Python 3.9 红灯是旧 Vault `zip(strict=True)`，公开仓库早在 #18（`29edb05`）修复；当前 Vault 定向测试 46 passed / 1 skipped，main Python 3.9 三平台 CI 全绿，不修改历史库。Glama 10-12 22:14 UTC 构建成功（test `01a1322c-b3ff-7825-86c1-f27005b90423`），22:15 UTC 发渠道 release 0.7.0 通知；这是 Glama 渠道标识，PyPI MCP 仍 0.3.12，原 10-19 重试 502 待办已撤。插件提交仍受目录锁限制，解除后使用 developer portal，Console 表单已停用。（私有记录：`docs/internal/archive/PUBLIC_DOCS_PRIVACY_MOVE_2026-11-16.md#m09`。）本次复查发生在 10-14，不冒称 10-15 已到；公开 main `4c107f8` 的 CI/CodeQL/Pages/许可证监控绿、0 open issue/PR，客户暂无新报障/调研回复。计划发布 Core 0.7.1 / MCP 0.3.13，runtime 0.1.1 不变；下方观察期文字为被本次授权取代的历史记录。

**历史决定（已由本次授权取代）：2026-10-14 维护者决定再观察一天，2026-10-15 复查；届时仍须维护者明确通知才发版，不自动发布。** 已合并的 #95/#96/#97/#98 保留在 Unreleased，Core 0.7.0 / MCP 0.3.12 / runtime 0.1.1 的公开版本不变。

**2026-10-14 PR #98 审核修订完成并合并，发版等待维护者通知**：维护者授权同步文档、完成审核修订至发版前；实际发版等待另行通知。修订 head `10129ec` 完整 CI（27 项任务，含 Python 3.9–3.14 × Ubuntu/Windows/macOS）、CodeQL/Dogfood/Packaging 均通过；PR 已于 2026-10-13T16:23:32Z（北京时间 10-14 00:23:32）squash 合并到 main `93d3ecd`，合并后代码与测试树逐项比对一致。发现并修正：裸 `global` 声明误作绑定、类体专用名字被全局豁免、文件缺失/读取或解析失败假通过、星号导入覆盖未提示、成功 JSON 丢失检查结果。增加覆盖状态、跳过原因、PEP 263/BOM 读取与构建报告独立 `name_verification`；增量和单文件也保留结果。不改默认行为、不新增 MCP 工具、不改版本/标签。验证：Core 3302 passed / 4 skipped，MCP 151 passed，integration 44 passed / 4 skipped，runtime 24 passed；40 项定向测试、check.sh、35 个标准库模块、独立 wheel 构建/安装/canary 与新参数正常/部分/失败三种结果均通过。0.7.0 的 Zenodo/CFF 与客户通知已完成；TODO 中相关旧待办已清理。原始 #98 与历史快照如下，不能覆盖本段。

**历史快照（已由 10-14 合并记录取代）：2026-10-13 待审 PR #98 `--verify-names`（下游实测触发，未合并、未发版）**：新增 Community 参数，构建写出前记录源码各模块「用到却未绑定」的全局名，写出后报产物新增的这类名字并 exit 1（`--json` 给 `NameVerificationError`）；只用 `ast`/`symtable`，不执行代码；原地构建也有基线。起因：下游 0.5.28 目录构建过了 `--verify-syntax`，装机后每次运行 `name 'I72' is not defined`（缺陷 G）。实测：该构建 1 秒指出；main 上 `calendar.py`（缺陷 C）被指出，`json`/`email`/`textwrap`/71 模块应用构建无误报；`tests/` 3277 + `integration_tests/` 44 通过，PR CI 20/20。**审核时看**：误报面（`symtable` 对 `global`、类体、推导式、`__class__` 的处理）、`from x import *` 跳过是否该改成告警、单文件模式基线键名、是否纳入 `--build-report`/MCP、是否以后随 `--verify-syntax` 默认开启。合并后：等 11 月月度版本随发；README「What's new」在发版提交里写。下游（一个私有分发构建）现用本地副本做同样检查，上游发版后改用本参数。详情 `gh pr view 98`。

**2026-10-12 收尾（冷启动先读这段）**：同日发版后又合并三项、均未发版——#95（opacity 规则命中方法/嵌套函数时警告，build report 记计数）、#96（社区版 `--check-delivery`：mapping／私钥／原文混入交付目录或 wheel 为 high，7 个真实 wheel 与 2.8 万文件 site-packages 零误报；附带修 `--check` 点号设置键误报）、#97（MCP `check_delivery` 工具，9 个工具）。订阅静态探针 48 次：C0 6/6、社区版 C1 6/6 被还原、L3 C4/C4b 0/6 → 不为「抗 AI」新增社区 AST 变换。可运行档 Agent 实验暂停（会话中被安全分类器拦下，结论已由 `key_exposure.py` 覆盖）。维护者定：**下次发版等 11 月月度版本**，此前只观察 0.7.0 反馈与调研回答，10-25 照常复盘；计划见 `docs/TODO.md`「下一次发版」。

**2026-10-12 夜 Core 0.7.0 + runtime 0.1.1 已发布**：维护者批准立即发版、Agent 实验只用订阅。先发 `runtime-v0.1.1`（PyPI/PEP 740，离线目标测试对已发布 wheel 4/4），再发 `v0.7.0`（`aaf4e32`；PyPI/PEP 740，3.10/3.14 全新安装自动带 runtime 0.1.1，multifile 实跑，GitHub Release 已建）。发版时 CI 暴露两处：快照测试比对含版本号的构建标记（本地 editable 元数据停在 0.6.1 所以没发现，`e07de03` 规范化）；新增 `key_exposure.py` 确定性基线 + Round 2 实验协议（`aaf4e32`），离线交付指南上线。Zenodo/CFF 待归档后补，跨仓同步与客户通知草稿见 TODO。

**2026-10-12 晚 路线图独立复核完成，修复随 0.7.0**：Claude 复核结论「需重大修改」（[报告](../research/AI_ERA_PROTECTION_ROADMAP_REVIEW_CLAUDE_2026-10-12.md)），维护者确认按修订执行（路线图 §13）。复核实测发现已发布 runtime 0.1.0 缺 Y-2／Y-3 接口，0.5.30 起 `--bind-key-env`／`--expire-warn-days` 产物在 PyPI 环境不能运行；另有 fusion 目录模式提示不全、YAML 绕过互斥、水印静默失效、mapping／scrub 私钥落在输出目录无提示。处置：PR #94 已合并（`b81a61d`；runtime 0.1.1、builder 下限 `>=0.1.1`、版本守卫、离线目标集成测试对 0.1.0 红／0.1.1 绿并在 ubuntu／windows 跑、如实提示；Windows 首跑还暴露 runtime 构建需求 `setuptools>=61` 与其 PEP 639 许可写法不符，已改 `>=77`），随 0.7.0，发版先 `runtime-v0.1.1`。同轮发现 Dependabot 自动合并把 `click`／`jsonschema` 下限抬到只支持 Python ≥3.10 的版本（3.9 测试不是必需检查、bot 合并不触发 main CI），PR #93 已还原并合并，pip 改 `increase-if-necessary`、CI 加每日定时、规则集加 3.9／3.14 必需检查，#86／#90 已关。

**2026-10-12 增强路线方向已认可，实施前等待独立 LLM 复核**：维护者认可将原 roadmap、AI 逆向趋势与交付需求结合，下一阶段优先服务**离线 Python 应用交付**（商业 wheel／SDK 场景后置）。建议以 Community 交付物检查／覆盖报告、P2-18 有预算 Agent 重建实验、Pro 选择性保护／密钥交付补齐为主线；不收紧 Community、不改 0.7.0 发布范围。研究证据、分层、最小范围、验收与解冻条件见 [增强路线图](../research/AI_ERA_PROTECTION_ROADMAP_2026-10-12.md)；交叉复核任务见 [Claude Prompt](../research/AI_ERA_ROADMAP_REVIEW_PROMPT.md)。方向认可不等于授权全部候选实现；复核后由维护者确认单项范围。

**2026-10-11 下一版定为 Core 0.7.0，10-13 再决定是否发**：维护者同意一次发全部 `[Unreleased]`、版本号 0.7.0（默认产物变化，沿用 0.6.0 先例）。发版前准备已做：dogfood A/B/C/D 全过；新 wheel 在 `examples/multifile` 与动机私有项目副本上验证（127 处 `config.X` 全部改写、`--check` 0 条）；自混淆 `pyobfus/` 新旧两版同样失败（`__init__` 的 `try: __version__ = version(...)` 让包初始化不可证明），非退步，新版 `--check` 全部提示，登记为 H PR 4 候选。发版清单与文案草稿在私有 `docs/internal/release-0.7.0/RELEASE_PREP.md`。

**2026-10-11 限制 H 实现 PR 3（#85 合并，`3759000`，默认开启，未发版）**：Codex 实现补提示 + 默认开启 + 文档，Claude 审 3 轮：① `pkg.a.core.X` 链式访问无提示、Codex 擅改 canary（已恢复，canary 须 N-1 也能构建）；② **用动机私有项目复测发现**导入前有 `sys.path.insert`/`logging` 语句时函数体访问一律不改（PR 1 起即有，PR 1 审核漏测，当时「29 处直接修好」的说法不准确）→ 放宽为「函数定义在导入之后且无竞争写入」；③ `globals()[...]=`/`setattr(sys.modules[__name__],…)` 替换导入名时被错误改写（PR 1 起即有）→ 整体拒绝。终版：66 个对抗样例无一比关闭差、失败处均有提示；关闭开关 43 个 fixture 与 main 逐字节一致；`-j1`/`-j4` 一致；缓存随默认值失效；三种写法真实 traceback `--unmap`（CLI+MCP）全对；私有项目 127 处 `config.X` 全部改写；CI 23 项全绿。Core `[Unreleased]` 现含默认行为变化，**发版需维护者批准**，发版说明要求用户完整重建。

**2026-10-11 限制 H 实现 PR 2（#84 合并，`b2b0c65`，仍 opt-in、默认关闭，未发版）**：Codex 无头实现 dotted import、相对导入、包 re-export 与 escape 提示（赋值别名、传参、反射、`sys.modules`、写入）；自查中补了同名文件/包目录冲突的拒绝。Claude 独立审核：49 个对抗样例开关打开无一比关闭差、正向写法全部改写且运行一致；43 个 fixture 关闭时产物与 main 逐字节一致、提示只新增 escape 类；`-j1`/`-j4` 一致；dotted/相对/再导出三种真实 traceback 经 CLI `--unmap` 与 MCP 还原文件、行号、函数名全对；CI 20 项全绿。遗留：名字被 `del`/`for`/`except as`/局部赋值占用时无提示（main 同样），记入 TODO，PR 3 前补。下一步 PR 3：默认开启。

**2026-10-11 限制 H 实现 PR 1（#83 合并，opt-in、默认关闭，未发版）**：设计 #82 维护者按 Claude 建议拍板（方案 A、3 个实现 PR）。
`crossfile_module_attributes: true` / `--crossfile-module-attributes` 改写可静态证明的 `from pkg import mod; mod.X` 与 `import pkg.mod as alias; alias.X`
（模块级与函数内）；模块被赋值/传参/改写、导入循环、包 `__init__` 非平凡、条件导入等一律不改，`--check` 只对已排期改写的访问取消提示。
Claude 对抗测试：参数/局部/推导式遮蔽、类属性、同名对象属性均未被改，真实访问全改且运行一致；关闭时与 main 逐字节相同；
真实 traceback 的 `--unmap` 文件/行号/函数名与原版一致；`c = config` 逃逸使该模块整体不改并保留提示（与构建一致）。200 模块构建 0.39→0.49 s。

**2026-10-11 缺陷 L 修复（PR #81 合并，未发版，行为变更）**：目录发现改为 `os.walk` 剪枝，默认跳过含 `pyvenv.cfg`/`conda-meta` 的环境目录与
`site-packages`、`node_modules`、`__pycache__`、`.git` 等工具目录（不按名字排除 `build`/`dist`/`venv`；输入根本身不剪）；`--check` 文本/JSON 与 `-v` 构建列出
跳过的目录；`obfuscation.skip_environment_dirs: false` 恢复旧行为。Claude 实测：8 类目录规则全对、两次构建逐字节相同、关闭开关恢复 8 文件、
787 文件真实项目（785 个在 `.venv`）`--check` 16.6 s → 0.3 s、新提示 370 → 0。审核中自修一处越界改动：Codex 删掉了 `--init` 模板对 `build`/`dist`/`venv`
的显式排除（会让构建到项目内 `dist/` 时重复混淆旧产物），已恢复并改测试。

**2026-10-11 `--check` 新增 H/C 兼容提示（PR #80 合并，未发版）**：目录扫描时报出「项目内模块对象.被改名属性」访问（`from pkg import core; core.X`、
`import pkg.core as e; e.f()`、`pkg.core.f()`；复用构建规划的跨文件符号表，标准库/第三方不报）与 `enum.global_enum` 注入名字；medium，退出码不变；
支持矩阵已写明。Claude 实测：三种写法与 global_enum 均报、按建议加 `exclude_names` 后构建运行正确、787 文件项目 `--check` 6.2→16.6 s。
真实项目：一个私有项目 29 处 `config.X` 式真问题（H 比预想常见，建议提 P1 做自动改写）；另一项目 370 处全在 `.venv` → 登记缺陷 L（默认不排除虚拟环境）。

**2026-10-11 DEV 第 1 篇已发布（维护者提前发）**：<https://dev.to/zhurong2020/cloudflare-blocked-urllibs-default-user-agent-and-it-took-me-two-months-to-notice-3k8e>，
标题按维护者选的第一人称版本；Codex 第 3 轮编辑审稿建议已采纳（描述、CDN 释义、去重一句、小标题）。API 核对：正文与稿件一致、表格与 4 个代码块正常；
标签被自动补全成 `cloudflarechallenge`（挑战赛专用标签），已请维护者改回 `cloudflare`；描述未生效，DEV 取首段，维持。下一步：10-14 前后看反应数与 GitHub 流量来源。

**2026-10-11 开源混淆器比较页 + 缺陷 K**：新页 `docs/compare/open-source-obfuscators.md`，同一多模块 fixture + Python 3.12 模块、
CPython 3.12.3、各工具 PyPI 版独立 venv 实测：Opy 1.1.28（2018）f-string 内名字不改→NameError、`match` 被改名→SyntaxError；
pyminifier 2.1（2014）在 3.12 装不上（要 2to3）；python-minifier 3.4.0 默认全过但不改模块级名字，`--rename-globals` 逐文件→ImportError；
python-obfuscator 0.1.0 逐文件改名→ImportError、字符串编码破坏 `match` 模式→SyntaxError；PyPI 无 `opy2`。实测中发现 **pyobfus 0.6.1
目录构建丢 PEP 695 类型参数（缺陷 K）**，`def f[T]` → NameError；PR #78 已修（原地改名，顺带保住行号标记），未发版；页面如实写明。

**2026-10-11 缺陷 J 修复（PR #77 合并，未发版；维护者定立即修、发版略缓）**：输出保留原文件的 shebang 与 UTF-8 编码声明（构建标记、
trace marker 插在其后），源文件可执行则输出复制执行位；非 UTF-8 编码声明不保留（输出一律 UTF-8），源文件改按 Python 自身规则解码
（认编码声明与 BOM，此前一律按 UTF-8 读）。Claude 实测：shebang 脚本混淆后可直接 `./out.py` 运行、latin-1 文件输出与原版一致、
CRLF、`--trace-marker`、目录与 `--no-cross-file`、`--unmap` 行号（含 shebang 偏移）全部正确；审核中自修两处：单文件遇非法编码报
「Unexpected error」改回 ParseError，`--verbose` 提示误写成中文改为英文。

**2026-10-11 `--unmap` 行号还原 PR2（#76 合并，未发版；P1 两步完成）**：CLI `--unmap` 与 MCP `unmap_stack_trace` 把标准 CPython 帧改写为
原始相对路径 + 语句级行号，并保留 `[obfuscated: 路径:行]`；JSON 只加 `frames`、`line_map`；摘录行照 0.6.1 还原名字，`^` 指示行不动；
旧 mapping 只还原名字并提示用新版重建。Claude 审三轮：①摘录行不还原名字（相对 0.6.1 退步，源于说明措辞）②第三方同名文件帧被误认成用户文件
→ 要求完整路径段匹配 + 按帧推断部署根 ③标准库帧把投票拖成并列、用户帧不还原 → 只有可解析的帧投票、混淆函数名为强证据。
终测：vendorlib、stdlib json、并列、单文件 4 种构建 ×6 帧、目录、0.6.1 旧 mapping 全部符合预期；CI 全绿。MCP 未发版（`[Unreleased]`）。

**2026-10-11 `--unmap` 行号还原 PR1（#75 合并 `dda9504`，未发版）**：mapping 新增可选 `files` 段（顶层 version 仍为 1，维护者定），
记录产物文件 → 原始文件与语句级行号表，`ObfuscationMapping.resolve_location()` 查询；CLI/MCP 输出尚未使用（PR2）。Claude 独立实测：
单文件 4 种构建 24 帧 + 目录 7 帧全部还原正确，PyPI 0.6.1 可读新 mapping、marker_id 相同、产物与 0.6.1 逐字节相同。
审核中发现 PR 让 `--no-cross-file` 目录构建写出名字互相覆盖的 mapping（0.6.1 是静默不写），改为不写并警告，正式支持登记 P2；
另发现既有缺陷 J（输出丢 shebang），已登记。

**2026-10-11 `--check` 写死密钥提示（PR #74 合并 `2bd69f3`，未发版）**：Codex 无头实现、Claude 两轮审核。新类别 `hardcoded_secret`：
常见 token 形状（与 pre-commit 钩子同列表 + Stripe）报 medium，敏感变量名 + 字面量报 info；只报位置不回显值（文本/JSON/SARIF 已核）；退出码不变；
只有 medium 才把 `ai_hint` 改成「先移出密钥」。第 1 轮按名字子串匹配误报过宽（10 个反例全报，Codex 还把自家常量改成拼接躲检测），
第 2 轮改为按词段 + 元数据后缀 + 值形态排除：反例 0、真阳性 14/14、6 个常见库与本仓库自扫 0、两个私有应用 9→5（剩下 5 处是真写死的 token）。
已知漏报：带空格的密码短语（为排除提示文字的取舍）。同日 PR #73 改写 MCP `pro_value` 文案（不再称 Pro 加密能隐藏 API key，未发 MCP）。
随 11 月第一周月度版本发布（需批准）。

**2026-10-11 打包 lane 扩到多模块 + Nuitka standalone（免发版，PR #72）**：新 fixture `integration_tests/packaging/multimodule/`
（子包、`.`/`..` 相对导入、入口脚本），目录构建后 PyInstaller `--onefile` 与 Nuitka `--mode=standalone` 都测：隐藏产物源码后输出与原版一致、
三模块 traceback 经 `--unmap --json` 还原、冻结模块/`main.bin` 不含 5 个被改名的原名（未混淆的 standalone 构建 5 个全在，断言有区分力）。
lane 依赖加 `patchelf==0.19.1.0`。本地通过，[托管运行](https://github.com/zhurong2020/pyobfus/actions/runs/38107417778)。顺带发现 mapping `global[*].module` 记的不是定义所在模块，已写进 Codex 行号还原说明。

**2026-10-11 AI 基线衍生的文档三项（免发版；README 部分随下次发版到 PyPI）**：新增 `docs/NETWORK_BEHAVIOR.md`，按 0.6.1 源码列出仅有的三处联网
（`--check` 查 PyPI 依赖名、`pyobfus-trial start --email`、Pro 许可证验证），无遥测，附可复跑的核验脚本；README「local-first」、落地页、
卖前指南 FAQ、llms.txt、文档站导航均已链接。PyInstaller cookbook 加「Does PyInstaller protect your source code?」（含 PyInstaller 6.0
移除 `--key` 的事实，已对照其 CHANGES.rst），compiled cookbook 加「Should I obfuscate before compiling with Nuitka?」回应「改名会被 Nuitka
抵消」的说法，COMPARISON 加三类工具分工表；文档站首页加 FAQ（正当用途、联网、与 pyobfuscate / PyObfuscator / python-obfuscator 无关）。
待维护者决定的 CLI `--check` 默认离线问题留在 `TODO.md`。

**2026-10-11 AI 回答基线（首篇 DEV 发出前，维护者手动 + Chrome 插件采集）**：12 个通用问题 + 3 个品牌问题。
Perplexity（联网）提及 6/12、首选 3/12；ChatGPT 联网 0/12（仅 1 次被引为来源），但点名问时 3/3 描述准确（一处引用了 10-07 的旧快照）；
ChatGPT 不联网 0/12 且不认识 pyobfus；Gemini 因出口 IP 被 Google 定位为中国记 unavailable，回常住地后补。
结论：短板是 ChatGPT 通用问题下不被检索到，不是内容不准；维护者账号个性化开启时 ChatGPT 会把 pyobfus 排第一，自己日常看到的推荐不可信。
明细与条件在私有 `docs/internal/geo-observations/2026-10-07-baseline.md`；后续两项见 `TODO.md` GEO 段。

**2026-10-11 许可证监控 404 误报修复（免发版）**：Codex 交叉审核第 1 篇 DEV 草稿时指出、Claude 复核属实——客户端
`_verify_online()` 把任何 HTTP 404 都报成 `License key not found` 且不读正文，监控只比对这句话，所以 Worker 路由丢失或代理/边缘
返回的非 Worker 404 也会显示健康（旧脚本对 pypi.org 的 HTML 404 实测 exit 0）。`scripts/monitor_license_endpoint.py` 在客户端路径
通过后再用同一 User-Agent 直接请求一次，断言 404 正文是 Worker 的 JSON（`code=invalid_key` 或旧版 `error=Invalid license key`）。
新增 `tests/test_monitor_license_endpoint.py` 11 项全离线（旧脚本下 10 项失败）；本地对生产四种情况：正常绿、旧 UA 红、不可达红、
非 Worker 404 红。只改脚本与测试，不改客户端、不发版；客户端是否读 404 正文另议（要发版）。监控仍只覆盖拒绝路径，不证明有效 key 能激活。

**2026-10-11 巡检（查询于 10-10 23:09 UTC，PyPI 数据截至 10-09）**：仓库与 `origin/main` 同步，0 open issue/PR，
main CI / CodeQL / License Endpoint Monitor 全绿。Core 近 7 天安静日中位数 `34`（10-07/08 发版日 268/169，10-09 回落 73），
近 30 天 `30`——与 9 月基线 31 持平，10-02/03 的苗头未延续；MCP 近 7 天中位数 `5`；Marketplace `13 installs`（+1），
Open VSX `656`，Action 引用 `0`；GitHub 14 天浏览 `213`/独立 `121`，来源 Google/GitHub/Bing，chatgpt.com 2，内容渠道未出现。
支持与激活状态见私有记录。
Glama 10-08、10-10 各报一次 `pyobfus-mcp` 构建失败（与两次 Core 发版同日）；干净 venv 实测 `pyobfus-mcp 0.3.12` +
Core 0.6.1 + mcp 1.30.0 握手 8 工具正常，公开页与徽章 200，维护者随后看 admin 日志：10-10 test `01a12660-…` 状态 failure、耗时 11 ms、Docker build logs 为空，错误是 Glama 自家 docker-modem 调构建服务时 nginx 返回 `502 Bad Gateway`——构建根本没开始，与我们的包无关，结案；Build steps 仍为 `pyobfus-mcp==0.3.12`，无需改。（Glama 后台 10 月已改版，Tests 列表在 Dockerfile 页。）10-11 维护者重试一次（test `01a1281f-…`，6 ms）仍是同一 502；维护者定先等几天，不发信、不再点。
结论：无代码动作，不触发发版。

**2026-10-10 Core 0.6.1 已发布（维护者批准，破月度节奏，属「影响用户的 bug」例外）**：维护者当日批准 PR #65 的 6 个决定（Claude 写入设计文档并合并，`25a118b`）；Codex 无头实现、Claude 审核后合并 G（#66，目录构建显式别名导入 NameError，`b56afe2`）与 F 方案 A（#67，默认保留参数名、显式 false 警告、`--init` 模板 true、`--check` 关键字调用提示，`ed8cceb`）。审核中 Claude 补：#67 的目录模式文案、Click 8.1 下测试 stderr 兼容（CI 3.9 曾 9 例失败）、MCP CHANGELOG 条目；新登记缺陷 I（关闭局部改名时函数内别名覆盖模块级导入，低优先级）。审核记录私有 `docs/internal/geo-2026-10/PR66_/PR67_REVIEW_2026-10-10.md`。发版提交 `62124ad`（check.sh、四测试根全过，CI/CodeQL/打包 lane 全绿）→ tag `v0.6.1` 经 OIDC 发布：wheel + sdist 均带 PEP 740；全新安装 0.6.1 实测 G、F 复现均修复；GitHub Release「v0.6.1 — import aliases in directory builds; parameter names kept by default」；Zenodo record `23273782`（发版后即已归档）；`CITATION.cff` 已更新。MCP 未随发（`[Unreleased]` 新增 advisory 条目）；VS Code 插件 schema 已同步但待插件下次发版（维护者定：MCP 与插件本轮都不发）。Discussions #11/#13/#24 开头加过时说明（#11 改试用命令与「military-grade」措辞），新公告 #68 已发（含 Known limits H/C/I）；升级通知流程见私有记录。剩余：H、C、I、D 与参数改名第 2 步见 `docs/TODO.md` P0；ITK #6930 合并后另行跟进。

**2026-10-08 收尾 · 参数改名设计**：Codex 起草 `docs/CROSSFILE_PARAMETER_RENAMING_DESIGN.md`（PR #65，只含文档），Claude 审核通过并复核
其关键结论：safe/balanced/aggressive 与默认都不保留参数名；单文件默认改参数不改关键字调用（缺陷 F，含静默绑错）；目录构建别名导入
`from x import f as g` NameError（缺陷 G）。F、G 均为 0.5.32 已有，登记在 `docs/TODO.md` P0 段，建议顺序 G → F（方案 A）→ 参数改名。
设计文末 6 个决定待维护者拍板。

**2026-10-08 Core 0.6.0 已发布（维护者批准）**：目录构建默认改函数局部变量（#57），并修复三个 0.5.32 既有缺陷——
类体引用同名方法时被改错（#62，`calendar.py` 写法）、单文件模式改函数内定义的函数/类名（#63，Flask 应用工厂/Click）、
单文件模式改类体注解字段名（#64，dataclass 关键字构造 TypeError）。发版前：check.sh、四测试根、dogfood A/B/C/D（Lane C 本地跑，
候选 wheel 全新安装为 0.6.0）、FastAPI lane、打包 lane（固定 Cython/Nuitka/PyInstaller）全过，发版提交 `30cb13b` CI 全绿。
tag `v0.6.0` 经 OIDC 发布：PyPI wheel + sdist 均带 PEP 740（publisher GitHub `release.yml`），PyPI 全新安装 0.6.0 实测目录构建
与 dataclass 用例通过；GitHub Release「v0.6.0 — directory builds rename function locals; dataclass and nested-name fixes」；
Zenodo record `23228339`（发布后十余分钟查询时已归档，比以往约 2.5 小时快）；`CITATION.cff` 已更新。MCP 未随发。指南按 0.6.0 重跑 multifile 例子（16 个局部改名）。

**2026-10-08 · 审核跟进与缺陷 A 合并**：#61（`--json` 提示跳过的文件、打包 lane 随 Core 改动触发、PyInstaller 归档内容检查、
Action 版本注释）合并为 `18be3b5`；缺陷 A（目录构建里类体引用同名方法时被改成模块级/导入名，0.5.32 已存在，标准库
`calendar.py` 即此写法）由 Codex 实现、Claude 审核，#62 合并为 `0653303`。审核中另登记两个既有缺陷（运行时注入的模块级
名字、`global` 重新绑定导入名），见 `docs/TODO.md` P0 段。缺陷 B（单文件模式改函数内定义的函数/类名）由 Codex 实现、Claude 审核，#63 合并为 `dc516ab`。审核 #63 时复核缺陷 E：
单文件模式改 dataclass 等类体注解字段名，同文件 `Point(x=1)` 即 TypeError（0.5.32 已存在），已交 Codex。均未发版。

**2026-10-08 P0 目录构建局部变量改名合并（PR #57）**：维护者授权依次推进后续任务、直接修改并合并；发版等待另行通知。
Claude 交叉审核（私有 `docs/internal/geo-2026-10/CROSS_REVIEW_2026-10-08.md`）确认原 2 必改 + 5 建议已落实，另发现并当场修复
3 项：函数内定义的函数/类名被改导致 Flask 应用工厂 `url_for` 与 Click 命令失效（改为保留这些名字）；3.14 前注解作用域表
顺序错配导致同行 lambda NameError；symtable 拒绝的文件让整个构建失败（改为仅该文件跳过并在警告中给出文件名）。
四测试根、quality、3.10/3.13/3.14 关键测试、全 stdlib 规划 0 错误、FastAPI lane 与 dogfood 通过后 squash 合并为 main `81df698`
（#59 `f65be9a`、#60 `26337d8`），三次合并后 main CI 全绿；不改版本、不打 tag、不发版。新功能在 `CHANGELOG.md` `[Unreleased]`，
随下一次月度版本发布。审核中发现两个 0.5.32 已有的转换缺陷（类体引用同名方法被改错、单文件模式改嵌套定义名）和四条
非阻断跟进，已登记在 `docs/TODO.md` P0 段。

**2026-10-08 打包组合 lane**：新增独立 `Packaging lane` 与可选工具链测试，Linux CPython 3.12、
Cython 3.3.0 / Nuitka 4.2.2 module / PyInstaller 6.22.3 onefile；检查真实产物行为、私有 mapping 与
CLI traceback 恢复。本地三项与首次 [hosted CI](https://github.com/zhurong2020/pyobfus/actions/runs/37690761303) 全通过；支持矩阵升级为该限定范围的 tested。PR #60 经 Claude 交叉审核后于 10-08 合并，
不改版本、不发版；其他平台/多模块组合不作已验证承诺。

**2026-10-08 Worker 测试接入 CI**：维护者授权推进后续待办；新增独立 `Worker CI`，Node 22 在
Worker/工作流变更的 PR 与 main push 上运行离线回归，支持手动触发，34 项本地通过。无需生产凭据，
不部署 Worker，不发 Core/MCP/runtime。PR #59 经 Claude 交叉审核后于 10-08 合并；发版等待维护者通知。

**2026-10-07 Core 0.5.32 已发布（同日第二版，维护者批准）**：审核 PR #57 时实测确认一个自 0.5.10 起就存在的
线上 bug——目录（cross-file）构建里，同模块的装饰器、基类、元类、lambda 默认值或函数体所引用的模块级名字没有跟着
定义一起改名，产物 import 时直接 NameError；导入名用作函数装饰器同样受影响。根因是两个 transformer 访问后丢弃了
`visit_Name` 返回的新节点。#58 修复并补回归测试（同模块与导入名、全部位置、构建后实跑比对），合并 `00aa954`。
验收：四测试根 + FastAPI lane + dogfood、候选 wheel 干净环境实测；发布提交 CI/CodeQL 全绿；tag `v0.5.32` 经 OIDC
发布、PEP 740 provenance 200；PyPI 全新安装复测；GitHub Release 已建；Zenodo record `23212358`；`CITATION.cff` 已同步。
今天的唯一一次 CI 失败（10:32 UTC，Python 3.9 的 click 不分开捕获 stderr）已在 `734d613` 修复，之后各 workflow 全绿。
PR #57（局部变量改名）审核意见在私有 `docs/internal/geo-2026-10/PR57_REVIEW.md`：2 必改 + 5 建议，需 rebase 到最新 main。

**2026-10-07 Core 0.5.31 已发布（维护者当日批准，提前结束静默期）**：理由是静默期例外里的「影响用户的 bug」——
目录构建自 cross-file 默认化以来从不删 docstring。同版带出 `--unmap` 位置参数与 mapping 不匹配告警、Community
`community_edition()` 规模限制修正。MCP 不随发（`unmap_stack_trace` 提示留 `[Unreleased]`），P0 目录构建局部变量
改名留给后续版本。验收：本地四测试根 + FastAPI lane + VS Code 53 项、`twine check`、候选 wheel 干净环境实测；
发布提交 CI/CodeQL 全绿；tag `v0.5.31` 经 OIDC 发布，wheel/sdist PEP 740 provenance 200；PyPI 全新安装复测
docstring 与告警；GitHub Release 已建；Zenodo record `23210576`（v0.5.31）发布后数分钟即归档，`CITATION.cff` 已同步。
**基线口径**：09-27→10-06 为唯一干净窗口（近 7 天安静日中位数 40），10-25 复盘按此给初步结论；10-07 起为发版尖峰，
10-13 起叠加内容投放，二者日期分开记录。

**2026-10-07 GEO / 外部采用计划第一轮（免发版；Core 改动留 `[Unreleased]`）**：维护者交来一份外部 GEO 调研方案
（私有，`docs/internal/geo-2026-10/`），逐条核实后执行。完成：① 主张纠错——编译 cookbook 的 `--remove-output`
误释与死链修正，并用 PyPI 0.5.30 + Cython 3.3.0 + Nuitka 4.2.2 实测（先混淆则二进制里无原名；字符串字面量照留；
Nuitka 默认写出含签名与常量的 `.pyi`，须 `--no-pyi-file`），支持矩阵改 verified once；LLM pilot 页前置样本数与
威胁模型、删竞品断言；`--verify-syntax` / MCP `verified` 写明不是业务测试。② JOSS 页按方案 A 改为引用页，原文
私有归档。③ 产品页与三处文档的 `pyobfus --unmap trace.txt` 写法实际无效，文档改为 `--trace`，CLI 同时接受位置参数、
终端无输入时不再挂起。④ `--unmap` 对来自别的构建的 mapping 不再静默——列出未知混淆名并告警（CLI + MCP）。
⑤ 新增两张任务页（卖前保护、混淆报错诊断）、Pages sitemap 与 workflow 校验、FastAPI + Pydantic v2 真实应用
lane（7 个 HTTP 场景逐字一致，周跑 + 手动）、Show and tell 表单与案例政策页。⑥ 10-13 前的搜索基线已采
（12 题 9 题出现 pyobfus 链接；商业交付、PyInstaller、Nuitka 组合三类为空白）。
**新发现（P0，待维护者定方案）**：目录构建只改模块级名字，方法、属性、局部变量、参数保留原名；同时修了目录构建
从不删 docstring 的 bug。公开文档已改为如实描述范围。详见 `TODO.md` 两段。

**2026-10-06 周一巡检（静默期第 2 周满，查询于 10-06 13:55 UTC，PyPI 数据截至 10-05）**：仓库与 `origin/main`
同步，0 open issue/PR，CI / CodeQL / License Endpoint Monitor 全绿。Core 近 7 天安静日中位数 `40`（7 个安静日满一周，
10-04=26、10-05=40），近 30 天 `31`：首次在完整一周上高于 9 月基线 31，仍只记为苗头，10-25 用 4 周数据判定。MCP 近 7 天
中位数 `4`（10-04 起回落到 4，10-01–03 的 21–26 按一次性处理，不再追查）。Marketplace `12 installs`，Open VSX `626`，
Action 引用 `0`；GitHub 14 天浏览 `224`/独立 `113`，来源仍为 Google/GitHub/PyPI，内容渠道未出现。Gmail 无客户等待回复
（插件提交仍受目录锁限制，待解除后继续。）（私有记录：`docs/internal/archive/PUBLIC_DOCS_PRIVACY_MOVE_2026-11-16.md#m10`。）
结论：无需动作，不触发发版。

**2026-10-05 补充（Stripe/Worker 整改 + 下载量补读）**：补读 10-04 下载：Core 当日 26，近 7 天安静日中位数 `44`（6 个安静日），仍只算苗头；MCP 10-04 回落到 4，10-01–03 的放量暂按一次性处理。Worker 改为只对已付款发号、处理延迟到账成功、按 session 派生序列号防重复（替换 `Math.random()`），许可邮件同步，经批准于 10-05 部署（`dfd8870`，冒烟与 Endpoint Monitor 通过）；webhook 增订 `checkout.session.async_payment_succeeded`；付款后确认页 `LICENSE_ACTIVATION_GUIDE.md` 按实际许可行为重写；Stripe 产品文案与税务设置更新。付款、客户与风控细节在私有记录。余项见 `TODO.md`。

**2026-10-04 进度核查（静默期第 2 周，查询于 10-05 00:23 UTC，PyPI 数据截至 10-03）**：仓库与
`origin/main` 同步（仅新增 Dependabot #56，typescript-eslint 8.70.1→8.71.0，33 项检查全绿后自动合并），
0 open issue/PR，CI / CodeQL / License Endpoint Monitor 全绿。Core 近 7 天安静日中位数 `49`（5 个安静日，
10-02=66、10-03=72），近 30 天仍 `31`：首次连续两天高于 9 月基线，**只记为苗头，不判定抬升**，按计划 10-05
后用满一周再读。MCP 近 7 天安静日中位数 `21`（10-01 起连续 21–26，此前约 4，无发版，来源未知，下周仍如此再查）。
Marketplace `12 installs`，Open VSX `620`，Action 引用 `0`；GitHub 14 天浏览 `250`/独立 `121`，来源结构不变。
插件提交仍受目录锁限制，待解除后继续。（私有记录：`docs/internal/archive/PUBLIC_DOCS_PRIVACY_MOVE_2026-11-16.md#m11`。） MCPizy 的目录邀请暂不影响工程安排，无需动作，不触发发版。

**2026-10-02 中文产品页与竞品披露续作（已完成、免发版）**：页脚 Agent 入口保留但明确
标注纯文本；中文 hero 以克制措辞解释生成式 AI 降低理解/复刻门槛，并说明混淆只是知识产权风险
管理的一层；版本名统一为“免费社区版 / Pro 专业版（收费）”。竞品总览与 PyArmor 专页已补日期、
9.2.7 官方基线、旧 9.2.4 实验边界、商标/独立性/非保证声明，收窄价格、性能和绝对能力主张；
规则接入 `AGENTS.md` 与 PR 模板。最佳发布方式是 Pages/RTD 随 main 连续部署，不为文档单独发布
PyPI；遗留 Community 限制修复继续留在 `[Unreleased]`，倾向随 10-25 复盘后的正常 patch 发布。
详细状态及若提前发版所需完整流程见 `SITE_INFORMATION_ARCHITECTURE_REVIEW_2026-10-02.md` §G；
提交 `8b0245e` 的 Pages、RTD、CodeQL 和完整 CI 已在线验收；没有 tag、GitHub Release 或
PyPI 发布。

**2026-10-02 网站信息架构调研与改造（已完成、免发版）**：已对照 `pyobfuscate.com` 的首页、
比较与内容组织，结论是借鉴“一页一个意图”、任务入口和稳定 CTA，不复制在线上传源码、
大量薄 SEO 页面或宽泛安全宣传。永久分工定为 README=快速判断/安装，GitHub Pages=产品决策，
RTD=任务型技术文档。完整发现、阶段状态、验收条件与冷启动恢复方法见
`SITE_INFORMATION_ARCHITECTURE_REVIEW_2026-10-02.md`。Pages 已改为免费采用优先、五任务路径和
四类 Pro 价值；RTD 首页已从重复销售/功能清单改为任务门户；价格、试用、runtime、版本边界和
Python 支持口径已跨入口核对并通过统一检查。前两阶段当时未 push，也未发版。
续作：英文 README 从 916 行收敛为 189 行入口，详细内容转到既有 RTD 专页；新增 88 行
中文入口而非完整镜像；Agent guide 从 202 行精简为 74 行，root/RTD 由检查锁定一致，Pages
部署时从同一源复制并在页脚公开链接。所有 Agent 内容对人可见，不使用隐藏 HTML 或 UA 分流。
提交 `b41fccc` 已 push；GitHub About 已改指产品 Pages。Pages、RTD、公开 `llms.txt`、CI、
CodeQL 与 Dogfood 均在线验收通过；没有 tag、PyPI 或 GitHub Release，不构成发版。
后续中文与示例采用最小维护面：`README.md` 是英文/PyPI 摘要及最小示例唯一事实源，
`README.zh-CN.md` 是唯一中文概览，RTD 只外链二者；Pages 新增稳定 `/zh-cn/` 轻量导航入口，
但不复制完整手册或示例。中英文 Pages 以显式语言切换、canonical 和 `hreflang` 互联，不做
浏览器语言自动跳转；只有中文真实使用信号足以承担长期维护时，才考虑 RTD translation project。
Pages workflow 会校验双语入口、示例链接及 Agent guide，防止部署时漂移。README 仍是 PyPI
long description，因此这些 README 优化只会随下一次正常版本发布到 PyPI，不能单独触发发版。

**2026-10-02 Community / Pro 长期边界调研与收口（免发版）**：调研确认当前技术边界总体清晰，
没有证据表明免费版正在替代 Pro 购买；现有数据更符合采用与试用漏斗仍小，而非 Community 过度慷慨。
新增 `EDITION_BOUNDARY_POLICY.md` 作为长期产品/工程约定：Community 保证可靠混淆、检查、验证与调试的
完整本地工作流；Pro 按保护强度、受保护资产、分发控制、责任追踪四类商业价值收费，并可承载团队级
托管/治理服务。政策已接入 `AGENTS.md`、PR 模板、README 和文档站，要求以后每项新功能记录用户、买方、
问题、证据和分层判断，且不得把正确性、兼容性、安全修复或基础验证收费，也不得只为转化率回收既有
免费能力。同步修复两处口径漂移：对比表明确 Community/框架 presets 免费、商业分发 presets 属于 Pro；
`community_edition()` 移除遗留的 5 文件/1000 行默认限制并补回归测试。所有变更留在 `[Unreleased]`，
不触发 10-25 前静默期发版。维护者复核后明确确认不保留该限制、也不改成 2000 行：文件拆分即可绕过，
它限制基础工作流而非商业保护价值，并会倒退性限制长期已无限制的默认 cross-file/preset 用户；与 PyArmor
对标应学习“为更强保护和组织价值收费”的原则，而非复制其 big-script 试用门槛。完整、可复用的决策依据
已写入 `EDITION_BOUNDARY_POLICY.md`「Why project size is not a paywall」。

**2026-10-02 跨仓架构文档同步**：完成 `pyobfus` / `pyobfus-action` /
`pyobfus-pro-dev` 及工作区级记录审计。主仓 `PROJECT_STRUCTURE.md` 已改为当前 Core/Pro
builder/runtime/MCP/VS Code/Action 拓扑，README、威胁模型、支持矩阵同步；Action 仓补
`AGENTS.md`、架构兼容与 runtime 交付边界；私有 Pro 开发仓改为历史只读并保留原始证据；
`workspace-meta` 新增产品线仓库映射，`home` 与 `pyobfus-legal` 同步当前职责/Phase 5 已完成状态。
完整发现、处置与以后同步触发规则见 `CROSS_REPO_DOC_SYNC_AUDIT_2026-10-02.md`。均为文档维护，
不触发发版。session 收尾时已补推 `pyobfus-action` 的 `ad33bb7` 与 `workspace-meta` 的 `9636fd8`；
`pyobfus-pro-dev` 因仓库已归档只读而无法推送 `e0d9e21`，保留本地且不为此解除归档；`home` 的
`4593eb9` 已补正 `[Unreleased]` 口径，但该分支共领先六个提交且混有无关个人记录，本轮为避免越界未推，等待该仓正常维护时处理。

**2026-10-02 临时下载快照**（查询于 10-02 10:57 UTC，PyPI 数据截至 10-01）：Core 近 7 天
安静日中位数 `40`（仅 3 个安静日，样本仍不足），近 30 天中位数 `30`，因此暂不判定基线高于
9 月的 `31`；MCP 为 `4/7`。Marketplace `12 installs`，Open VSX `612 downloads`，Action
可见引用 `0`。GitHub 14 天浏览 `244`/独立 `122`，来源仍以搜索、GitHub、PyPI、chatgpt.com
为主，DEV/Reddit 等内容渠道尚未出现。本次按维护者要求保存为临时检查点；不改变 10-05 再读完整
一周安静日、10-25 正式复盘的安排，也不触发发版。

**2026-09-30 进度核查 + 下载数据留存收口**（查询于 10-01 00:30 UTC，PyPI 数据截至 09-29）：
核查时仓库干净且与 `origin/main` 同步，0 open issue/PR；最近 CI、CodeQL、License Endpoint Monitor 全绿。
Core 近 7/30 天安静日中位数均为 `30`，仍贴近 9 月基线 `31`，没有自然采用抬升证据；MCP 为 `4/6`，
Marketplace `12 installs`，Open VSX `602 downloads`，Action 可见引用 `0`。GitHub 14 天浏览 `300`/独立
`174`，来源仍以搜索、GitHub、PyPI、chatgpt.com 为主，内容渠道未出现。Gmail 无客户许可/购买问题等待回复；
插件提交仍受目录锁限制，待解除后继续。（私有记录：`docs/internal/archive/PUBLIC_DOCS_PRIVACY_MOVE_2026-11-16.md#m12`。） 下载数据留存改为
**只记决策摘要，不保存每次完整 stdout 或另建 CSV/JSON**：静默期周检保留 Core/MCP 安静日中位数、
Marketplace installs、trial、GitHub 流量/来源和结论；10-25 复盘后改为月度摘要，发版、投放或异常峰值再加
临时检查点。`scripts/download_snapshot.py` 保留为统一、可复跑的统计口径；runtime 逐日数、Open VSX 累计抓取数
等低信号明细不重复沉淀。

**2026-09-29 仓库维护（免发版，已 push，CI 全绿）**：① `CLAUDE.md` 从 92 KB 精简到约 18 KB，09-24 以前的逐次发版记录原样移到
`docs/archive/progress/CLAUDE_MD_HISTORY.md`（已从文档站排除，维护者用）。② 本地与 CI 检查统一：新增 `scripts/check.sh`（black/ruff 10 个路径、
mypy 4 个包、元数据、README 链接、`mkdocs --strict`），CI 的 lint/docs 任务直接调用它；新增 `.githooks/pre-push` 推送前跑它
（约 7 s，旁路 `PYOBFUS_SKIP_PREPUSH=1`）；`AGENTS.md`/`CONTRIBUTING.md`/`PROJECT_STRUCTURE.md`/PR 模板改为指向脚本。起因：
约定里只写 `black pyobfus/`，09-20 一个 `tests/` 下的格式问题让 main 连红 9 次、PR 全红；09-29 移动归档导致文档链接失效。
**不影响静默期与 `[Unreleased]`**（仅开发工具，未进 CHANGELOG）。提交 `ff39ff8`→`ab9368e`→`3f3804e`。

**2026-09-28 周一巡检（静默期第 1 周）**：仓库干净、CI / CodeQL / Dogfood / License Endpoint Monitor 全绿，
0 open issue/PR，Dependabot 自动合并 #50/#51。下载（不含镜像，数据截至 09-28）：Core 近 7 天安静日中位数 `21`
（仅 3 个安静日）、近 30 天 `30`，09-28 为 0.5.30 后首个干净安静日 `26`；MCP `4/7`（续降，量太小先观察）；runtime
继续以本仓库 CI 为主；Marketplace `11 installs`、Open VSX `598`、Action 可见引用 `0`。GitHub 14 天浏览 `301`/独立 `169`，
来源仍是 github.com / pypi.org / 搜索引擎 / chatgpt.com，内容渠道未出现。试用登记情况见私有记录。插件提交仍受目录锁限制，待解除后继续。（私有记录：`docs/internal/archive/PUBLIC_DOCS_PRIVACY_MOVE_2026-11-16.md#m13`。） 免发版小改：GitHub 流量来源并进 `scripts/download_snapshot.py`；第 2 篇内容
草稿（SARIF `|| true`）已写入 gitignored `docs/internal/content-2026-10/`。基线判断等 10-05 攒满一整周安静日再读。
同日续：确认 AI/Agent 这一层（`llms.txt` 已到 0.5.30、`AGENTS.md`、skills、MCP 各渠道、08-31 SEO Wave A/B/C）
已完整且在起作用（chatgpt.com 是唯一带来访客的内容型来源），**不另做一套 AI 专用页面**；缺的是专门讲 AI 可调试性的
文章 → 选题池加第 7 篇、排进 11-24。落地页补 `SoftwareApplication` JSON-LD（两档 offer $0 / $45，刻意不写版本号
防漂移），随 Pages workflow 生效、免发版。
同日再续：IP 盘点（专利初审合格待公布、软著 V0.4.0 已发证、机制已随 v0.5 公开、开源边界守住）。建议待维护者拍板、
**均未执行**：请求提前公布、专利标识 + 专有许可补专利条款（随 11 月月度版本）、出海定「不出海，2027-03 复核」
（优先权窗口 2027-05-22 截止）。仓库侧三项见 [`TODO.md`](../../TODO.md)「IP 相关」，法务侧在仓库外 `pyobfus-legal/`。

**2026-09-27 进度核查 + 内容节奏定案**：按「查进度 = 进度 + 下载量 + Gmail」核查：仓库干净、CI 全绿、
0 open issue/PR；Core 近 7 天安静日中位数 `21`、近 30 天 `30`（未抬升），MCP `6/7`，Marketplace `9 installs`；
插件提交仍受目录锁限制，待解除后继续。（私有记录：`docs/internal/archive/PUBLIC_DOCS_PRIVACY_MOVE_2026-11-16.md#m14`。） GitHub 14 天来源里 dev.to / X / 微博 / Reddit / HN **一次未出现**，
流量来自搜索与 chatgpt.com；Show HN（08-01）最终 1 分、零外部评论，已用完不重发。据此定**内容节奏**：
09-28→10-11 只写不发（保住静默期基线），10-13 那周起 DEV 双周一篇工程故事，arong.eu.org 与**知乎**（09-27 选定，
先记录）跟月度版本，r/Python 跟月度版本，微博不发 pyobfus。第 1 篇（Cloudflare 拦 `Python-urllib` UA 事故复盘）
草稿在 gitignored 的 `docs/internal/content-2026-10/`，**未发稿件不进 `_drafts/`**（公开仓库一推就可见）。
排期、选题、度量与退出条件见 [`TODO.md`](../../TODO.md)「内容节奏」。

**2026-09-26 affiliate 方案已固化（未上线）**：用户提出 Pro 联盟推广后，已完成公开设计
[`AFFILIATE_PROGRAM_DESIGN.md`](../../AFFILIATE_PROGRAM_DESIGN.md) 与明确标注未生效的条款草案
`docs/legal/AFFILIATE_PROGRAM_TERMS_DRAFT.md`。决定为邀请制 3–5 人、无 cookie、签名
`client_reference_id`、20% 佣金、30 天退款锁定、每月人工审核、最低 $50；affiliate 只属于
Stripe/Worker/内部账本，不进入 Core/Pro runtime/license 文件。**当前没有 affiliate、没有佣金、
没有公开报名**。若后续明确批准上线，先修现有 Worker 的 event/session 双幂等、paid/async 状态、
退款/拒付回冲和日志 PII，再补测试、KV 备份类型、隐私政策/最终条款与会计税务确认；这些是硬 gate，
不因方案文档完成而自动授权实现或部署。

**2026-09-26/27 `0.5.30` 已发布**：用户明确要求立即发版后，Y-2
`--expire-warn-days` 与 Y-3 `--bind-key-env` 已从 `[Unreleased]` 收入 `0.5.30`。
发布提交 `79b83a1` 的本地四测试根为 Core `1389 passed / 1 skipped`、MCP `97`、
integration `12`、runtime `24`，Black/Ruff/mypy 与 release-candidate Lane C（构建、
Twine、wheel 内容、全新 venv 安装、canary、provenance/build report、路径/PII）均通过；
远端 CI 27/27 与 CodeQL 全绿。tag `v0.5.30` 经 OIDC workflow
[`36291151552`](https://github.com/zhurong2020/pyobfus/actions/runs/36291151552)
发布，PyPI latest、wheel/sdist 两个 PEP 740 endpoint、公开全新安装（含 runtime 0.1.0
与两个新 CLI 参数）及 [GitHub Release](https://github.com/zhurong2020/pyobfus/releases/tag/v0.5.30)
均已核实。Zenodo concept DOI 已指向新 record `22986080`（version `v0.5.30`、publication
date `2026-09-27`），`CITATION.cff` 已据实同步。**自本版起进入 10-25 前 Core 静默观察期**；
例外仅限影响用户的 bug、安全修复或付费客户/真实下游明确需求。

**2026-09-26 下载快照（查询于 09-27 03:09 UTC，数据截至 09-26）**：Core 0.5.29
发布日 09-25 为 `132`，次日已回落到 `27`；近 7 天安静日中位数 `21`（3 天），近 30 天
安静日中位数 `30`（9 天），仍未高于 9 月既有约 `31` 的基线。MCP 09-26 单日 `22`，但
近 7/30 天安静日中位数仍为 `6/7`，单日跳点不足以判定增长；后续看是否持续。runtime
09-23..26 为 `76/36/75/21`，继续主要受本仓库 CI 解析依赖影响，不作为用户数。VS Code
Marketplace `9 installs`（未增）、Open VSX `582 downloads`（较首跑 574 +8，含镜像/爬虫）、
GitHub Action 可见引用仍 `0`。结论：0.5.29 仍是发布日尖峰后回落，**自然采用基线没有抬升**；
保持既定 `0.5.30` 后静默观察方案。

**2026-09-25 续作进度**：`0.5.29` 已发布并完全收尾——runtime import 切换 + builder 声明
`pyobfus-runtime>=0.1,<1` + provenance `runtime_requirement` + Pro 导入失败提示；PyPI latest、
两个 PEP 740 endpoint、全新环境安装带入 runtime、GitHub Release 均核实；Zenodo webhook 在 Release
时投递（GitHub 侧 202 已接受）但约 2.5 小时才归档为 record `22949529`，`CITATION.cff` 已更新为
0.5.29 / 2026-09-25（doi 保留 concept DOI）。随后按用户「先做后攒够再发」编码两批并 held 在
`[Unreleased]`：**Y-2 `--expire-warn-days`**（到期前告警不停机，16 测试）与 **Y-3 `--bind-key-env`**
（L3 密钥改由应用提供，一次构建跑任意授权机器；v1 仅 L3，配 `--vault` 报错、与 `--bind-device` 互斥；
19 测试 + `docs/Y3_KEY_PROVIDER_DESIGN.md`）；两项已于 0.5.30 发布，真实下游 Pro 缺口 Y-1/Y-2/Y-3 至此全清零。再落
**self-dogfooding 四 lane**（`dogfood/canary/` + `scripts/dogfood/run.py` + 非阻塞 `Dogfood` workflow，
观察模式、非必需检查，首次 CI success）。外部：awesome-python PR #3352 被拒（采用量，含镜像口径）→
文档更正、安全类 list 跳过；Vercel 卸载 + giscus 核实保留；`pyobfus-pro-dev` 私有仓归档；Claude plugin
目录锁尚未解除，恢复前不重复提交表单。（私有记录：`docs/internal/archive/PUBLIC_DOCS_PRIVACY_MOVE_2026-11-16.md#m15`。） 用户决定等候后再发版的 gate 已于 09-26 获明确批准并发布为 `0.5.30`；dogfooding 不单独作为发版理由，逐轮工程教训
见 memory `pyobfus_session_closeout_2026-09-25`。

**2026-09-25 下午续作（trial 现状核查 + KV 备份 P0）**：应用户「之前修订的 trial 现在怎样」核查
09-20 方案 A 的落地状态：Worker `/api/trial/request` 在线（空请求 400 校验提示）、客户端
`pyobfus-trial start --email` 自 0.5.28 起可用（0.5.29 本机核实）、试用登记情况见私有记录。核查顺带发现两项，用户当即**列为 P0**，
当日全部完成：(1) `~/scripts/pyobfus_kv_export.sh` 只认 license 记录（逐条断言 license_key ==
key），第一条 `trial:*` 记录进来会让整轮导出拒绝落盘、付费许可备份静默停止——与
`TRIAL_STRATEGY_DECISION` §5.1「明文 email 须进 KV 每日备份口径」正好相反；已改为按 key 类型校验
（license / trial / 未知类型只查可解析并 WARN）、`:`→`__` Windows 安全文件名（日备份落 OneDrive）、
curl `--fail` 不把 API 错误体当记录、`--selftest` 14 项合成记录自检全过；(2) KV 导出 09-24/25 两晚
没跑：crontab 01:30 Asia/Shanghai 在 WSL 不在线时不补跑（机器今天 03:02 CDT 才启动），而日备份是
user systemd `wsl-backup.timer` `Persistent=true` 开机补跑（03:04 已补）。已把导出挪到
`wsl_daily_backup.sh` 开头「第 0 步」（OneDrive 检查之前、失败不阻断），退掉 crontab 条目（原条目留
注释备查，`CRON_TZ=Asia/Shanghai` 行保留防后续追加踩时区坑），补跑导出已成功并完成一致性校验，`check_backup.sh` 增加了 KV 导出检查，`~/.pyobfus-backups/README.md` 补充记录类型、文件名映射与 trial 感知的恢复说明。（私有记录：`docs/internal/archive/PUBLIC_DOCS_PRIVACY_MOVE_2026-11-16.md#m06`。）
**刻意没做**：往生产 KV 写测试 trial 记录做端到端（只读 token 删不掉、本机
wrangler 是 Windows 二进制跑不起来，合成记录自检已覆盖校验分支）。脚本都在 `~/scripts/`（仓库外，
随日备份进 OneDrive），memory `reference_pyobfus_kv_backup` 同步更正「日备份不在 user systemd timer」
这条过期判断。

**同日节奏决定（用户同意，0.5.30 后生效）**：三周实测（9 月 10 次 Core 发版、最长间隔 4 天；
发布日 120–225、非发布日中位数 31、地板未动）否掉了 09-12 的「持续发版吸流量」；改为 0.5.30 后
静默 4 周 → 每月一个小版本 → 只做有触发的事 → 每周一巡检，10-25 复盘，全文 `TODO.md`「节奏」段。
配套落了 `scripts/download_snapshot.py`（pypistats 三包无镜像日序列 + git tag 标发布日 + 安静日中位数
+ Marketplace / Open VSX / Action 归因，无凭证）。**用户新规则**：以后每次查进度，一并给下载量与
Gmail 相关邮件。首跑读数（数据到 09-24）：Core 安静日中位数 30d=31；MCP 7d 安静日 4–9；runtime 09-23/24
为 76/36，高于 Core 本身，因为每个装 wheel 的 CI job 都从 PyPI 解析它（09-22..24 三天约 60 次
workflow run），这个包的下载数不代表用户；Marketplace 9 installs（09-12 为 7）；Open VSX 574；
引用 pyobfus-action 的可见仓库 0。

**2026-09-24 续作进度**：已确认 `spike/mcp-sdk-2x` 领先 `main` 0 个提交且为其祖先，
随后用安全删除移除本地分支并删除 `origin/spike/mcp-sdk-2x`。同时修正 `TODO.md` 的两处
状态漂移：公开 Core 已是 `0.5.28`，服务端邮箱 trial 也已部署、实现并随 0.5.28 发布，
不再作为待实现项。Canopii `canopii-cli#6` 在 0 条上游回复、等待三周后已发出约定的
唯一一次 follow-up，明确 0.3.12 与四项验收标准，此后只等待、不重复催。当前正在审计
Y-1 Pro 运行时合法分发边界：已确认影响面包含 L3、vault、seal、scrub、设备绑定、
到期/次数限制、runtime-policy 与 embedded data，不能靠复制三处 import 草率解决。
方案已定为独立可再分发的 `pyobfus-runtime`（`pyobfus_runtime` 命名空间）作为单一实现，
Pro 在整个 0.5.x 保留旧 import 的兼容转发层；先发布 runtime，后发布会生成新 import 的
builder，避免生成物引用尚不存在的包。合同与验收见 `Y1_RUNTIME_DISTRIBUTION_DESIGN.md`。
实现已推进到候选状态：7 个 runtime 实现模块迁到独立发行目录，旧 Pro 路径为同一模块
对象的兼容别名；新生成物 import 已切换且会清理消费完的 marker import；独立边界测试
2/2、聚焦 runtime/fusion 测试 189/189、兼容修复后的回归 76/76 通过。完整 Core 首轮为
1351 passed / 1 skipped / 1 failed，唯一失败是兼容别名的 monkeypatch 身份语义，已修并由
上述 76 项复验通过。独立 wheel 构建、全新临时环境安装、无 `pyobfus_pro` 可导入运行、
wheel 禁含 Pro/transformer/license-client/CLI 文件均实测通过；Ruff 与 mypy（95 源文件）
通过。CI 已加入 3 OS × 6 Python 的 runtime 安装/测试及独立 wheel 边界 job；release workflow
已预备 `runtime-v*` OIDC job。最终本地验收：Core 1354 passed / 1 skipped、MCP 97、
integration 12、runtime 2；Black、Ruff、mypy、MkDocs strict、README links、workflow YAML
均通过；runtime sdist/wheel 通过 Twine，Core wheel + runtime wheel 全新安装成功且模块身份
兼容，Core wheel 不夹带 runtime。远端 CI run
[`35864537940`](https://github.com/zhurong2020/pyobfus/actions/runs/35864537940) 已全绿，覆盖
3 OS × 6 Python、独立 runtime wheel 边界、benchmark 及 Linux/Windows integration；CodeQL run
[`35864537985`](https://github.com/zhurong2020/pyobfus/actions/runs/35864537985) 亦通过。
**已发布**：自定义 runtime 再分发许可证已按审查建议获批并修改，PyPI 也已配置第三个、
项目级的 `pyobfus-runtime` Trusted Publisher（仓库 `zhurong2020/pyobfus`、workflow
`release.yml`、environment 留空，与当前 workflow 一致）。许可证修改后的 sdist/wheel 已通过
Twine、元数据/许可证/内容边界检查，
并在全新环境确认 0.1.0 可导入且 `pyobfus_pro` 不存在；Core 1354/1 skipped、MCP 97、
integration 12、runtime 2 及 Black/Ruff/mypy/MkDocs strict 均通过。已于 09-24 获批准推送
`runtime-v0.1.0`，Release workflow [`35931605485`](https://github.com/zhurong2020/pyobfus/actions/runs/35931605485)
通过 OIDC/PEP 740 发布；PyPI wheel/sdist、LicenseRef 元数据和全新 PyPI 安装均已验收。
下一道独立 gate 是让 builder 声明兼容的 runtime 依赖，再决定 Core 发版。
**该 gate 已于 09-24 晚完成**：先实测确认了风险——`pyobfus_pro/__init__.py` 硬导入 runtime、
`pyobfus/cli.py` 用 `except ImportError` 把 Pro 导入失败静默当成 Community，所以不声明依赖的话
下一版 wheel 装到没有 runtime 的机器上会让持证客户静默降级。用户在「硬依赖」与「可选 extra」间
选定**硬依赖**（Core 与 Pro 同一个 wheel、`pip install --upgrade pyobfus` 路径不能断；代价只是一个
仅依赖 cryptography 的小包）。落地：`pyproject.toml` 声明 `pyobfus-runtime>=0.1,<1`，单一来源
`pyobfus.constants.RUNTIME_REQUIREMENT`；provenance manifest 增 additive 字段
`runtime_requirement`（仅当 level=pro 且 fusion flag 触发，与 CLI 跑 fusion 的门槛完全一致）及
CycloneDX 输出组件属性 `pyobfus:runtime-requirement`，校验器兼容旧清单；CLI 三处 Pro 门槛在
`pyobfus_pro` 导入失败时说明缺 runtime 并给安装命令，不再当作无许可。19 个新测试
`tests/test_runtime_requirement.py`（pyproject 与常量一致 / 声明范围容纳仓库内 runtime 版本 /
Core wheel 不夹带 runtime / manifest 字段与校验 / CLI 提示）。验收：四测试根 1373+1skip / 97 / 12 / 2，
CI 范围 black+ruff+mypy 全过，mkdocs strict 过，本地 wheel METADATA 核实
`Requires-Dist: pyobfus-runtime<1,>=0.1` 且 0 个 runtime 文件；设计文档「Versioning」段改为记录
此决定与理由。**现在只剩 Core 0.5.29 发版 gate，须用户单独批准。**

分发侧已复核 awesome-python 最新规则、当前槽位及历史 PR/issue，无重复后提交单行
challenger PR [`vinta/awesome-python#3352`](https://github.com/vinta/awesome-python/pull/3352)；
PR 明示维护者身份与约 2k/月相对 pyarmor 约 290k/月的采用差距。
09-23 复查 PR 仍 open、无评论且对方 CI 通过；**09-24 12:10 UTC 被维护者 JinyangWang27 关闭**，原话
「A Challenger slot needs adoption-trajectory evidence, and pyobfus is at ~6k downloads/month versus ~313k for pyarmor. Happy to revisit as adoption grows.」
对方 6k 是含镜像口径（pypistats 近 30 天 with_mirrors 6538 / without_mirrors 2172），与我们
自报的 2k 不矛盾，拒的是采用量不是质量。按既定规则不争辩、不重开；对方留了「adoption grows」
再议的门，重提条件是非发布日基线明显抬升。安全类 awesome-list 门槛同为下载量，跳过；分发队列
直接推进到 AlternativeTo（需维护者账号）。本仓库 `fd620d2` 的 CI 与 CodeQL
也全绿。OneDrive 两个迁移旧副本已完成删除前 checksum rsync：排除版本库、缓存及迁移
标记后，两组与 `~/projects/` 同名目录均零差异，现只等维护者明确批准删除。pypistats
`without_mirrors` 数据已到 09-22：Core 在 0.5.28 发布日 `120` 后为 `18 / 21`，MCP 同期
`6 / 6 / 9`，仍无自然基线抬升。文档首页的浅色硬编码卡片/文字已改用 Material 主题变量，
避免暗色模式下 Community 与购买区块对比度失真。
旧 Jekyll 时代的紫色渐变也已替换为与 logo、`landing/index.html` 一致的 navy/cyan 色系，
关闭该视觉小尾巴。
0.5.28 的 Zenodo 链路也已补验：concept DOI `10.5281/zenodo.20846053` 当前 302 到
record `22858892`，其公开 API 明确返回 version `v0.5.28` 与 publication date
`2026-09-20`；无需轮换 webhook，继续按每次发版后验证。
维护者动作材料也进一步收口：MCP Trust Checker 1.14.0 的 `publish --help` 已实跑，确定
PyPI 包的准确登记命令与 `developer-tools` 分类；token 改走临时环境变量，禁止进入 history/
仓库/聊天。AlternativeTo 最新官方 FAQ 已复核，表单字段、诚实的 Freemium/Apache-2.0 +
商业 Pro 口径、PyArmor 单一替代关系和 logo 路径将写入 `DISTRIBUTION_CHANNELS.md`；免费队列
至少数月，$5 加急属于单独付费 gate，默认不买；awesome-python 已于 09-24 出结果（被拒），
「等它结果再投」的条件已解除，AlternativeTo 现只等维护者账号提交。
维护者进一步明确：两个 OneDrive 迁移副本由本人手工删除，AI 不执行云同步删除；以后
Core/MCP/runtime/Action 的所有本地开发、测试、构建和发版准备均从
`~/projects/` 下的 WSL 工作副本进行，OneDrive 只作迁移残留或备份。许可证审查
结论写入 `Y1_RUNTIME_DISTRIBUTION_DESIGN.md`：保留 PEP 639 `LicenseRef` 自定义商业再分发
许可，不改成开源；现已补入“允许纯打包变换但禁止功能修改”，并把模糊的“竞品”限制改成
禁止将 runtime 用于提供构建期混淆/保护产品或服务。第三个、项目级的
`pyobfus-runtime` Trusted Publisher 已建立并在首次发布后转为正式项目 Publisher；既有
Core/MCP Publisher 不会自动覆盖它。

更新时间：2026-09-22（**09-22 迁移后核查与收尾见下一段**；当时公开版本：Core **`0.5.28`**（reason codes + trial `--email` + CycloneDX 1.7，OIDC+PEP740 已发布、PyPI latest、两个 provenance 200、全新装验证、GitHub Release 已建、完整 CI+CodeQL 绿）/ MCP **`0.3.12`** /
VS Code **`0.4.3`**；**GitHub Action `pyobfus-action v1.0.1` 已上架 Marketplace**。本轮完成：**09-10 下载与渠道复查**——三个 0.5.22 发布后的
干净日 `65 / 48 / 31` 单调回落进安静区间，**09-08 悬置的「基线是否抬升」问题
已有答案：没有抬升**；MCP 09-07 的 235 已由 `16 / 23` 坐实为发版/重建自动化流量。
**本轮已发布 `Core 0.5.23`**（Community build marker + 绝对路径泄漏修复，
见下方 C.7.5）；MCP `[Unreleased]` 为空、未动；**`vscode-extension 0.4.3` 也已发布**
（schema 认识新键 `community_marker` + 此前 held 的双 registry Install 段；
Marketplace 与 Open VSX 两边均已 curl 复核为 0.4.3）。此前已完成
**Open VSX 首发上线并复核**（扩展现同时在
Marketplace 与 Open VSX，同版本）；**`pyobfus-mcp` 0.3.11 → 0.3.12 当日两发**
（修 `serverInfo` 版本广播 + 修 0.3.11 引入的启动崩溃回归）；**Glama 两条线
全部结清**——构建已恢复（连续两次 success），目录条目本就正常上架、
**不需要重新提交**。）

**09-22 迁移后核查与免发版收尾**（项目 09-21 由 OneDrive 同步目录物理迁入 `~/projects/pyobfus`）：
① **环境全绿**——git 干净、`core.hooksPath` 与钩子可执行位在、`filemode=true`、fsck 无错；venv 在新路径
重建（editable 元数据 0.5.28 / mcp 0.3.12）；三测试根 `1352 passed / 1 skipped`、`97`、`12`，ruff/mypy 干净，
扩展 typecheck 过；Pylance v3 基线齐；`docs/internal/`、`.claude/`、`.wrangler` 等 git-ignore 资产在；wrangler
4.136 经 npx 缓存可用且 WSL 侧 OAuth 有效；gh 已登录、CI/CodeQL 全绿、Dependabot 生效 0 告警；Zenodo concept
DOI → record `22858892` = v0.5.28 与 `CITATION.cff` 一致；09-22 02:01 每日备份已收 `pyobfus-legal`（13M）与
`docs/internal`（753K）。无 Windows 残留文件，8 个 CRLF 文件是索引里本来就有的。**旧 OneDrive 副本
（pyobfus 7.9G、pyobfus-legal 13M）经 rsync 逐文件比对确认零遗漏后已删**；同目录下 `pyobfus-action` 与
`pyobfus-backup-pre-filter-repo-20260503-2231` 两个旧副本也带 MOVED 标记、WSL 有副本，**未删，留维护者定**。
② **免发版收尾**——(a) **抗 AI 措辞改写（P1）完成**：README 48 处散文 em-dash、20 条 bold-colon 功能列表，
落地页 7 处、`docs/index.md` 2 处，改成带动词的句子或括号/冒号；命令、版本、链接、What's new 横幅、UI 标签
（`Unlock Pro`）原样；`check_readme_links.py` 与 `mkdocs build --strict` 通过；H2 骨架刻意未动。(b) **Alipay
「is being enabled」句已删**（维护者核实 Stripe 仍 Pending；等真 Enabled 再加回）。(c) CI black/ruff 范围
扩到 `examples/ scripts/`，5 个文件格式化 + 1 个 ruff F541 修掉，examples 相关测试通过。(d) 迁移残留：
`VSCODE_MARKETPLACE_PUBLISHER_SETUP.md` vsix 上传路径改为 `\\wsl.localhost\…` 占位写法，`AGENTS.md`
`.venv` 说明改写，`~/scripts/wsl_daily_backup.sh` 两行指向已迁走文件的 backup_pair 移除。
③ **外部状态**——**Claude plugin 08-02 的提交记录已消失**（Console「No submissions yet」），公开目录
2,320 条无 `pyobfus` = 从未批准；官方流程已改为 Console 表单 `platform.claude.com/plugins/submit` →
内部管线 → 每夜同步，**需维护者重新提交**（本地 validate 通过、从本仓库实装成功；文案
`docs/internal/CLAUDE_PLUGIN_RESUBMISSION_2026-09-22.md`）。**MCP Trust Checker 已实扫**（wheel 0.3.12：
A · 94/100 · 0 威胁；publish 到其 Registry 需维护者 token）。**awesome-python 已于 09-23 提交
PR #3352**（槽位 Distribution→Obfuscation 仅 pyarmor 一条，按 challenger 报并披露维护者身份；
当前只等待，不同时投第二个 awesome-list；**09-24 被拒，见文首 09-24 段**）。下载：Core 09-20 发布日 `120`、09-21 `18`，MCP `6 / 6`，基线未抬升。
本轮**不改 `pyobfus/` 代码、不发版**；README 改动到 PyPI 要等下次发版。收尾：5 个提交已 push，CI / CodeQL / Pages
在 `4dfaf29` 全绿；**维护者动作总表在 `TODO.md` 顶部**（plugin 重提 / Trust Registry
publish / OneDrive 残留两副本 / Y-1 优先级）。

**09-15 开发、候选版与运营复查**：Y-8 已修——控制流扁平化遇到“一条路径显式 return、
另一条路径自然落底”时，生成的共享 return slot 过去可能未初始化并抛
`UnboundLocalError`；现在状态机启动前按 Python 语义初始化为 `None`，并有最小分支和
`try/finally` early-return 两个回归测试。Y-6 已修：同模块/跨模块类改名后，eager
annotation 与默认值现在按 Python 定义时作用域同步改写；覆盖参数名遮蔽导入类型。
Y-5 文档漂移已清完，并新增 `OPACITY_CONFIG.md` 如实说明 CLI 只物化顶层函数的
encrypted 层。Y-4 基础合同已补：integration job 扩到 Ubuntu + Windows，单文件与
跨文件生成物均执行并与原输出比较。首次 Windows 实跑进一步发现 `--help` 的 Unicode
箭头不能写入默认 CP1252 控制台；已改为 ASCII 并增加编码回归测试。Core 版本已升到
**`0.5.27` 已按用户授权发版**，README/llms、Changelog 与 `CITATION.cff` 已同步；
PyPI OIDC workflow、GitHub Release、公开安装和两个 PyPI Integrity API provenance
endpoint 均已验证通过。此前推送的 Y-8 批次远端 CI 与
CodeQL 已恢复全绿；候选版本地验收为 Core `1334 passed, 1 skipped`、MCP `97 passed`、
integration `8 passed`，Black、Ruff、mypy、MkDocs strict、构建/Twine 与全新 venv wheel
安装均通过；候选提交推送后的完整 CI、Windows 生成物执行与 CodeQL 也已全部通过。
pypistats `without_mirrors` 数据已覆盖 09-14：Core 09-13 / 09-14 为
`122 / 41`（前者与 0.5.26 发布及验收重合，后者回到安静区间）；MCP 为 `5 / 9`，仍在
安静区间，没有自然采用抬升证据；该数据尚未包含 09-16 的 0.5.27 发布日。Gmail 近三天无新客户回复；Glama 自动邮件却把
09-13 的目录 release 称为 `pyobfus-mcp 0.5.27`，与真实 MCP 包版本 `0.3.12` 不一致，
属于其目录版本信号漂移，不代表 PyPI 发版。

**09-12 发布后续（同日）**：`0.5.25` 发布之后又完成三件事，均已 push、CI 全绿。
① **mcp SDK 2.x 兼容代码与 `mcp-sdk-2x` CI job 合并进 main**——该 job 在 main 上
首次真实运行并通过（`ci.yml` 只在 `main`/`develop` push 与 PR 触发，探路分支上
它从不运行）。**依赖上限仍为 `mcp<2.0.0`**；探路把立项理由推翻了：升 2.x 对
stdio server **拿不到 `2026-07-28` 协议**，两个 major 都只协商到 `2025-11-25`，
详见 [`MCP_SDK_2X_SPIKE.md`](../../MCP_SDK_2X_SPIKE.md)。② **新增只读
`pyobfus-review` skill**（只跑 `--check`/`--dry-run`，要构建就交回
`pyobfus-protect`）。`.github/skills/` 那条改为**教用户复制进自己仓库**——该约定
是仓库作用域的，而我们 skill 的受众是用户的仓库，本仓库只留一份 canonical。
③ **`COMPARISON.md` 给浏览器端混淆服务独立小节**（竞品已建 comparison SEO 矩阵）。
④ **抗 AI 措辞改写**——查后发现 README/COMPARISON/index/llms.txt **本来就没有**
「AI 读不懂」这类说法（定位恰恰相反），真正要改的只有
`LLM_RESISTANCE_BENCHMARK.md`：补进 arXiv 2609.04220（**直接在混淆代码上推理常常
等于甚至优于先还原**，强模型约 90% Pass@1）+ 新增红线**「不得把社区版当 AI 抗性
卖」**+ 修掉与 Acoda 自相矛盾的一句 + 目标句改为假设并点明 pilot 只有 5 样本。
⑤ **新建 [`SUPPORT_MATRIX.md`](../../SUPPORT_MATRIX.md)**（tested / verified once /
advisory-only 三档严格定义，指不到 CI job 或有日期记录的一律降级）。写表逼出三条
以前没明说的事实：**运行**生成代码只在 Linux 证明过（变换本身 3 OS × 6 版本有测）、
**框架 preset 只测排除清单不测真实应用能否跑**、**`examples/` 无一在 CI 执行**。
**剩余任务的顺序、验收标准与周期性检查已收敛到 [`TODO.md`](../../TODO.md)。**
⚠️ 同轮两次自我纠错：先前说 COMPARISON「缺在线服务这一类」是**说过头**（本来就有
一行一段，只是太薄）；更要紧的是一度把 pyobfus 的联网行为**写反**——
**CLI 的 `--check` 默认联网做 PyPI 依赖核对、`--offline` 才关**，只有 MCP 工具
是默认关闭。两处已改正。

**09-12 冷启动更新**：Core 最新日/周/月（`without_mirrors`）为
`123 / 614 / 1,947`，09-10 单日 123 与 0.5.23 发版/验收重合，不作为自然采用；
MCP 为 `4 / 325 / 1,044`，已回安静区间。Marketplace `202 downloads / 7 installs`，
Open VSX `466 downloads / 0 reviews`，两者计数不可相加。GitHub 仍为 7 stars /
2 forks / 0 issue，最近 main CI 与 CodeQL 全绿。原排为 0.5.23 的 unified
verifiable build report 因版本号已由 marker 使用，顺延为 0.5.24，并已于
**2026-09-12 发布**（用户批准「按照流程发版」）：原子写、输出 SHA-256、
plan/config/transform/cache/verification/artifact/marker/provenance 统一投影，路径冲突
保护及 exclusion-pattern 隐私回归均已覆盖。tag `v0.5.24` 经 OIDC + PEP 740 发
PyPI（`latest=0.5.24`，wheel/sdist 两个 provenance endpoint 均 200），全新 venv
装已发布 wheel 实跑确认报告 `tool.version=0.5.24` 且无绝对路径，GitHub Release
已建，Release / CI 全矩阵 / CodeQL / Pages 全绿。发版前四项实测覆盖了容易被
「跑通就算」蒙混的路径：未请求验证记为 `requested=false` 而非通过、构建失败不留
报告、dry-run 只列 planned artifact 不写文件、报告路径与 input/output/mapping/
provenance 冲突时退出码 1。⚠️ 环境陷阱：本地 venv 的 editable dist-info 停在
0.5.19，导致本地实跑的 marker/report 都写 0.5.19，**不是发布缺陷**（PyPI 安装读
自己的元数据）；核验输出里的版本号前先 `pip install -e .` 刷新。见
[`VERIFIABLE_BUILD_REPORT.md`](../../VERIFIABLE_BUILD_REPORT.md)。

- **✅ Open VSX 已发布上线**：`zhurong2020.pyobfus` **v0.4.2**，页面
  <https://open-vsx.org/extension/zhurong2020/pyobfus>。同日独立复核：页面与
  API 均 HTTP 200，`version=0.4.2`、`license=Apache-2.0`、
  `timestamp=2026-09-07T00:59:01Z`、`allVersions=[latest, 0.4.2]`。
  上传后**立即**查询返回的 `Extension not found` 已确认只是索引传播延迟，同日
  自行追上——**不要因首次 404 就下"发布失败"的结论**。API 里的
  `verified: false` 是 namespace **归属验证**标记（公开 namespace 默认 false），
  与发布成败无关；`downloadCount=0` 是发布当天的正常起点。至此 Marketplace 与
  Open VSX 两边同为 `0.4.2`，一致。发布记录 + 再发布 runbook 见
  [`OPEN_VSX_PUBLISH_PLAN.md`](../../OPEN_VSX_PUBLISH_PLAN.md)，凭证存 Vaultwarden
  条目 `Open VSX Access Token (pyobfus)`（唯一副本，不进仓库/CI，维护者定期
  轮换）。
- **🟢 Glama：2026-09-07 全线结清，无待办**。两条线分别收口：
  **① 构建**——渠道构建已由独立实测验证恢复。（私有记录：`docs/internal/archive/PUBLIC_DOCS_PRIVACY_MOVE_2026-11-16.md#m16`。）
  连续两次 `Status: success`（`01a07845` 14s / `01a07aa2` 14.2s），后者跑的是
  0.3.12、8 工具握手正常；Build steps 已由维护者手工改到 `==0.3.12`。
  **② 目录条目**——公开搜索与页面状态已证实条目可用。（私有记录：`docs/internal/archive/PUBLIC_DOCS_PRIVACY_MOVE_2026-11-16.md#m17`。）
  工具逐个索引评分，无任何 pending/unapproved 标记，详情页与徽章均 200。
  **不要重新提交**（有产生重复条目 / 改动 URL 打断 README 徽章的风险）。
  其余政策不变：不为 Glama 改 pyobfus-mcp 代码。
  - **✅ 09-07 构建侧已坐实恢复**：test `01a07845-…` 详情页显式
    `Status: success`、耗时 14s。五个 Docker 阶段全过、导出镜像；09-05/09-06
    那种「拉 `debian:trixie-slim` 元数据阶段就死」未复现；装上
    `pyobfus-mcp==0.3.10` + `pyobfus==0.5.22`；真实握手 `initialize`
    （协议 2025-11-25）+ `ListToolsRequest` 返回**全部 8 工具**。同时
    `Release Created ... 0.5.21` 说明 Recent Releases 面板是**由构建产生**的，
    这也说明版本标签可以作为构建产出信号；日志 `2026-09-06T19:50`(UTC) 与面板 `2026-09-07 03:50`(+8) 是同一次运行。（私有记录：`docs/internal/archive/PUBLIC_DOCS_PRIVACY_MOVE_2026-11-16.md#m18`。）
  - **同次构建里的两处不一致（不阻塞，但别重复发现）**：① Build Spec 写
    `pinnedCommit: null`，克隆日志却 checkout `d2f5d75e74…`——与 08-24 那次
    （当时是 `e44e687`）同款，是 Glama 长期元数据不一致，非新故障，无运行时
    影响。② **后台的 Python 版本设置不决定实际安装位置**：配置写 3.12、
    Dockerfile 也跑 `uv python install 3.12`，但安装日志是
    `Using Python 3.13.5 environment at: /usr`——`uv pip install --system`
    装进了 Debian 系统 Python。未观察到功能影响，但别把那个字段读成"运行时
    解释器由我控制"。
  - **09-07 旧证据留档（已被上面的 status 字段取代）**：*事实*——Build steps 确为
    `pyobfus-mcp==0.3.10`（手工改的那次生效了）；Pinned SHA 已是 `d2f5d75` 且
    页面标 `(sync)`，是历来第一次不落后 HEAD；Recent Tests 新增
    `01a07845-…`（09-07 03:50，标 `0.5.21`），构成新增的构建观察记录。（私有记录：`docs/internal/archive/PUBLIC_DOCS_PRIVACY_MOVE_2026-11-16.md#m19`。）
    *推断*——面板**没有 pass/fail 字段**（与 08-24 同一局限），所以**不记成功**；
    但三条已知失败的记录都没有版本标签，这条有，且 Recent Releases 同日多了
    `0.5.21`，形状上像是跑到了产出 release，属**倾向性证据**。*待确认*——点进
    该条 test 的详情/日志看显式结果（08-24 对 `01a033e4` 就是这么坐实的），
    确认后才可把构建侧记为恢复。
- **分发扩展调研已记录**：见 [`DISTRIBUTION_EXPANSION_RESEARCH_2026-09-07.md`](../research/DISTRIBUTION_EXPANSION_RESEARCH_2026-09-07.md)。结论是不提交 `free-for.dev`，后续顺序为 Open VSX、GitHub Action、`awesome-python`、安全类 awesome-list、AlternativeTo、Smithery、Product Hunt。**其中 Open VSX 已于本日完成**，队列下一个是 GitHub Action。
- **2026-09-20 本轮：三透镜重排 + trial 决策与实现 + OSPS 收口 + P0 对标文档**（已 commit+push，共 7 提交）：
  - **规划重排**：对标竞品（PyArmor 9.2.7 上 VMC/ECC）、国际最佳实践（CycloneDX 1.7
    落 ECMA-424、SLSA v1.2、OSPS 2026-02-19）、本地已完成/未发版，把 provenance 簇
    收拢为 **P0 可验证性主线**、明确**不追**保护强度。见 `TODO.md` 顶部。
  - **Trial 策略（决策 A，`TRIAL_STRATEGY_DECISION_2026-09-20.md`）**：维持本地 5 天
    不设额度上限、不改先收费；新增**服务端邮箱登记 trial** 做去重+获客。
    **Worker `/api/trial/request` 已实现 + 部署上线**（版本 `9a0fb84a`，
    `TRIAL_SIGNING_SECRET` 已设，端点五项 curl 验证通过，测试 KV 记录已清理）；
    **客户端 `pyobfus-trial start --email` 已实现**（联网失败回退本地、显式 UA 绕
    Cloudflare 1010、UTC Z 时间戳 3.9/3.10 兼容）。**已随 0.5.28 发布**。
  - **OSPS 补齐**：4 个维护者开关（私密漏洞上报 / secret scanning+push protection /
    `protect-main` ruleset / Dependabot，均 gh api 核实）+ 4 份文档（GOVERNANCE /
    THREAT_MODEL / dependabot.yml / CI 最小权限）。差距表
    `OSPS_BASELINE_SELF_ASSESSMENT_2026-09-20.md`。开 Dependabot 即报 7 个 npm 传递
    依赖告警（全在 vscode-extension 构建期）——**已全部解决**：非破坏性 `npm audit fix` + `serialize-javascript`/`diff` 两个 override（避开 `--force` 的 test-cli 降级），`npm audit`=0、53 测试全过、dev-tree only 不发扩展版（commit 2e603db）。
  - **P0 对标文档**：`SUPPLY_CHAIN_ASSURANCE.md` 把 PEP 740/build report/provenance
    映射到 SLSA v1.2（L2 达标、L3 部分不声称）与 CycloneDX 1.7。P0 剩 reason code（代码）。
  - **Dependabot 16 PR 清零（收尾）**：开 Dependabot 后自动开 16 个 version-update PR，逐个 review 合 8 个（含 checkout/upload-artifact v7）+ codeql-action 成对升 v4.38.0（一次提交）+ 关 6 个并加 `dependabot.yml` ignore 止噪（npm `@types/vscode`/dev-major、pip ruff minor/major）。review 挡下 4 个会打红 main 的真问题。16→0、main 全绿。
  - **Dependabot 第二波已全部合并 + 建 auto-merge 治本**：合第一批后 Dependabot 重扫开了 6 个新 PR（#44 干净 npm 组 + #45–#49 五个 gh-actions 主版本 setup-python/codecov/pages 系列），**全绿全部合并**；#46/#47/#49 改 pages.yml（PR CI 不覆盖）合后 **main 的 Pages 工作流 success** 验证文档部署正常。**治本**：新增 `.github/workflows/dependabot-auto-merge.yml`（fetch-metadata v3.1.0 SHA-pin），patch/minor 更新 CI 绿后**自动合并**（repo `allow_auto_merge` 已开）、major 仍留人工 review。稳态：日常只会看到少数 major PR,其余自动。**16+6 全清零、0 open PR、main 全绿。**
  - **仍等 gate**：MCP SDK 2.x 攒着待发；分发上架队列（awesome-python 09-24 已拒，下一项 AlternativeTo，需维护者账号）；OSPS DCO（主动延后）与 L3 阈值政策。
- **2026-09-19 完成 TODO 前三项（队列因此前移）**：三项都已实测验收，已从
  `TODO.md` 移出。
  - **① CycloneDX 版本声明对齐 —— 选了「升 1.7」，因此要发版**。
    `provenance.py` 的 `specVersion` 由写死 `"1.6"` 改为常量
    `CYCLONEDX_SPEC_VERSION = "1.7"`，校验侧改为接受
    `SUPPORTED_CYCLONEDX_SPEC_VERSIONS = ("1.6", "1.7")`，**旧版本写出的
    manifest 继续有效**。**证据不是自说自话**：把真实产出的 `cyclonedx` 段拿去
    对官方 `bom-1.7.schema.json` 跑 JSON Schema 校验通过，只改 `specVersion`
    字符串后对 `bom-1.6.schema.json` 同样通过——坐实了「字段子集未变、两版都
    合法」这句话。同时核实 `bom-1.8.schema.json` 返回 404，1.7 确为现行最新。
    **1.7 的 TLP 分发约束评估结论是不用**：`metadata.distributionConstraints.tlp`
    确实存在（schema 枚举 `CLEAR/GREEN/AMBER/AMBER_AND_STRICT/RED`），但它是
    *共享标签* 不是访问控制，对「交付给指定客户的受保护构建」真正卡住的是
    Y-1 那个运行时分发问题，不是清单上贴什么标。理由写进
    [`PROVENANCE_MANIFEST.md`](../../PROVENANCE_MANIFEST.md)。改动 held 在
    `CHANGELOG.md` 的 `[Unreleased]`，**发版仍是独立 gate**。
  - **② `examples/` 第一批进 CI 实跑 —— 免发版，`SUPPORT_MATRIX.md` 最大缺口已补**。
    新增 `integration_tests/test_examples.py`；**不需要改 workflow**，因为
    `integration` job 本来就跑 `pytest integration_tests/`，且该 job 已是
    Ubuntu + Windows 双平台。四个示例各自**执行产物并断言行为**，不是只看退出码：
    `string_encoding.py` 与 `keyword_arguments.py`（后者带 `--preserve-param-names`）
    比对 stdout 与原始运行逐字相同；`ai_debugging/` 跑完整往返——混淆版崩溃、
    断言 traceback 里**不含**原函数名 `order_total`，再用 `--unmap` 断言原名被还原；
    `import_hook/` 断言自定义 loader 能加载混淆模块，且 `top_secret_algorithm`
    等原始标识符**没有**出现在被加载的源码里。本地 12/12 通过、**无一 skip**。
    `pyinstaller/` 与 `compiled_packaging/` 需要外部工具链，按计划仍留 advisory-only。
  - **③ 测试 fixture 漏临时目录 —— 免发版，Python 与 TS 两侧都修**。
    Python 侧：`test_license_embed.py` 不再用 `NamedTemporaryFile(delete=False)`
    （HOME 已 monkeypatch 到 `tmp_path`，计数器随之落在每测试目录里）；
    `test_license_verification.py` 删掉那个**从没人用过也从没人删过**的
    `mkdtemp()`（模块级 autouse fixture 早已把许可缓存绑到 `tmp_path`）。
    TS 侧新增 `test/suite/helpers/tempdir.ts`（`trackTempDir` +
    `suiteTeardown(cleanupTrackedTempDirs)`），覆盖四个 suite 的 `mkdtemp*`。
    **验收是量出来的**：跑完整 `/tmp` 目录前后快照 `diff` 为空，扩展 53 测试
    跑完 `pyobfus-*` 计数仍为 0。顺带修了 integration 测试一个真实隐患——它原本
    读**开发者本机真实** `~/.pyobfus` 状态，本机装了 Pro 就会让「community」
    断言失败；现指向空临时 HOME，与 `AGENTS.md` 那条红线一致。
  - **四个测试根全绿**：core 1336 passed/1 skipped、MCP 97、integration 12、
    扩展 53；CI 同口径的 black/ruff/mypy 全过。
  - **已 push，CI 实跑确认**（run `35442045181`）：CI / CodeQL / VSCode Extension CI
    三条全绿，且 `Integration Tests (windows-latest)` 与 `(ubuntu-latest)` 两个 job
    里**四个新 examples 测试都是 PASSED、无一 skip**——跨平台执行这一层不再是本机
    口头结论。
  - **顺带查出一条到期未办的外部事项**：Canopii `canopii-cli#6` 仍 `OPEN`、0 条回复、
    最后更新 2026-09-02（距今 17 天），**已越过既定的 14 天 follow-up 窗口**。根因是
    它此前只写在本文件深处、没进 `TODO.md` 的「外部等待」，到期了也没人看见——已连同
    MCP Trust Checker 一起登记进 `TODO.md`。
- **2026-09-19 下载量复查（数据截止 09-18，含 09-16 的 0.5.27 发布日）**：Core
  recent 口径日/周/月 `32 / 605 / 2,274`。09-14～09-18 逐日（`without_mirrors`）：
  `41` → `99`(09-15) → `68`(09-16, 0.5.27 发布日) → `18`(09-17) → `32`(09-18)。
  **TODO 里悬置的「09-15 的 99 是否基线抬升」已有答案：没有抬升**——09-16
  发布日之后两个干净日 `18 / 32` 回落到 20–40 安静区间，99 判定为 0.5.26 的
  发布长尾。另 09-16 发布日 `68` 明显低于历史尖峰（123/225/122），本轮不解读、
  继续观察。MCP recent 日/周/月 `9 / 66 / 991`，仍在安静区间。GitHub
  **9 stars**（较 09-10 的 7 +2）/ 2 forks / 0 open issue。发版吸流量策略的
  收益继续按「非发布日基线」衡量：基线未见抬升。
- **2026-09-16 下载量复查（数据截止 09-15，不含 09-16 的 0.5.27 发布日）**：Core
  `99 / 678 / 2,336`（日/周/月，`without_mirrors`）。09-09～09-15 七日逐日：
  `31`(09-09) → `123`(09-10, 0.5.23) → `37`(09-11) → `225`(09-12, 0.5.24/0.5.25)
  → `122`(09-13, 0.5.26) → `41`(09-14) → `99`(09-15)。发布日尖峰规律不变
  （123/225/122），随后回落；但 **09-15 的 `99` 高于既往 20–40 安静区间**，是
  0.5.26（09-13）异常长尾还是新基线抬升，需待 09-16 发布日之后 2–3 个干净日
  （09-17 起）才能判定，本次不当作自然增长。月累计 trailing 30 天由 09-10 的
  `1,874` 升至 `2,336`，主因窗口右移纳入更多发布日；剔除尖峰后非发布日基线未见
  持续抬升。09-16 的 0.5.27 发布日数据尚未入 pypistats（约 1 天延迟）。MCP
  09-13/09-14 为 `5 / 9`，仍在安静区间。分渠道口径见
  [`DISTRIBUTION_CHANNELS.md`](../../DISTRIBUTION_CHANNELS.md)。
- **2026-09-10 下载与渠道复查（数据截止 09-09）**：Core `31 / 509 / 1,874`
  （日/周/月，`without_mirrors`）。0.5.22 发布日 09-06 为 `158`，其后三个干净
  非发布日 `65`(09-07) → `48`(09-08) → `31`(09-09) 单调回落到 20–40 安静区间，
  与历次发布尾巴形状一致（09-01 `146`、09-04 `137`、08-28 `127`）。**因此
  09-08 那条「65 偏高、可能是基线抬升」的观察在两个新数据点下不成立。**
  9 月至今 9 天合计 `674`（均值 74.9、中位数 52），8 月 31 天合计 `2,426`
  （均值 78.3、中位数 38）——剔除发布尖峰后月环比基本持平。MCP 09-07 的 `235`
  之后是 `16` / `23`，回到 8 月中位数 `10` 的量级，明确归类为发版与 Glama
  重建产生的自动化流量。VS Code Marketplace `183 downloads / 7 installs`
  （两天 +6，installs 未变）；Open VSX `228 downloads / 0 reviews`（两天 +8）。
  GitHub 7 stars / 2 forks / 0 open issue / 0 PR，CI 与 CodeQL 全绿。
  口径与分渠道明细见 [`DISTRIBUTION_CHANNELS.md`](../../DISTRIBUTION_CHANNELS.md)。
- **2026-09-08 下载与渠道快照（数据截止 09-07）**：pypistats
  `without_mirrors` 口径下，`pyobfus` 日/周/月为 **65 / 595 / 1,840**；8 月
  合计 2,426（日均 78.3、中位数 38），09-01～09-07 合计 595（日均 85、
  中位数 65），可查区间 2026-03-11～09-07 累计 6,418。09-07 是 0.5.22
  发布后的首个非发布日，65 高于此前安静日常见的 20～40，但**单个干净日不足以
  宣称基线抬升**。`pyobfus-mcp` 09-01～09-07 合计 **414**（日均 59.1、
  中位数 19），09-07 单日 **235**；该日与 0.3.11/0.3.12 发版、公开安装验收和
  Glama 重建重合，不能解释为自然采用；可查区间 2026-04-22～09-07 累计
  2,686。VS Code Marketplace API 为 **177 downloads / 7 installs**，Open VSX
  为 **220 downloads / 0 reviews**；Open VSX 的 downloadCount 不是独立安装数，
  两个 registry 的计数也不能相加。GitHub 为 **7 stars / 2 forks / 0 open
  issues**；48 个 Release 的显式附件累计下载 40，说明主要安装入口仍是 PyPI。
  口径与分渠道明细同步在 [`DISTRIBUTION_CHANNELS.md`](../../DISTRIBUTION_CHANNELS.md)。

## 2026-09-13 · 许可系统可靠性（本轮主线 · 冷启动先读这段）

许可排障发现联网激活可靠性缺陷（细节见私有记录）：
Cloudflare 边缘拦 `urllib` 默认的 `Python-urllib/*` User-Agent（403 +
`error code: 1010`），请求根本到不了 Worker，客户端把它退化成一句无信息量的
`Access denied`。**实测对照**：只改 UA，`Python-urllib` 被拦，`python-requests`、
浏览器 UA、甚至完全不发 UA 都通。

CDN 策略变更暴露了两件设计缺陷：许可系统
**fail closed**，而且**没有任何监控**。排查中又查出三件更早的缺陷，都比主故障更久：

- **验证状态需明确区分**：空 `devices` 且无 `last_verified` 不能视作验证成功。
- **设备槽位缺少自助释放路径**：达到上限会阻断重新注册；个案细节见私有记录。
- **设备指纹把 `platform.release()` 算进哈希**，OS 小版本升级就换身份、本地缓存
  随之失效、CLI 报「没有许可证」、重新注册再烧一格，表现为同一台机器被当成新设备。另外 `uuid.getnode()` 拿不到网卡
  地址时 Python 返回随机数，那样每次运行都是新设备。

还有一个反向缺陷：**吊销从来没生效过**。服务端说 revoked，客户端的离线缓存回退
把它吞掉，照样返回 valid，消息里还原样印着 "revoked"。

### 已完成（四项，均已 commit，未发版未部署）

1. **UA 修复 + 合成监控**（`04788b5`）。验证请求现在自报家门；定时 workflow 用一个
   **不存在的**序列号打生产端点，断言拿回的是 Worker 自己的 JSON——零副作用，不碰
   客户数据、不占设备槽位、不需要真序列号进 CI secrets。已实测正常时绿、复刻旧 UA
   故障时红、端点不可达时红。
2. **fail open / fail closed 各归其位**（`aec5d0c`）。设备标识漂移不再让本地缓存
   失效（HMAC 签名仍然校验并仍然拒绝被改过的缓存）；吊销与过期改为独立异常、越过
   缓存；响应带稳定 `code`，客户端同时认旧的纯文本形式；Worker 不再拒绝第 4 台，
   改为淘汰最久未用的。
3. **`pyobfus-license deactivate` + 管理端重置端点**（`3699b6b`）。释放设备成了客户
   自己的一条命令。服务器不可达时**什么都不改**，包括本地许可——槽位还占着，把能用的
   本地许可也删掉只会让客户更糟。管理端点先验票再查库，所以未授权方无法靠响应
   探知某个序列号是否存在，且用独立 secret 而非 Cloudflare API token。
4. **设备指纹改为持久化随机标识**（`9c4df59`）。`~/.pyobfus/device_id` 跨 OS 升级、
   venv、重建容器都稳定。该文件可复制，但旁边的许可缓存同样可复制，而
   `register --no-verify` 本来就能不联网注册——硬件指纹挡不住任何人，却真的让客户
   丢了许可证。设备上限的作用是防止一个 key 传遍整个组织，滥用由吊销处理。

### 已发布（2026-09-13，用户批准）

按正确顺序执行：**先部署 Worker，再发客户端**（新客户端会调 `/api/deactivate`，
顺序反了客户会打到没有该路由的服务器）。

- KV 导出已完成，记录与文件名的一致性已校验，备份保存在仓库外。（私有记录：`docs/internal/archive/PUBLIC_DOCS_PRIVACY_MOVE_2026-11-16.md#m07`。）
- **Worker 已部署**（Version ID `212bf0ad-…`），`ADMIN_TOKEN` 经
  `wrangler secret put` 写入，明文只存 Vaultwarden 条目
  `pyobfus Worker ADMIN_TOKEN (license reset endpoint)`（Worker secret 只写不可读，
  那是唯一可读副本）。生产逐项验证：未知 key 两个端点均返回带 `code` 的 JSON；
  管理端点无 token / 错 token 均 401，且**真假序列号响应逐字相同**（不泄露存在性）。
- **`0.5.26` 已发布**。tag `v0.5.26` 经 OIDC 发 PyPI，两个 PEP 740 provenance
  endpoint 均 200，全新 venv 装已发布 wheel 后**对生产端点真实激活成功**并跑通
  Pro 构建，随后用 `deactivate` 收尾、未留测试设备。GitHub Release 已建，说明里
  写明 `--no-verify`（升级只救新安装）。`CITATION.cff` 已同步到 Zenodo record
  `22731176`。
- **合成监控已在 CI 环境实跑通过**（push 时按 paths 触发，`success`）。

⚠️ **踩到一次已记录在案的坑**：PyPI JSON API 已显示 `0.5.26`，但 `pip install` 仍
报 `No matching distribution` 约一分钟——**是 simple index 传播延迟，不是发布失败**，
等一会重试即可。

### 未随本轮发布

`pyobfus_mcp/CHANGELOG.md` 的 `[Unreleased]` 有 mcp SDK 2.x 兼容一条，**刻意没有
捆绑**进这次的紧急修复；且每发一次 MCP 都要手工改 Glama Build steps。

### 同日顺带（文档站与仓库门面）

对着竞品 `pyobfuscate.com` 复看了自家门面，结论是**问题不在缺花哨网站，在导航是
一份文件清单**：24 条里 7 条是内部规划文档（TODO、当前计划、两份带日期的 feature
research、distribution research、SDK spike、next-feature decision），公开挂在产品
文档站目录上，比主题老旧更伤。已按读者意图重组为 Getting started / Compare /
Cookbooks / Verifying a build / Distribution，文件仍在仓库、URL 仍可访问，不断旧链接。

- **主题 readthedocs → Material**。此前那个选择其实是**默认造成的**：RTD 在没有
  声明依赖时只装裸 mkdocs。现已建 `docs/requirements.txt` 并在 `.readthedocs.yaml`
  显式声明，版本钉死，免得主题发版悄悄改线上站。
- **`docs/internal/` 在构建层排除**。该目录已 gitignore，但有一个归档文件早于该
  规则、一直在被发布。构建层排除让本地构建与线上一致，不再让 ignore 规则兼两份工作。
- **修了 7 条一直断着的站内链接**（指向 `../README.md`/`../CHANGELOG.md`/
  `../CONTRIBUTING.md`/`../pyobfus.yaml` 这些不在文档树里的文件），并新增
  `mkdocs build --strict` 的 CI job——此前**没有任何 CI 检查文档构建**，所以没人发现。
- **社交预览图**（`scripts/generate_social_preview.py` + `docs/assets/social-preview.png`）
  由维护者上传，已核实生效。刻意不用生图模型：卡片的正文全是字，拼错产品名比没有图更糟。

**不学竞品的部分**：他们那 20 多个浏览器端小工具与在线混淆器是流量漏斗式商业模式，
对我们要养一个 Web 应用，且**直接抵触唯一真正的差异点——代码不离开你的机器**。

### 同日续：用户逐个点过一遍公开门面，查出五处（前四处已修）

**① README 的链接在 PyPI 上全是坏的。** 用户点 `pyobfus-mcp` 得到 404。README 是包的
long_description，PyPI 把相对链接按 `pypi.org/project/pyobfus/` 解析，**46 条全部落空**。
它们在 GitHub 上显示完美，而那正是我们平时看的视图。已全改绝对 URL +
`scripts/check_readme_links.py` 进 CI（正负两向验过）。

**② PyPI 侧边栏推的是内部文档。** "AI Integration Guide" 指向一份四月的内部策略备忘录
（开头自报我们的下载量与 star 数），"Current Plan" 指向中文内部排期。**后者不该翻译而该撤掉**
——陌生人从「计划」链接想看的是 Changelog，而它本来就在列表里。前者改指
`templates/ai-integration/`（那才是它一直承诺的可拷贝说明），腾出的位置给了对比页与 MCP 包。
⚠️ **要发版才会到 PyPI**，项目 URL 是打包时固化的。

**③ GitHub Pages 站「没渲染」，根因是两个生成器在构建同一个 `docs/`。** RTD 用 mkdocs+Material，
Pages 用 Jekyll+cayman，后者根本不读 `mkdocs.yml`，所以文档站的所有改进对它无效。
**而 README 把「购买页」指向的正是这个站**——最该体面的一页是文档构建的副产品。
已分离：Pages 改 Actions 构建独立的 `landing/index.html`（10 KB，零依赖、零外部请求、
响应式、跟随深浅色），`docs/_config.yml` 删除，workflow 在部署前断言 README 依赖的
`#purchase-professional-edition` 锚点仍在。**重复内容也随之消失**（`/COMPARISON.html`
等旧路径现返回 404）。价格与条款取自 `pyobfus/constants.py` 与既有购买段，未自拟。

**④ README 购买链接的显示文字是 `pyobfus.github.io/purchase`**——那不是我们的域名，已改。

**⑤ Discussions 沉寂**：6 个主题全部由维护者发起，5 个零评论，唯一评论也是自己回的，
最后两条停在 8 月 1 日。**这不是维护问题而是还没有社区**，多发公告不会改变它，
暂不投精力，等真实外部提问再顺势开。

**遗留（未做，不急）**：`docs/index.md` 的购买段仍是当年为 Jekyll 写的内联 HTML，
配色是旧的紫色渐变，与落地页和 logo 的品牌色不一致。Material 能正常渲染，只是不好看。


### 运维缺口（未闭合）

Worker 曾缺少设备重置接口，需人工维护 KV（细节见私有记录）。端点现在有了，但 **KV 仍无定期导出**，
「改动前先导出」目前只是约定不是机制。

## 后续待办（2026-09-07 整理 · 冷启动看这里）

**A. 需维护者手工操作（外部账号，均不阻塞本地开发）**

1. ~~**Glama 构建确认**~~ ✅ **2026-09-07 已完成** — test
   `01a07845-…` 详情页 `Status: success` / 14s，8 工具握手正常。构建侧不再是
   阻塞项。
2. ~~**Glama 重新提交**~~ ❌ **2026-09-07 撤销：前提被证伪，不要做** —— 查了此前
   一直没人查的那一项：**公开目录搜索本身**。
   `https://glama.ai/mcp/servers?query=pyobfus` 返回 `pyobfus-mcp`（owner
   `zhurong2020`），带 **A license / A quality / A maintenance** 三项评分，
   单个工具被逐个索引并各自评分，**没有任何 pending / unapproved /
   under-review 标记**；详情页与徽章均 HTTP 200。在一个 83,209 条目的目录里
   可搜索、有评分、持续重建的记录，就是**已上架**。
   - 目录状态应以公开搜索、页面和构建实测交叉核验，支持往来仅保留在私有记录。（私有记录：`docs/internal/archive/PUBLIC_DOCS_PRIVACY_MOVE_2026-11-16.md#m20`。）
   - **方法教训（比结论更重要）**：`/api/mcp/v1/servers/...` 先返回
     `not_found`、后返回 **HTTP 401**，被我们当作「条目不在目录里」的证据用了
     好几周。**它不是。** 401 是认证失败（该端点现已对所有人要求 API key），
     废弃路径上的 `not_found` 也说明不了上架状态。**拿不到访问权 ≠ 东西不存在。**
     正确探针是公开搜索页，一个请求的成本，却一直没跑。
   - 撤销理由：重新提交有真实下行风险（可能产生重复条目、或改动 URL 从而
     打断 README 评分徽章），换来的却是修一个并不存在的问题。

3. **Claude Plugin Marketplace** — Aug 2 提交，09-07 复查仍 `Submitted and
   pending review`，已 36 天无状态变化。政策不变：被动等待，不为
   `protected_project` → `protect_project` 笔误单独重新提交，除非 Anthropic
   给出编辑入口。下轮周期复查。
4. ~~**Vaultwarden 条目补账号元数据**~~ ✅ **2026-09-07 已完成** — notes 已
   补 Eclipse 身份根、token 标签 `pyobfus-local-publish`、**expires: never**、
   namespace 未验证的准确含义、限流提示与三份文档指针；写前写后各核一次
   password 指纹未变。
5. **Open VSX namespace 归属验证**（可选）— 现为 `not verified`，是"未申请"
   不是"被拒"，不影响安装。想要归属标记才需申请。

**B. 有明确时间点**

6. ~~**下载量干净日复查**~~ ✅ **2026-09-10 已结案** — 三个干净日
   `65 / 48 / 31` 单调回落进 20–40 安静区间，**基线未抬升**，09-08 的偏高读数
   是发布尾巴而非新信号。MCP 的 235 也已由 `16 / 23` 证实为发版/重建流量。
   本项转为常规周期复查，不再作为有时间点的待办。
7. ~~**Open VSX 首次数据复查**~~ ✅ **2026-09-08 已完成**，09-10 续测
   `downloadCount=228`（两天 +8）、`reviewCount=0`。该字段是下载计数而非独立
   安装用户，**不与 Marketplace 相加**；Marketplace 同期 183 downloads /
   7 installs。后续并入周期性渠道复查。

**C. 本地可做**

7.1. ✅ **已随 `0.5.25` 发布（2026-09-12）：包 `__init__.py` re-export 三方名字
   不一致** + 同族的「`import json` 模块绑定被改名」（实现可复现性时发现，
   非那次改动引入；用户拍板先修这个）。
   两趟登记 + 链式解析 + 第三方源不登记 + 包名 alias，9 个新回归测试在未修复树上
   全失败、修复后全过。两文件最小复现与修法见
   [`FEATURE_EXPANSION_RESEARCH_2026-09-12.md`](../research/FEATURE_EXPANSION_RESEARCH_2026-09-12.md)
   §3.3b：`__all__` 里的名字在生成的包里根本不存在；更大 fixture 上调用方的
   `import` 语句未改写而调用点已改写。三种 flag 组合均复现。建议单独排期，
   不要和可复现性改动混在同一个版本。

7.5. **✅ `Core 0.5.23` 已于 2026-09-10 发布**（用户明确批准「按照流程发版」）
   = Community build marker。**实现前先实测了当前行为，发现设计
   文档的前提是错的，且错在两个方向**：
   - Community 输出**根本没有 marker**——`add_header_comment` 在单文件路径上
     是死代码（非 fusion 分支用 `generate_to_file` 从 AST 重新生成，把加好
     header 的字符串丢掉了），目录模式则从未调用它。
   - **只有 Pro build-fusion 路径真的写出了那个 header**，而且写的正是
     `# Original: <绝对路径>`——所以「绝对路径泄漏」是 **Pro 侧的真实缺陷**，
     不是设计文档以为的免费版行为。
   因此本次实现做了两件事而非一件：**删掉绝对路径**（改成项目相对 POSIX 路径
   → 落到 basename → 省略字段），**并让 marker 真正落到每条输出路径**。
   marker 为 `# pyobfus:generated format=1 edition=<community|pro>`，prologue
   安全（shebang 保持首行、PEP 263 cookie 保持前两行内）、幂等、与
   `# pyobfus:obfuscated` 前缀刻意区分。新增 `--community-marker/
   --no-community-marker`（tri-state，不覆盖 preset/config）与配置键
   `community_marker: auto|on|off`；`output_marker` 以**附加字段**进 dry-run
   plan 与 provenance manifest（旧 manifest 仍能通过校验）。
   **验收**：36 个新测试（`tests/test_build_marker.py`），四个测试根全绿
   （core 1289 / MCP 97 / integration 7 / vscode-extension 53），
   black/ruff/mypy 干净，Pro fusion 产物实测仍可执行且无绝对路径，跨文件产物
   实测 import + 执行结果正确。README「What's new」横幅按发布流程写在**打 tag
   之前**的提交里（吸取 0.5.14 教训），已核实存在于被 tag 的树内。
   设计文档已就地更正前提，见
   [`COMMUNITY_BUILD_MARKER_DESIGN.md`](../../COMMUNITY_BUILD_MARKER_DESIGN.md)。

8. ~~**GitHub Action / GitHub Marketplace**~~ ✅ **2026-09-10 已建仓发版**
   —— https://github.com/zhurong2020/pyobfus-action ，**v1.0.0** + 移动的 `v1`
   tag，8-job CI 全绿（Ubuntu/macOS/Windows × 两种模式 × 两种 gate ×
   工具错误路径 × 版本钉住），并已从**外部私有仓库**实测 `@v1` 可消费。
   核心价值不是包一层命令，而是消掉 `|| true` 陷阱：pyobfus 发现高危问题退出码
   为 1，会在 SARIF 上传步骤之前杀掉 job，官方文档的绕法 `|| true` 会连真正的
   工具错误一起吞掉。该 action 先写产物与输出、后判定成败，并把「findings」与
   「工具错误」分开——`fail-on: never` 只压前者，路径写错照样失败（CI 有专门
   断言）。**分仓是硬性要求**：Marketplace 要求 `action.yml` 在仓库根目录且一仓
   一 action。**上架名为 `pyobfus scan and build`**：`github.com/pyobfus` 是
   第三方账号，GitHub 拒绝与已有用户重名的 listing，且**不因不活跃释放用户名**
   （只受理商标投诉），此事已定论。**已于同日上架 Marketplace**：
   <https://github.com/marketplace/actions/pyobfus-scan-and-build>（Security +
   Continuous integration 两个分类，显示 v1.0.1）。⚠️ **第二个只在上架页面才暴露
   的限制：description 上限 125 字符**，首版 151 被拒 → 发 **v1.0.1**（111 字符）
   并把 `v1` 移过去；**v1.0.0 未强推**——精确版本 tag 只有不可变才值得被 pin。
   两条限制现均由该仓库 CI 断言。测试仓库已删除。
   **归因查询（本 action 存在的理由，周期性复盘时与下载量一起看）**：

   <https://github.com/search?q=%22zhurong2020%2Fpyobfus-action%22+path%3A.github%2Fworkflows&type=code>

   诚实边界：它量的是**可见性不是采纳量**；结果为 0 也是一个确定答案，而不是
   现在这种无法归因的数字——这才是本轮真正的交付物，别把「上架了」当成增长。
   原调研见
   [`DISTRIBUTION_EXPANSION_RESEARCH_2026-09-07.md`](../research/DISTRIBUTION_EXPANSION_RESEARCH_2026-09-07.md)。
9. ~~**🐛 `serverInfo` 版本号报错**~~ ✅ **2026-09-07 已修复**（未发版，在
   `[Unreleased]`）——修法：`_build_server()` 构造后调用新的 fail-soft helper
   `_set_server_version(app, __version__)` 给内层 lowlevel `Server.version`
   打戳；`_mcp_server` 是私有属性，helper 用 `getattr` + `hasattr` 保护，SDK
   内部若改名则服务器照常启动、仅版本号退回旧的错误行为（**绝不能让装饰性缺陷
   变成启动崩溃**——0.1.2 就是被这个坑过）。补 2 条回归测试：一条断言握手
   `create_initialization_options().server_version` 等于本包版本并显式报出
   "SDK 版本又泄漏了"，一条断言 helper 在缺 `_mcp_server` / 缺 `version` 两种
   情形下返回 `False` 且不抛。验证：MCP 测试根 **95 passed**、black/ruff 干净、
   mypy 按 CI 口径 `Success: no issues found in 84 source files`（与改动前一致）。
   下面是原始取证，保留备查：
   握手返回 `serverInfo: {name: "pyobfus", version: "1.29.1"}`，而 `1.29.1`
   是**该镜像里 mcp SDK 的版本**，不是 `pyobfus-mcp` 的 0.3.10。也就是说每个
   MCP 客户端看到的都是一个本包从未有过的版本号，且会随 SDK 升级而变。
   根因已在代码中证实（非推测）：`server.py:62-64` 的注释声称「FastMCP 会从包
   元数据填充版本」，**该说法为假**——`FastMCP(name=...)` 会把内层 lowlevel
   `Server.version` 留成 `None`，SDK 于是报自己的版本。对照已装 SDK
   （mcp 1.27.0）核实：`FastMCP.__init__` **无** `version` 参数（所以 0.1.2
   那次移除是对的），而 `mcp.server.lowlevel.Server.__init__` **有**。构造后设
   `app._mcp_server.version = __version__` 可让
   `create_initialization_options().server_version` 正确返回 `0.3.10`，已端到端
   验证。**注意**：`_mcp_server` 是私有属性，落地时要加保护性判断（`getattr`
   + 存在性检查）并补一条断言测试，不要裸赋值。
   → 这条使 `0.3.11` 从「只有一条元数据 URL 修复」变成**有实质内容**，值得
   重新评估是否发版。
10. ~~**`pyobfus-mcp 0.3.11` 是否发版重新评估**~~ ✅ **2026-09-07 已发布**（用户
   明确批准）。含两条 Fixed：握手 `serverInfo.version` 修复 + 退役的 Registry
   URL 替换。发布间隔合规（0.3.10 是 09-01，隔 6 天，远超「1-2 天」门槛）。
   **发布结果（均已独立核验）**：PyPI `latest=0.3.11`、wheel+sdist 两个 PEP 740
   provenance 端点 HTTP 200；MCP Registry `0.3.11` `active`/`isLatest=true`；
   GitHub Release `mcp-v0.3.11` 已建并附上**从 PyPI 下载的**两个产物（与线上
   字节一致）；Release workflow 全绿。**端到端验收**：全新 venv 从 PyPI 装
   0.3.11，解析到的 mcp SDK 恰是 **1.29.1**（正是当初泄漏的那个版本），握手
   现在正确报 `0.3.11`、8 工具齐全——同条件下旧 bug 不复现。
   ✅ **Glama Build steps 已由维护者手工改到 `==0.3.12`（2026-09-07）**，并触发
   test `01a07aa2-…`（14:51，`Status: success`/14.2s）。**该次日志给出了 C-9 的
   生产级闭环证据**：instance log 的 `serverInfo` now 读作
   `{name: "pyobfus", version: "0.3.12"}`，此前读作 `"1.29.1"`——而该镜像里装的
   仍是 `mcp==1.29.1`，即当初泄漏的那个 SDK 版本原样还在，只是不再被误报了。
   8 工具齐全。**bug 从 Glama 日志发现，也在 Glama 日志闭环，同环境同 SDK。**
   另：这已是**连续第二次**构建成功（`01a07845` 14s / `01a07aa2` 14.2s），
   对照此前连续五次失败，构建恢复从单点变成了模式。
   📌 **流程认知修正**：`release.yml` **不含** MCP Registry 步骤，Registry 是
   独立的 `mcp-publisher publish`（本轮已执行）。别以为打 tag 就两边都发了。
   🔴 **0.3.11 引入启动崩溃回归，已由 0.3.12 同日修复**：版本查找当时写成模块
   顶层 `from pyobfus_mcp import __version__`，cwd 含无 `__init__.py` 的
   `pyobfus_mcp/` 目录时（本仓库布局 + editable 安装）合并成 namespace package、
   `__init__.py` 不执行 → 导入期 `ImportError`，服务器起不来。
   ⚠️ **影响范围经实测更正（别沿用最初的判断）**：发 0.3.12 时曾按「启动崩溃、
   PyPI 上的 0.3.11 带此缺陷」定性并据此跳过间隔门。事后同环境对照实测发现：
   **普通 `pip install` 即使在遮蔽 cwd 下也不崩**（site-packages 的正规包优先于
   namespace portion，0.3.11/0.3.12 两版均验证）；崩溃**需要 editable 安装**——
   其 `__editable__` finder 解析子模块、而目录抢走顶层名。**即影响面是开发/CI，
   不是用户**。0.3.12 本身仍是正确修复，但当初传达的紧迫性被夸大了。教训写进
   §C-9 结论：本地那次同样的 `ImportError` 曾被误判为「测试环境伪影」——它不是。
   0.3.12 改为全程受保护的 `_package_version()`（包属性 → dist 元数据 → None
   跳过），补 subprocess 回归测试复刻 CI 命令，并验证过该测试真能抓住此 bug。

**已完成（2026-09-07，勿重复做）**：Open VSX 发布 + 上线复核 · 全量文档同步 ·
pre-commit 凭证扫描 · 两份归档文档的更正横幅 · 09-07 下载量快照 ·
发版 runbook 补 Open VSX 步骤 · **Glama 构建成功坐实** · Vaultwarden 账号
元数据补全 · 注册表账号入口落档。

---

- **Core `0.5.22`** = Python 3.14 remote-debug 硬化 advisory（此前 held 的
  `fe898c7`）。发布前三测试根 1253+93+7 全过、black/ruff/mypy 干净；tag
  `v0.5.22` 经 OIDC + PEP 740 发到 PyPI（`latest=0.5.22`，wheel/sdist 两个
  provenance endpoint 均 HTTP 200），GitHub Release 已建，Release/CI 全矩阵/
  CodeQL/Pages 均绿。README「What's new」横幅按流程写进了打 tag 前的同一 commit
  （`b17a50d`），PyPI 页面描述未落后。功能文档 09-04 那轮已同步，双份 `llms.txt`
  仍 byte-identical，本轮未再动。
  - **验证注意点**：全新无许可 venv 跑 `--check` **看不到**这条 advisory 属正确
    行为——`anti_debug` 是 Pro 功能，无许可时 `level` 被降级成 `community`。改用
    直接调 `PreflightChecker(protection_intent=True, target_python_min="3.14")`
    验证发布包，三种组合（3.14 触发 / 3.12 不触发 / 无保护意图不触发）均符合
    设计。下次验证这类 Pro 语境的 advisory 时直接走 API，别只看 CLI 输出。
- **`vscode-extension 0.4.2`** = Security 修复（`dd91387`，09-02 起 held 4 天）：
  "Generate pyobfus.yaml" 对 CLI 返回的配置路径做 realpath 规范化，要求文件名为
  `pyobfus.yaml` 且必须落在工作区内，拒绝符号链接逃逸。份量诚实说是防御性收紧，
  不是在堵正在被利用的洞。53 测试全过、lint/typecheck/打包干净，tag
  `vscode-v0.4.2` + GitHub Release（附 `pyobfus-0.4.2.vsix`）已建，并已核实该
  tag **未误触发** PyPI Release workflow。**Marketplace 手工上传待维护者执行**，
  上传后用 `curl` 核实公开 listing 返回 `"version":"0.4.2"`。
- **`pyobfus-mcp` 当日两发 `0.3.11` → `0.3.12`（均已完成全链路核验）**：原计划
  压着不发（`[Unreleased]` 只有一条退役 Registry URL 的元数据修复，不值得付一次
  手工 Glama Build-steps bump）。当天从 Glama instance 日志查出
  `serverInfo.version` 广播的是 mcp SDK 版本而非本包版本，内容分量改变 → 发
  **0.3.11**；随后 CI 抓到 0.3.11 引入的启动崩溃回归（版本查找写在模块顶层导入，
  遇 namespace 遮蔽即 `ImportError`）→ 同日发 **0.3.12**（崩溃类跳过间隔门，
  先例 vscode-extension 0.2.1）。PyPI `latest=0.3.12` + 两个 provenance 200、
  MCP Registry `isLatest`、GitHub Release 附 PyPI 原始产物，均已独立核验。
- **下载量复查（数据截止 09-05）**：`pyobfus` 日/周/月 52 / 520 / 1,796；
  `pyobfus-mcp` 10 / 199 / 824。每日序列显示发布日一律 117–151、非发布日一律
  6–52，五次发布形状完全一致。**09-01 的 SEO 小版本没有带来可观测的有机增长**
  （09-01 冲到 146/107，09-02 立刻回落到 19/6，09-03 为 18/19，与发版前非发布日
  无区别）——CLAUDE.md 里挂着的那个「等数据覆盖 09-02 再评价」待评项就此结案。
  09-05 的 52 是窗口内最高非发布日，但紧跟 0.5.21 发布且同日 MCP 已回落到 10，
  更像发布尾巴，需再看 2–3 个干净日。结论：下载量目前给不出需求信号，发版决策
  不应以它为依据。
- **下载量再查（2026-09-07，数据截止 09-06）**：`pyobfus` 日/周/月
  **158 / 561 / 1,809**；`pyobfus-mcp` **5 / 185 / 816**。**09-06 是 0.5.22
  发布日**，158 落在既有发布日区间（117–158）内，形状与前五次一致；month 相比
  上次的 1,796 基本持平，week 上升只是 158 进了窗口；MCP 本轮未发版，5 属低位
  非发布日。**这次取数不能结掉上一条挂着的问题**——「09-05 的 52 是否基线抬升」
  需要干净日，而 09-06 被发布污染，干净日自 09-07 起算，数据要等 09-08 之后再看。
  判断不变：仍无有机增长信号。
  - 取数补充：`/recent` 对两个包都会 429。可直接用
    `overall?mirrors=false` 每日序列自算 day/7d/30d——本次用 `pyobfus-mcp`
    做过口径校验，自算值与 `/recent` 实测 `5 / 185 / 816` 完全一致，限流时
    不必干等。

更新时间：2026-09-06（历史工程观察）：匿名 API 返回认证失败，不能作为目录健康检查口径，目录状态应使用公开页面和实测交叉核验。（私有记录：`docs/internal/archive/PUBLIC_DOCS_PRIVACY_MOVE_2026-11-16.md#m21`。）
另两处经证伪的旧结论：admin「Build steps」**不会自动跟版**（停在
`0.3.8`、跨过 0.3.9/0.3.10，2026-09-06 由维护者手工改到 `0.3.10`）；Glama 构建
**不读仓库里的 `pyobfus_mcp/Dockerfile`**，而是用 admin Build Spec 合成一份
Dockerfile（`debian:trixie-slim` + uv + mcp-proxy + `git clone` 后 checkout 当时
的 main tip），仓库那份只对人工审核有意义。仓库侧两处过期物料已修并推送
（`e967754`）：Dockerfile pin `0.2.0`→`0.3.10`、`glama.yaml` 由「Seven tools」
改为八工具并补上 `protect_project` 与 Copilot/CodeBuddy 客户端。已实测验证：干净
venv 装 `pyobfus-mcp==0.3.10` 后跑真实 MCP `initialize` + `tools/list` 握手，
8 工具齐全，introspection 侧无问题。构建仍连续失败于 Glama 自家 BuildKit 拉
`debian:trixie-slim`：09-05 `01a06fa7-…`（7 分钟，`context deadline exceeded`）、
09-06 `01a074ae-…`（1m38s，平台侧构建失败）、09-06 手工重试
`01a074b6-…`（2m，`AbortError: Build aborted`，其构建超时），三次均在任何 build
step 执行前失败；渠道恢复后需由维护者手工核查 Build steps 与后台重试，不阻塞本地开发主线。

更新时间：2026-09-04（`pyobfus` **0.5.21 已发布**——SARIF preflight +
两个 cross-file/preset bug 修复，见下方 gate 小节。`pyobfus-mcp` 仍 0.3.10、
`vscode-extension` 仍 0.4.1，本轮均未动。**下一小版本 `0.5.22` 内容已实现并
held 在 `[Unreleased]`：Python 3.14 remote-debug 硬化 advisory（触发条件方案
A）——用户决定过几天再发，发版四步（版本号/CHANGELOG/README 横幅/tag）待用户
通知，不自行发版。** 以下历史段保留 09-03 关账内容。）

更新时间：2026-09-03（`pyobfus` 0.5.20 与 `pyobfus-mcp` 0.3.10 已发布；
`vscode-extension` 最新仍为 0.4.1。开票流程限制与处理规则见私有记录。长尾词/AI 搜索优化
Wave A/B/C 均已于 2026-09-01 完成。Wave C 经用户明确批准作为独立
SEO 小版本发布：Core 0.5.20 / MCP 0.3.10 已在 PyPI、GitHub Release 与
MCP Registry 全渠道核实；Registry 0.3.10 为 `active` / `isLatest=true`。
0.5.18 正式发布已获用户明确批准
并完成。结构化 dry-run plan 与 syntax-only 构建后验证随后作为两个独立 commit
实现，经用户明确批准于 2026-08-30 组成 `pyobfus 0.5.19` 发布：tag `v0.5.19`
经 OIDC workflow 发到 PyPI，wheel/sdist 两个 Integrity provenance endpoint 均
HTTP 200，全新虚拟环境 `pip install pyobfus==0.5.19` 已核实带上两个新 flag，
GitHub Release 已建，Release / CI 全矩阵 / CodeQL 均绿。后续正式发布仍须单独
取得用户同意）

这份文档是当前项目状态和后续计划的中文单一入口，面向维护者日常查看。旧的
`ROADMAP.md` 和 `POST_V0.4_TODO.md` 保留为历史归档和详细来源，但后续日常
决策优先看本文。

## 2026-09-02 session 关账 / 下次 cold-start 交接

- **仓库与发布状态**：Core 0.5.20、MCP 0.3.10、VS Code 0.4.1 仍是最新
  公开版本；0.5.20/0.3.10 全渠道发布已经收口。本 session 的 tracked 修订均已
  推送到 `main`；关闭前仍应以 `git status`、`origin/main` 和 GitHub Actions
  实时结果为准，不在文档冻结会自行过期的 tip。
- **✅ `Core 0.5.21` 已于 2026-09-04 发布**（用户明确批准 push+tag）——SARIF
  preflight **加上**一并纳入的两个 cross-file/preset bug 修复。tag `v0.5.21`
  经 OIDC + PEP 740 发到 PyPI（`latest=0.5.21`，wheel/sdist 两个 provenance
  endpoint 均 HTTP 200），全新 venv `pip install pyobfus==0.5.21` 已核实带上
  `--sarif`，GitHub Release 已建，Release/CI 全矩阵/CodeQL 均绿。发布后首个
  main CI 曾因一处**脆弱的测试断言**（numeric-obfuscation 目录模式用子串
  `= 42` 检查，被随机 32 位 XOR 分量的十进制前缀 `42…` 误中）在单个 Py3.14
  matrix job 红一次；已改成基于解析 AST 的整数字面量断言（20 万次压力测试零
  误报），commit `1e62674` 推送后 main CI 转绿。产品代码正确、发布 wheel 不受
  影响，无需重新发版。详见 [`V0.5.21_RELEASE_PLAN.md`](../releases/V0.5.21_RELEASE_PLAN.md)。
  Community build marker 已
  完成设计，但仍为 P2；不能与 0.5.21 捆绑。国际 self-dogfooding 结论已进入
  AGENTS、贡献指南与 provenance 文档，当前只允许 audit/manual lane，不得把
  public wheel 自混淆。
- **✅ `Core 0.5.22`（当时 held，已于 2026-09-06 发布——详见本文顶部 09-06 块）= Python 3.14 remote-debug 硬化 advisory**
  （`FEATURE_EXPANSION_RESEARCH_2026-09-02.md` 推荐顺序 #3，用户 2026-09-04
  拍板做这个、触发条件用方案 A）。给 `pyobfus --check` 复用现有
  `compatibility_advisory` 类别新增一条 INFO advisory：当 effective build **同时**
  ①请求反调试保护（`config.anti_debug` = `--anti-debug` 或 commercial/maximum/
  trial 保护型 preset）**和**②目标 Python ≥ 3.14（`config.requires_python_min`
  楼层，否则回落运行解释器）时触发，提示用 `-X disable_remote_debug` /
  `PYTHON_DISABLE_REMOTE_DEBUG=1` 在解释器启动时关闭 PEP 768，诚实说明现有
  anti-debug 注入无法替代。不改 exit code、无源码/密钥泄露、SARIF 自动投影为
  note。代码/13 测试/docs（新 `REMOTE_DEBUG_HARDENING.md` + mkdocs nav + CHANGELOG
  `[Unreleased]` + README/llms/index）均已推 `origin/main`（commit `fe898c7`），
  三测试根全绿、CI 全矩阵/CodeQL 绿。（当时的 gate「用户决定过几天再发、发版待通知」已于 2026-09-06 由用户批准并执行，此处不再是生效指令。）
- **本轮文档修订**：重写了描述废弃工作流的 `docs/INTEGRATION_TESTING.md`，修了
  `docs/PACKAGE_INSPECTION.md` 与 INTEGRATION_TESTING 的死链，并把三个早已发布
  却漏在发现面的 Community flag（`--numeric-obfuscation`/`--strip-ai-artifacts`/
  `--incremental`）补录到 README/llms/index。
- **本轮真实安全加固**：VS Code 生成配置增加 workspace/symlink containment；
  draft Worker 把 WordPress 管理员凭据目标限制为公共 HTTPS origin。对应测试、
  CHANGELOG/README 与公开提交均已完成；这两项不改变 pyobfus-mcp 包边界。
- **外部跟踪**：Canopii maintainer 已验证，上游
  [canopii-cli#6](https://github.com/canopii-dev/canopii-cli/issues/6) 等待回复/重扫；
  按 P0 的四项标准验收，14 天无回复只 follow up 一次。MCP Trust Checker
  登记尚未执行；Claude plugin 仍只观察 approve/reject/补材料状态。
- **用户/流量证据**：最新 pypistats 数据只到 08-31，尚不能评价 09-01 SEO
  发版；等覆盖至少 09-02 后再比较发布日与首个完整非发布日。没有新增 issue/
  PR/Discussion 或 `dependency_advisory` 独立需求信号，不拆包、不刷评分。
- **索引职责**：README/llms 面向已发布用户能力，本轮计划不应提前写入；
  `ROADMAP.md`/`POST_V0.4_TODO.md` 是归档，不回填当前状态。活的仓内入口是本文，
  Claude 专属冷启动是根 `CLAUDE.md`，外部渠道看 `DISTRIBUTION_CHANNELS.md`；
  跨项目索引与两个 Claude project-memory namespace 需与本段同步。
- **非阻塞维护债**：本轮 Actions 全绿，但 runner 已提示 SHA-pinned CodeQL
  Action v3 将于 2026-12 弃用，当前 `actions/setup-python` 仍以 Node 20 action
  运行并被 runner 强制切到 Node 24；后续独立维护 commit 应核实官方新 SHA 后
  升级，不能为消 warning 放松 SHA pin。MkDocs 普通 build 成功；`--strict`
  仍被 39 条既有历史/内部归档链接 warning 阻断，本轮已修唯一相关的 Canopii
  失效锚点，其余按独立 docs-hygiene 批次处理，不与 0.5.21 功能实现捆绑。

## 一句话定位

pyobfus 是面向 AI 辅助开发时代的 Python 代码保护工具：保留纯 Python / AST
工作流、框架兼容、反向栈追踪映射、结构化 JSON CLI、MCP/VS Code 集成，并用
可验证的供应链与工具完整性证据建立信任。

核心策略不是追 PyArmor / Nuitka 的 native / bytecode VM 赛道，而是在
“可调试、可验证、可被 AI 工具正确使用”的代码保护工作流上拉开差距。

### 🆕 2026-09-02 Nuitka 借鉴方向与免费版水印决策

在不偏离 AST、框架兼容、AI 可操作和可验证交付这条原定线路的前提下，后续
持续吸收 Nuitka 的工程化优点，但不复制其编译器/安装器产品边界：

1. **统一可验证 build report（P2 · v1 已随 0.5.24 发布）**：把现有 dry-run plan、effective config、
   选中/排除原因、transform/保留统计、缓存判断、syntax/import 验证、输出摘要
   与 provenance 关系收敛到一个 versioned fact model；人类摘要、JSON、SARIF、
   provenance 都从同一事实源投影，避免口径漂移。
2. **持续验证矩阵（P2）**：明确区分 supported / tested / advisory-only，覆盖
   Python 版本、框架 preset、操作系统及 PyInstaller/Nuitka/Cython 交付组合。
3. **reason code 与社区兼容数据（P2）**：每个 excluded file、preserved symbol、
   disabled transform 都给稳定 reason code；框架例外优先沉淀为可审查 profile +
   regression fixture，不在 transformer 中继续堆不可解释分支。
4. **组合而非重造（长期原则）**：pyobfus 继续做保护前置层，由外部工具负责
   native compilation、onefile 与 installer；真实组合失败才升级 recipe/adapter。

关于“免费版增加水印”，代码审计确认 Community 输出**已经默认带可见 pyobfus
header**，另有 opt-in `--trace-marker`，Pro 还有独立 `--fingerprint` 法证水印。
决策不是新增隐蔽/强制防盗版层，而是把现有 header 正式升级为
**Community build marker（P2，设计已定、实现仍 gated）**：

- 默认保持透明 attribution，与当前行为兼容；comment-only、零运行时成本；
- 增加 machine-readable format/edition，但不宣称不可删除或可证明真实性；
- 原始文件字段只能是 project-relative path/basename，修复当前可能写入绝对路径
  的隐私风险；严禁 buyer/license/device/mapping/secret/PII 与任何 phone-home；
- 与 trace marker（AI 反向映射工作流）和 Pro forensic watermark（买家泄漏追踪）
  三层严格分离，Core/Pro 源码边界不变；
- 不把“删除一个开源注释”包装成 Pro 安全卖点；提供显式 policy 适配禁止 banner
  的企业构建环境，状态进入 config hash / dry-run / provenance。

完整设计、威胁模型、schema 影响与验收项见
[`COMMUNITY_BUILD_MARKER_DESIGN.md`](../../COMMUNITY_BUILD_MARKER_DESIGN.md)；扩展调研已同步
到 [`FEATURE_EXPANSION_RESEARCH_2026-09-02.md`](../research/FEATURE_EXPANSION_RESEARCH_2026-09-02.md)。
本节不授权版本号、tag 或正式发布；近期实现顺序仍以 SARIF、只读 review skill、
Python 3.14 remote-debug advisory 为 P1，build report / marker 排在 P2。

### 🎯 下一小版本：Core 0.5.21 = SARIF preflight + 两个 bug 修复（已实现，待发布）

用户于 2026-09-02 要求提前实现下一小版本，并拍板把本轮发现的两个 cross-file/
preset bug 修复**一并纳入 `0.5.21` 一起发**。**代码、测试、文档均已在本地实现
并全绿（core 1240 passed/1 skipped、MCP+integration 100 passed、black/ruff/mypy
全清、`python -m build`+`twine check` 通过），held 在各自 `[Unreleased]`；版本号、
tag、正式发布留待冷启动后单独批准，不要自行发版。** 目标窗口仍是 09-04～09-05
量级，但日期不是发布理由；发布前仍需真实 SARIF upload smoke（audit-only，不作
阻塞门）、一张 code scanning finding 截图和用户明确授权。

本版内容 = ①SARIF preflight + ②两个 bug 修复：

**① SARIF preflight**（`pyobfus/core/sarif.py` + `--check --sarif PATH`）：纯
projection，消费现有 `PreflightReport`，不二次扫描、不改 detection/severity/
`0-1-2` exit code；12 条 `PYOBFUS/<category>` 规则、severity→error/warning/note
映射、0→1 基列号转换、config-excluded suppression、parse-error invocation
notification；严禁 snippet/literal/绝对路径/license/mapping/secret 进入 SARIF，
`--sarif` 仅 `--check` 有效、原子写、写失败走结构化 error envelope。24 个测试用
vendored SARIF 2.1.0 schema 离线校验。文档 `docs/SARIF_CODE_SCANNING.md`（含
least-privilege GitHub Actions recipe）+ README/llms/index/CHANGELOG 已同步。

**② 两个真实 bug 修复**（`pyobfus/core/content_transforms.py` + `--level`
tri-state）：默认 cross-file 目录模式此前只做 name/import 映射，**静默丢弃全部
内容级变换**（`--string-encryption`/`--numeric-obfuscation`/`--strip-ai-artifacts`/
`--control-flow`/`--anti-debug`/`--dead-code` 以及 commercial/library/trial/maximum
等 Pro preset），退出码 0、无告警；另外 `--level` 默认值会把 preset 的 `pro`
level 覆盖回 `community`，使所有 Pro preset 不加 `--level pro` 就降级为社区输出。
两者均已修：单文件与 cross-file 现共用同一内容变换管线（不再分叉），`--level`
改 tri-state（同 issue #25）。8 个回归测试含跨文件运行时正确性。

SARIF 范围纪律（仍适用）：

- 只新增 `pyobfus --check PATH --sarif FILE`；SARIF 写文件，原 text/`--json`
  stdout 与 `0/1/2` exit code 均保持兼容；
- 复用完整 `PreflightReport`，新增单向 projection，不二次扫描、不另算风险；
- stable category rule ID、保守 severity mapping、deterministic fingerprint、
  config-excluded suppression、parse-error invocation notification；
- 只允许相对路径和固定安全消息，严禁 snippet/literal/绝对路径/license/mapping/
  buyer/device/secret 进入 SARIF；pyobfus 不持有 GitHub token，也不负责上传；
- 本版不捆 Community marker、build report、新 transform、MCP schema 或 VS Code
  改动，避免为了发版扩大回归面。

持续发布采用“有意义的小增量”而非空版本：

1. `0.5.21`：SARIF preflight，预计 09-04/05；
2. `0.5.22` 候选：间隔 3～5 天，Python 3.14 remote-debug 启动策略 advisory +
   现有 Community header 绝对路径隐私修复，须先完成专项设计；
3. `0.5.24`：统一 verifiable build report MVP；v1 schema 与实现 09-12 完成，
   同日经用户批准发布（PyPI `latest=0.5.24`，两个 provenance endpoint 200）；
4. `pyobfus-mcp 0.3.11` 独立节奏；当前 `[Unreleased]` 仅 Registry URL 修复，
   单独发版价值不足，需与 MCP conformance evidence 或真实 MCP 增量组合。

运营节奏目标约每周两个“可发布机会”，通常给每版至少 48～72 小时用于 CI、
渠道索引和下载观察；若验收证据不完整则跳过窗口。持续记录非发布日下载基线，
不得把 tag/CI/依赖解析尖峰误判为留存增长。正式版本号修改、tag、PyPI/GitHub
Release 仍沿用现有 gate，必须再次取得用户明确授权。

### 🆕 2026-09-02 国际 self-dogfooding / bootstrap 最佳实践调研

专项结论见
[`SELF_DOGFOODING_BEST_PRACTICES.md`](../../SELF_DOGFOODING_BEST_PRACTICES.md)。调研采用
GCC/Rust bootstrap、OASIS SARIF 2.1.0、SLSA 1.2、GitHub Code Scanning/
attestation 与 Reproducible Builds 官方资料，并参考 Diverse Double-Compiling
对循环信任的处理。结论不是“正式包自混淆”，而是四条分离的 dogfood lane：

1. **当前源码自分析**：先 artifact-only，再 SARIF audit-only；完成 triage、
   suppression 和稳定 identity 后，只阻断新增未豁免 high 与 parse error。
2. **稳定版 N-1 / checkout N 双通道 canary**：两版处理同一受控 fixture，比较
   file selection/reason/exit/runtime/unmap/verification 等语义；只有显式确定性模式
   才比较 bytes，避免把随机 Pro 输出差异误报为失败。
3. **release-candidate wheel 验证**：fresh venv 安装真实 wheel 后跑 canary，不能
   只测 editable checkout；发布后再核实 PyPI attestation/digest/public install。
4. **reproducibility probe**：变化 temp path/locale/timezone/hash seed/file order，
   将差异分类为预期随机性、版本变化或环境/path/time 泄漏。

2026-09-02 已实际运行 `--check pyobfus --offline --no-config --json`：扫描 41 files、
0 parse error、`8 high / 12 medium / 36 low / 3 info`。其中 `compile()`、规则定义内
`.pt/.pyx/.pye` literal、动态 config/mapping access 与公共 `__all__` 多为工具自身
有意行为，证明现在直接设 blocking gate 会误阻断；也证明不能把整个 `pyobfus/`
glob 排除。正确顺序是人工 triage → 精确、带 reason/owner/review condition 的
suppression → 两个观察窗口 → new-finding gate，且不得为 dashboard 变绿而削弱
通用规则。

`0.5.21` 产品范围仍只含 SARIF generator；自身仓库作为首个 manual/audit-only
真实上传 smoke，不声明未经完整比较的 `baselineState`，不在本版直接改 CI gate。
后续 maintenance increment 再加入 N-1/N canary + artifact-only self-SARIF job。
公开 Core/Pro wheel 当前不做 self-obfuscation：源码已经公开，保护收益为零附近，
却会破坏 auditability、source/wheel 对照、调试和可复现性。本文不授权 workflow、
版本号、tag 或发布变更。

## 当前状态

- **2026-09-01 SEO 小版本发布**：`pyobfus 0.5.20` 与
  `pyobfus-mcp 0.3.10` 已通过 OIDC 发布，四个 wheel/sdist Integrity
  provenance endpoints 均 HTTP 200，全新环境同时安装两个 wheel 并
  核实版本/manifest，GitHub Releases 已建。本次只改 README/FAQ、
  PyPI keywords 与 MCP Registry description，运行时和 schemas 不变。
  2026-09-02 Registry 端点恢复后已成功发布 0.3.10，公共 version endpoint
  独立核实为 `active` / `isLatest=true`，新版 intent description 已生效。

- **2026-08-28 发布完成**：`pyobfus 0.5.18` 与 `pyobfus-mcp 0.3.9` 已通过
  tag 触发的 OIDC workflow 发布到 PyPI，并分别创建 GitHub Release；四个
  wheel/sdist Integrity provenance endpoint 均返回 HTTP 200。MCP Registry
  0.3.9 已公开核实为 `active` / `isLatest=true`，全新虚拟环境从公开 PyPI
  安装 `pyobfus-mcp==0.3.9` 会解析到 Core 0.5.18，manifest 校验通过。

- **2026-08-24 发布完成**：`pyobfus 0.5.17` 与 `pyobfus-mcp 0.3.8` 已通过
  tag 触发的 OIDC workflow 发布到 PyPI，两个 wheel 的 Integrity provenance
  endpoint 均返回 HTTP 200；GitHub Releases 已创建。MCP Registry 0.3.8 已
  发布并公开核实为 `active` / `isLatest=true`。VS Code 扩展 `[Unreleased]`
  为空，本轮保持 0.4.1 不动。

- **2026-08-30 发布完成**：`pyobfus 0.5.19` 已通过 tag `v0.5.19` 触发的
  OIDC workflow 发布到 PyPI——`--dry-run --json` 新增 versioned `plan` 对象
  （effective config / 选中与排除文件及原因 / artifacts 交付角色，只给
  cwd-relative label，`apply_supported=false`），以及 opt-in `--verify-syntax`
  构建后内存 `compile()` 验证（不 import、不执行、不写 `__pycache__`，JSON 只
  声明 `syntax_valid`）。两个 wheel/sdist Integrity provenance endpoint 均
  HTTP 200；MCP 与 VS Code 扩展本轮无改动（`[Unreleased]` 均为空）。
- **2026-08-31 docs cleanup**（commits `4482eb7`/`f1c3e4a`/`ac6a572`/`e3ed135`）：
  ① `llms.txt` ↔ `docs/llms.txt` 两份孪生文件此前双向漂移（~5 commit），已完整
  对账为 byte-identical（`cmp` 干净、指针全 resolve、`mkdocs build` 核实
  `docs/llms.txt` 发布到站点根）；顺带刷新 `llms-full.txt`（MCP 工具表 5→8 个按
  shipped `tool_manifest.json` 校对、Versioning 段补到 0.5.19、示例 header→
  `v0.5.19`、Links `Roadmap`→`Current plan`）。`llms-full.txt` 无 `docs/` 孪生
  （llmstxt.org 规范只要求 `/docs/llms.txt`），非缺失。② mkdocs Home 页
  `docs/index.md` 补 headline 反向映射 / `--check` / 0.5.19 flags + 补全 Pro
  build-fusion 行 + 修过期 `--expire` 示例日期；`CONFIG_AWARE_CHECK_DESIGN.md`
  Rollout 段时态修正；`PROVENANCE_MANIFEST.md` 样例 JSON `pyobfus_version`
  0.5.13→0.5.19。其余候选（`AGENTS.md` / `pyobfus_mcp/README.md` 8 工具表 /
  `skills/pyobfus-protect/SKILL.md` / `templates/ai-integration/` / `_drafts/`
  0.4.0 营销稿 / 归档 docs）逐个核实无需改。
- 主包：当前 `pyobfus 0.5.20`（2026-09-01）；最新运行时能力仍来自 0.5.19
  的结构化 dry-run plan 与 syntax-only 构建后验证，以及 0.5.18 的配置感知
  `--check`。0.5.20 只更新发现元数据和 README/FAQ，不改变运行时。
- MCP 包：当前 `pyobfus-mcp 0.3.10`（2026-09-01，Registry 于 09-02 补发布）；
  最新工具能力仍来自 0.3.9 的默认开启 `use_project_config`，依赖下限为
  `pyobfus>=0.5.18`。0.3.10 只更新发现元数据，工具行为和 schemas 不变。
- VS Code 扩展：`0.4.1` 已 tag + GitHub Release 发布（P2-33，"Why trust this
  extension" 小节强化 Nx Console 事件对比 + CodeQL/CI 签名信号），**Marketplace
  手工上传也已由用户完成**——微软 "[Succeeded]" 确认邮件已收到，公开 listing
  `curl` 核实已返回 `"version":"0.4.1"`。
- 🆕 **新增 `scripts/check_unreleased_changelogs.py`**：本轮发布前发现
  `pyobfus-mcp`/`vscode-extension` 两份 CHANGELOG 的 `[Unreleased]` 内容已经
  held 了几天没人想起来一起发——写了个脚本扫描仓库内三份 CHANGELOG 的
  `[Unreleased]` 段落，已接入本地专用的 `docs/internal/PYPI_RELEASE_GUIDE.md`
  发布前检查清单，避免同类遗漏再犯。
- Glama admin「Build steps」已于 2026-08-24 自动更新到
  `pyobfus-mcp==0.3.8`；21:09 的新测试已确认 success（12.1s），安装日志为
  MCP 0.3.8 + Core 0.5.17，实时 `ListToolsRequest` 返回完整 8 工具及新增
  `verify_dependencies_online` schema。新公开 API 仍返回 `tools: []`，现已由
  成功实例日志反证为纯 Glama 目录同步问题，非我方包或配置问题。
- GitHub：主分支健康，当前公开 issues/PRs 为 0，CI/CodeQL 全绿。
- README/`llms.txt`/两个 `pyproject.toml`/`server.json` 的 AI 客户端定位
  文案已补 GitHub Copilot + CodeBuddy（实时搜索核实后添加，非训练记忆），
  README tagline 结尾改成"any MCP-compatible AI agent"泛称。
- ✅ **v0.5.14 那次 PyPI description 落后一个版本的问题已随 0.5.15 自然翻新**
  （新包快照带上了正确的 README 横幅），流程教训已固化进 `CLAUDE.md` 发布
  流程清单（README 横幅须在打 tag 前的同一提交里更新），0.5.15 发布时已
  实际验证生效，不再是待办。
- 近期下载（2026-08-20 发布前快照，pypistats.org）：`pyobfus` day/week/
  month `26 / 295 / 1,912`；`pyobfus-mcp` `8 / 124 / 687`。较 08-17 安静基线
  （`9/206/1,870` / `0/46/581`）周环比明显上升（pyobfus +43%，mcp +170%），
  但按历史经验（发布后 1-3 天的跳变多为 CI/依赖解析噪音），暂不当作真实
  有机增长信号——下次复查时对比是否回落。
- **2026-08-21 周期性复查**：下载量快照与 08-20 基线**完全一致**（pyobfus
  `26/295/1,912`、mcp `8/124/687`），发布后的跳变未再放大，维持"发布噪音
  而非有机增长"判断，无需调整任何动作；Glama 与 Claude plugin 状态复查亦无
  变化（详见 P0 小节与 `docs/DISTRIBUTION_CHANNELS.md`）。
- **2026-08-24 下载量复查（pypistats.org，数据截止 08-23，不含当天新发布）**：
  `pyobfus` day/week/month `27 / 502 / 2,059`，相对 08-20/21 基线周 +70%、
  月 +7.7%；`pyobfus-mcp` `11 / 242 / 772`，周 +95%、月 +12.4%。但 overall
  日序列显示增量高度集中于发布日：主包 08-17/20/22 分别 `124/119/151`，
  MCP 08-17/22 分别 `95/110`，到 08-23 已回落为 `27/11`。因此只记录为
  “周/月累计上升”，不升级为自然用户增长信号；pypistats 会排除已知镜像，
  但仍包含 CI/CD 下载。下一次最早在数据覆盖 08-24 发布后 2-3 天时复查，
  且仍以非发布日基线是否抬升为判断标准。
- **2026-08-26 首次 post-release 复查（数据截止 08-25）**：08-24 发布日
  `pyobfus` / `pyobfus-mcp` 分别为 `137 / 99`，08-25 随即回落为 `27 / 8`；
  最新 day/week/month 为 `27/512/2,178` 与 `8/245/874`。GitHub 仍为
  6 stars、2 forks、0 open issue/PR，Discussions 无新评论；08-24 clone
  `268/31 unique`，08-25 回落为 `10/6 unique`。维持“发布/自动化噪音，尚无
  有机增长或 dependency_advisory 独立需求信号”判断。完整证据见
  `docs/archive/research/EXTERNAL_CHANNEL_SNAPSHOT_2026-08-24.md` 的 08-26 复查小节。
- **2026-09-02 第二次周期复查（数据截止 08-31）**：最新 day/week/month 为
  Core `31/376/2,338`、MCP `6/232/1,090`。剔除发布日后，Core 08-25--31
  均值/中位数为 `26.4/27`，与安静基线一致；MCP 为 `13.5/12`，虽略高但样本
  短且紧邻密集发布，不升级为有机增长。GitHub 14 天为 `1,999 clones / 202
  unique`、`214 views / 85 unique`，仍有明显发布尖峰；6 stars、2 forks、0
  open issue/PR，Discussion 无新反馈。数据尚未覆盖 09-01 的 0.5.20/0.3.10，
  待至少覆盖 09-02 后再做该版本专项复查。
- **开票流程限制**：企业开票需求暴露了 guest checkout 与 send-invoice PDF 的限制；按私有 runbook 在 Stripe 外开票，不据此推断团队许可或企业功能需求（细节见私有记录）。
- **2026-08-24 发布后反馈全量审计**：GitHub 当前 0 open issue、0 open PR；
  Discussions 共 6 条，最新项目公告仍为 08-01 且 0 评论，尚无人提到
  `dependency_advisory` 或要求脱离混淆单独使用。仓库已有 6 stars / 2 forks；
  过去 14 天 GitHub Traffic 为 155 views / 65 unique visitors、1,480 clones /
  158 unique cloners。克隆量同样由 08-17/20/22 发布日尖峰主导，但 08-23
  仍有 10 个 unique clones，是比“仅下载量”稍强、但仍不足以证明留存的弱
  兴趣信号。来源包括 GitHub、Google、Bing、PyPI、ChatGPT；Stripe/Jira 各
  只有 1 个来源访问，不能解释为购买或企业采用。VS Code Marketplace API：
  0.4.1、3 installs、124 downloads，无可识别的真实评分/评论信号。最新 main
  CI、CodeQL、Pages 及两个 release workflow 全绿。
- 同类工具扫描确认不能把 `dependency_advisory` 当成空白赛道：Python/PyPI
  已有名为 `slopcheck` 的独立工具，另有 `slopscan`；npm 侧同名 slopcheck
  已扩展到 markdown/agent rule 文件、unpublished/security-hold 检测。近期研究
  也在做已注册包的年龄、发布次数、作者/仓库等概率式风险判断。当前 pyobfus
  的“只证伪不存在的声明依赖”定位仍诚实，但若将来独立，差异化不能只停留
  在 PyPI 404 检查，应优先考虑 AI-agent JSON/SARIF 工作流和注册后可疑度证据。
- **2026-08-22 追加（非发布，held 在 `[Unreleased]`）**：一次竞品/MCP 安全
  调研顺带产出两处已核实的诚实文档更新——`docs/COMPARISON.md` 补 PyArmor
  VMC（可逆 VM 字节码）/ECC（不可逆 C 编译）函数体虚拟化模式的技术细节，
  先查证官方 features 文档才落笔（最初 WebSearch 摘要在两份官方 GitHub
  changelog 里都对不上号，坐实"不能直接采信搜索摘要"）；`docs/MCP_SECURITY_SCAN.md`
  新增 SSRF 自查小节，grep 全部 `pyobfus_mcp` 源码确认零出站 HTTP/URL-fetch
  代码路径，SSRF 类风险（OWASP 数据：7000+ 公开 MCP server 中 36.7% 中招）
  对当前工具面不适用。顺带用 PyPI JSON API 核实 PyArmor 最新版仍是 9.2.6
  （2026-07-27，非搜索摘要含糊提到的"9.2.7"）；`docs/ROADMAP.md` 里旧的
  "9.2.6（June 2026）"月份有误，但那是已归档的历史扫描快照，按惯例不回溯
  改写。两个 commit（`1616e5a`/`462213f`）已推送，等下次自然发布节奏带上。
- **2026-08-22 又追加（同日新增，非发布，held 在 `[Unreleased]`）：
  `--check` 新增 `dependency_advisory` 类别**——源自
  `~/projects/NEXT_TOOL_OPPORTUNITY_SCAN.md` 机会扫描的 A1 候选（Python
  vibe-coding 安全检查/hallucinated-dependency 检测），user 拍板"先做成
  pyobfus 内部 advisory 做低成本验证"。检测 `requirements*.txt`/
  `pyproject.toml` 声明的依赖是否在公开 PyPI 上真实存在，命中"不存在"时
  给出 MEDIUM 级 risk（含 slopsquatting 说明 + 自定义 index 场景下调低置信度
  的 caveat）。**CLI 默认联网**（`pyobfus --check` 会真的发 PyPI 请求，
  `--offline` 关掉）；**MCP 侧 `check_obfuscation_risks` 默认离线**
  （新增 `verify_dependencies_online` 参数需显式传 `true` 才联网）——两者
  刻意不同默认值，是为了不让 pyobfus-mcp 已经建立的"零出站网络"安全姿态
  被静默打破。这也是仓库第一次出现出站网络调用，**上面那条"SSRF 自查……
  零出站 HTTP 代码路径"的结论已随之更新**（`docs/MCP_SECURITY_SCAN.md` 已
  同步修订，不是删除旧结论而是记录"新增一条、为什么它不构成 SSRF 模式"）。
  新模块 `pyobfus/core/dependency_advisory.py` + 新 cookbook
  `docs/DEPENDENCY_ADVISORY_COOKBOOK.md`（含诚实的能力边界：只能证伪"名字
  不存在"，抓不到"已被抢注"的更危险场景）。21+6 个新测试，三个测试根
  +black/ruff/mypy（含 CI 实际用的 `mypy pyobfus/ pyobfus_pro/
  pyobfus_mcp/pyobfus_mcp/` 联合调用）全绿。**用户已明确要求这次先只提交
  到 main、不升版本号，等用户后续通知再发布**——不要在没有新指示的情况下
  自行打 tag/发布。发布前用户还要求：持续关注真实使用情况（GitHub
  issue/反馈）、可能主动征求用户意见、并观察同类竞品动态，作为后续
  "留在 pyobfus 内部" vs "拆成独立包/品牌"决策的依据，详见机会扫描文档
  与 memory `project_next_tool_opportunity_scan_2026-08-22.md`。
- **2026-08-22 又一轮（同日，两个独立 commit `8d0fc0c`/`c864bdf`）：AI-agent
  面向的 Pro 引导审计 + 一个真实存在的文档自相矛盾被发现并修正**。用户想
  给 AI agent 补"如实"的 Pro 引导（安全完整性/一次性付费/大项目不受限
  三点），动手前先审计全项目现有的 AI 面向提示（`ai_hint`/`pro_value`/
  `recommend_tier`/`llms.txt`/`SKILL.md` 等）——发现 README 自相矛盾：
  一处脚注说"Community Edition 无文件/行数限制"，另一处 FAQ 对比表却说
  "Free tier: Clear limits (5 files/1000 LOC)"。**实测验证**：
  `community_edition()` 的 5 文件/1000 行上限只在 legacy `--no-cross-file`
  路径和单文件模式生效，cross-file 模式（**当前默认**）和**所有具名
  preset**（含 `safe`/`balanced`/`aggressive`）从未接入这个检查——真实
  多文件项目今天在 Free 版上默认就是无限制的，测试套件也只用
  `--no-cross-file` 测过这条限制，从未覆盖默认路径，因此从未被发现。
  **用户拍板"改文档不改代码"**（不为此引入对现有 Free 用户的破坏性行为
  变更）——commit `8d0fc0c` 修正 README/`trial_cli.py`/`recommend_tier`/
  `config_schema.py`(+ 重新生成 vscode schema) 五处失真表述，改成更强的
  诚实卖点："pyobfus 无论 Free/Pro 都没有项目规模限制，对比 PyArmor 试用版
  实测约 935-940 行/文件封顶"。`docs/COMPARISON.md` 本身这块内容**一直是对的**
  （已有完整实测方法论），只是 README 和 CLI 文案漂移掉了。commit `c864bdf`
  在 `llms.txt`+`SKILL.md` 新增"何时该提 Pro"小节（只在扫描真给出
  `pro_value`/`pro_action` 信号时才提，给精确数字不给模糊形容词，绝不拿
  项目规模当理由）+ `_pro_unlock()` 新增 `pricing_model: "one_time"` 字段。
  三个测试根+black/ruff/mypy 全绿，两个 commit 已推送，CI（含
  VSCode Extension CI，因改了 schema 文件触发）全绿。
- 外部分发状态：
  - Glama 旧公开 API 路径
    `/api/mcp/v1/servers/io.github.zhurong2020/pyobfus-mcp` 当前返回
    `not_found`；公开页面 `/mcp/servers/zhurong2020/pyobfus` 仍可打开，页面内
    可解析到 8 个工具名。下一步不是改 pyobfus-mcp 代码，而是确认 Glama 当前
    推荐的 public API / listing 查询路径，并在 Discord `#support` 跟进旧路径
    失效或同步状态。维护者 2026-08-17 手工复核对应 Discord 频道：暂未看到
    Glama 回复，本轮跳过，等待外部反馈或下一次周期复查。
  - Claude plugin submission 已由维护者在 Console
    `/plugins/submissions` 于 2026-08-17 手工复核：`pyobfus` 仍为
    `Submitted and pending review`，日期 Aug 2；提交描述里的
    `One-call protected_project workflow` typo 仍存在，继续机会性修复，不为
    typo 单独重提。

## 已完成的关键能力

### Community / Core

- `--check` 风险扫描：eval/exec、动态属性、框架反射等。
- `--init` 自动生成 `pyobfus.yaml`。
- `--unmap` 反向映射 obfuscated stack trace。
- `--trace-marker` 在输出文件里写入可恢复提示，帮助 AI 或开发者找到 mapping。
- 全局 `--json`，适合 CLI、MCP、IDE 可靠调用。
- 框架预设：FastAPI、Django、Flask、Pydantic、Click、SQLAlchemy、ML。
- `--strip-ai-artifacts`、`--numeric-obfuscation`、`--provenance-manifest`。

### Pro

- Selective Opacity、Runtime String Vault、forensic watermarking。
- device/expiry/period license binding。
- `--seal-code`、`--scrub-traceback` / `pyobfus-unscrub`。
- import obfuscation、embedded encrypted data、runtime policy、anti-debug。

### AI / IDE / MCP

- `pyobfus-mcp` 暴露 8 个工具，返回稳定 JSON contract、`ai_hint` 和
  `next_tool`。
- MCP tool-description integrity：`pyobfus-mcp-verify`。
- VS Code 扩展已支持风险诊断、反向栈追踪、生成配置、右键 obfuscate、
  Pro trial/unlock funnel、`pyobfus.yaml` IntelliSense。
- 2026-08-14 起，VS Code 的 Reverse Stack Trace 流程开始利用 trace marker
  的 `mapping=...` 提示来定位 mapping 文件选择器。

## 竞品与最佳实践判断

### 竞品现状

- PyArmor 9.2.x 继续加深 RFT / BCC / JIT / Themida / VMC / ECC / runtime
  assert / mix-str 路线，优势是 bytecode/native/runtime 不透明交付。
- Nuitka Commercial 强调 data hiding、protected data files、encrypted output、
  traceback encryption、compiled delivery。其 traceback encryption 当前仍是对称
  加密，并称未来计划支持非对称。
- SOURCEdefender 是 `.pye` import-hook 加密产品，AES-256、TTL、PyInstaller
  bundling，偏 opaque encrypted-file delivery。

这些产品验证了“更强 runtime/data protection”有需求，但它们主线不是
AI-debuggable workflow。pyobfus 不应把 v0.6 的主目标变成模仿 native VM 或
bytecode 加密。

### 🆕 2026-08-20 竞品 + 生态扫描（实时搜索核实，非训练记忆）

完整版见 `docs/ROADMAP.md`「Planning refresh from 2026-08-20」小节，中文摘要：

- **PyLocket——一个此前未扫描过的新对手**，定位比 SOURCEdefender 更"完整平台"：
  逐函数字节码加密（非整文件）+ 设备绑定密钥（激活时下发、从不内嵌进产物）
  + anti-debug/anti-VM/内存保护 + 内置 licensing/delivery/checkout 全套商业化
  基础设施。仅支持 **Python 3.12-3.14**（比 pyobfus 的 3.9-3.14 窄），定价
  是订阅 + $4/激活许可（与 pyobfus $45 一次性完全不同形态）。**关键发现**：
  它的官方文档/营销材料完全没有提到调试支持、traceback 处理或 AI 辅助工作流
  ——在 pyobfus 主打的"可调试保护"这条赛道上，PyLocket 并不构成竞争，它拼的
  是防篡改强度和商业化完整度。**不追它的逐函数加密架构**（仍属于此前反复
  排除的 native/opaque-runtime 主线），但值得诚实加进 `COMPARISON.md`。
- **MCP 安全扫描生态已经成熟**：Cisco `mcp-scanner`、Invariant `MCP-Scan`
  等可信品牌工具出现，且研究反复确认"目前没有被广泛采纳的公开 MCP server
  认证/审查标准"——这是给 `pyobfus-mcp` 加一个新信任信号的低成本机会（跑
  Cisco 的扫描器、结果干净就公开引用，同 OpenSSF badge 的逻辑）。
- **PEP 740 attestation 采用率仍然很低**（360 个最热门 PyPI 包里只有约 5%
  已上传 attestation）——pyobfus 已经做了，且比生态平均水平领先很多，值得
  在定位文案里继续强调，不是"已经普及、不再是差异化"的东西。
- **VS Code Marketplace 恶意插件浪潮在加剧**（GlassWorm/WhiteCobra 蠕虫式
  campaign、Open VSX 08 月下架 77 个"evil-twin"插件、Nx Console 带
  Verified-Publisher 徽章却在 05 月被植入凭证窃取器影响 220 万安装量）——
  **"Verified Publisher" 徽章现在被行业公认为不可靠信号**，反向验证了
  pyobfus 一直坚持的策略（不靠徽章，靠 OpenSSF/PEP740/CodeQL-clean/
  Apache-2.0 可审计这类结构性可验证信号），值得把这些信号在 Marketplace
  listing 文案本身里做得更显眼，不能只放在 README 里点进去才看到。
- **Python 3.14 free-threading（PEP 779）已从实验特性转正**——pyobfus 声称
  支持 3.9-3.14，但 Pro 运行时组件（Runtime String Vault、license binding、
  anti-debug）目前没有针对 free-threaded build（`python3.14t`）做过验证，
  是一个此前没被标记过的真实兼容性缺口（不是假设性的）。
- decompiler 生态对现代 Python（3.8+）依然不成熟——重新确认（不是新发现）
  P3-1 `--output-pyc` spike 不需要因此提高优先级。

### 国际最佳实践

- PyPI PEP 740 / Integrity API 让 release provenance 成为公开信任面。
- PyPI 自己也明确：attestation 证明包从哪里来，不证明代码一定可信。
- PEP 770 建议 SBOM 使用 CycloneDX 或 SPDX，优先 UTF-8 JSON，包含创建时间、
  creating tool、主组件、组件关系和软件标识。
- CycloneDX CLI 已支持 validate、sign、verify、convert、diff、merge、add files。
- MCP 2026-07-28 方向是 stateless core、cacheable list results、header routing、
  auth hardening。
- MCP Authorization 仍明确区分：HTTP transport 才走 OAuth；stdio server 应从
  环境拿凭据，不应照搬 HTTP OAuth。
- MCP Registry `server.json` schema 越来越重视 repository ID、package hash、
  exact version、命令参数注入风险等 trust metadata。

## 后续优先级

### P0：外部状态继续跟进

1. Canopii `canopii-cli#6` 回复与解决状态
   - **2026-09-02 已提交**：<https://github.com/canopii-dev/canopii-cli/issues/6>，
     请求按 `pyobfus-mcp==0.3.10` PyPI artifact / Registry 声明的
     `pyobfus_mcp` subfolder 重扫，并修正 FastMCP 8 工具未提取的问题；提交时
     issue 为 Open、暂无回复。
   - 我方已先修复审计中确有价值的两项纵深防御：VS Code 生成配置的 workspace
     containment（`dd91387`）及 Worker `WP_BASE_URL` 公共 HTTPS origin 限制
     （`450718c`）；不把 sibling 路径误报当作不处理真实建议的理由。
   - 后续外部状态复查时查看 issue 的 comment/state；若上游要求最小复现、
     artifact 或 extractor fixture，优先提供，不等待下一次发版。
   - 上游重扫后必须核实四项，而非只看总分：① latest 至少为 v0.3.10；
     ② 识别 8 个 tools；③ `pyobfus_pro/`、`examples/`、VS Code/Worker 不再计入
     MCP 包 evidence；④ PyPI PEP 740 provenance 是否被识别。把结果同步回
     `DISTRIBUTION_CHANNELS.md` 与外部快照。
   - 14 天无回复时只做一次简短 follow-up；若明确关闭且不支持 package/subfolder
     scope，则记录工具局限并停止为分数投入。修正前不嵌 39/F badge，也不为
     提分改变产品安全边界。

2. Glama public API / listing 状态
   - 2026-08-17 手工复核 Discord 对应频道：暂未看到 Glama 回复。
   - 继续在 Glama Discord `#support` 等待 / 跟进，但本轮不阻塞本地工作。
   - 每次冷启动同时检查旧 API 路径和公开页面能否列出 8 个工具。
   - 找到 Glama 当前推荐 API 后，替换旧的 `tools: []` 检查口径。
   - 不为 Glama 单独改 pyobfus-mcp 代码，除非 Glama 给出可复现的本地问题。
   - **2026-08-17 证据**：mcp 0.3.6 发布后照惯例重新 pin Build steps，
     触发的新构建（`01a00e39-...`）15 分钟后失败，`ECONNRESET`/"aborted"，
     卡在拉取 `debian:trixie-slim` 基础镜像元数据这一步——与 08-07 那次失败
     （`context deadline exceeded`，同一卡点）是**第二个独立复现实例**，
     错误签名不同但卡点相同，指向 Glama 构建集群拉取该 base image 的网络层
     问题，与 pyobfus-mcp 包/配置无关（Build steps 已确认正确显示
     `pyobfus-mcp==0.3.6`）。
   - **2026-08-20 第三方独立复现（不是我们自己的数据点）**：user 转发
     Glama `#support` 频道全文，至少 3 位其他 maintainer（Considus/Andrei
     Lungeanu/ojkingston）报了完全相同的 `debian:trixie-slim` 构建卡点和
     错误签名，累计 5+ 个互不相关的 server 撞到同一故障；另有 maintainer
     （mellowmelomel/nolpak14/Cabal_hunter）独立报了与我们完全一致的
     "页面工具正常、公开 API 却 `tools: []`/字段陈旧"症状。两点均坐实此前
     判断——纯 Glama 平台侧构建基础设施 + 目录同步层问题，与 pyobfus-mcp
     包/配置无关，继续不需要我方改代码。Frank/Glama team 对频道内所有报告
     （含我们的两条）都尚未回复，看起来在处理积压，**用户决定不主动追发
     消息**。详见 memory `glama_zero_tools_repro_2026-08-07.md`。
   - **2026-08-21 复查**：旧 API 路径仍 `not_found`；公开页面正常且列出
     全部 8 个工具，但页面版本元数据仍停在 v0.5.13（当前 0.5.15）——维持
     "Glama 侧目录同步陈旧"判断。Discord `#support` 与 Recent Tests 两项
     需 user 登录后手工查，本轮未变化。

3. Claude plugin marketplace
   - 2026-08-20 user 再次核实 Console 页面：仍为 `Submitted and pending
     review`，日期 Aug 2，提交描述里的 `protected_project` typo 也仍在。
   - 2026-08-21：Console 登录墙，程序化无法核实，维持 user 手工复查。
   - 后续每轮外部状态检查只需确认是否出现 approve / reject / 补充信息。
   - 如 Anthropic 给出修改入口，再顺手修 `protected_project` typo 为
     `protect_project`。

### ✅ 已发布（原 P1/P2 打磨项，2026-08-17 三包发版后收口）

1. `P2-25` VS Code trace/config workflow polish — **已发布于 `vscode-extension`
   0.4.0**（tag + GitHub Release + Marketplace 手工上传均已完成，`curl` 核实
   公开 listing 已返回 `"version":"0.4.0"`）。
     - Reverse Stack Trace 利用 `--trace-marker` 自动定位 mapping 文件。
     - Reverse Stack Trace 复用共享 CLI 错误提示；旧版 pyobfus / 解释器错误现在
       给出和 obfuscate / generate-config 一致的 Upgrade / Select Interpreter
       动作入口。
     - Obfuscate with pyobfus 识别配置 unknown-key 错误，并提供打开自动发现的
       `pyobfus.yaml` 动作入口。
     - Core `pyobfus --validate-config --json`（`pyobfus` 0.5.14 已发布）已有
       稳定 JSON contract。
     - VS Code 已新增 `pyobfus: Validate pyobfus.yaml`，基于 JSON contract 显示
       validation 摘要，并把错误/警告写入 pyobfus output channel。
   - 该轮 trace/config polish 已可收束；除非实际使用发现新痛点，不继续扩大
     VS Code scope。
   - 原则：只做小而确定的 UX 改善，不改变 core 语义。

2. `P2-28` MCP Registry / `server.json` schema hardening — **已发布于
   `pyobfus-mcp` 0.3.6**（PyPI + MCP Registry，`isLatest=true` 已核实）。
   - 用官方 `2025-12-11` schema 重新验证 `pyobfus_mcp/server.json`，并补充
     GitHub repository stable ID `1093960892`。
   - `fileSha256` 暂不补：PyPI 有 wheel/sdist 多 artifact，填错单一 hash 比不填
     可选 hash 风险更高。
   - 已明确 HTTP OAuth / Server Card 对当前 stdio server 不适用。
   - 新增 `test_version_metadata.py` 回归测试，防止版本号三处（`__init__.py`/
     `pyproject.toml`/`server.json`）再次漂移。
   - ✅ Glama admin「Build steps」字段已由用户手工改成 `0.3.6`（确认无误），
     但触发的新构建随后失败（`ECONNRESET`，Glama 自家基础设施问题，非我方
     配置问题）——详见 P0 小节。

3. `P2-26` obfuscated-output SBOM + provenance manifest — **已发布于
   `pyobfus` 0.5.14**。
   - 在现有 `--provenance-manifest` 基础上扩展：manifest 保留原字段和
     integrity digest，同时新增 input SHA-256、可用时的 git commit，以及
     CycloneDX-compatible `cyclonedx` 子结构（file components + input/output/
     mapping relationships）。
   - 用户文档已补 `docs/PROVENANCE_MANIFEST.md`，README / `llms.txt` 已同步。
   - CLI 已新增 `--verify-provenance-manifest`，可校验 pyobfus manifest shape、
     CycloneDX-compatible relationships 和本地 integrity digest，并支持 JSON 输出。
   - 当前先不扩独立 `--sbom` 入口；只有当用户或外部工具明确需要 standalone
     CycloneDX 文件时，再单独开后续项。
   - 价值：竞品能保护代码/数据，但通常不给"被保护产物"的供应链记录。
   - 口径：这是 provenance / reproducibility / tamper-evidence，不是"证明代码可信"。

4. `P2-27` attestation verification helper / trust report — **docs-first 已发布**
   （新增 `docs/RELEASE_PROVENANCE_VERIFICATION.md`）。
   - 2026-08-17 三包发版后已重新核实：PyPI JSON API 最新版本
     `pyobfus 0.5.14`、`pyobfus-mcp 0.3.6`；四个最新 wheel/sdist 的 PyPI
     Integrity API provenance endpoint 均返回真实 `HTTP 200`（非文本平移）。
   - 文档给出 `pypi-attestations verify pypi` 的完整验证口径；当前不手写
     sigstore / DSSE 校验逻辑。
   - 输出要诚实：证明发布身份和产物 digest，不证明代码没有漏洞或恶意。

### ✅ P1：`P2-29` compatibility checks — 已发布于 `pyobfus` 0.5.15（2026-08-20）

针对真实交付组合补诊断与文档，**未新增任何 transform**（遵守"明确不做"）。

- **`--check` 新增 `compatibility_advisory` 类别**（`pyobfus/core/preflight.py`，
  severity `low`/`info`，不改动 `exit_code` 语义，不阻塞 CI）。自动流入 VS Code
  红线（`diagnosticsProvider.ts` 消费 `Risk` contract，`low→Information`/
  `info→Hint`）与 MCP `check_obfuscation_risks` 工具（包裹 `PreflightChecker`）——
  **VS Code / MCP 无需改代码**。
  - import-hook / 加密文件生态：`import sourcedefender`、`.pye` 字面量、
    `sys.meta_path` 赋值/变更、`importlib.abc` 子类。
  - 编译打包：`import nuitka` / `import Cython` / `.pyx` 字面量。
  - model-serving：检测到 `ml` preset 时追加一条 `info` 级建议，指向保留
    mapping 做反向栈追踪。
- **三篇 cookbook**（`docs/`）：`IMPORT_HOOK_COOKBOOK.md`、
  `COMPILED_PACKAGING_COOKBOOK.md`、`MODEL_SERVING_COOKBOOK.md`，沿用
  `PYINSTALLER_COOKBOOK.md` 的 compose-not-compete 格式。
- **两个端到端复现示例**（`examples/`，参考性、不进 pytest）：
  `examples/import_hook/`（标准库自定义 import hook，无需付费依赖即可跑通）、
  `examples/compiled_packaging/`（Cython，免费）。
- 回归测试：`tests/test_preflight.py` 新增 9 条 `compatibility_advisory` 用例。
- 后续机会（未并入本轮）：`--check` 接入已配置 `--config` / `exclude_patterns`
  以减少真实组合的误报，属独立行为改动，留作单独小项。

### ✅ 2026-08-20 扫描新增，2026-08-22 三包发布收口

用户要求"依次完成上述所有功能，但等几天再发布"——四项实现+验证+提交到 main
后 held 了两天（沿用本项目一贯的"功能先合并、发布单独 gate"节奏），
2026-08-22 统一切版本号发布（`pyobfus` 0.5.16 / `pyobfus-mcp` 0.3.7 /
`vscode-extension` 0.4.1，各自独立 tag + PyPI/MCP Registry/Marketplace 全渠道
核实）。发布前用新写的 `scripts/check_unreleased_changelogs.py` 核对，
确认三份 CHANGELOG 均已清空 `[Unreleased]`。

1. ✅ `P2-30` **已发布于 `pyobfus` 0.5.16**。`docs/COMPARISON.md` 加了
   `### pyobfus vs PyLocket` 完整小节——诚实列出它的真实优势（逐函数字节码
   加密+设备绑定密钥，防篡改强度确实比 pyobfus AST+Pro vault 强），同时点出
   三个真实差距（Python 版本覆盖更窄、订阅+按许可计费 vs 一次性 $45、完全
   没提调试/AI 工作流支持）。
2. ✅ `P2-31` **已发布于 `pyobfus-mcp` 0.3.7**（PyPI + MCP Registry，
   `isLatest=true` 已核实）。实际跑了 Cisco `cisco-ai-mcp-scanner`（PyPI 真实
   工具，非模拟）扫真实发布的 `pyobfus-mcp` 0.3.6（干净 venv 装的 PyPI 包，
   非本地开发版）——**8/8 工具 SAFE，0 findings**（YARA + 依赖漏洞审计两个
   离线 analyzer，不需要 API key）。过程中撞到扫描器自己的一个 CLI bug
   （`vulnerable-package` 子命令参数解析冲突），改用直接 `pip-audit --strict`
   交叉验证同样干净。新建 `docs/MCP_SECURITY_SCAN.md`（完整可复现步骤 + 诚实
   的适用范围声明：只测了离线 analyzer，`api`/`llm`/`behavioral`/`virustotal`
   需要付费 key 没测），`pyobfus_mcp/README.md` 加了摘要小节引用。
3. ✅ `P2-32` **已发布于 `pyobfus` 0.5.16**。下载了 python-build-standalone
   的 free-threaded Python 3.14.7 独立构建（不需要 sudo/apt），核实
   `sys._is_gil_enabled()` 确实是 `False`，然后：① 完整核心测试套件 1169
   passed/1 skipped 全过（含所有 Pro 运行时测试文件：Vault/license
   binding/scrub/seal）；② 真实端到端冒烟测试（不只是单测）——用
   `--seal-code --scrub-traceback` 混淆一个样例文件，在 `python3.14t` 下执行
   保护产物，正常路径输出正确且 GIL 确认仍是禁用状态；异常路径触发真实
   KeyError，确认 RSA+AES 加密 hook 正确触发，再用 `pyobfus-unscrub` 完整
   解密回原始 traceback——free-threading 下全链路走通。新建
   `docs/PYTHON314_FREETHREADING.md`，诚实声明适用范围（验证的是单进程使用
   场景，没有专门做并发多线程访问 Pro 运行时状态的压力测试，因为这不是
   pyobfus 的正常使用模式）。
4. ✅ `P2-33` **已发布于 `vscode-extension` 0.4.1**（Marketplace 手工上传已
   完成，微软确认邮件已收到，公开 listing 核实为 `"version":"0.4.1"`）。
   调研发现原计划部分过时——`package.json` description 和 README "Why trust
   this extension" 小节其实早在之前的 session 里就已经把 OpenSSF/PEP740
   放得很显眼了，不是"只塞在 README 里点进去才看到"。真正补的是这次扫描里
   发现的新证据：**Nx Console 事件**（220 万安装量、带 Marketplace 自己的
   "Verified Publisher"徽章，2026 年 5 月还是被植入了凭证窃取器）——比原有
   的 2025 年 4 月"Python Obfuscator for VSCode"案例更有说服力，直接证明
   徽章不可靠。另外补了两条此前没写但真实可核实的信号：零个 open CodeQL
   alert（链接到 Security tab）+ CI/CD 全部第三方 Action SHA-pinned
   （`gh api` + `grep` 实测核实后才写）。

### 下一轮功能候选（首选项已随 0.5.18 / 0.3.9 发布）

2026-08-26 已完成本轮本地代码审计与官方资料调研，完整证据和取舍见
`docs/archive/research/FEATURE_EXPANSION_RESEARCH_2026-08-26.md`。2026-08-27 已把首选候选
（配置感知 `--check`）落成**可直接实现的设计** `docs/CONFIG_AWARE_CHECK_DESIGN.md`
（含 `--check`/MCP 共用的 `core/config_resolve.py` helper、`PreflightReport` 增量字段、JSON
契约全文、测试清单、rollout）。调研+设计解决了技术依据，但不等于用户验证；
用户已于 2026-08-28 打开实现 gate，并接受下方三个推荐决策；首选项已进入
代码与测试，并在用户明确批准后完成 0.5.18 / 0.3.9 全渠道发布。开票处理规则见私有记录。

**发布 gate（用户 2026-08-28 再确认）**：实现完成不等于允许发布。正式改
版本号、打 tag 或触发 PyPI/MCP/Marketplace 发布前必须再次取得用户明确同意。
多个功能不捆成一次大版本：本轮只准备配置感知 `--check`；dry-run plan 与
syntax-only verification 留作后续独立节奏项，结合下载回落情况，通常至少间隔
1–2 天逐项评估和发布。

**测试隔离已修复（2026-08-28）**：trial、Pro license cache、license-embed
run counter 测试不再读写开发者真实 `~/.pyobfus` / HOME，而是逐测试绑定
pytest `tmp_path`。在 Codex 的只读 HOME 沙箱中直接运行标准
`venv/bin/pytest tests/` 已通过（1201 passed, 1 skipped），不再需要临时覆盖
`HOME=/tmp/...`；生产默认状态路径未改变。

**今日发布验证（2026-08-28）**：Core 0.5.18 / MCP 0.3.9 的版本元数据、
CHANGELOG、README highlight、MCP `server.json` 与依赖下限（`pyobfus>=0.5.18`）
已同步。Core 1201 passed / 1 skipped、MCP 93 passed、端到端 7 passed，Black、
Ruff、联合 mypy、tool manifest 均通过；两包 wheel/sdist 在 `/tmp` 隔离构建，
四个制品 `twine check` 全通过，并在全新 venv 中按 Core→MCP 顺序安装后核实
`pyobfus --version == 0.5.18` 与 MCP manifest digest。首次主分支 CI 因尚未发布的
Core 依赖下限导致 MCP latest-SDK smoke 从 PyPI 解析失败；提交 `99a6b84` 改为
同时安装本地 Core 候选后，全矩阵复跑通过。随后按 Core→MCP 顺序发布，四个
provenance endpoint、两个 GitHub Release、MCP Registry `active` / `isLatest`
以及公开 PyPI 全新安装均已核实。CI 另提示旧版 `setup-python` 将由 GitHub
强制切到 Node 24；后续应在独立维护提交中核实并更新固定 SHA，不阻塞本次发布。

**已确认的 3 个设计决策**（详见设计文档 §Open questions）：
1. `--check PATH` 的配置发现根：跟 build 一样用工作目录（推荐）vs 相对 `PATH`。
2. `mitigated_by` 是否允许改写 `--check --json` 里的 `severity` 字符串
   （永不动 `high`、永不影响 `exit_code`），还是只加注解、保留原 severity。
3. 首版降级范围是否够（只 `exclude_names ↔ dynamic_attr` 字面量 +
   `safe` preset 的 `__all__`），其余降级留后续。

1. **配置感知的 `--check`（当前首选代码候选；设计已完成）**
   - 已有依据：P2-29 收口时已经明确记录 `--check` 接入 `--config` /
     `exclude_patterns` 可降低真实组合误报；CLI/MCP/VS Code 共用现有 Risk
     contract，增量路径清楚。
   - 调研结论：复用真实 build 的 config discovery/override；excluded file 的
     finding 从主风险数移出但单列 `excluded_findings`，不静默丢失；只有配置
     确实缓解风险时才注释/降级，dependency declaration 保持项目级扫描。
   - 设计要点（`docs/CONFIG_AWARE_CHECK_DESIGN.md`）：新增 `--no-config`
     回退开关；`--check` 开始认已有的 `--config`/`--preset`；新增
     `core/config_resolve.py::resolve_effective_config`，先供 `--check`/MCP
     共用并镜像 build 优先级；build 重构留到 dry-run plan 独立增量，避免本轮
     顺带改变成熟的 build/Pro license 路径；
     `PreflightReport` 增 `files_excluded` + `excluded_risks`，`to_dict()`
     增 `effective_config`/`files_excluded`/`excluded_findings`，`Risk` 增
     可选 `mitigated_by`——`severity_counts`/`exit_code`/`risks[]` 形状对
     现有消费方不变；预计单个 `pyobfus` minor（0.5.18），MCP 侧
     `use_project_config` 可同波或后续 `pyobfus-mcp` 版本。

2. **结构化保护计划 `--dry-run --json` plan 对象**
   - ✅ **2026-08-30 已随 `pyobfus 0.5.19` 发布**：沿用现有
     `--dry-run --json`，新增 versioned `plan` 对象；commit `3758482`。
     JSON 列 effective config 摘要/哈希、选中与排除文件及原因、planned
     artifacts，并用 `ship` / `retain-internal` / `optional` 标明交付角色。
     所有路径只给 cwd-relative label 或 basename，不输出源码 literal、密钥、
     device fingerprint 或绝对 home path；`apply_supported=false`，不能把 plan
     保存后直接 apply。非 dry-run JSON contract 不新增 `plan`。
   - 调研结论：有 Terraform plan/JSON、Nuitka compilation report 等成熟工作流
     证据，但无需新增命令；优先给现有 `--dry-run --json` 增加 versioned `plan`
     对象，列 effective config 摘要、选中/排除文件与原因、planned artifacts。
   - 安全边界：不输出 literal/vault/key/device fingerprint/绝对 home path；首版
     plan 不可保存后直接 apply，避免引入第二套状态管理。

3. **受控的构建后验证**
   - ✅ **2026-08-30 已随 `pyobfus 0.5.19` 发布**：新增显式
     `--verify-syntax`；commit `1a1b18c`。构建写出后逐个读取生成的 `.py` 并在
     内存调用 `compile(..., "exec", dont_inherit=True)`，不 import、不执行、
     不生成 `__pycache__`。JSON 只报告 `mode=syntax-only`、`syntax_valid`、
     `files_checked` 与相对错误位置；失败返回结构化 error 并明确禁止交付。
     `--dry-run` 与 `--verify-syntax` 互斥，避免声称验证尚未生成的产物。
   - 调研结论：拒绝任意 `--verify-command` 和默认 import（会执行用户代码）；
     只做 syntax-only spike，优先内存 `compile(..., "exec")`，不在输出目录留下
     `__pycache__`。JSON 只能声明 `syntax_valid`，不能宣传 runtime verified。
   - MCP 不接受任意命令；隔离 import verifier 仅在将来有明确需求时再研究。

4. **标准 delivery bundle**
   - 调研结论：当前不做 zip/tar bundle；自动把 mapping 与交付代码打包是安全
     foot-gun。改为在 plan/provenance 中将 artifact 标为 `ship`、
     `retain-internal`、`optional`，保持 mapping 默认在 output 外。
   - 只有反复出现“需要单一交付包”企业反馈时才重新评估 archive。

5. **mapping 安全增强**
   - 调研结论：先做 mapping-inside-output warning + 安全存储文档；需要真实性
     的团队可用 Sigstore/cosign 对覆盖 mapping digest 的 provenance 签名。
   - 内置加密暂缓：它会引入密码/密钥输入、CI secret、恢复/轮换和 encrypted
     unmap UX；没有具体存储威胁模型前不实现。

6. **轻量团队/许可证管理 UX**
   - 调研结论：近期只补 vendor/billing FAQ、三设备/CI/缓存删除与服务端撤销的
     边界说明；现有 `status --json` 已覆盖本机信息。
   - 自助 list/deactivate 需要 Worker machine-resource model、客户鉴权和隐私/
     并发处理，等重复 activation 支持请求再 spike；不做 portal/SSO/复杂 server。

7. **`dependency_advisory` 第二阶段**
   - 已有专项机会/竞品扫描与毕业标准；候选仍是注册后可疑度、SARIF/CI、缓存/
     并发、私有 index allowlist。继续以真实反馈触发，不立即拆包。

8. **兼容性矩阵自动化**
   - 已有 P2-29 advisory、三篇 cookbook、PyInstaller/compiled/import-hook
     示例与 Python 3.14t 实测基础；“统一 compatibility report 命令”尚未做
     独立用户价值调研。
   - 调研结论：不新增 `compatibility-report` 命令；把 detected signals、配置缓解
     和 cookbook 链接合入 config-aware `--check`/dry-run plan。静态扫描永远不
     输出“已兼容”结论；只有复现过的支持案例或实测组合才扩规则。

### P3：探索项

1. `P3-1` `--output-pyc` feasibility spike
   - 只做 spike，不承诺产品化。
   - 退出标准：
     - 是否明显提高 decompilation resistance；
     - 是否保留 mapping/unmap 和 traceback debugging；
     - 是否破坏框架反射兼容；
     - 是否影响 PyInstaller / packaging；
     - 是否只是低质量模仿 PyArmor/SOURCEdefender。

2. `P3-2` hosted/remote MCP endpoint
   - 等 Glama / Claude 外部分发稳定后再考虑。
   - 如做，只先暴露 read-only / side-effect-free tools。
   - 必须有 rate limit、audit log、无 token passthrough。
   - 不牺牲本地 stdio MCP 的可靠性。

### 🆕 2026-09-12 功能扩展与最佳实践调研（最新一轮，优先读这份）

完整证据、优先级与验收标准见
[`FEATURE_EXPANSION_RESEARCH_2026-09-12.md`](../research/FEATURE_EXPANSION_RESEARCH_2026-09-12.md)。
0.5.24 发布当日按用户要求做的规划轮。两条**实测**结论决定了新顺序：
① **跨文件模式输出不可复现**（同输入三次构建，哈希随 `PYTHONHASHSEED` 变化；
单文件模式稳定），意味着 0.5.24 刚发布的 `outputs[].sha256` 第三方无法重建复核
→ 建议作为下一个功能版本，补完这条证据链；② **`mcp` SDK 2.x 下服务器构建失败**
（`FastMCP` 已更名 `MCPServer`），当前 `<2.0.0` 上限正在保护用户，但规范
`2026-07-28` 已 GA、我们停在最高协商 `2025-11-25`，且 CI 那个叫
`mcp-sdk-latest` 的 job 因本包上限实际并没有在测 2.x → 建议做 spike + 真 2.x
CI，该 spike 同时就是存量 P2「MCP conformance evidence」。其余顺序：CycloneDX
版本声明对齐（现写死 1.6，1.7 已是 ECMA-424 第 2 版）、兼容性矩阵、稳定 reason
code、只读 review Skill 落位 `.github/skills/`、OSPS Baseline 自评、文档诚实性
更新。**本轮不授权任何实现或发布。**

### 🆕 2026-09-02 功能扩展调研

完整证据与候选取舍见
[`FEATURE_EXPANSION_RESEARCH_2026-09-02.md`](../research/FEATURE_EXPANSION_RESEARCH_2026-09-02.md)。
本轮覆盖 PyArmor/Nuitka 最新状态、公开用户问题、Python 3.14 远程调试、SARIF、
GitHub Copilot Skills/MCP、长时 Agent 与 MCP 新路线；未发现支持新增混淆算法、
delivery archive、hosted MCP 或 license portal 的真实需求。

当前推荐顺序：

1. **P1：`--check` SARIF 2.1.0 输出**——复用现有 preflight engine，把结果接入
   PR/code scanning；保持 JSON/exit code 兼容，禁止在 SARIF 泄露 literal、绝对
   路径、mapping 或 license 数据。先设计稳定 rule ID / fingerprint，再实现。
2. **P1：只读 preflight review Skill/template**——面向 `.github/skills/` 与通用
   Skill 客户端，只运行 check/读取 dry-run plan，不混淆、不写交付物、不执行
   arbitrary verify command；与现有 mutating `pyobfus-protect` Skill 分工。
3. **P1 small：Python 3.14 PEP 768 remote-debug advisory**——提示受保护部署使用
   `-X disable_remote_debug` / `PYTHON_DISABLE_REMOTE_DEBUG=1`；不得声称现有
   anti-debug 注入能关闭必须在解释器启动时控制的机制。
4. **P2：MCP 官方 conformance evidence**——先跑测试并记录支持基线；当前 stdio
   server 不因 roadmap 存在就实现 Tasks、elicitation、OAuth 或 Server Card。
5. **继续 hold**：import/runtime verifier 扩展、installer/bundle、hosted MCP、
   mapping 加密和新 transform，等待具体失败案例或重复用户需求。

竞品事实纠正（**此条本身已于 2026-09-12 被推翻，保留原文以记录教训**）：
当时写「PyArmor 最新仍为 9.2.6（2026-07-23），上次扫描写成 9.2.7 属错误」。
按 PyPI 不可变的 `upload_time`，9.2.6 是 2026-07-27、**9.2.7 是 2026-08-29**，
所以 08-31 那轮写 9.2.7 是对的，这条「更正」才是错的、连日期也不对。
教训与本项目既有的一致：更正（包括更正自己）之前先取证。详见
[`FEATURE_EXPANSION_RESEARCH_2026-09-12.md`](../research/FEATURE_EXPANSION_RESEARCH_2026-09-12.md) §3.4。Nuitka 4.2 新增 Python 3.14 正式支持、
3.15 初步支持和跨平台 installer，但它强化的是“组合与验证报告”方向，不改变
pyobfus 不追 compiler/installer 主线的判断。

## 明确不做

- 不把 PyArmor-style BCC/JIT/Themida/VMC 作为 v0.6 主线。
- 不把 attestation / manifest 宣传成“代码可信证明”。
- 不为当前 stdio MCP server 实现 HTTP OAuth / Server Card / hosted connector。
- 不做 anti-VM / sandbox-evasion 类能力，避免工具定位被污染。
- 不做云端 obfuscation-as-a-service，避免破坏隐私定位。
- 不做复杂企业 license server；可保留 Cloudflare Worker / recipe 级参考。
- 不追 PyLocket 的逐函数字节码加密+设备绑定密钥架构（仍属 native/opaque
  runtime 主线，非 AI-debuggable 定位）；不建它那种 licensing/checkout/
  delivery 商业化平台（是完全不同的产品类别）。

## 下次工作建议

### ✅ 外部状态复查已收口（2026-09-02）

- MCP Registry 0.3.10 已在端点恢复后成功发布，公共 version endpoint 核实
  `active` / `isLatest=true`；无需重打 tag、重发 PyPI 或改代码。
- docs commit `289752a` 的 CI run `33521916080` 已 success；其 CodeQL / Pages
  以及最新收尾 commit `4b7bf9a` 的 CI / CodeQL / Pages 也全部 success。
- 本轮 Core 0.5.20 / MCP 0.3.10 发版已完成全渠道验证，无剩余发布事项。

1. `dependency_advisory` 已随 `pyobfus 0.5.17` / `pyobfus-mcp 0.3.8` 发布并
   完成 PyPI、PEP 740 provenance、GitHub Release、MCP Registry 全渠道核实。
   下一步按下方毕业标准收集真实使用反馈；`vscode-extension` 本轮无待发布
   内容，保持 0.4.1。
2. `P2-29` compatibility checks（0.5.15）与本轮 `P2-30`~`P2-33`（本轮发布）
   均已收口。后续若有真实用户反馈新的交付组合（如 PyInstaller 之外的
   bundler、其他 import-hook 产品），再机会性扩检测信号或补 cookbook，
   仍遵守"优先诊断 + 文档、不新增 transform"。
3. Glama：2026-08-20 已有多位第三方 maintainer 独立复现我们报告过的两个
   症状（构建卡 `debian:trixie-slim`、页面正常但公开 API `tools: []`），
   进一步确认是 Glama 平台侧问题。继续被动等 `#support` 回复，不主动追发
   消息、不改代码。✅ **2026-08-21 已复查**：旧 API 路径仍 `not_found`、
   公开页面 8 工具可列出但版本元数据陈旧（v0.5.13，且 08-22 发现它把核心包
   `pyobfus` 的 Release 标签和 `pyobfus-mcp` 自己的版本号搞混，见
   `docs/DISTRIBUTION_CHANNELS.md` Glama 小节）。`pyobfus-mcp==0.3.8` Build
   steps 已更新，新测试 success 且实时列出 8 工具，无需再手工 re-pin。下次
   只需检查：① 公开 API 的 `tools: []` 是否恢复；② Discord 是否回复。
4. Claude plugin marketplace：用户于 2026-08-24 再次手工确认仍为
   `Submitted and pending review`（Aug 2），只需等待 approve/reject/补充信息。
5. 下载量：✅ 2026-09-02 已完成第二次周期复查（数据截止 08-31）。最新
   rolling day/week/month 为 Core `31/376/2,338`、MCP `6/232/1,090`；Core
   非发布日中位数仍为 `27`，MCP 为 `12`，整体仍由发布尖峰主导，未证明有机
   增长。因数据尚未覆盖 09-01 SEO 发版，待至少覆盖 09-02 后补一次专项复查。
6. 竞品/生态扫描节奏：本项目历史扫描是"版本发布前后触发一次"，不是固定
   周期盯梢（05-09→06-22→07-07→08-06→08-14→08-20，间隔 1-6 周不等）。
   2026-08-22 又做了一轮（见下方"2026-08-22 扫描"小节），产出的行动项已
   held 到 main，等下次自然发布节点再切版本号——不要因为"该扫了"本身去扫，
   要有具体触发点（新对手/生态政策变化）或临近下次发布。
   **2026-08-31 又做了一轮 + 长尾词/AI 搜索优化规划**（用户请求触发）：完整
   结论、竞品表、15 个 surface 的关键词计划与 Wave A/B/C 优先级见
   [`docs/archive/research/SEO_AND_COMPETITOR_SCAN_2026-08-31.md`](../research/SEO_AND_COMPETITOR_SCAN_2026-08-31.md)。
   要点：PyArmor 9.2.7 / Nuitka Commercial 无实质变化；两个新 AST 系
   entrant（`davidteather/python-obfuscator` MIT v0.1.0 很薄但撞通用名、
   CodeEnigma ~58★ 定位最像但走加密字节码 loader、无反向映射/AI/MCP）；
   在线混淆站是 comparison 关键词的真实 SERP 对手；slopsquatting 检测赛道
   已拥挤（喂给 #8 的 graduation 判断）。执行等用户 gate。
7. **进展更新（源自 2026-08-22 `NEXT_TOOL_OPPORTUNITY_SCAN`）：
   pyobfus-mcp MCP 信任目录**——扫描时发现 MCP
   信任评分赛道已有至少 4 个独立竞品（MCP Skills 的 Verified badge、
   Canopii Trust Index、MCP Trust Checker、企业级 MintMCP+SOC2），结论
   是"不做新产品，低成本参与现有信任目录"。MCP Skills 已完成评分但未达
   Verified；Canopii 已验证 maintainer、完成合理加固并提交 upstream #6，
   后续按本页 P0 验收；MCP Trust Checker 的登记仍待执行。结果统一记录在
   `docs/DISTRIBUTION_CHANNELS.md`，不占用现有"1-2 天间隔"发布节奏。
8. **新增（2026-08-22）：`dependency_advisory` 发布后的"毕业标准"跟踪
   计划**——user 明确要求"先内部做、但一定要关注后续使用情况，可能还需要
   主动征求用户意见，并且观察网上同类竞品的情况"，同时表态自己倾向认为
   最终独立包更好。发布（等用户通知）之后按下面三条持续跟踪，作为"留在
   pyobfus 内部" vs "拆成独立包/品牌"的判断依据：
   - **使用信号**（pyobfus 无遥测，只能看间接信号）：GitHub issue/
     Discussion 里是否有人主动提到这个检查、是否有人问"能不能脱离混淆
     单独用"、`--check`/`check_obfuscation_risks` 相关的 Star/下载增量
     是否在发布窗口后出现异常。每次例行下载量复查（见上面第 5 条）时顺手
     瞄一眼 GitHub 通知，不用单独起一个监测任务。
   - **主动征求意见**：下次发布这个功能时，release notes / README 里
     明确写"这是一个实验性功能，欢迎反馈"并给出 GitHub issue 模板入口，
     而不是悄悄上线指望自然被发现——用户已经说了"可能还需要主动征求"，
     不要假设沉默=没需求。
   - **竞品动态**：`slopcheck` 及其他 hallucinated-dependency /
     slopsquatting 检测工具的成熟度目前仅初步核实过（见机会扫描文档），
     下次触发竞品扫描（第 6 条节奏）时顺带查一次这个细分类目是否有新
     进入者或明显做得更好的对手，而不是假设格局不变。
   - 判断"何时拆独立包"没有固定时间表，出现下面任一信号就该主动向 user
     提出讨论，而不是等 user 先问：① 有人明确提出"不要混淆功能，只要这个
     检查"；② 竞品格局出现值得抢位的空窗（例如 slopcheck 明显不活跃/
     体验差）；③ 使用信号显著高于 pyobfus 其它 advisory 类别（说明买家
   画像可能不同，见本次讨论第 2 条判断依据）。
9. **2026-08-24 审计后的执行顺序**：
   - 本轮外部渠道、下载/反馈基线、MCP Skills 与 Canopii 证据已冻结到
     `docs/archive/research/EXTERNAL_CHANNEL_SNAPSHOT_2026-08-24.md`；几天后复查应以该文档
     为对照，不凭印象比较 rolling 数字。
   - ✅ 08-26 已完成首次复查：08-25 PyPI 下载回落为 `27/8`，GitHub clone
     回落为 `10/6 unique`；issue/PR/Discussion 无新增，README/CHANGELOG 各仅
     3 unique views。尚无有机增长或 advisory 独立需求信号。
   - Claude plugin 仍 pending；Glama 21:09 测试已成功，二者本轮核实完成。
   - MCP Skills 已实跑：6.06 / established / 14 signals / no safety findings，
     但因 `SINGLE_AUTHOR_LOW_ADOPTION` + `low_legit` disqualifier 未达 Verified。
     不花钱买 full report、不为评分刷指标，等真实采用/外部贡献后复评。
   - Canopii 后续已扫描到 v0.3.9 但仍为 39/F，并显示 `no tools extracted`。
     maintainer 已验证；合理的 sibling 防御已修，monorepo scope / FastMCP
     extractor 问题已提交 upstream #6。回复、重扫与验收转入本页 P0；当前
     不嵌 F badge、不为扫描器改产品逻辑。MCP Trust Checker 登记仍待执行。
   - 若 1-2 周仍无主动反馈，开一条简短 GitHub Discussion 投票，明确问：
     “留在 pyobfus --check / 独立 Python 包 / 暂无需求”，不能把无 Issue
     等同于无需求。
   - 在出现毕业信号前，不立刻拆包。若进入独立包 spike，第一批候选不是更多
     registry，而是：注册后可疑度（包年龄/发布历史/源码链接）、SARIF/CI
     可阻断模式、缓存/并发/私有 index allowlist；保持现有 advisory 默认
     非阻断和诚实能力边界。
10. **客户反馈与下一轮功能 gate**：开票需求本身不构成新增功能证据（细节见私有记录）。
    若收到实际使用功能或大项目/CI/CD/团队工作流反馈，作为上方 P2 候选
    排序证据。`--plan` 已随 0.5.19 发布；delivery bundle、mapping 加密、团队
    license UX 仍需真实重复需求才做。
11. **✅ 长尾词 / AI 搜索优化 rollout（2026-09-01 完成）**：
    完整规划 = [`docs/archive/research/SEO_AND_COMPETITOR_SCAN_2026-08-31.md`](../research/SEO_AND_COMPETITOR_SCAN_2026-08-31.md)
    §2（15 个 surface + 目标意图短语 + Wave A/B/C + 红线）。用户意向：**过几天
    就这些内容发一个小版本（或与其它功能合并发布）**。执行拆分：
    - **Wave A**（维护者操作，非代码，无需发版，可立即做）：改 GitHub 仓库
      description（去掉 "Enterprise-grade / 50% lower cost" 定位漂移）、补
      `homepageUrl` = RTD、加约 7 个 topics；可由维护者在 GitHub 设置页或
      通过认证 API 完成。
      ✅ **2026-09-01 已通过 GitHub API 完成**：description 已改为 AST + reverse
      mapping + pre-shipping / AI-debuggable intent；homepage 指向 RTD；topics
      13→19，新增计划中的发现词并移除易误导的 `python-obfuscator-online`。
      可选 S14 置顶 FAQ Discussion 暂不创建，等待真实讨论触发。
    - **Wave B**（纯 docs，无发版 gate，可随时并入一轮 `docs:` commit）：
      `ai-catalog.json` `representativeQueries` 4→~10；`llms.txt` 三孪生加
      精简 `## FAQ` + `## Compared to`（改后 `cmp` 必须 byte-identical +
      `mkdocs build` 复核 + 保持精简）；`mkdocs.yml` `site_description` 扩写；
      `docs/index.md` 引言段重写；`COMPARISON.md` 补 CodeEnigma /
      `python-obfuscator` / SOURCEdefender / 在线工具行；`CITATION.cff`
      keywords（**不碰 version/date-released**）。
      ✅ **2026-09-01 已完成**：AI catalog 扩到 10 个代表性任务问句；两份
      `llms.txt` 增 FAQ + Compared to 且 byte-identical，`llms-full.txt` 增选型
      问答；扩写 RTD meta description 与首页引言；comparison 补 CodeEnigma、
      `python-obfuscator`、SOURCEdefender、在线工具；CFF 只增关键词，未动归档
      version/date。JSON/CFF 解析、`cmp`、`git diff --check`、MkDocs strict build
      均通过（仅既有链接/nav warnings）。S15 JSON-LD 暂不做。
    - **Wave C**（并入下次发版的同一 commit，PyPI 需版本号才刷新）：
      `server.json` description 改意图短语（走 `pyobfus-mcp` 版本）；两个
      `pyproject.toml` 的 keywords 补 `reverse-mapping`/`unmap`/`deobfuscation`/
      `provenance`/`slopsquatting`/`obfuscate-before-shipping` 簇；README FAQ
      加 3 条 + 引言段确保含 "obfuscate before shipping" / "debug obfuscated
      stack traces"（**必须在打 tag 前的同一 commit**）。
      ✅ **已经用户明确批准作为独立 SEO 版本发布**：Core
      0.5.20 / MCP 0.3.10 的 PyPI、PEP 740、GitHub Releases 与 MCP Registry
      均已核实；Registry 0.3.10 为 `active` / `isLatest=true`。
    - 红线：同一短语不跨 >2 surface、不堆砌；发版前复核 "50% lower cost"
      对 PyArmor 现价是否仍成立（`COMPARISON.md` 仍写 $89）。
    - 附带的 `dependency_advisory` #8 判断：slopsquatting 检测赛道已拥挤
      （见 scan §1.2），倾向**保留在 `--check` 内部不拆包**，待用户确认。

## 恢复工作清单（按序执行）

> 2026-09-01 起生效（支持事项细节见私有记录）；正式发版继续等待用户单独确认。

1. **前置检查**：`git status` 干净、`origin/main` 已同步；三个测试根
   （`tests/`、`pyobfus_mcp/tests/`、`integration_tests/`）+ `black`/`ruff`/
   CI 用的联合 `mypy pyobfus/ pyobfus_pro/ pyobfus_mcp/pyobfus_mcp/` 全绿。
2. **确认 3 个设计决策**（见上方“下一轮功能候选”小节，或直接问用户）——
   发现根、`mitigated_by` 是否改 severity、首版降级范围。定了才动手。
3. **实现配置感知 `--check`**，严格按 `docs/CONFIG_AWARE_CHECK_DESIGN.md`：
   - 新建 `pyobfus/core/config_resolve.py`（`resolve_effective_config` +
     `ConfigProvenance`），本轮供 `--check`/MCP 共用；build 路径重构延后到
     dry-run plan 独立增量，届时必须保持同 config 对象和 Pro license gate。
   - `pyobfus/cli.py`：`_handle_check` 加 `config_path`/`preset`/`no_config`/
     `level` 参数；dispatch 处转发已解析值；新增 `--no-config` flag；
     `format_report_text` 加 “Effective config” + “Excluded files” 两行。
   - `pyobfus/core/preflight.py`：`PreflightChecker` 加 `preserve_names`/
     `report_excluded`；`_check_directory` 分桶 included/excluded；
     `PreflightReport` 加 `files_excluded`/`excluded_risks`，`to_dict()`
     加 `effective_config`/`files_excluded`/`excluded_findings`；`Risk` 加
     可选 `mitigated_by`；`_finalize` 实现两条降级规则 + 依赖 advisory
     保持项目级（加注释说明）。
   - 测试：按设计文档 §Tests 清单补 `tests/test_preflight.py`、
     `tests/test_json_cli.py`、`pyobfus_mcp/tests/`、config_resolve 单测；
     守住 “`PreflightChecker()` 无参 → `to_dict()` 与改动前逐字节一致”。
   - 文档：`docs/DEPENDENCY_ADVISORY_COOKBOOK.md` 补注释；README `--check`
     示例块 + `docs/llms.txt` 加 “`--check` 与你的配置” 小节。
4. **MCP 侧**（可同波或后续 `pyobfus-mcp` 版本）：`check_obfuscation_risks`
   加 `use_project_config: bool = True`，payload 增 `effective_config`/
   `excluded_findings`；更新 `pyobfus_mcp/CHANGELOG.md` + tool-manifest
   描述；VS Code 无需改。
5. **发布**：0.5.18 / MCP 0.3.9 已在用户最终批准后完成 tag、PyPI、GitHub
   Release、PEP 740 provenance、MCP Registry 与公开安装验证。后续版本继续在
   发布前运行 `scripts/check_unreleased_changelogs.py`，固定先 Core、后 MCP，
   并逐次取得用户明确批准。
6. **候选 2/3**（`--dry-run --json` plan 对象、syntax-only 验证 spike）：
   ✅ 已于 2026-08-30 按两个独立 commit 实现，经用户明确批准组成
   `pyobfus 0.5.19` 发布（tag `v0.5.19`，OIDC + PEP 740，PyPI/GitHub Release/
   全矩阵 CI/CodeQL 均绿，全新 venv 安装核实带两个新 flag）。发布前质量门为
   Core 1208 passed/1 skipped、MCP 93 passed、端到端 7 passed，Black/Ruff/
   联合 mypy 全绿。MCP 与 VS Code 扩展本轮 `[Unreleased]` 均为空，未动。
7. **长尾词 / AI 搜索优化 rollout**（见上方"下次工作建议" #11 + scan doc §2）：
   ✅ Wave A/B/C 均完成；Core 0.5.20 / MCP 0.3.10 已完成 PyPI、PEP 740、
   GitHub Releases 与 MCP Registry 全渠道核实，无剩余发布事项。
<!-- END VERBATIM CURRENT PLAN -->
