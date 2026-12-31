# 路线执行跟踪 — 2026-11-16 起

状态：**维护者 2026-11-16 批准按顺序推进 T0–T4**；实现交无头 Codex，Claude 审核、
独立复跑检查并提交。每个 PR 的合并、任何发版、Worker 部署和许可签发仍是各自独立
的 gate，须维护者逐次明确批准。本文件是本轮唯一进度台账：每项完成后在此更新状态与
证据链接，再从 [TODO](TODO.md) 移除。

Core 0.18.0 预览实现 [#297](https://github.com/zhurong2020/pyobfus/pull/297) 已合并，
承接的 v0.2 设计稿 #296 已关闭。MCP 清单兼容修复 #301 已合并。
2026-12-31 已发布 Core 0.18.0、MCP 0.3.19 和 Glama 0.18.1，见[发布核验](CORE_0_18_0_RELEASE_2026-12-31.md)。

依据：[11-15 竞品与路线复核](archive/research/COMPETITIVE_ROADMAP_RESEARCH_2026-11-15.md)。该复核的
0–4 周 P0（公开交付参考应用、Windows Nuitka 单格验收、一个冻结格式的
`--check-delivery`）与“下一次自然 Core 发版”已在 11-15 完成（Core 0.15.0）；
Nuitka 验收结果为 partial（D9 unknown、Pro 阶段 C blocked），见
[参考应用验收](DELIVERY_REFERENCE_APP_ACCEPTANCE_2026-11-15.md)。

## 规则

- 同一时间只推进一个产品项；每项写明用户／证据、验收和停止条件。
- 后续版本遵循 12-06 维护者确认的 P1–P3 优先级与验收条件。
- 客户、付款与支持细节只进私有 `docs/internal/`。

## 任务台账

| ID | 任务 | 窗口 | 状态 | 验收 / 停止条件 | 证据 |
|---|---|---|---|---|---|
| T0 | 11-16 周检；推送 11-16 收尾文档 | 11-16 | ✅ 完成 | 只记录，不改功能 | 见下方 T0 记录；#243 已合并 `062579f` |
| T1 | ROADMAP 重定基线（五类 6–12 个月表，历史原样归档）；TODO 清除已完成层，维护者清单拆分 | 11-16 | ✅ 完成 | 链接全部可解析；版本正确；ROADMAP／TODO 行数明显下降；历史原样保存 | [#245](https://github.com/zhurong2020/pyobfus/pull/245) 已合并 `8969a05`：ROADMAP 734→约 140 行、TODO 702→191 行；历史逐字节保存（已 `cmp` 核对） |
| T2 | 刷新 `COMPARISON.md` 快照（按 11-15 核对的版本／价格，补 PyLocket） | 11-16 | ✅ 完成 | 每条有官方链接与核对日期；对外发布前重查；不发版 | [#246](https://github.com/zhurong2020/pyobfus/pull/246) 已合并 `6a0aeef`：版本与价格 11-16 在线复核；PyLocket 许可失效表述按定价页与计费条款并列 |
| T3 | 参考应用 PyInstaller onedir/onefile + Core 0.15.0 CArchive 交付检查；修 Windows workflow 旧 v4.6.2 注释 | 11-23～29 | ✅ 完成 | 顶层成员实际被检查；PYZ 明确 uninspected；不得出现假 clean；发现缺陷才改产品代码 | [#244](https://github.com/zhurong2020/pyobfus/pull/244) 已合并 `4c00a7c`，CI 42 项通过（packaging lane 用 PyInstaller 6.22.3）：onefile 29/21/8 → warn；三种植入均 fail／exit 1；traceback 4 帧全还原；本地复跑 9 passed／3 skipped |
| T3b | 目录扫描对 onedir 内的冻结可执行文件执行 CArchive 检查（T3 发现） | 11-16 | ✅ 完成（随 Core 0.16.0 发布） | 目录扫描与单文件路径给出相同的逐文件检查结果；沿用现有边界；unknown 仍为 unknown；不执行载荷 | [#247](https://github.com/zhurong2020/pyobfus/pull/247) 已合并 `397584b`：参考应用 onedir 目录检查 inspected=1；另修可执行成员「输出与输入一致不算泄漏」误报；Windows CRLF 测试问题已修 |
| T4 | 需求入口：交付受阻／冻结格式 issue 模板、参考应用反馈入口、3 个指标与 P1/P2 触发门槛 | 11-16 | ✅ 完成 | 门槛写入 ROADMAP 表 | [#245](https://github.com/zhurong2020/pyobfus/pull/245) 已合并：issue 模板、`delivery-blocker` 标签已建、门槛与 90 天停止规则 |
| T5 | Pro 阶段 C：补 L3 冻结交付验证（改用纯本地试用，未签发许可） | 11-16 | ✅ 完成（随 Core 0.16.0 发布） | 不碰真实密钥；隔离 HOME；缺失／错误密钥失败关闭 | [#248](https://github.com/zhurong2020/pyobfus/pull/248) 已合并 `39503ac`：onefile／onedir 通过；发现并修复冻结目录误报 `l3_build_mismatch` → medium `l3_unverified_frozen`；packaging lane 改为普通安装 runtime |
| T6 | 12 月第一周搜索／AI 可见性；约 12-04 Core 0.12.0 T+30d（之后逐版本观察并入周检） | 12-01～05 | 完成（含 unknown） | 不将检索命中当 AI 推荐率，不提前完成 12-04 观察 | 12-01 Web 检索／公开页面已留证；T+30d 于 12-06 补记（[观察表](archive/releases/CORE_012_POST_RELEASE_OBSERVATION.md)）；Bing 与可比模型测量记 unknown，转入周检 |
| T7 | 以“自管、可验证交付”整理 Pro 购买路径 | 11-16 | ✅ 完成 | 每条主张有可复现证据；不改价格／条款；落地页合并即上线，合并前维护者审最终文案 | [#250](https://github.com/zhurong2020/pyobfus/pull/250) 已合并 `b250c1e`：维护者审定文案（更积极、四类能力全站统一、入口句精简）；中英文落地页线上已核 |
| T8 | pyobfus 及相关项目文档审计（多个版本后的一致性复核） | 11-16 | ✅ 完成（#252 于 12-02 合并；通知已发送） | 见下方 T8 方案 | 约 96 条发现；修复：#251 隐私、#253 用户文档、#254 内部入口、Action #5、workspace-meta `0346b80`；后续回信按维护者清单跟踪 |

## 隐私政策更新安排（2026-11-16 维护者决定）

审计发现隐私政策／条款与实际行为有出入，维护者决定按隐私最佳实践处理（透明告知、最小化、
存储期限、如实披露服务商）。因当天已向客户发过升级通知，不在同日再发第二封。顺序如下，
每一步都需维护者单独批准：

1. ✅ 2026-11-16：[#255](https://github.com/zhurong2020/pyobfus/pull/255) 合并 `4fcb4bb` 并经维护者批准部署为
   Worker **`39d425d7`**（回滚 `209eb969`，部署前 KV 全量导出已做）。定时清扫已登记（`17 3 * * 1`；Cloudflare 以 1＝周日，实为每周日 03:17 UTC，
   首次 2026-11-22 已成功执行）。线上验证：端点监控健康；自有许可签名 CI 准入成功且产物可运行；伪造许可被拒且无产物；
   自有记录结构完好，90 天内的审计记录按规则保留。
2. 约 11-23 周检前后：维护者审定 [#252](https://github.com/zhurong2020/pyobfus/pull/252) 定稿与客户通知稿
   （私有）；原拟确认统一 30 天删除承诺，11-25 已决定不新增该保证，改按适用法律处理。
   生效日期仍定为通知日后 30 天；既有承诺能否变更不得仅凭通知期推定。
3. 通知当天发出通知并合并 #252（填入正式生效日期，去掉草稿标记）。

### 2026-11-25 接续验收

- Worker 生产只读快照与部署前及清扫前备份比较，许可与设备槽位一致，CI 遥测符合最小化。
  无到期审计记录残留；实际超期删除与 trial 转换缺线上样本，只由离线回归覆盖。
- 首次 Cron 的确切执行时间待 Cloudflare Scheduled Event／日志证明，不能仅凭快照关闭该项。
- 每日 KV 导出网络超时已修复专用代理配置并完成无交互代理环境导出；导出器补 trial 去重记录兼容。
  下一次定时运行及自然备份包含性仍待观察。私有材料在 `docs/internal/retention-acceptance-2026-11-25/`。
- #252 与通知本地审定稿已补实际部署日；维护者确认避免额外自愿承诺，删除请求改按适用法律处理，
  同步修订固定响应／泄露通知时限、第三方与保护效果边界。通知日期及最终公开文稿仍待审定；未发送、未合并。
  详见 [11-25 收尾](archive/sessions/SESSION_CLOSEOUT_2026-11-25.md)。
- 11-26：维护者决定适用法改佛罗里达州（本地定稿与通知稿已改），#252 远端同步／通知日仍待批准。
  首次自然备份未完整完成（本机到 Cloudflare API／云存储的网络超时、一次运行被重启打断），已手动补导出；
  本地独有资产备份改为加密上云，待解密验证。详见 [11-26 收尾](archive/sessions/SESSION_CLOSEOUT_2026-11-26.md)。

### 2026-11-25 文稿复核交接

- 11-25 晚独立复核已完成（Claude），本地三份稿已修正事实与透明度问题；结论 `docs/internal/retention-acceptance-2026-11-25/CLAUDE_REVIEW_2026-11-25.md`。
  后续为维护者决定 → 定通知日 → 同步 #252 → 发信与合并。
- 维护者要求保存原则、调研与修订证据，供另一 LLM 独立复核。长期规范为
  [对外承诺起草原则](PUBLIC_COMMITMENTS_POLICY.md)；完整私有交接入口为
  `docs/internal/retention-acceptance-2026-11-25/LLM_REVIEW_HANDOFF.md`。
- 已区分公开法律原文、远端 #252 旧稿、本地修订及修订前副本，附差异、版本与哈希。
  原则已确定，文稿仍待独立复核与最终审定；未发信、未更新远端 PR、未合并或发布。

## T8 文档审计方案（2026-11-16 排期）

维护者在连续多个版本（0.12.0–0.15.0 及未发版改动）后要求审计 pyobfus 与所有相关项目的文档。
沿用 [08-02](archive/research/DOC_SYNC_AUDIT_2026-08-02.md) 与 [10-02 跨仓](archive/research/CROSS_REPO_DOC_SYNC_AUDIT_2026-10-02.md)
审计的方法，先出报告再分仓修复；T7 合并后开始，避免与其文案改动冲突。

1. **事实基线**（Claude）：一页当前事实表——各包版本、Glama 渠道、Worker 版本、
   `--check-delivery` 当前与未发版行为、版别边界、支持矩阵、关键日期。所有审计以此对照。
2. **只读审计**（无头 Codex，按范围拆分并行，只写报告不改文件）：
   (a) 面向用户：README／README.zh-CN、文档站导航页与指南、`llms*.txt`、skills、
   集成模板、`ai-catalog.json`、落地页中英文；(b) 子包：`pyobfus_mcp`、`pyobfus_runtime`、
   `vscode-extension` 的 README／CHANGELOG；(c) 内部入口：CLAUDE.md／AGENTS.md「Where to look
   next」堆积、CURRENT_PLAN_ZH（2662 行）、TODO／ROADMAP、SESSION_CLOSEOUT 与 COLD_START 系列；
   (d) `pyobfus-action` 仓；(e) 工作区索引：`workspace-meta` 中涉及 pyobfus 的 6 份文件。
   每条发现写明文件:行、与事实表的差异、建议动作（改／删／折叠／保留）。
3. **复核与分级**（Claude）：抽查每份报告，按「事实错误／过期版本与死链／结构臃肿／可延后」
   分级；CLAUDE.md、AGENTS.md 与工作区索引按工作区「指令＋指针，不装历史」规则瘦身，
   历史原样归档。
4. **修复**：每个仓单独 PR（Codex 实现、Claude 审核）；外部渠道（Marketplace、Open VSX、
   Glama、mcp.so、PyPI 页面）只出差异清单，由维护者手动处理或随下次发版带出。
5. **不送外部模型**：`pyobfus-legal`（含个人信息，非 git）只由 Claude 只读核对版本／
   日期引用；`pyobfus-pro-dev`（专利证据库，已归档只读）不在修复范围；私有 memory 由
   Claude 自行整理。

验收：事实表中每项在所有公开入口一致；`scripts/check.sh` 与各仓 CI 通过；新增链接全部可解析；
CLAUDE.md／AGENTS.md 体积明显下降且无悬空指针；外部渠道差异清单交维护者。

## T3 新发现（2026-11-16）

对 onedir 输出**目录**做 `--check-delivery` 时，目录扫描不解析其中 bootloader 的 CArchive
（`found=1, inspected=0`，如实报 warn，不是假 clean）；直接检查该可执行文件则会解析。已登记为
ROADMAP Delivery 表的 Community 候选；**11-16 维护者批准实施**（任务 T3b，见下）。

## T0 记录（2026-11-16）

- CI：main 最近 CI／CodeQL／Dogfood／Draft PDF／IndexNow 全部成功；11-15 `a240609`
  的 3.15 集成红灯已由 #235 修复。License Endpoint Monitor 近 5 次成功。无开放 issue／PR。
- 下载（`scripts/download_snapshot.py`，数据至 11-15）：Core 近 7 天 803、安静日中位数 52；
  30 天 4318、安静日中位数 78；MCP 近 7 天安静日中位数 7。11-15 发版日 304 为尖峰，不计增长。
  Marketplace installs 18，Open VSX 886，Action 归因 0。
- 邮件：未发现等待回复的客户来信；Glama 通知为渠道 0.14.1 构建／发布与临时托管实例到期
  提醒（与渠道 release 分开判断）。通知后续只记私有支持日志。

## T8 钩子兼容后续（2026-11-17）

- 分支 `fix/hooks-bash32`：四处 `mapfile` 改为保留空白和反斜线的读取循环；
  macOS 钩子测试明确使用 `/bin/bash`，Windows 仍跳过 POSIX shim。
- 已补空索引／干净内容回归，并修正测试 shim 对空索引的模拟；专项 43 passed。
- 验证：`scripts/check.sh` 通过；真实 GNU bash 3.2.57 与系统 bash 的专项测试均
  43 passed（临时构建于 `/tmp`，未修改系统 bash）。
- 独立测试根：Core 5200 passed / 56 skipped；MCP 167 passed；CLI 集成
  378 passed / 10 skipped；runtime 与基准测试通过。全部使用正常 HOME。
- 状态：[PR #258](https://github.com/zhurong2020/pyobfus/pull/258) 托管 CI 42 项全部通过，
  11-19 维护者批准后 squash 合并为 `a125825`。未发版、未部署。

## 周检记录（2026-11-19）

- 下载（`scripts/download_snapshot.py --days 14`，数据至 11-18）：Core 近 7 天 784、
  安静日中位数 46；30 天 4180、安静日中位数 59。11-15 发版日 304、次日 218 为尖峰，不计增长。
  MCP 近 7 天 65、中位数 4；runtime 数量主要来自本仓 CI，不作采用指标。
  Marketplace installs 19，Open VSX 894，Action 归因 0；GitHub 14 天访问 263／独立 160。
- 邮件（11-16 起）：未发现等待回复的客户来信。Glama 通知为 pyobfus-mcp 渠道 0.15.0
  构建成功／发布与临时托管实例到期；其余为已处理 PR 的 CI 通知。通知后续只记私有支持日志。
- 需求触发：无 `delivery-blocker` issue、无交付受阻支持请求，ROADMAP 需求门控项均未触发。
- 产品网站（维护者 11-19 按最佳实践决定）：不在 arong-vps／openclaw 自建；继续 GitHub Pages
  ＋ ReadTheDocs ＋ Cloudflare Worker。T6 后再判断是否启用独立域名（Cloudflare 指向现有 Pages，
  旧地址 301），条件与验收见 ROADMAP「Distribution」表。

## 发版前接续（2026-12-01）

- main `9dbbba6` 的定时 CI 因两格 macOS 托管 runner 容量不足失败，重跑后 21 格全部成功，
  合计 47 个 job 无失败／取消。证据：[run 46432803106](https://github.com/zhurong2020/pyobfus/actions/runs/46432803106)。
- 发现并单独准备 VS Code 开发依赖锁文件修复 [#265](https://github.com/zhurong2020/pyobfus/pull/265)；
  cross-spawn 7.1.2 / glob 14.0.7，本地 npm audit 0；53 项扩展测试与全套 Python 独立根通过。待托管检查及批准合并。
- 备份：本地 48 个加密归档隔离解密校验通过；补传云端并校验，抽样云端下载还原通过。
  专用代理回退已补；旧明文清理清单待批准，下一次自然云备份和整体镜像新鲜度待观察。
- 首次 Cron：以本台账部署段和 TODO 后续记录为准，11-22 周日 03:17 UTC 已成功；
  上述“2026-11-25 接续验收”中的待证明项是当时快照。本次现有 API 权限不能独立读取该后台证据，未重验。
- #252 最终政策与通知候选、差异和日期清单已准备；日期及同步／发信／合并均未批准，不改公开文本。
- T6：12 题 Web API 检索与公开页面检查已留证；与 11 月隔离 AI 回答不是同一测量口径。
  模型测量待允许启动；GSC/Bing 登录后台与 12-04 观察待接续，独立域名决定仍待证据。
- 月底复盘及内容实际发布核账已记录；未将旧排期认定完成。私有材料统一在
  `docs/internal/prerelease-2026-12-01/`；公开接续见 [12-01 收尾](archive/sessions/SESSION_CLOSEOUT_2026-12-01.md)。

### 12-01 后续：已批准合并与备份清理

- #265 合并 `82351e1`，#262 合并 `7b6277c`；均核对各自 head 的托管检查后执行，未绕过保护。
  main 合并后 CI、CodeQL、Worker CI、IndexNow 成功。
- 已按本次批准的冻结清单完成旧明文清理；本地及云端复核无已核范围残留，加密替代包保留。
  原 22 个未核候选不纳入清理范围；证据在私有 `docs/internal/prerelease-2026-12-01/`。
- #252 最新待审稿同步至 `99b9a72` 并通过全部检查；保留草稿／生效日占位，不代表通知、政策生效或合并。
- 剩余顺序：#252 文本及通知日审定、下一次自然备份观察、T6 连接后数据核查及到期观察；不重开已完成的合并和清理。

### OpenSEO 安装与 OAuth 接续

- 用户完成网页的 Pages GSC 资源选择后，明确授权在当前代理安装官方插件并引导登录。
- 插件及公开捆绑技能已安装启用；登录进程退出码 0 并明确报告 OAuth 成功。当前会话工具尚未加载，
  不把登录成功当成免费 API/GSC 读取已经验证；重启后先核对真实账号、项目和资源。
- 第二个文档站项目／绑定尚未确认；不要假定两个资源均已接通。未运行付费研究或自动跟踪。
- 冷启动私有入口：`docs/internal/prerelease-2026-12-01/OPENSEO_RESTART_HANDOFF_2026-12-01.md`。
  不保存授权码、令牌或完整回调链接，不重复安装已有插件。

## 2026-12-02 发布后校准

- Core 0.16.0 已发布；PR #268 merge commit `6551c9e`，发布 workflow run `46794814520` 成功，47/47 main CI matrix 与 packaging lane 通过。验收边界和哈希见 [发布核验](archive/releases/CORE_0_16_0_RELEASE_2026-12-02.md)。此前“12 月中旬前无计划发版”是旧决策快照，不再适用于当前发布状态。
- #252 于 12-02 合并至 `80c1285`；政策／条款有效日 2027-01-01。维护者确认通知邮件已手工发送。后续只跟踪回信，不保存客户身份或邮件正文到本仓。
- 下一次自然 Google Drive 备份和整体镜像验收仍未通过／完成：12-02 KV 导出超时，暂存 I/O 报错，标记仍停在 11-21。运维项与 Core 发布互不构成 gate。
- T6 部分完成：已查询 GSC，但当期量级为 7 clicks / 48 impressions；Bing、可比模型测量和 12-04 Core 0.12.0 T+30d 观察仍待完成。不能从小样本推导增长或域名决策。
- 公开 GitHub 主仓核验时无开放 issue／PR；这是“未见登记请求”，不是无用户需求证明。
- 12-02 路线研究见 [产品、Agent 与逆向工程校准](archive/research/COMPETITIVE_ROADMAP_RESEARCH_2026-12-02.md)。核心方向未反转；补入 CLI + MCP + Skills／插件的分层 Agent 策略，并将 pycdc-rs 3.15 反编译声称作为有待复现的风险信号。独立[canary 评估计划](REVERSE_ENGINEERING_CANARY_EVALUATION_PLAN_2026-12-02.md)首轮已完成：pyobfus 0.16.0、pycdc v0.8.4、CPython 3.10/3.12/3.15；21/21 个产物每版均可编译且与各条件输入 AST 完全一致，行为向量全通过，36/36 重复解码组输出相同。详见[结果](REVERSE_ENGINEERING_CANARY_EVALUATION_RESULTS_2026-12-02.md)。3.9 和第二独立工具未测，不作外推；无产品代码改动依据。
- 发布后发现 `CITATION.cff` 仍标 0.15.0；已更新 v0.16.0 与 Zenodo record 24735712，随 #269 于 12-03 合并。

12-03：#269 合并；12-03 自然备份含 Google Drive 上传已成功（备份验收关闭）；canary 研究已完成；敏感资产检查设计已评审，实现待批准。

12-06：T6 到期观察补记完成（Bing、可比模型测量为 unknown，不据此作增长或域名决定）；Glama 渠道 12-04 自动发布的 0.16.0 仍装 Core 0.15.0；维护者 12-06 改 Build steps 后发布渠道 0.16.1（Core 0.16.0，测试成功、九工具发现通过）。

12-06：维护者选择实现敏感资产检查（`--sensitive-assets-manifest`，CLI＋MCP，JSON 兼容扩展、不升 version）；无头 Codex 实现两轮，Claude 审核并复跑全部测试根。

12-06：#272 已合并至 1c11fe8。T6 已结项。敏感资产检查列入 0.17.0 / MCP 0.3.18。
[12-06 会话收尾](archive/sessions/SESSION_CLOSEOUT_2026-12-06.md)记录 P1–P3 排期。

12-08：产品站迁移 #273、接续 #274 和依赖更新 #275/#276 已合并。
[Pages 部署](https://github.com/zhurong2020/pyobfus/actions/runs/48003954323)
已发布新域名 robots 与 sitemap，IndexNow 返回 202。GSC 抓取状态待复查。
P1 验收与后续版本顺序见 [TODO](TODO.md) 和 [路线图](ROADMAP.md)。

12-08 发版准备：#277 合入 P1 候选，#278 合入无状态 GitHub App token 检测。
候选与主分支 CI 的证据见 [0.17.0 发版准备](CORE_0_17_0_RELEASE_PREPARATION.md)。
12-08 收尾：#279–#281 文档整理已合并。候选 `1937b32` 的完整 CI 通过 49 项，
常规 main CI 重跑通过 41 项。当时维护者决定暂缓发版，待确认实际日期后再跑最终发版提交的完整矩阵。

## 2026-12-11 Core 0.17.0 与 MCP 0.3.18 发布

- #282 squash 合并为 `f2f1464`，与通过完整矩阵的 `5d658eb` 树一致。
  Core 0.17.0 与 MCP 0.3.18 已发布至 PyPI，MCP Registry 已发布 0.3.18，
  Zenodo concept DOI 已解析至 v0.17.0 记录 25076576。最终验证和渠道证据见
  [发布核验](CORE_0_17_0_RELEASE_2026-12-11.md)。
- Glama 构建测试 `01a262f0-9fb5-7a61-8b68-2b21f7eeea42` 通过（Core 0.17.0 / MCP 0.3.18，九个工具），渠道 0.16.2 于 12-11 发布。

### 2026-12-11 公开联系邮箱与 Worker 部署

- [#286](https://github.com/zhurong2020/pyobfus/pull/286) 经维护者批准合并 `c97f221`：按日期的维护记录移入
  `docs/archive/`；公开联系邮箱改为 `license@arong.eu.org`（维护者先确认该地址已配置转发并收到测试信）。
- 经维护者批准部署为 Worker **`f69d29aa`**（回滚 `39d425d7`）。相对上次部署只改许可邮件的联系文字与 `reply_to`；
  定时清扫 `17 3 * * 1` 随部署保留。线上验证：健康端点 200；伪造许可被拒（`invalid_key`）。
- PyPI 上 Core／MCP 的作者邮箱随下次发版更新。
