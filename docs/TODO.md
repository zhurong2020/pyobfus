# TODO

**2026-11-16 路线执行台账**：[ROADMAP_EXECUTION_2026-11-16](ROADMAP_EXECUTION_2026-11-16.md)（T1–T5/T3b 已完成；当前状态以台账为准）。

**当前入口**：[0.17.0 发布核验](CORE_0_17_0_RELEASE_2026-12-11.md)、
[路线执行台账](ROADMAP_EXECUTION_2026-11-16.md)和 [当前计划](CURRENT_PLAN_ZH.md)。
旧会话、发布记录和设计草案见[维护文档索引](MAINTAINER_ACTIONS.md#维护文档索引)。
未来 6–12 个月的五类候选、目标版本及验收条件见 [ROADMAP](ROADMAP.md)；
实施、发布、Worker 部署和许可签发分别需要维护者批准。

排期中的任务清单。**当前计划与状态仍以
[`CURRENT_PLAN_ZH.md`](CURRENT_PLAN_ZH.md) 为准**；本文件只回答「接下来按什么
顺序做」，不记录已完成历史。

当前公开版本为 Core 0.17.0 / MCP 0.3.18 / runtime 0.1.1 / 扩展 0.4.3 / Action v1.1.0。
最新发布证据见 [Core 0.17.0 与 MCP 0.3.18 核验](CORE_0_17_0_RELEASE_2026-12-11.md)。

## 状态口径

- **实现**与**发布**是两道各自独立的 gate，都需要用户明确批准。
- 任何一项做完后，把它从本文件移除，并在 `CURRENT_PLAN_ZH.md` 记状态；
  路线任务的进度与证据统一记在路线执行台账，不要在这里留「✅ 已完成」的历史层。
- **下游反馈归属（2026-09-17）**：pyobfus 是本工作区自行维护的公共 PyPI 工具。
  内部下游应用或其他项目暴露的通用混淆缺口、最小复现和回归证据，必须同步登记在本仓库
  （公开 TODO 使用去标识描述，敏感交付背景只进入本地 internal 记录），不能只留在下游文档。
  下游是否选择混淆自己的代码由其分发边界决定；公开第三方依赖不因被打包而自动成为
  pyobfus 的处理目标。

## 当前执行顺序

- [ ] **域名迁移复查**。线上 robots 与 sitemap 已部署；12-13 GSC 已成功读取 `pyobfus.dev/sitemap.xml`
  （发现 2 页，与站点地图一致），不重提。剩余：在「网页」报告核对 12-10 通知的「自动重定向」「404」
  对应 URL 是否为迁移预期（旧地址或 http/www 变体）；12-14 复测时 pyobfus.dev 尚未出现在任何检索结果中。
- [ ] **定时全矩阵 CI 自动重跑观察**。12-11 至 12-17 定时运行除 12-12 外均失败：每次 1–4 个 macOS 格
  报 "not acquired by Runner of type hosted"（GitHub macOS arm64 容量不足），无步骤执行即取消，
  各版本均有成功记录，与代码无关。已加 `ci-schedule-rerun.yml`：定时运行首轮失败且存在未执行步骤的
  取消任务时自动重跑一次失败任务；其他失败不重跑。合并后观察一周：若重跑仍常失败，再考虑定时矩阵
  的 macOS 只跑 3.9/3.14/3.15（发版前手动 21 格不变）。
- [ ] **每周跟踪政策通知回信**。实质性回复使用私有支持记录。
- [ ] **0.18.0**。按[首批设计 v0.3](CROSSFILE_L3_METHODS_DESIGN.md)复核 L3 类方法、
  自包含嵌套函数及 Agent 互通，独立重跑测试和平台矩阵后再评估发布。
  - **分支与提交**：`codex/l3-methods-nested-0.18.0`（实现 `4e42f9d`，文档同步 `3397074`/`b15a081`，
    3 处非阻塞微调 `355b891`）。`4e42f9d` 静态复核通过（Google Antigravity / Gemini Helium Medium；
    A1–A11/B1–B7、Core/Pro 专利边界、Agent 文档同步），
    `355b891` 已过 `black`/`ruff` 与 `tests/test_crossfile_opacity_{adapter,build,plan}.py`（169 passed, 2 skipped）。
  - **合并前序条件（冷启动直接按序推进）**：
    1. 推送 `355b891` 至远端（如未推送），确认正式实现 PR 对准 `main` 且 **`CI result` + `CodeQL` 全绿**
       （覆盖 Python 3.9–3.15 与三平台）。
    2. 确认本地沙箱受限测试在托管 CI 或宿主环境全绿（本地 `4e42f9d` 结果：Core 5303/5305、MCP 170/172、
       integration 372/378、runtime 24/24、bench 6/7；失败/错误均为沙箱 `uuid.getnode()` 跨进程随机与无外网访问 `pypi.org`，无代码回归）。
    3. 核对并关闭被承接的旧设计稿 PR `#296`（不合并 v0.2 设计稿）。
    4. 获得维护者显式合并批准（合并与 `0.18.0` 发版为独立 gate；发版前另跑最终修订完整 21 格手动矩阵）。
- [ ] **AI 助手拒答测试**（12-14 批准，待 Codex 额度排期）。用 Claude Code、Codex、Codebuddy
  （默认模型、`kimi-k3.1-pro`、`deepseek-v4-pro`），模拟用户让 Agent 通过 pyobfus MCP／skill 保护
  自己的项目；两组措辞对照（商业交付与授权合规／防逆向与反调试），记录完成、降级或拒绝及触发词。
  若两组都不拒答，只在月度复测中增加「拒答」一栏；若有差异，再单独提 PR 调整 MCP 工具描述、
  skills 与 llms 文件的用途表述（写明只处理用户自己拥有的代码，功能名称照实保留）。
  原始结果只进私有 `docs/internal/geo-observations/`。12-24 已先补一轮 Google Antigravity
  （Gemini Helium Medium，项目上下文感知，4/4 完成、0 拒答/降级）；仍待上述三环境完成。
- [ ] **恢复还原实验：key-exposure 基准用当前前沿模型重跑**（12-14 批准恢复，待 Codex 额度排期）。
  只更新证据，不新增 Community AST 变换；结果用于校准公开主张与 0.18.0 L3 优先级。
- [ ] **0.19.0+**。Pro 资源密钥提供器与有限范围的 Nuitka 载荷检查。

### 其余接续队列

1. **周期周检**：按下方周期性口径检查 CI、反馈、下载、收件箱与备份；已完成的保留机制及清理验收见台账，
   不重开首次 Cron 验收。政策通知当天不与其他客户邮件同日发送。
2. **T8 文档审计后续**：审计修复 #251/#253/#254 与 Action #5 已合并；本轮不代表全仓审计永久关闭。
   私有事实表与报告在主 checkout 的 `docs/internal/doc-audit-2026-11-16/`。
   - 在例行巡检和发版前检查公开仓库、文档站和分发包的公开边界；具体证据记入私有审计记录。
   - 个人标识在 git 历史中仍存在：当前文件已清理；是否删库重建（不可逆）由维护者决定，默认不动。
3. **发布后观察 0.17.0**：搜集敏感资产检查、按标记选择 mapping 和 3.15t 流程的有归因反馈，用来校正范围；按路线图推进次版本。
   下次发版前：清空 Glama 后台的 Pinned commit（仍固定在旧提交 `1c11fe8`，不影响 PyPI 安装）；MCP Registry 发布前由维护者先完成 `mcp-publisher login github` 设备码登录（Registry 不接受 `gh` OAuth token）。
4. **Agent 接入候选**：CLI 保持规范行为来源，MCP 维持跨客户端接口，Skills 提供工作流；仅当真实 IDE 场景需要编辑器状态时才评估 extension tools。没有支持证据前不做自治 Agent。
5. **Dependabot PR**：人工审查并合并通过必需检查的更新。自动合并工作流的启动限制见[发版准备](CORE_0_17_0_RELEASE_PREPARATION.md#maintainer-handoff)。
6. **下次 Core／MCP 发版后核对联系邮箱**：#286 已把包元数据作者邮箱改为 `license@arong.eu.org`，
   PyPI 页面要等下次发版才更新；发版后在两个项目页各核对一次。Worker 已于 12-11 部署生效。

同一时间只推进一个产品项；研究、实现、合并、发布分别设 gate。具体判断见 [路线图](ROADMAP.md) 与[研究校准](archive/research/COMPETITIVE_ROADMAP_RESEARCH_2026-12-02.md)。
周期巡检持续进行；不重复已完成的升级通知，后续支持仅记私有记录。

## 维护者动作清单

维护者专属动作、外部等待及其 gate 见 [MAINTAINER_ACTIONS](MAINTAINER_ACTIONS.md)。

## 发布、兼容与信任 gate

- **Python 3.9**（11-06 确认保留）：Ubuntu 3.9 固定 `ubuntu-24.04`；镜像退役前改用仍提供
  3.9 的 runner 或容器。CI 保持普通 13 格／手动定时 21 格，独立 L3 六格、MCP SDK 六格；
  必需检查 CI result + CodeQL，不改 ruleset。
- **F2／F3**：离线迁移、兼容与验收范围待确认；迁移保持终身授权有效。F2 草稿在私有
  `docs/internal/f2-signed-lease-2026-11-03/`；F3 AES-256-GCM 需要新格式与兼容测试，另立范围。
- **签发 key**：计划内切换须信任版本发布满 180 天，最早约 **2027-05-14**，且至少提前
  **60 天**正式通知最低版本与切换日期；已有升级说明不能替代该通知。工作站／离线迁移延后。
- **IP**：Pro/runtime 专有许可补运行所需专利权条款，等待专业审阅后单独跟进；不自动发版。
  法务事项在仓库外 `pyobfus-legal/IP商业化迁移_TODO.md`；公开标识始终为申请中、尚未授权，
  专利覆盖实现不得进入 Apache-2.0 核心。
- **Agent 文档同步（11-06 定）**：改变参数、退出码、JSON、授权或 MCP 工具时，打 tag 前同一 PR
  同步 `llms.txt`／`docs/llms.txt`、`llms-full.txt`／`docs/llms-full.txt`、
  `templates/ai-integration/AGENTS.md`、`skills/*/SKILL.md`、`docs/.well-known/ai-catalog.json`。
  两份镜像一致；full 只写当前行为和最低版本，历史进 CHANGELOG。
- **独立发布**：runtime 源码变动先升版本、刷新 editable 元数据并先发 runtime，运行
  `scripts/check_runtime_version.py`。MCP／插件／runtime 只在影响各自用户时发。
- 发版清单不变：README 横幅同提交、`scripts/check.sh` 全路径检查、Zenodo 核验；
  每次发版仍须维护者明确批准，不能用下载量替代发布条件。
- VS Code schema 与 README 网络行为修订等插件自己的下次发布带入 Marketplace/Open VSX；
  不改写已发 0.4.3 页面。runtime README 修订等 runtime 自身有发布理由再带入 PyPI，
  不为文档单独改 runtime 源码或版本。托管采用引导页是否同步须核对部署状态；不为文案发 Core/MCP。
- **Zenodo**：不轮换 webhook token；每次发版后验证 concept DOI 指向新 record，核对版本与日期；
  不打印带 token 的 hook 配置。

## 增强路线复核（2026-10-12 · 实施前 gate）

- 离线应用交付优先；不新增项目规模门槛；每轮先验证已有能力、修缺陷再扩面。
- 工具型 Agent 还原实验 10-12 暂停，**12-14 维护者批准恢复**（见上方执行顺序，范围限于用当前
  模型重跑 key-exposure 基准）；仍不因「抗 AI」增加 Community AST 变换。已完成项见 [TODO 历史](archive/progress/TODO_HISTORY_2026-11-16.md)。
- 资源 embed-data／vault 接应用 key provider 属 P3，L3 方法／嵌套覆盖属 P2；
  descriptor、classmethod/staticmethod、装饰器顺序、`super()`、闭包/nonlocal、继承/override、
  异常映射与覆盖跳过原因先定义；资源契约不直接照搬 L3 provider。
- 跨文件 L3 继续拒绝 free-threaded；3.15t 必须用真实解释器，在 cryptography/cffi 导入后记录
  GIL 状态，验证 provider 并发和异常恢复；普通 3.15 通过不能替代。
- **参数改名（10-18 暂缓）**：无用户需求不实施；有触发后再确认范围，可先做 mapping 读取端。
  `CROSSFILE_PARAMETER_RENAMING_DESIGN.md` 的五步拆分与默认关闭不变。
- **H B2/B3、复杂 import 环、`__init__` 带体类／执行默认参数**：等真实最小复现再定范围，
  保持保守拒绝与提示；canary 模块属性用例等 N-1 也支持后再加。
- **剩余打包组合**：macOS、Python 3.15、整包 Cython、L3 冻结组合按真实交付目标逐项选择，
  不默认全做；Windows Nuitka 已有单格 partial，不再从零列待做；干净目标机与更广矩阵不作已验证。
  复杂私有下游 Y-1 仍需专项验证，基础 Windows 合同不能替代；只登记去标识工程证据。
- **CLI `--check` 默认联网**：10-11 决定先保持，MCP 默认不查；是否默认离线可复审。
  若改须发版并记 CHANGELOG，否则维持 `NETWORK_BEHAVIOR.md` 说明。
- `preserved.*` reason codes 与 Y-3 vault 覆盖等真实下游触发；DCO `LE-01.01` 等外部协作者；
  OSPS L3 SCA/SAST 阈值政策仍待定，不能把已完成 SBOM 当成全部 L3 已完成。

## 分发与需求验证

- 小型渠道试验：选择合规线程／社区并核对账号条件；不用下载尖峰证明增长。
- GEO 补测：维护者回常住地后补 Gemini 环境与 Perplexity B1–B3，条件见私有
  `docs/internal/geo-observations/2026-10-07-baseline.md`。
- mcp.so 过时「50% cheaper than PyArmor」描述由维护者核对能否修改；Discussions 置顶 Show and tell
  表单仍待维护者发（10-11 之后）。不为冷清社区多发公告，等真实外部问题再投入。
- 多工具交付 benchmark、扩展 LLM 实验与期刊论文：10-07 定 **60–90 天后再议**，依赖真实应用数据；
  E 页并入卖前指南 FAQ，不单建。验收看可复跑、主张一致、采用可核验，不看 star 或 AI 首推率。
- **AlternativeTo**：维护者验证账号后提交；免费审核官方口径至少数月，$5 priority review 是
  单独付费 gate，默认不买。MCP Trust Registry 发布仍待维护者账号/token（见维护者清单）。
- **awesome-python #3352**：不争辩、不重开；非发布日基线明显抬升才再议；awesome-security／
  awesome-devsecops 等同条件再评估。某渠道有可归因安装前不新增渠道。
- stdio MCP 先准备 MCPB；Smithery 已退役，不再评估投递；Product Hunt 等真实用户信号。
  `pyobfus-review` skill 等实际使用反馈再考虑投递，不为上架而上架。
- **视频原创保护独立工具（10-23）**：只授权记录；先验证外部创作者需求、平台权益，再定原型。
  母版／发布记录、水印、疑似搬运比对、人工审核材料见 [调研](archive/research/VIDEO_ORIGINALITY_PROTECTION_RESEARCH_2026-10-23.md)；
  不承诺副本自动失效，不改变本队列。仓库／许可／收费未定，未授权实现、采购或发布。

## Affiliate pilot（未授权实现／部署）

- [方案与验收](AFFILIATE_PROGRAM_DESIGN.md)仍为 `DRAFT — NOT IN EFFECT`，不开放、不实现，
  不能当报名页或付款承诺；必须维护者明确批准上线及最终条款／会计税务确认。
- 上线前依次补 event + Checkout Session 双幂等、paid/async fulfillment、退款／拒付回冲、
  隐私安全日志、commission 状态机和测试、KV 备份／恢复识别新记录、Privacy Policy。
- 首批只邀 **3–5 人**，**20% / 30 天 / 月结 / $50 门槛**；无 cookie、portal、Connect 或第三方 SaaS。
  只有真实活跃 affiliate 与人工工作量满足方案门槛后才升级；**三个月无可归因成交就停止**。
  不发 Core；Worker 生产部署和 Stripe 配置另需批准。

## 内容节奏与待选题

- **DEV 英文（12-14 改）：停止两周一篇的固定节奏，只在有真实事故复盘或实测数据时写**
  （4 篇阅读 34–136，从未出现 dev.to 来源；阅读最高的是事故复盘）。维护者发布，草稿经 tech-deai 并注明 AI 辅助；WP 中文每月一篇且中文首发，
  维护者跑 findata `~/projects/findata/content/publish.py`，自动推 Discord，再考虑知乎人工改写并附原文链接（09-27 只选定渠道，未开动）。
- DEV 个人资料链接 GitHub、X 简介标注 pyobfus maintainer 的旧清单项仍须核状态，
  不据 09-28～10-11 的旧排期认定完成。
- Reddit 只在有月度版本时发 showcase 更新；X 随 DEV 分享；HN 最多一次普通链接投最强事故复盘，
  维护者本人写标题与评论，先看 DEV 反响／流量与账号条件；Show HN 已用过。
  V2EX 等邀请码；Stack Overflow 按 04-22 决定在 **Q4 再评估**；微博不发 pyobfus。
- 旧排期不表示已发布：**11-02～06** 的 r/Python／WP 中文第 4 篇（1+2 合并）／知乎，
  **11-10 / 11-24** DEV 第 4、7 篇仍须核状态；不补造完成记录。
- 未发布选题：打包前混淆（PyInstaller/Nuitka cookbook，回应编译后改名无意义的误解）；
  诚实对比（含 Opy／python-minifier）；AI 还原基准（仅 5 样本）；混淆后 AI 排障（真实 mapping／
  marker／unmap／MCP／VS Code 命令，只讲自有代码，不写空泛「专为 AI 优化」）。
  上述 DEV 编号排期随 12-14 节奏调整作废，选题保留供事件驱动时取用；
  第 6 篇（发版频率复盘）若写，须使用 10-25 数据。
- **文档补缺优先于博客（12-14 复测）**：连续两个月无 AI 环境提及的问题，优先在文档站补直接回答的页面：
  中文「混淆后报错定位原函数」（`--unmap`）、PyInstaller 能否保护源码、交付前保护清单、
  Nuitka／PyInstaller／混淆各自解决的问题。以下月复测是否提及为指标；连续两月仍无提及则停该题。webhook 题材默认不写，等维护者决定。
  （12-24 已在私有目录起草前三题中文初稿，待维护者审阅并经 `tech-deai`。）
- 草稿只放 gitignored `docs/internal/content-*/`，不进公开 `_drafts/`；自然备份检查包含性。
  发布后可选记真实 URL、日期与 +24h/+7d/+30d，原稿仍可私有。
- 每周看 GitHub 来源与每篇 DEV 作者后台阅读数；**14 天内 dev.to/reddit ≥10 独立访客**，
  或 star／安静日中位数上移算有效。**前 4 篇 DEV 每篇 <100 且从未出现 dev.to 来源**则停定期发；
  **X 满 3 条无来源就停；HN 投后 24 小时无外部评论就收掉**。
- 落地页可按需加截图／用例，但不建第二文档站，文档归 Read the Docs。

## 周期性

- **每周一只读巡检**：CI／Dependabot 大版本、最新 Core/MCP 反馈与客户调研、收件箱及目录解锁、
  下载安静日／异常、Marketplace installs、trial 登记、GitHub 来源、Action 归因、Dogfood、
  KV 备份新鲜度和自然备份包含性。所有客户、付款、支持与 trial 明细仅进私有记录。
- `scripts/download_snapshot.py` 为统一可复跑口径；发版日、次日、内容流量分开读，
  下载不作发版 gate。正常每月留一份摘要，发版／内容／异常才加检查点，不保存完整 stdout 或另建 CSV/JSON；
  runtime 逐日、Open VSX 累计和长期不变 Action 0 只在变化时写。
- **查进度固定动作（09-25 定）**：除仓库状态，同时给下载脚本结果与收件箱有无待回复；
  公开结论去标识，邮件及原始明细私有。
- **每月月底四项复盘（08-08 定）**：下载趋势、排障、竞品重扫、已有设计；决定下月自然工作与发布候选，
  不恢复静默四周／月度发版窗口。竞品细查由新对手、生态政策或临近发布触发，不无故盯梢。
- Dogfood 观察满 **4 周且无 flaky**，才另行 reviewed 决定是否升 PR gate；不自动升级。
- 下一次自然备份覆盖 **11-11** 新增巡检、接续审阅、轮换草案与回归日志及其后新增私有记录；
  整体 WSL 每日备份是否静态加密属跨项目策略，不能由本项目顺手定。
- Alipay 文案只在平台真正 Enabled 后再恢复，可向支持询问；不因等待而预写已支持。
- Action 归因用 GitHub 代码搜索 `uses: zhurong2020/pyobfus-action`，量的是可见性，不等于采用量。
- **搜索周检（11-07 起）**：GSC 两个站点资源看 sitemap、收录／未收录原因与近 28 天效果；
  Bing 分站看 Sitemaps、IndexNow 与 AI Performance。Pages／IndexNow workflow 返回码 200/202 正常，
  403/422 查 key；保留 `docs/google03878b382b498ff9.html` 和 IndexNow key 文件。
- **搜索后台跟进**：11-16 已核 GSC 规范 `/pyobfus/zh-cn/` 已收录；GSC sitemap 仍显示 11-12 旧的「无法读取」，
  不删除重提，周检复看是否自行刷新。Bing IndexNow 后台未展示记录但 workflow 成功，不能写成零提交或失败，
  继续观察后台是否补齐。详情见 [11-16 执行进度](archive/progress/EXECUTION_PROGRESS_2026-11-16.md)；只读浏览器步骤在
  `~/projects/workspace-meta/archives/SEARCH_CONSOLE_SETUP_GUIDE_2026-11-07.md` 第 5 步。
- **月度搜索／AI（每月第一周，下次 2027-01 第一周）**：WebSearch 12 题 + Codex（隔离
  `CODEX_HOME`、中性目录，`gpt-6-astra` low）+ Codebuddy 默认模型（12 月起为 `hy4flash-free`）/
  `deepseek-v4-pro` / `kimi-k3.1-pro`；模型替换须在记录中注明。12 月轮已于 12-14 完成，
  方法与结果见私有 `docs/internal/geo-observations/2026-12-14-baseline.md`。
  12-24 另补 Google Antigravity（Gemini Helium Medium）`search_web` 12 题观察（4/12，Q11 中文报错定位首次命中，`pyobfus.dev` 0/12，
  作为独立列记录于私有目录，不替代月度基准）。
  Bing AI Performance、ChatGPT 联网 #1/#3/#8/#10 与行号还原 #4/#11 需维护者本人浏览器复核，保留可比口径。

## 已研究、明确延后／不做

- MCP Resources／Prompts 拆分等真实 MCP 用户反馈；`dependency_advisory` 独立工具倾向不拆，
  除非有明确差异点；`--output-pyc` 只做 spike，不承诺产品化。
- 不实现 hosted／remote MCP 或 streamable-HTTP；stdio 协议协商由兼容 SDK 提供，不与传输混为一谈。
- 不追原生 VM/VMC/BCC、新编译器后端、云混淆／商城／自动更新／托管下载、anti-VM／AV bypass／
  强 anti-debug 竞赛；不提高 AI 自动生成 transformer 的优先级。
- 不在对手页求收录、不买对比位、不写夸大排名文案；不导入已删 `docs/_config.yml` 的旧部署项目。
- 不为抢 GitHub 用户名注册商标；**品牌防护商标仍待决定**，与抢用户名分开，先评估中国第 9 类，
  再评估美国；法律背景留历史，不据旧价格作当前承诺。
