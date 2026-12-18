# 跨文件 L3：类方法与嵌套函数的最小子集设计

状态：2026-12-18 设计草案 **v0.2**（0.18.0，P2）。**本轮只交设计，未实现任何新开关，也未改变已发布产物行为。** 实施与发布分别是独立的批准 gate（见 [AGENTS.md](../AGENTS.md)）。

v0.2 依据第一轮独立评审（私有 [CROSSFILE_L3_METHODS_DESIGN_REVIEW_2026-12-18](internal/CROSSFILE_L3_METHODS_DESIGN_REVIEW_2026-12-18.md)）修订，并采纳维护者 2026-12-18 的范围决定：**首批延后 `super()` 方法**。两条最吃重的 P0 论断（运行时 `stub.__code__` 赋值对带 `__class__` 自由变量的 code 直接 `ValueError`；方法 `co_name` 不含类名）已由本设计在 WSL CPython 复现确认。

本文件是 [CROSSFILE_OPACITY_DESIGN.md](CROSSFILE_OPACITY_DESIGN.md) 的增量：复用其 opt-in 开关、TOML 选择、应用密钥来源、`--jobs 1`、allowlist 预检与私有报告约定，不重述。路线图条目见 [ROADMAP.md](ROADMAP.md)「L3 methods / nested functions」行。

## 1. 用户、问题和边界

目标用户与跨文件 L3 相同：交付多模块 Python 应用、已有自己授权／密钥分发方式的 Pro 使用者。他们已能对**模块级普通同步函数**做跨文件改名加密交付，现在希望把保护扩展到**类的普通方法**与**少量自包含嵌套函数**。

不扩大保护边界的宣称：不新增社区版规模限制，不建设托管授权平台，不声称授权运行者无法取出代码；首次调用后解密出的 `__code__` 在进程内可读。本设计只扩大「可被选中加密的对象种类」，不改变 L3 的信任模型，也不新增模块/函数级 AAD、密文替换防护或撤销已解密代码的承诺（沿用基础设计边界）。

分层仍遵循 [EDITION_BOUNDARY_POLICY.md](EDITION_BOUNDARY_POLICY.md)：选择计划、一致改名、作用域绑定元数据、跳过／失败说明、本地调试与映射属 Community；L3 编译加密、密钥装配、运行时 dispatch 属 Pro。

## 2. 当前实现的确切阻断点（实现前已核验）

以 `design/l3-methods-0.18.0` 分支读取的 `pyobfus_pro/crossfile_opacity_adapter.py`、`crossfile_opacity_build.py`、`pyobfus_runtime/pyobfus_runtime/opacity.py` 为准：

1. **重写只遍历模块体**：`_rewrite_module` 只对 `tree.body` 顶层 `FunctionDef`/`AsyncFunctionDef` 置桩挂 dispatch（adapter.py:338–361）。`ClassDef` 内方法、`def` 内嵌套函数从不被访问。
2. **自由变量要求为空**：原始 code 提取后与 round-trip 都要求 `co_freevars` 为空（adapter.py:143–148、417–427）。**v0.2 把这条保留为首批的刻意规则，而不是要放开的限制**——见第 4 节。
3. **dispatch 追加到 `decorator_list` 末尾 = `decorator_list[-1]` = 最先应用 = 最内层**（实测确认 AST 顺序，adapter.py:347–356）。对方法恰好正确：dispatch 先包住原函数，外层 `@classmethod`/`@staticmethod` 再包装。追加末尾**不改**；需补的是共存装饰器白名单与「dispatch 仍在最内层」的校验。
4. **运行时 `stub.__code__ = cached_code`**（opacity.py:199–206）：空桩 0 自由变量，赋入带自由变量的 code 直接 `ValueError: requires a code object with 0 free vars`。**这是延后 `super()` 的根因**——带 `super` 的方法必有 `__class__` 自由变量。
5. **发出校验、code 提取、round-trip 名称检查均按裸名在模块体进行**：`_verify_emitted` 用 `reparsed.body` 顶层 `def` 名字映射（adapter.py:462–478）；`_extract_target_codes` 仅遍历 `module_code.co_consts` 按 `co_name` 匹配（adapter.py:256–273）；round-trip 比对 `co_name`（adapter.py:417–424）。方法 `co_name` 只是 `method`，不含类名——三处都会在「不同类同名方法」上出错或碰撞。

选择侧较浅：`_functions` 已产出点分名（build.py:80–88），resolver 已能命中 `module.Class.method`；真正拒绝在 `plan_module_targets` 只收「无条件顶层函数」。需扩展的是**计划器合格判定**、**适配器重写／提取／校验**与**绑定身份**。

## 3. opt-in 与首批范围

