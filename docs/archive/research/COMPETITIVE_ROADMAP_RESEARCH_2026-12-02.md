# 产品、Agent 与逆向工程路线校准（2026-12-02）

本次调研用于更新未来 6–12 个月的候选路线，不构成实现、合并、发布、部署、商业承诺或路线项目排期授权。核对公开信息日期为 2026-12-02；产品版本与内部状态按当日主线及发布记录核实。竞品功能描述以官方页面为主，未在本文中独立复现的能力均明确标成厂商／项目方声明。

## 结论摘要

1. **产品主轴仍成立。** pyobfus 的区分点不是“让代码无法还原”，而是把本地保护、可验证交付、私有映射和可恢复调试连成一个可审计工作流。Core 0.16.0 已发布；下一步先观察这条工作流是否解决真实交付问题，不因版本发布自动扩展变换器。
2. **Agent 接入叙事需要扩宽。** MCP 仍是跨客户端、可复用的机器接口；Skills／agent plugins 负责提供可复用任务流程；IDE 扩展工具只用于需要编辑器 API 或活动编辑器状态的功能。当前没有证据支持建设自主 Agent 或远程处理用户源码。
3. **逆向风险需要重新取样。** 当前最新 pycdc-rs v0.8.4 于 11-29 发布，注明与 v0.8.3 二进制相同、没有反编译器代码变化；项目宣称兼容 CPython 2.0–3.15，并宣称 622 模块语义等价、768/768 行为通过。这些是项目自述，尚非 pyobfus 独立复现。其发布说明也披露 3.9 及更早版本对混合短路表达式仍有已知限制。CPython 文档明确字节码不是稳定跨版本接口。由此应做有边界的授权 canary 评估、修正公开保护预期，不应把它转成“反反编译”功能承诺。
4. **当前产品需求证据仍薄。** 截至当日 GitHub 主仓没有开放 Issue／PR。OpenSEO 所见 GSC 期间数据只有 7 次点击、48 次展示；样本量不足以支持增长、转化或定位结论。无用户阻塞证据时，保留既有需求门槛和停止规则。
5. **路线状态须从 0.15.0／发版前切换到 0.16.0／发布后。** 用户回信跟踪、自然 Google Drive 备份验收和 T6 到期观察是运维待办；不应伪装成产品发布阻塞，也不应因调研直接生成下个版本范围。

## 产品基线与定位

Core 0.16.0 于 2026-12-02 发布（#268）；此前计划文档仍把 0.15.0 标成当前版本，并把 0.16.0 交付检查功能标为未发布，需在本次校准中统一。0.16.0 的增量是交付检查对目录内冻结可执行文件的边界检查、检查结果与风险等级修正；PYZ／marshal 载荷仍不检查，未知内容仍不得报告为 clean。版本和工件证据见 [发布核验](../releases/CORE_0_16_0_RELEASE_2026-12-02.md)。

建议继续以四个面向用户的动词表达产品：

- **Protect**：本地、多文件、框架感知的 AST 保护；说明保留／跳过边界，不暗示绝对不可逆。
- **Verify**：构建覆盖、交付包静态检查和供应链证据；未知、截断、未解析与已检查须分别呈现。
- **Debug**：私有映射、反向 traceback；映射与受保护产物保持受控分发。
- **Deliver**：CI、打包验收、离线许可与真实环境边界；将“已验证”限定到具体解释器、平台与工具组合。

竞争品给出的产品参照并不要求追求功能对等：PyArmor 的官方文档覆盖 native runtime、脚本和包分发等保护模式；PyLocket 面向保护、许可与更新分发；Nuitka Commercial 涵盖商业交付与数据文件保护。这些页面支持“客户也会把保护与交付／授权一起评估”的判断，但不证明 pyobfus 应扩成托管分发产品。价格、版本、平台矩阵和功能在发布前会变，应在 [COMPARISON](../../COMPARISON.md) 中按日期独立复核。

## 竞争与买方工作流

