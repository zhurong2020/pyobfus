# 敏感资源／原始资产交付检查：范围评估（2026-12-02）

> **接续状态（2026-12-08）**。[#272](https://github.com/zhurong2020/pyobfus/pull/272) 已合入
> CLI 与 MCP 的资产指纹检查。版本与验收见 [0.17.0 发版准备](CORE_0_17_0_RELEASE_PREPARATION.md)。

本文保存 2026-12-02 实施前的范围评估。接口和评审意见见[设计记录](RESOURCE_LEAK_CHECK_IMPLEMENTATION_DESIGN_2026-12-02.md)。 T3 冻结交付验收给出了嵌入载荷不可见的工程缺口，符合 ROADMAP 中“维护者自身 T3 证据可触发范围评估”的条件。这不等同于客户需求，也不自动授权代码或格式支持扩展。

## 用户问题

用户把 Python 应用、wheel 或冻结程序交付出去时，可能意外把本来不该交付的原始业务资源、内部规则文件或构建期资产一起打包。现有检查能发现若干已知错误，但无法知道某个普通 `.json`、数据库、模型或配置文件是否被用户视为私有资产。

## 现有能力与边界

`pyobfus --check-delivery` 已能检查目录、wheel 和有限的 PyInstaller CArchive 内容，包括 mapping、私钥、借助 provenance manifest 精确匹配的原始源码、未记录 Python 输出及部分 L3／bytecode 状态。检查本地执行，不导入或运行交付文件。已知边界：

- 普通资源文件没有通用的“敏感”判定；只看扩展名、文件名或熵会产生误报，也无法知道文件是否本来就应公开。
- 原始源码识别要求 provenance manifest 中已有输入 hash；它只做精确匹配，不识别改写、重新编码或语义等价内容。
- PyInstaller CArchive 有界检查不解析 PYZ／marshal payload；其他未知或嵌套容器不应被表述为已检查。
- `--check`／MCP 风险扫描中的凭据形状检查面向源码输入，不替代交付物中的通用 secret scanner；delivery 文档明确建议配合 gitleaks 或 TruffleHog。

T3 [Nuitka acceptance](DELIVERY_REFERENCE_APP_ACCEPTANCE_2026-11-15.md) 记录了冻结程序载荷内部检查为 unknown。这证明存在一个 coverage gap，不证明该样本泄露了敏感资源，也不证明 pyobfus 应解析 Nuitka 或所有格式。

## 最小可验证的候选方向

先研究一个**用户显式声明“不得出现在交付物中”的资产指纹检查**：用户在本地提供受限资产的 manifest（相对标识 + 文件 SHA-256；内容不上传、不打印），工具在当前已支持的目录、wheel 和 PyInstaller 可见成员中做精确 hash 比对。匹配时指出交付物内的路径及声明项；不匹配只表示“在已检查字节中未发现精确副本”，不能表示资产未被改写或未藏在不透明 payload 中。

此方向优先复用现有有界遍历和未知状态，不扩充容器解码器。manifest 格式、路径隐私、内容 hash 对低熵资产的侧信道风险、是否并入 provenance manifest，均须在实现前另行决定。本文件不冻结 CLI 参数、JSON schema 或文件格式。

### 设计原则

1. **用户声明敏感性**：普通资源不会因文件名、后缀、可读性或熵被默认标成敏感。
2. **精确匹配、窄结论**：首版只报告逐字节 hash 匹配；任何变换或未知容器都不能推断为安全。
3. **沿用交付边界**：默认只检查当前格式及已有容量上限；不执行交付物、不联网、不上传源文件或资产。
4. **unknown 一等公民**：不可见、超限、格式不支持或 manifest 无法验证时，报告 unknown/warn，不报告 clean。
5. **保留通用工具边界**：凭据扫描仍推荐专用 scanner；pyobfus 的功能聚焦发布物是否包含用户明确标记的原始资产。
6. **Community 起步**：本地交付正确性与基本验证按 edition policy 属 Community。若未来加入组织策略、集中审计或托管治理，再单独评估 Pro 边界。

## 验收草案（实现立项前待确认）

- 正向：显式标记的合成私有资源原样进入目录、wheel 或可见 CArchive 成员时，稳定报告匹配路径／条目。
- 负向：未标记的公开图标、公开文档及普通资源不报敏感泄漏；内容 hash 改变时不声称已匹配。
- 边界：把样本放入不透明或不支持的 payload 时返回 unknown；超过预算、恶意路径、重复 zip 条目或特殊文件按现有 fail-closed 策略处理。
- 隐私：不打印内容、绝对源路径、资产本身或完整 hash 到默认人类消息；JSON 的稳定字段与退出码需单独设计并测试。
- 合同：检查完全离线、不执行任何交付内容；输出能区分 matched、checked-no-match、unknown、invalid manifest。

## 进入实现的门槛与停止条件

ROADMAP 既定触发器允许一条交付阻塞报告／支持请求，或维护者 T3 证据缺口，启动**范围评估**。当前仅满足后一项。进入实现还需维护者接受范围、完成 manifest 格式与隐私 review、证明检查不与现有 provenance/source/hash 逻辑冲突，并准备正负及 unknown fixtures。若用户没有可重复问题且 T3 unknown 已由诚实报告满足需求，则保持不排期；不为覆盖率而实现 Nuitka／PYZ 通用解码。

## 接续

下一步是评审[实现设计草案](RESOURCE_LEAK_CHECK_IMPLEMENTATION_DESIGN_2026-12-02.md)中的 manifest、hash 隐私与 JSON 合同决定。接受范围只授权准备实现设计，不等同于实现、合并或发版批准。相关路线门槛见 [ROADMAP](ROADMAP.md)，当前运维与产品队列见 [TODO](TODO.md)。