复用现有 `--crossfile-opacity` 开关与全部前置条件（有效 Pro 授权、跨文件目录输入、TOML opacity_config、应用密钥来源、`--jobs 1`、allowlist 预检覆盖 `FUSION_FIELDS` 全 14 项）。**不新增面向用户的开关**，不引入第二个密钥来源或第二套标记语法。首批仍只支持 TOML 选择，点分限定名 `pkg.mod.ClassName.method`、`pkg.mod.outer.inner`；first-match 语义与只 materialize encrypted 层不变。

**首批不提升最低 runtime 版本**：延后 `super()` 后所有目标都是零自由变量，沿用现有 `__code__` 赋值路径，runtime 契约不变。

## 4. 可保护对象、拒绝规则与语义定义

### 4.1 首批合格的唯一硬条件：编译后 `co_freevars` 为空

首批合格对象 = 以下种类 **且** 其编译所得 code object `co_freevars` 为空：

- 直接位于 `class` 体、无装饰器或仅带白名单装饰器（见 4.3）的普通同步方法；
- `@classmethod` / `@staticmethod` 方法；
- 自包含的嵌套函数。

**自由变量判定一律以实际编译结果为准，不以语法猜测**（评审 B-01/B-02）。实测：任何对 `super` 的引用（零参、显式 `super(C, self)`、甚至局部重绑定过 `super` 的方法）与直接书写 `__class__` 都会产生 `('__class__',)` 自由变量；而 `self.super`、字符串 `"super"`、显式引用类名 `C` 不会。`@staticmethod`/`@classmethod` **不保证**零自由变量——定义在工厂函数内闭合外层局部的 staticmethod 实测 `co_freevars == ('x',)`。因此计划器必须编译候选、读 `co_freevars`，非空即拒。

### 4.2 `super()` 与 `__class__`（首批延后，拒绝并给理由码）

延后根因见 §2 阻断点 4。带 `super`/直接 `__class__` 的方法 `co_freevars` 非空，首批一律拒绝，理由码 `unsupported_class_cell_usage`（与泛泛的闭包理由码区分，便于日后单独放开）。

下一批若支持，需让桩自带原生 `__class__` 闭包单元（CPython 装饰时 cell 为空、`type.__new__` 后填充为定义类），并处理元类 `__new__`/`__prepare__`、`__classcell__` 传递、定义类未就绪时的失败行为，且 closure 布局匹配才能替换 `__code__`；牵涉最低 runtime 版本提升与先发 runtime。本设计不在首批承诺。

### 4.3 装饰器顺序与白名单（已修正）

- dispatch 挂最内层（`decorator_list[-1]`，现有追加末尾已满足），外层只允许白名单装饰器。
- 白名单仅 `classmethod`、`staticmethod`，且须**静态可证**：按裸名或 `builtins.` 限定识别、该名在模块内未被重绑定、未被自定义 `__prepare__` 命名空间改写。
- **最多一个**白名单装饰器；`@classmethod` 与 `@staticmethod` 叠加等非法/无意义组合拒绝（评审 D-01）。
- `@property`、`functools.cached_property`、`functools.singledispatchmethod`、`abc.abstractmethod`、按属性引用的装饰器（`abc.abstractmethod` 等）、任何用户自定义或无法静态证明的装饰器 → 拒绝，理由码 `unsupported_method_decorator`。`@property` 的 getter/setter/deleter 三段与 descriptor 协议留待绑定感知设计。

### 4.4 classmethod / staticmethod

底层 `__func__` 的 code 若 `co_freevars` 为空（见 4.1，须实测不得假设）即可加密。第一参数语义由外层装饰器负责，dispatch wrapper 不介入绑定，只还原并调用原 code。`inspect.signature` 经 `__wrapped__` 可用，`__defaults__`/`__code__` 是 wrapper 属性，不承诺严格反射等价（沿用基础设计 §3）。

### 4.5 descriptor 协议（边界）

首批不对任意 descriptor（实现 `__get__`/`__set__`/`__set_name__`）做特殊支持；只加密方法函数体字节码，不改其作为 descriptor 的外层包装。`@property` 不在首批（见 4.3）。自定义 descriptor 类的 `__get__` 等若本身是 4.1 合格方法可被选中，但 `descriptor_identity_unsupported` 需要**可静态检测的具体条件**（例如目标被用作依赖 `__func__`/`__code__` 对象等价的 descriptor）——无法普遍预测反射依赖，故该理由码只在可静态识别的情形触发，不作兜底（评审 D-05）。

### 4.6 继承 / override

加密以**定义该方法的类**为准：`Base.m` 与 `Derived.m` 是独立限定名、独立目标、各自加密或跳过。首批不含 `super()`，故不涉及 `__class__` 单元绑定；普通 override 下各方法独立工作，与明文一致。跨类共享同一 code 的别名（`Derived.m = Base.m`）按稳定性规则拒绝，理由码 `rebound_method_alias`。