| 参照 | 可观察的方向 | 对 pyobfus 的启发 | 不应推导出的结论 |
|---|---|---|---|
| PyArmor | Native runtime、不同部署方式与设备／期限控制 | 对比时用具体解释器、平台和失败边界；突出 pyobfus 的源码级可审计流程与映射调试 | 不为追逐“更强保护”把 native runtime 引入 Community，也不宣称强于它 |
| PyLocket | 当前公开 beta 面向 Python 3.12+ 桌面应用，宣传 CLI、在线 dashboard、按设备授权、自动发放／更新、整包加密及函数级内存解密 | 市场参照已明显扩展到“保护 + 授权 + 交付平台”；pyobfus 应明确自己支持源代码／CI 交付工作流的不同边界，并问用户是否真的需要自助授权托管 | 页面所述防护强度、解密架构与“数小时／数月”成本均是厂商宣传，未独立验证；不能据此证明市场已要求 pyobfus 做 SaaS，也不能复述为事实 |
| Nuitka Commercial | 编译交付、数据文件保护等商业能力 | 继续把冻结格式检查作为准确性工具，严格区分工具链与载荷是否实际检查 | 不据此扩大格式矩阵、复制编译器功能或改成全包解析承诺 |

**差异化建议：**销售可验证流程，不销售不可逆神话；持续改进兼容性、可解释跳过、私有映射和交付检查的证据质量。外部竞品比较必须遵循 `docs/COMPARISON.md` 和 `docs/PUBLIC_COMMITMENTS_POLICY.md` 的版本／日期／证据边界。

## AI Agent 与开发者工作流

