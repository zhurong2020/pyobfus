# 会话收尾 — 2026-12-02：发布后与路线校准

## 已核实状态

- Core **0.16.0 已发布**；#268 合并至 `6551c9e`，发布 workflow run `46794814520` 成功，47/47 main CI matrix 与 packaging lane 均通过。发布边界及工件摘要见[发布核验](../releases/CORE_0_16_0_RELEASE_2026-12-02.md)。
- #252 于 12-02 合并至 `80c1285`；政策／条款生效日为 2027-01-01。维护者告知邮件已手工发送；后续按周跟踪回信，不在公开仓库记录收件人或邮件细节。
- GitHub 主仓当时无开放 issue 或 PR。它只能说明该处未见已登记需求，不能证明没有私下需求或包下载用户的问题。
- 0.16.0 发布过程中 `CITATION.cff` 仍写 0.15.0/旧 Zenodo 记录；本轮已修订为 v0.16.0、2026-12-02、record 24735712。此文档修订尚未提交。
- 12-02 自然备份未通过：KV 导出网络超时且暂存 I/O 报错。云目的地为 Google Drive；暂存目录的 OneDrive 旧名不代表云端目的地；整体镜像完成标记未更新。它是独立运维任务，不是发布阻断项。
- T6 数据仍有限：GSC 期间样本 7 clicks / 48 impressions；Bing、可比 AI 模型数据和 12-04 T+30d 到期观察未完成。小样本不支持市场增长、域名或渠道决策。

## 本轮研究与校准

- 新增[产品、Agent 与逆向工程路线研究](../research/COMPETITIVE_ROADMAP_RESEARCH_2026-12-02.md)：重申 Protect／Verify／Debug／Deliver 主轴；将 Agent 路线校准为 CLI 原语、MCP 跨客户端工具、Skills 流程指导，编辑器工具以真实 editor-local 需求为前提。
- 纳入 pycdc-rs 对 Python 3.15 支持和高恢复率的项目方自述作为风险信号；没有把自述冒充独立测试。提出只用自有／公开 canary，分别测编译、AST、语义、常量与映射泄漏的时间盒研究。
- 已按[独立评估计划](../../REVERSE_ENGINEERING_CANARY_EVALUATION_PLAN_2026-12-02.md)完成首轮自有／公开 canary 评估，结果见[报告](../../REVERSE_ENGINEERING_CANARY_EVALUATION_RESULTS_2026-12-02.md)：在 CPython 3.10.19、3.12.3、3.15.0 与 pycdc v0.8.4 下，每版 21/21 输出可编译且与对应输入 AST 完全一致；行为向量全部通过；36/36 重复解码组结果一致。结果说明该工具能在这些样本上恢复可运行结构，不构成全源码或通用恢复率结论。
- 实验使用 PyPI 0.16.0 公布 wheel 的隔离安装；准备时发现发布核验文档中的 wheel／sdist 摘要与 PyPI 官方 JSON 不同，已按官方 JSON 修正。仓库 `venv/` 的元数据仍为 0.15.0。Python 3.9／3.11 未安装；3.9 的旧版混合短路边界仍未测。
- 更新 `ROADMAP.md`、`TODO.md`、`CURRENT_PLAN_ZH.md` 与 `MAINTAINER_ACTIONS.md` 的当前版本、#252 状态、发布后队列和需求门槛；旧 12-01 接续仍保留为历史快照。

## 当前 To-do 顺序

1. 每周检查政策通知回信；有需处理的内容按私有支持流程记录。
2. 验证下一次自然备份：KV 导出、本地暂存、Google Drive 上传及整体镜像标记。
3. 完成 T6 同口径 12-04 观察；缺失项明确记为 unknown。
4. 评审[敏感资源／原始资产检查范围与设计](../../RESOURCE_LEAK_CHECK_SCOPE_2026-12-02.md)：T3 unknown payload 证据满足范围评估触发器；目前建议用户 opt-in 资产指纹 + 精确 hash 匹配，并保持未知载荷为 unknown。实现设计草案已准备，评审 manifest、hash 隐私及 JSON 合同；实现未获批准。
5. 收集 0.16.0 交付检查的有归因反馈；仅在可复现缺陷或触发门槛时提产品项。

## 未做事项与边界

- 未改产品代码或新增功能。反编译器只在隔离环境中处理冻结的自有／公开 canary；未测试客户制品。
- 后续接续另行记录；未发新邮件、未部署 Worker、未签发许可。
- 发布后 21-cell 全矩阵适用于后续最终发布修订；本次按当时发布记录确认 47/47 主矩阵与 packaging lane。

## 接续记录（2026-12-02）

- 用户确认继续讨论路线优先级后，检查了现有 `delivery_check.py`、Core 0.16.0 `--check-delivery` 的能力、T3/Nuitka 验收和 edition policy。当前已检测 mapping、私钥、provenance 支持的精确原始源码 hash、未登记 Python 输出及部分冻结包成员；普通资源没有通用敏感性判断，PYZ／marshal 等载荷明确为 unknown。
- T3 acceptance 的 `D9=unknown` 证明一个格式覆盖缺口，不证明真实资产泄漏或客户阻塞。ROADMAP 明确允许维护者自己的 T3 gap 触发范围评估；因此新增[范围评估文档](../../RESOURCE_LEAK_CHECK_SCOPE_2026-12-02.md)，仅建议 opt-in 精确资产指纹检查，并列出正／负／unknown 验收合同与隐私问题。
- ROADMAP、TODO、CURRENT_PLAN_ZH、AGENTS 与本接续记录已同步：下一项是评审 manifest 与隐私边界；实现仍需独立维护者决定。逆向恢复评估保持已完成状态；Python 3.9 与第二工具是可选后续。尚未改代码、运行新测试或增加发布 gate。

## 接续记录（推送与设计，2026-12-02）

- 用户要求推送并继续后续任务。分支 `docs/policy-notice-followup-20261202` 已推送并跟踪 `origin/docs/policy-notice-followup-20261202`；当时包含 11 个本地提交，push hook 执行 `scripts/check.sh all` 并通过。
- 根据范围评估继续准备[实现设计草案](../../RESOURCE_LEAK_CHECK_IMPLEMENTATION_DESIGN_2026-12-02.md)：拟议输入为显式 opt-in 的受限资产 ID + SHA-256 manifest；只对目录、wheel、现有 PyInstaller CArchive 可见成员作精确字节匹配；不匹配仅说明已检查字节未见精确副本，opaque payload 保持 unknown。草案列出 manifest 隐私、CLI、JSON 版本兼容、输出路径和测试合同等待决项。
- 设计草案及 ROADMAP／TODO／当前计划等状态文件已同步；分支 `docs/policy-notice-followup-20261202` 已推送至 `origin`，最新推送提交为 `628b86d`。本次 session closeout 更新随后分类提交。产品代码与测试未改／未运行；实现、合并和发布仍需各自 gate。