### 4.7 嵌套函数与父子目标重叠

- 仅纳入自包含嵌套函数（`co_freevars` 为空）。闭合外层局部、被 `nonlocal` 写入者拒绝，理由码 `closure_captures_locals` / `nonlocal_target`。
- **禁止同时选中祖先与后代**（外层函数与其内部嵌套函数、或方法与其内部嵌套函数同时命中）：先外层置桩会使内层 AST 消失，外层 payload 仍携带原始内层 code 可绕过内层独立 dispatch，自底向上重编译超出首批范围。首批拒绝此组合，理由码 `overlapping_encrypted_targets`（评审 E-01）。
- 方法内部定义的**类**及其方法不在首批（作用域与类创建钩子复杂），拒绝，理由码 `unsupported_nested_class`。
- generator/async 嵌套、带 `type_params` 的嵌套沿用基础设计既有拒绝。

### 4.8 异常映射

wrapper 调用解密 code 抛出的异常原样透传，不包裹不改类型；traceback 顶帧多出 wrapper 帧，帧数不承诺与明文相同。解密／授权失败抛 L3 既有受控异常类型，不因「这是方法」新增类型。**运行期失败无法自动登记到既有构建报告**（报告在构建期生成），故构建期拒绝（理由码）与运行期异常须在文档中分述（评审 C-03 下沉）。

### 4.9 拒绝理由码总表（首批）

| 构造 | 结果 | 理由码 |
|---|---|---|
| 合格普通方法 / classmethod / staticmethod（co_freevars 空） | 纳入 | — |
| 自包含嵌套函数（co_freevars 空） | 纳入 | — |
| 带 super / 直接 `__class__` 的方法 | 构建失败 | `unsupported_class_cell_usage` |
| 编译后仍有其它自由变量（含工厂内 staticmethod） | 构建失败 | `closure_captures_locals` |
| 被 `nonlocal` 写入的内层函数 | 构建失败 | `nonlocal_target` |
| `@property`/自定义/属性引用/不可证装饰器 | 构建失败 | `unsupported_method_decorator` |
| 多个装饰器或非法叠加 | 构建失败 | `unsupported_method_decorator` |
| 跨类别名重绑定 | 构建失败 | `rebound_method_alias` |
| 同时选中祖先与后代 | 构建失败 | `overlapping_encrypted_targets` |
| 方法内部定义的类／其方法 | 构建失败 | `unsupported_nested_class` |
| 元类注入 / `setattr` 动态定义 / 自定义 `__prepare__` 命名空间 | 构建失败或未匹配（见 §5、F-03） | `dynamic_method_binding` |
| 隐式特殊方法（`__new__`/`__init_subclass__`/`__class_getitem__`/`__set_name__`） | 构建失败 | `unsupported_class_creation_hook` |
| 条件／循环内定义 | 构建失败 | `method_not_stable` |

async、generator、泛型等沿用基础设计既有理由码。所有「命中不支持对象」一律**构建失败并列理由**，不以 skip 代替已请求的保护。

## 5. 计划与变换顺序

```mermaid
flowchart LR
  A[原文分析：按定义身份建目标表] --> B[Pro 计划：编译候选读 co_freevars，按 4.x 判定]
  B --> C[Core 既有一致改名与导入改写]
  C --> D[Pro：按作用域路径置桩，dispatch 挂最内层，提取并加密对应 code]
  D --> E[作用域感知校验 + 私有 mapping + 覆盖统计]
```

与现有流程的改动面：

