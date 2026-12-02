# pyobfus 自有 Canary 字节码恢复评估方案

**状态：方案已定，运行前置核验中；尚未运行反编译器。** 本文定义如何评估静态 Python 字节码反编译器对 pyobfus 自有／公开样本的表现；不构成产品功能设计、发布 gate、竞品结论或安全保证。任何产品代码变更须在出现可复现的产品缺陷后另行立项。

相关材料：

- [产品、Agent 与逆向工程路线校准](COMPETITIVE_ROADMAP_RESEARCH_2026-12-02.md)
- [Self-dogfooding 实践](SELF_DOGFOODING_BEST_PRACTICES.md)
- [现有 LLM semantic-recovery benchmark](LLM_RESISTANCE_BENCHMARK.md)
- [`dogfood/canary/`](https://github.com/zhurong2020/pyobfus/tree/main/dogfood/canary)
- [`benchmarks/llm_resistance/`](https://github.com/zhurong2020/pyobfus/tree/main/benchmarks/llm_resistance)

## 研究问题

对于精确固定的 CPython 版本和公开静态反编译工具：

1. 未混淆 `.pyc` 的正控制是否成功，能否验证被测反编译器在该版本的基本能力？
2. Core 公开 AST 变换生成的 `.pyc` 是否更容易得到可编译、结构相似或语义等价的输出？
3. 不同混淆条件下，哪些信息仍直接留在字节码中（字符串、常量、接口名称、异常结构），哪些只是经源码形状变化而更难读？
4. 哪些观察可以支持改进用户指引或保护边界说明？哪些只能标记为未知？

本文**不**询问“所有 Python 混淆是否可破解”，不估计所有工具／解释器／项目的通用成功率，也不测运行时内存转储、密钥提取、动态 attach 或反许可行为。

## 与现有工作边界

| 资产 | 已有作用 | 本研究如何使用 |
|---|---|---|
| `dogfood/canary/` | 多文件导入与稳定输出的语义合同；运行 `python app.py` 得到 25 | 第一批输入候选，构建原始和受保护输出后，作为语义验证控制 |
| `benchmarks/llm_resistance/` | 多种攻击者对变换后源码进行语义重建，已有 C0–C5 条件与隔离执行设计 | 不复制其 LLM 测量；可以复用公开小样本作补充，单独报告其来源 |
| 新的 decompiler run manifest | 记录反编译器、CPython、构建与结果 | 新增为只读研究产物或脚本；第一轮不得把第三方反编译器加入产品运行依赖、CI 必需项或发布 gate |

静态反编译与 LLM 还原是不同攻击者和不同测量。反编译器给出可编译程序，不保证原始 AST、标识符、注释或行为完全恢复；LLM 能写出等价实现，也不证明能取回原始源码。两套结果不合并成单一“恢复率”。

## 样本与条件

### 首轮候选

1. `dogfood/canary/mathpkg/` 的公开多文件包与入口程序。保留固定输入／输出合同。
2. 现有公开 `benchmarks/llm_resistance/corpus/` 中挑选 2–3 个不同结构的微型样本（例如分支、闭包／异常、字符串与常量）；不复制任何客户代码。
3. 如现有样本没有覆盖 Python 3.12+ 的新语法，可新增纯合成 fixture：comprehension、match、类型参数或 t-string。新增 fixture 需独立 review，保持短小、确定性、无网络／文件／环境副作用。

第一轮最多 8 个模块，覆盖多文件导入与至少 4 类语法结构；不要声称这是有统计代表性的真实项目 corpus。首轮的三个 fixture 已选定，下面记录当前源摘要；开跑时必须确认哈希一致，并把预期行为向量一并锁定。输入不得含真实密钥、客户数据、私人映射或付费用户制品；字符串泄漏检查使用无害的合成 sentinel，结果中说明它是测试标记。

### 首轮冻结候选（源摘要）

核对依据：当前 checkout 提交 `7235557`；SHA-256 为源码文件的逐文件摘要。代码源文件共 6 个模块（其中包含 `__init__.py`）和 2 个 JSON 行为向量文件。运行前再次核对全部哈希，若任意一项变化则更新 manifest／记录，不能静默替换。

| Fixture | 文件 | SHA-256 | 预期合同 |
|---|---|---|---|
| dogfood multi-file canary | `dogfood/canary/app.py` | `33f4158f007754a482d964e5ab32c311bdfb9da08ff0e042362ec95d252b933c` | `python app.py` exit 0，stdout 为 `25`；四个模块验证 package re-export、跨文件导入与入口 |
| dogfood multi-file canary | `dogfood/canary/mathpkg/__init__.py` | `25eb8131bfd47b27e2de564a1970a178fb5c5732f8b1570e6d86acba53292bbf` | `__all__` 公开名与 re-export |
| dogfood multi-file canary | `dogfood/canary/mathpkg/core.py` | `f56237b89ace898649e1efa0826b618d6bb7f35eab671e3a3ee82721a82e1f85` | 跨文件 consumer；输入 6 时输出链路结果 25 |
| dogfood multi-file canary | `dogfood/canary/mathpkg/helpers.py` | `e6408254483e4bafc83ea2b92f0d752947424ce78363ad336c5a794f72c18d3a` | leaf import、局部名与整数运算 |
| Luhn synthetic vector fixture | `benchmarks/llm_resistance/corpus/luhn.py` | `12fed675467dd69f62e7eb6906396bd32e3032bc8c8f64d72b027e15e3969376` | loop、comprehension、分支；现有 vectors 见下行 |
| Luhn synthetic vector fixture | `benchmarks/llm_resistance/corpus/luhn.json` | `4868a70b3f560c2ef47c57ddbc2fbb365438060677faea360ba06d1c6eb7b9e9` | 6 个固定输入／输出向量；原 corpus 标 `public_knowledge: true`，仅用于解析／行为 smoke，不作为抗源码重建证据 |
| tiered price synthetic fixture | `benchmarks/llm_resistance/corpus/price_rules.py` | `f9fc4e51d6b1edd3f419023d18bc06fbc8996a9b48c4f0d778f200d0f8802100` | 多层分支、浮点／round 与两个合成 coupon 字符串 |
| tiered price synthetic fixture | `benchmarks/llm_resistance/corpus/price_rules.json` | `116dce82c47c0dd0be9a9a15b1aac96c5943b987b03c28755412abe0fb9cf5b5` | 7 个固定输入／输出向量 |

Luhn／price-rule 源码各自作为单模块；dogfood canary 为一个四模块项目。dogfood 合同来自其 README 与 `tests/test_dogfood_canary.py` 的现存断言，本轮只读核对过文件和摘要，没有运行 fixture。Luhn 的向量含公开测试号码，属于既有合成 benchmark 数据，不是客户数据；报告里不需要复印原始号码。

### 比较条件

每个样本分别构建以下条件，应用完全相同的解释器补丁版本与构建方式：

| 条件 | 输入到编译器的内容 | 用途 |
|---|---|---|
| B0：原始正控制 | 原始公开 `.py` → `.pyc` | 确认工具和解释器基线有效 |
| B1：Core default | Core 默认输出 `.py` → `.pyc` | 评估常见名称／结构变换后的恢复表现 |
| B2：Core stronger preset | 预先记录的公开 preset 输出 `.py` → `.pyc` | 观察变换强度变化，不将 preset 名称解释成安全等级 |
| B3：特定变换（可选） | 单独启用字符串加密／控制流等一项 → `.pyc` | 仅当样本确有该构造、且可以隔离单一因素时纳入 |

所有条件都用受支持的 CLI 生成，锁定 config、命令行、Core 版本、wheel 摘要、Python 版本及随机种子（若适用）。记录 obfuscation 报告的保留／跳过原因。若变换未生效、构建失败或输出与上一阶结果相同，记为 no-op／invalid，不把它计入该变换效果。

**排除首轮：** Pro L3（Selective Opacity、Vault）、PyInstaller／Nuitka 容器解包、二进制反汇编、运行时内存、跨设备授权、anti-debug／anti-VM。它们需要不同的攻击面、许可证和验证条件，应另立范围；不能由 `.pyc` 研究外推。

### 已知版本风险的定向样本

pycdc v0.8.3 release notes 记录：3.10–3.15 的若干混合短路 guard 已修复，而 3.9 及更早使用不同 `JUMP_IF_*_OR_POP` 布局，混合短路仍可能被错误重建。现有冻结样本含单独的 `and`／`or`，但不含该精确形状。运行前应将下面的无副作用合成函数加入临时 manifest，至少在 CPython 3.9 与 3.10 对照；临时源按文中的代码逐字 materialize 并计算 SHA-256。若未加该形状，则报告须明确 3.9 混合短路覆盖缺失。

```python
def mixed_guard(flag, cached, matches):
    if not flag or (cached and matches):
        return "skip"
    return "process"
```

对三个参数枚举全部 8 种 bool 组合，行为预期为 `not flag or (cached and matches)` 时返回 `"skip"`，否则返回 `"process"`。此定向样本专门用于检验公开版本说明所指的边界，不代表客户代码或一般保护效果。

## 反编译器选择与环境锁定

- 首轮候选工具：`ejfkdev/pycdc` v0.8.4（2026-11-29 发布；截至 2026-12-02 的 latest）。Release 标注 tag 已验证签名，说明二进制与 v0.8.3 相同且没有反编译器代码变化；官方仓库 `LICENSE` 为 MIT。Linux x86_64 主程序 release SHA-256 为 `7582aa9a3c86baafaf6524c8ee612f5b7869454b2596a55ef1588dd69cdb0941`。资料见 [v0.8.4 release](https://github.com/ejfkdev/pycdc/releases/tag/v0.8.4)、[release 索引与资产摘要](https://github.com/ejfkdev/pycdc/releases)、[LICENSE](https://github.com/ejfkdev/pycdc/blob/main/LICENSE)。运行前再次核验 tag、下载摘要、签名／来源和许可证；固定后记录在 manifest。由于 0.8.4 无反编译器代码变化，行为结论应标明代码基线与 release packaging tag，避免误把 0.8.4 当作算法变化。
- 可选第二工具：仅选一个有可获得正式版本、明确支持被测 Python 版本的工具作异源对照。兼容范围不明或必须从任意分支编译时，先不加入首轮。
- CPython：首轮建议覆盖 Core 支持范围的低端、当前主流和新字节码端各一版，例如 3.9、3.12、3.15。开跑时锁定准确补丁版本、发行构建摘要及操作系统；某解释器或工具版本不可用就记录 unavailable，不用相邻版本冒充。
- 无网络执行：下载与摘要验证在运行前完成；实际反编译和验证放在隔离、无网的临时目录。工具崩溃、超时、非零退出、未生成文件分别记录，不能将其混成“成功反编译”。
- 工具输出视为不可信代码。只对固定 canary 测试；如需执行重建结果，使用隔离的只读／无网络子进程、受限资源、临时 HOME 和超时。先做语法编译与静态审查，再跑既定行为向量；不要从手工导入当前工作目录来验证。

## 观测指标

每个（样本、条件、Python、工具）单独生成一条结果，保留各阶段分母：

1. **工具解析**：是否识别 bytecode 版本；进程退出码、错误类型、耗时、峰值内存（若可测）。
2. **源码输出**：是否输出文件；能否被同一解释器 `compile()`；反编译是否有占位符、丢弃函数或未知 opcode 注释。
3. **AST 形状**：对原始与恢复源码比较 `ast.dump()`；明确归一化规则（例如忽略位置属性、可选 docstring），同时单独报告严格 AST 一致率。未等价语法重写不能视为完全相同。
4. **行为等价**：在每个 fixture 事先定义的完整输入／输出与异常向量上运行；全部向量通过才算“本样本通过行为检查”。覆盖不充分要明确标记，不能将通过有限向量写成普遍等价。
5. **信息残留**：对测试 sentinel、公开接口名称、字面量和常量分别记录在 `.pyc` 原始 bytes、反汇编文本和还原源码中是否可见。测试 sentinel 只验证预设探针，不称作所有秘密泄漏概率。
6. **失败分型**：unsupported version、invalid input、tool failure、no source、source parse fail、semantic mismatch、semantic vectors pass。无文件、部分文件、部分测试需另报，不能强行二分。

建议报告计数表而非把小样本折算成带小数的全局百分比；每个比例同时给出 `x/n`。不以“源码还原成功”形容 AST 不同但语义测试通过的结果，应分别写“输出可编译”与“测试向量行为匹配”。

## 重复性与验收

研究记录须可从固定输入重新生成：

- Git commit/tag 与干净工作树状态、fixture 文件摘要、变换配置与完整 argv；
- `pyobfus --version`、wheel / sdist SHA-256、Python 实现与精确版本、OS 镜像／构建摘要；
- 反编译器 release tag、下载来源、SHA-256、许可证及完整 argv；
- 每条样本的 stdout/stderr（需先检查无敏感内容）、退出码、文件摘要、阶段结果和观察者备注；
- 汇总表、脚本版本、AST 归一化规则、行为向量覆盖与已知缺口。

重复跑两次。B0 正控制的每一个样本、解释器与工具组合必须产出可解析源码并通过全部已定义行为向量，否则该组合**无效**，不得用来判断混淆变换效果。B0 成功仅说明正控制可用，不能证明工具覆盖全部 Python 代码。若反编译结果不稳定、工具缺少可核验来源或样本覆盖不足，停止并报告限制，不扩展结论。

研究不要求任何 Core 变换条件达到某个“不被反编译”的阈值。任何一项出现等价恢复，不自动构成产品缺陷；结合用户资产模型，只用于改进选择建议和保护边界文案。若发现产品会误导地声称“字节码不可恢复”或存在不符合已发布行为的缺陷，另开精确的文档／代码 issue，并独立 review。

## 时间盒与输出

**建议最多 2 个工作日**：半天固定样本、工具和环境；一天执行和复核；半天整理报告。遇到需开发新反编译器、破解签名／许可、付费服务或使用客户制品时立即停止，不用扩大范围解决。

输出先保存于未跟踪或忽略的 `benchmarks/recovery_assessment/results/`，审查后只将汇总表、命令／版本、散列与解释边界提交到公共文档；不提交二进制工具、原始下载包、个人路径、完整环境变量或任何私人制品。若需添加 fixture／脚本，先另开 PR，保持其为维护的研究样本，不加到默认 CI 或产品依赖。

研究最终只回答：**在这组固定自有样本、具体解释器和具体工具版本下，观察到哪些可复现的字节码恢复结果；哪些结论仍未知；是否需要校正用户指引。** 不外推至客户代码、未测版本或动态分析。

## 当前下一步

1. 已只读冻结 `dogfood/canary/` 与两个现有 benchmark fixture 的源码／向量摘要；运行前再核哈希。
2. 已核 pycdc v0.8.4 的 MIT 许可与候选 release 摘要；下载后仍要逐字节复核官方 SHA-256。
3. CPython 3.10.19、3.12.3、3.13.11、3.14.3、3.15.0 可用；本机没有 3.9／3.11。首轮优先测 3.10、3.12、3.15；3.9 短路限制单独报告 unavailable，除非可提供隔离的 3.9 解释器，不能以 3.10 冒充 3.9。
4. 仓库 `venv/` 的 `pyobfus` 元数据仍报告 0.15.0，本地 launcher 不用作 0.16.0 结果来源。应使用 0.16.0 公布 wheel（摘要见[发布核验](CORE_0_16_0_RELEASE_2026-12-02.md)）在隔离环境中生成样本；单独记录 Python、wheel 与依赖版本。
5. 结果写到 gitignored `benchmarks/recovery_assessment/results/`。运行前确认未纳入客户、付费 Pro 密钥、私有映射或任何联网生成代码。