VS Code 当前官方扩展指引将 agent plugin（可捆绑 Skills、MCP server、commands 等）、MCP tools 和编辑器 Language Model Tools 列为不同扩展路径；其中 plugin/Skills 适合跨客户端的专业流程，编辑器工具适合依赖 VS Code API 或实时编辑器状态的能力。MCP sampling 和 roots 的变更也要求维护协议兼容，而不是只测试自家客户端。详见 [VS Code AI extensibility](https://code.visualstudio.com/api/extension-guides/ai/ai-extensibility-overview)、[MCP integration](https://code.visualstudio.com/api/extension-guides/ai/mcp) 与 [Language Model Tools](https://code.visualstudio.com/api/extension-guides/ai/tools)。

路线校准：

1. 以 CLI 为稳定原语；MCP 保持薄封装，现有工具按“inspect／plan／build／verify／debug”工作流检查可发现性、schema、错误与 `next_tool` 指引。
2. Skills 给不同任务提供安全步骤、解释边界和验证方法；一个 task 可被多个 MCP 客户端复用。不要复制业务实现到各个 Agent 插件。
3. 仅当 VS Code 用户确实需要 editor-local context 时，评估扩展工具调用本地 CLI 的薄适配；不直接调用模型 API，不将源码发送到 pyobfus 托管服务。
4. 遵循最小功能、权限和自主度：默认只读分析；写文件、构建、覆盖和发布要由用户显式请求；把源码、配置、注释和依赖内容当作不可信输入，避免 prompt injection 诱导 Agent 扩权。工具说明与 MCP annotations 只是提示，客户端侧权限确认仍必需。拒绝任意 shell 注入、无界路径访问及隐式上传。[OWASP Excessive Agency](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/) 与 [Prompt Injection](https://genai.owasp.org/glossary/prompt-injection/) 给出相应风险分类。
5. 维持 mode-specific JSON 合同：每个 CLI／MCP 模式只返回其约定字段；新增 Agent 功能必须同步 llms 双镜像、模板、Skills、AI catalog 与变更记录。

**可排期的轻量工作（需单独确定范围）：**用公开 fixtures 做 MCP 协议和客户端兼容性 smoke matrix；提升 tool descriptions、输入校验、错误恢复提示和 Skill 入口；测量真实 Agent 任务的一次成功率与错误调用率。**当前不建议：**自建自治 Agent、提示词黑盒优化、自动执行任意 shell、云端代码分析或为榜单而加工具。

## 逆向工程与可验证的保护边界

新兴参考：[`ejfkdev/pycdc`](https://github.com/ejfkdev/pycdc) 的 v0.8.4 是截至 2026-12-02 的最新发布，项目说明它只改 binstall 元数据，二进制与 v0.8.3 相同。README 宣称支持 Python 2.0–3.15，给出 622 模块 corpus、768 个行为用例及广泛重编译结果；严格 AST 相同数明显低于可重编译数。项目自己的 v0.8.3 发布记录还指出，3.9 及更早版本的短路表达式使用不同字节码布局，混合 and/or 形状可能仍被错误重建。可重编译不等于源码完全恢复，也不等于在 pyobfus 输出上的结果。这些均是项目方声明与限制，尚非 pyobfus 独立复现。CPython 官方 [`dis` 文档](https://docs.python.org/3.15/library/dis.html)明确 bytecode 是实现细节，可能随版本或 VM 改变；这既说明维护反编译器的成本，也不构成保护保证。

**建议新增一个有时间盒的“自有 canary 可恢复性评估”研究任务，作为审计而非产品 gate：**

- 只测公开或自有 fixture，限定许可清楚的工具与构建产物；记录操作系统、Python 精确版本、工具版本、命令、散列和失败。
- 同一 fixture 分开度量：PYC 可编译／可执行、AST 形状相同、关键语义保留、字符串／常量泄漏、源级逻辑可读性、pyobfus 映射是否泄漏。结果不能合并成单一“破解率”。
- 包含原始 `.pyc`、普通 pyobfus 输出、不同预设输出和一次冻结包输出对照；解释器版本要匹配。评估时不得把新反编译工具当作测试依赖或发版阻断门。
- 不测试第三方客户制品、不处理真实商业源码、不写自动化绕过许可、反调试、AV、反沙箱功能。若研究揭示保护声明不准确，先改文档与风险说明，再以独立证据决定是否开发。
- 公开表述只限测试样本、工具版本和观察结果；不得泛化成所有项目、所有版本或“已证明可／不可逆”。

成功标准是帮助用户按资产价值选择源码保护、编译、密钥／服务端边界与访问控制，而非让所有 Python 项目都使用更强混淆。可阅读性减少、符号／常量恢复、动态行为和内存检查都是不同风险面；源代码混淆不能取代秘密管理、权限控制或服务端隔离。

## 路线项目校准

| 优先级 | 项目 | 新判断与完成门槛 | 当前状态 |
|---|---|---|---|
| P0 运维 | 发布后回信跟踪 | 每周查看 Gmail；对有实质内容的回复按私有支持规则处理，公开 TODO 只写匿名工程主题 | 已列入维护者动作，持续跟踪 |
| P0 运维 | Google Drive 自然备份验收 | 需自然运行完成 KV 导出、本地暂存、上传及整体镜像新鲜度证据；旧 OneDrive 命名路径不改变目的地判断 | 待下一次成功自然运行；非发版 gate |
| P1 调研 | T6 搜索／AI 可见性 | 12-04 到期复核 Core 0.12.0 T+30d；统一查询、市场、locale、时间、模型／搜索源与截取规则；GSC 小样本只作可见性线索 | 部分完成；模型/Bing/连接后期间数据未全 |
| P1 研究 | pycdc canary 恢复性复现 | [首轮结果](../../REVERSE_ENGINEERING_CANARY_EVALUATION_RESULTS_2026-12-02.md)：CPython 3.10/3.12/3.15 上 21/21 条件样本可编译、行为向量全部通过；3.9 与第二独立工具未测 | 首轮完成；只在用户需求或明确问题出现时补测，不预设产品变更 |
| P1 范围评估 | 敏感资源／原始资产交付检查 | [范围评估](../../RESOURCE_LEAK_CHECK_SCOPE_2026-12-02.md)和[实现设计草案](../../RESOURCE_LEAK_CHECK_IMPLEMENTATION_DESIGN_2026-12-02.md)：核清现有 mapping／key／精确源码 hash 检查与 T3 unknown payload gap，提出 opt-in 精确资产指纹检查 | T3 证据满足范围评审触发；设计草案待审 manifest、隐私与 unknown/JSON 合同，尚未批准实现 |
| P2 兼容 | MCP／Agent 客户端互通 | 对当前协议与一两个实际客户端跑公开 fixtures；从工具描述、输入错误和下一工具指引找真实缺陷 | 研究候选；暂不加客户端矩阵或功能 |
| P2 质量 | 0.16.0 使用／交付观察 | 搜集有归因的安装、支持和 delivery-blocker 反馈；重点核目录检查结果是否可理解、是否出现误报 | 等真实数据；无缺陷不发版 |
| P3 条件项 | 资源检查、L3 descriptors/closures、第二冻结格式、3.15t | 原 demand trigger、语义前置条件和真实解释器要求继续有效 | 不排期 |

不变的 stop rule：无复现缺陷、无独立需求或无兼容承诺时，不实现、不扩矩阵、不发版；没有可比样本时报告“未知”，不以发行日流量代替增长。

## 来源与局限

均于 2026-12-02 查看；变动事实在真正发布比较内容时仍需重查。

- [VS Code AI extensibility](https://code.visualstudio.com/api/extension-guides/ai/ai-extensibility-overview)：官方扩展路线选择说明。
- [VS Code MCP integration](https://code.visualstudio.com/api/extension-guides/ai/mcp)：官方 MCP 客户端互通与生命周期说明。
- [VS Code Language Model Tools](https://code.visualstudio.com/api/extension-guides/ai/tools)：编辑器内扩展工具说明。
- [OWASP Excessive Agency](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/) 与 [Prompt Injection](https://genai.owasp.org/glossary/prompt-injection/)：Agent 权限、自动调用与不可信输入风险参考。
- [Python 3.15 `dis`](https://docs.python.org/3.15/library/dis.html)：CPython 字节码边界说明。
- [pycdc-rs v0.8.4 release](https://github.com/ejfkdev/pycdc/releases/tag/v0.8.4)、[README](https://github.com/ejfkdev/pycdc) 与 [MIT license](https://github.com/ejfkdev/pycdc/blob/main/LICENSE)：版本、资产摘要、兼容性声明与项目方测试结果；尚未由 pyobfus 独立复现。
- [PyArmor 9.3.1 on PyPI](https://pypi.org/project/pyarmor/9.3.1/) 与 [PyArmor 文档](https://pyarmor.readthedocs.io/en/latest/)。包版本是可变事实，不能替代逐项能力测试。
- [PyLocket](https://pylocket.com/) / [官方文档](https://docs.pylocket.com/part-1-tutorials/getting-started/)：产品叙述参照，价格与兼容范围发布前重核。
- [Nuitka Commercial](https://nuitka.net/doc/commercial.html)：官方商业能力说明。
- 仓库内：[2026-11-15 竞品研究](COMPETITIVE_ROADMAP_RESEARCH_2026-11-15.md)、[0.16.0 发布核验](../releases/CORE_0_16_0_RELEASE_2026-12-02.md)、[执行台账](../../ROADMAP_EXECUTION_2026-11-16.md)、[用户承诺原则](../../PUBLIC_COMMITMENTS_POLICY.md)。

本次未下载或执行第三方反编译器，未测量第三方保护器的实际恢复率，也未把小样本搜索数据解释成产品市场契合。下一步应先执行授权 canary 研究，再据证据决定是否补充 `COMPARISON.md` 或公开保护边界。

研究执行的具体样本、控制条件、环境锁定与指标已拆成[独立评估方案](../../REVERSE_ENGINEERING_CANARY_EVALUATION_PLAN_2026-12-02.md)；该方案尚未运行。