1. **绑定身份（评审 E-02，P0）**：建立「原定义身份 → 最终作用域路径 → 具体定义」的映射。点分路径不足以区分 `if/else` 中两个 `outer.inner`；须结合定义位置与 source digest（沿用基础设计的稳定绑定要求）。**不得用 `co_qualname` 作为必要定位手段**——Python 3.9/3.10 无该属性。AST 定位、code 提取、报告三者用同一身份。
2. **code 提取与 round-trip（评审 A-01/A-02，P0）**：`_extract_target_codes` 不能只按 `co_name` 在 `module_code.co_consts` 平面匹配——方法 code 嵌在类 code 之内，且同名会碰撞；须沿作用域路径下行提取。round-trip 名称检查比对 `co_name`（方法为裸名）须配合作用域身份，不能用点分名直接比。
3. **最终名绑定表（评审 A-03）**：builder 传 `final_name`，`_final_name_table` 当前只用模块映射（core/crossfile_opacity.py:156–168）；须补类/嵌套作用域的最终名对应。
4. **重写按作用域路径定位**：沿 `selected` 的点分路径下行到对应 `ClassDef`/外层 `def`，对唯一那个 `FunctionDef` 置桩。
5. **模块级初始化锚点（评审 E-03，P1）**：cipher 常量、key 表达式、helper import 必须插在**触发嵌套定义执行的用户代码之前**（现为紧邻模块级目标前，adapter.py:340–346），否则 `def inner` 执行其 dispatch 装饰器时 `CIPHER`/`KEY` 尚未赋值将 `NameError`；同时保留 guard、docstring、`__future__` import 与 provider 时序。
6. **名称查找与 `__prepare__`（评审 E-04，P1）**：`_used_identifiers` 避免静态名冲突（adapter.py:276–303），但自定义类 `__prepare__` 命名空间可截获 helper 名；首批对自定义 `__prepare__` 的类拒绝（`dynamic_method_binding`）或限定支持范围。普通嵌套函数还须防外围局部绑定遮蔽新增装饰器表达式。
7. **校验改为作用域感知**：`_verify_emitted` 接收目标作用域路径，按路径定位唯一 `FunctionDef`，确认为桩体、dispatch 在最内层、白名单装饰器在其外层。按裸名的旧查找退役。
8. **traceback 映射（评审 E-05，P1）**：builder 现记录 `(code_filename, final_name, binding.name)`（build.py:237），reader 按文件身份与函数名查表（core/crossfile_opacity_debug.py:90–150）；同文件、同最终名、不同原名会建表失败（同模块不同类的同名方法）。须更新私有 mapping 契约为含作用域/类限定的唯一身份，或在歧义时明确拒绝。

密钥不泄漏校验（`_assert_no_key_leak`）、round-trip code 等价校验沿用；`co_freevars` 断言保持「必须为空」（首批不放开）。

## 6. 验收条件（Acceptance，实现时逐项验证）

- 普通实例方法、classmethod、staticmethod 各一例：行为、参数绑定、返回值、异常类型与明文一致。
- 工厂函数内闭合外层局部的 staticmethod：按 `closure_captures_locals` 拒绝（证明按编译结果判定）。
- 带 `super`/直接 `__class__` 的方法：按 `unsupported_class_cell_usage` 构建失败。
- 自包含嵌套函数：加密后可调用；闭包／`nonlocal` 按理由码拒绝。
- 多次调用外层函数、分别创建加密嵌套函数：行为正确。
- 外层与内层同时选中：按 `overlapping_encrypted_targets` 构建失败。
- 装饰器顺序：发出源码中 dispatch 在白名单装饰器内层；`@property`／自定义／多装饰器按理由码失败。
- 继承：`Base.m` 加密、`Derived.m` 跳过（及反向）各自独立生效；同模块不同类同名方法的 traceback 映射正确或明确拒绝。
- 不支持对象与合格目标混合选中：**整个构建失败**，不部分产出。
- 定位不依赖 `co_qualname`（在 3.9/3.10 验证）。
- 跨文件 L3 继续拒绝 free-threaded（3.15t 真实解释器验证）；本扩展不改该守卫。
- 既有顶层函数 L3 回归不变；six-cell 平台验证与总 CI 通过。

## 7. 明确推迟（不在首批）

- **`super()` 与直接 `__class__` 方法**（维护者 2026-12-18 决定延后；需自带 cell 的桩 + 原生 `__classcell__` + runtime 版本提升）。
- `@property`、`functools` 系、`abc.abstractmethod`、任意用户/属性引用装饰器，多装饰器组合。
- 任意 descriptor 元编程、依赖 `__code__`/`__func__`/`__defaults__` 对象等价的反射应用。
- 闭合外层局部的闭包、`nonlocal` 目标、generator/async 方法与嵌套、带 `type_params` 者。
- 方法内部定义的类、元类注入/`setattr` 动态定义的方法、自定义 `__prepare__` 命名空间的类、`__init_subclass__`/`__set_name__`/`__class_getitem__` 钩子语义。
- 手写标记（绑定感知设计单独处理）、同时选中祖先与后代、多 worker／并发密钥缓存、free-threaded 支持。

推迟项若出现真实下游最小复现，再按 ROADMAP「等真实触发再定范围」逐项评估。

## 8. 评审修订落实对照

本节对应私有评审的 checklist，便于第二轮复核：A-01/A-02/A-03 → §5 项 2、3；B-01/B-02 → §4.1；C-01~C-04（super/cell）→ §4.2 延后 + §7；D-01~D-05 → §4.3、§4.5、§4.9；E-01 → §4.7；E-02 → §5 项 1；E-03 → §5 项 5；E-04 → §5 项 6；E-05 → §5 项 8；F-03 → §4.9 末行与 §5 项 6。延后 `super()` 使 C 类 P0 整体退出首批范围。
