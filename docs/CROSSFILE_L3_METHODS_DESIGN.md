# 跨文件 L3：类方法与嵌套函数的最小子集设计

状态：2026-12-18 设计草案（0.18.0，P2）。**本轮只交设计，未实现任何新开关，也未改变已发布产物行为。** 实施与发布分别是独立的批准 gate（见 [AGENTS.md](../AGENTS.md)）。

本文件是 [CROSSFILE_OPACITY_DESIGN.md](CROSSFILE_OPACITY_DESIGN.md) 的增量：复用其 opt-in 开关、TOML 选择、应用密钥来源、`--jobs 1`、allowlist 预检与私有报告约定，不重述。路线图条目见 [ROADMAP.md](ROADMAP.md) 的「L3 methods / nested functions」行（P2 / 0.18.0），其 Acceptance 要求在排期实现前先定义本文件第 4 节列出的全部语义。

## 1. 用户、问题和边界

目标用户与跨文件 L3 相同：交付多模块 Python 应用、已有自己授权／密钥分发方式的 Pro 使用者。他们已能对**模块级普通同步函数**做跨文件改名加密交付，现在希望把同样的保护扩展到**类的方法**和**少量嵌套函数**，因为真实算法往往写在类里。

不扩大保护边界的宣称：不新增社区版规模限制，不建设托管授权平台，不声称授权运行者无法取出代码。方法与函数一样，首次调用后解密出的 `__code__` 在进程内可读；本设计只扩大「可被选中加密的对象种类」，不改变 L3 的信任模型。

分层仍遵循 [EDITION_BOUNDARY_POLICY.md](EDITION_BOUNDARY_POLICY.md)：选择计划、一致改名、跳过／失败说明、本地调试属 Community；L3 编译加密、密钥装配、运行时 dispatch 属 Pro。Core 只传递不透明计划与结果。

## 2. 当前实现的确切阻断点（实现前必须对齐）

以 main 的 `pyobfus_pro/crossfile_opacity_adapter.py` 与 `crossfile_opacity_build.py` 为准，方法／嵌套函数今天被拒绝有四个独立原因，设计必须逐条处理，不能只放开其中之一：

1. **重写只遍历模块体**：`_rewrite_module` 只对 `tree.body` 中的顶层 `FunctionDef`/`AsyncFunctionDef` 置桩并挂 dispatch 装饰器。`ClassDef` 内的方法、另一 `def` 内的嵌套函数从不会被访问。
2. **自由变量必须为空**：`_verify_emitted` 之外，round-trip 与发出校验都要求 `co_freevars` 为空（「only supports self-contained top-level functions」）。这会拒绝任何闭包、`nonlocal`，以及**任何使用 `super` 的方法**——零参与显式 `super(C, self)` 都会让编译器合成 `__class__` 自由变量（本设计实测确认）。
3. **dispatch 装饰器追加到 `decorator_list` 末尾**：末尾 = `decorator_list[-1]` = **最先应用、最内层**（本设计实测确认 AST 顺序）。这对方法**恰好是正确位置**——dispatch 应先包住原函数，再由外层 `@classmethod`/`@staticmethod` 包装。所以追加末尾不是 bug、不需要反转；真正缺的是（a）限制能与之共存的外层装饰器白名单，（b）发出校验确认 dispatch 仍在最内层。
4. **发出校验按裸名在模块体查找**：`_verify_emitted` 用 `reparsed.body` 的顶层 `def` 名字映射目标，既找不到 `Class.method`，也无法区分不同类中的同名方法。

选择侧阻断点较浅：`_functions` 已经产出点分限定名（`Class.method`、`outer.inner`），`resolver.resolve(f"{module}.{name}")` 已能命中 TOML 规则；真正拒绝发生在 `plan_module_targets` 只把「无条件顶层函数」放进 `selected`。因此 opt-in 表面大体已在，需要扩展的是**计划器的合格判定**与**适配器的重写／校验**。

## 3. opt-in 与首批范围

复用现有 `--crossfile-opacity` 开关与其全部前置条件（有效 Pro 授权、跨文件目录输入、TOML opacity_config、应用密钥来源、`--jobs 1`、allowlist 预检覆盖 `FUSION_FIELDS` 全 14 项）。**不新增面向用户的开关**：方法与嵌套函数的资格由 TOML 规则命中 + 计划器判定决定，不引入第二个密钥来源或第二套标记语法。首批仍只支持 TOML 选择，不支持手写 `@opacity` 标记。

TOML 目标限定名沿用点分形式：`pkg.mod.ClassName.method`、`pkg.mod.outer.inner`。first-match 语义与只 materialize encrypted 层不变。

## 4. 可保护对象、拒绝规则与语义定义

### 4.1 首批**纳入**

- 直接位于 `class` 体、**无装饰器或仅带下列已定义装饰器**的普通同步方法：实例方法、`@classmethod`、`@staticmethod`。
- 位于 `class` 体、使用 `super()`（零参或显式）的上述方法——需 4.2 的 `__class__` 单元处理。
- 自包含的嵌套函数：其编译所得 `co_freevars` 为空（即不闭合外层局部名），且不被外层以 `nonlocal` 写入。

### 4.2 `super()` 与 `__class__` 单元（新定义的语义）

实测：任何在方法体内引用 `super` 的方法（含显式 `super(C, self)`）其 code object 带 `co_freevars == ('__class__',)`，其余方法为空。因此：

- 首批把 `__class__` 视为**唯一允许的自由变量**，且仅当它由 `super` 使用引入时。其它任何自由变量名一律拒绝。
- 加密的 code object 脱离了原类定义环境，运行时 dispatch 必须在调用时提供 `__class__` 单元，绑定到**定义该方法的类对象**（不是运行时 `type(self)`，以保持零参 `super()` 原语义）。装配时机见第 5 节。
- 若方法体除 `__class__` 外还有自由变量（例如方法定义在另一函数内、闭合了外层局部），首批拒绝，理由码 `method_extra_freevars`。

### 4.3 装饰器顺序（新定义的语义）

- dispatch 装饰器必须挂在**最内层**（紧贴函数、最先应用），使 `@classmethod`/`@staticmethod` 在其**外层**后应用；即置桩后 `decorator_list` 为 `[classmethod/staticmethod, <dispatch>]`（源码自上而下，dispatch 是 `decorator_list[-1]`）。现有「追加到末尾」已经把 dispatch 放在 `decorator_list[-1]`（最内层），对方法正确、无需改动顺序；需要补的是对共存装饰器的白名单限制与校验。
- 首批允许共存的装饰器**白名单**仅 `staticmethod`、`classmethod`（按裸名或 `builtins` 限定识别，且该名未被重绑定）。`@property`、`functools` 系、任何用户自定义或无法静态证明的装饰器 → 拒绝，理由码 `unsupported_method_decorator`。`@property` 推迟到绑定感知设计（getter/setter/deleter 三段与 descriptor 协议交互需单独定义）。

### 4.4 classmethod / staticmethod（新定义的语义）

- 两者底层 `__func__` 的 code object 无自由变量（实测），与顶层函数同构，可加密。
- 第一参数语义由外层 `classmethod`/`staticmethod` 装饰器负责，dispatch wrapper 不介入绑定；wrapper 只还原并调用原 code object。`inspect.signature` 经 `__wrapped__` 可用，但 `__defaults__`/`__code__` 是 wrapper 的属性，不承诺严格反射等价（沿用 CROSSFILE_OPACITY_DESIGN §3 的 wrapper 约定）。

### 4.5 descriptor 协议（新定义的边界）

- 首批**不**对任意 descriptor（实现 `__get__`/`__set__`/`__set_name__` 的对象）做特殊支持；被加密的只是方法的函数体字节码，不改变该方法作为 descriptor 的外层包装。
- `@property` 明确不在首批（见 4.3）。自定义 descriptor 类的 `__get__` 等方法本身若是 4.1 的普通方法，可被选中；但不承诺保留依赖 `__code__`/`__func__` 对象等价的 descriptor 元编程。理由码 `descriptor_identity_unsupported`。

### 4.6 继承 / override（新定义的语义）

- 加密以**定义该方法的类**为准：`Base.m` 与 `Derived.m` 是两个独立限定名、独立目标，各自加密或跳过。TOML 命中 `pkg.mod.Base.m` 不影响 `Derived.m`。
- `__class__` 单元绑定到定义类，保证 override 后 `Base.m` 里零参 `super()` 仍解析 Base 的 MRO 上一级，与明文一致。
- 不支持跨类共享同一 code object 的别名（`Derived.m = Base.m`）作为稳定目标：此类重绑定按 §2 的稳定性规则拒绝，理由码 `rebound_method_alias`。

### 4.7 嵌套函数（新定义的边界）

- 仅纳入自包含嵌套函数（`co_freevars` 为空）。闭合外层局部的闭包、被 `nonlocal` 写入的内层函数 → 拒绝，理由码 `closure_captures_locals` / `nonlocal_target`。
- 外层函数自身可独立被选中；内层是否被选中与外层无关，各自判定。
- generator/async 嵌套、带 `type_params` 的嵌套沿用 CROSSFILE_OPACITY_DESIGN §3 的既有拒绝。

### 4.8 异常映射（新定义的语义）

- wrapper 调用解密 code object 抛出的异常**原样透传**，不包裹、不改类型；traceback 顶帧会多出 wrapper 帧，帧数不承诺与明文相同（沿用既有约定）。
- 解密／授权失败（缺密钥、错密钥、blob 损坏）抛 L3 运行时既有的受控异常类型，与现有顶层函数路径一致，不因「这是方法」而新增异常类型。
- 定义类未就绪即调用（理论上不应发生，见第 5 节装配时机）→ 受控 `RuntimeError`，理由在私有报告登记，不静默返回 `None`。

### 4.9 拒绝规则总表（在既有表基础上新增）

| 请求 | 新模式结果 | 理由码 |
|---|---|---|
| encrypted 命中普通方法（含 super） | 纳入目标集合 | — |
| encrypted 命中 classmethod/staticmethod | 纳入；dispatch 置最内层 | — |
| 命中 `@property` 或自定义装饰器方法 | 构建失败 | `unsupported_method_decorator` |
| 方法除 `__class__` 外另有自由变量 | 构建失败 | `method_extra_freevars` |
| 闭合外层局部的嵌套函数 | 构建失败 | `closure_captures_locals` |
| 被 `nonlocal` 写入的内层函数 | 构建失败 | `nonlocal_target` |
| 跨类别名重绑定的方法 | 构建失败 | `rebound_method_alias` |
| 条件定义／循环内定义的方法 | 构建失败（沿用稳定性规则） | `method_not_stable` |

「命中不支持对象」一律**构建失败并列理由**，不以 skip 代替已请求的保护（沿用既有红线）。

## 5. 计划与变换顺序

```mermaid
flowchart LR
  A[原文分析：点分限定名 + 类/嵌套作用域] --> B[Pro 计划：按 4.x 判定 selected/rejected+理由码]
  B --> C[Core 既有一致改名与导入改写]
  C --> D[Pro：对类内/嵌套目标置桩，dispatch 挂最内层，编译加密原 code]
  D --> E[结构化校验：按作用域路径定位桩，报告与私有 mapping]
```

与现有流程的三处差异（实现时的改动面）：

1. **重写改为按作用域路径定位**：不再只扫 `tree.body`，而是沿 `selected` 目标的点分路径下行到对应 `ClassDef`/外层 `def`，对准确的那一个 `FunctionDef` 置桩。cipher-blob 常量与密钥表达式仍放在**模块顶层**——类体与嵌套作用域内的装饰器表达式在定义时可见模块级名字，无需在类体内复制密钥（避免在更多作用域暴露密钥名）。
2. **`__class__` 单元装配**：对带 `super` 的方法，dispatch wrapper 在类对象创建后、首次调用时取得定义类并构造 `__class__` 单元再运行 code object。装配时机确保「定义类已就绪」：方法 dispatch 在类定义**执行完毕后**首次调用才需要类对象，普通使用路径天然满足；若在类体执行中途被调用，按 4.8 报 `RuntimeError`，不猜测。
3. **校验改为作用域感知**：`_verify_emitted` 接收目标的作用域路径，在 re-parse 树上按路径定位到唯一 `FunctionDef`，确认其为桩体且 dispatch 在**最内层**，并确认 `classmethod`/`staticmethod` 若存在则在其外层。按裸名的旧查找退役。

密钥不泄漏校验（`_assert_no_key_leak`）、round-trip 校验沿用；round-trip 的 `co_freevars` 断言放宽为「空集，或仅 `{'__class__'}` 且该目标标记为 super 方法」。

## 6. 验收条件（Acceptance，实现时逐项验证）

实现 PR 必须给出可复跑证据，覆盖：

- 普通实例方法、classmethod、staticmethod 各一例：加密后行为、参数绑定、返回值、异常类型与明文一致。
- 零参 `super()` 与显式 `super(C, self)` 方法：override 场景下 MRO 解析与明文一致；`__class__` 绑定到定义类。
- 自包含嵌套函数：加密后可调用；闭包／`nonlocal` 例按理由码拒绝。
- 装饰器顺序：发出源码中 dispatch 在 `classmethod`/`staticmethod` 内层；`@property`／自定义装饰器按理由码构建失败。
- 继承：`Base.m` 加密、`Derived.m` 跳过（及反向）各自独立生效。
- 全部 4.9 理由码各有一条触发用例，且是**构建失败**而非静默 skip。
- 跨文件 L3 继续拒绝 free-threaded（3.15t 用真实解释器验证，沿用 ROADMAP 守则）；本扩展不改变该守卫。
- 既有顶层函数 L3 回归不变；six-cell 平台验证与总 CI 通过。

## 7. 明确推迟（不在首批）

- `@property`（getter/setter/deleter 三段 + descriptor 协议）、`functools` 系与任意用户装饰器。
- 任意 descriptor 元编程、依赖 `__code__`/`__func__`/`__defaults__` 对象等价的反射应用。
- 闭合外层局部的闭包、`nonlocal` 写入目标、generator/async 方法与嵌套。
- 手写标记（绑定感知设计单独处理）、多 worker／并发密钥缓存、free-threaded 支持。
- 跨类别名、动态生成的方法（`setattr`/元类注入）、`__init_subclass__`/`__set_name__` 挂钩语义。

推迟项若出现真实下游最小复现，再按 ROADMAP 的「等真实触发再定范围」逐项评估，不预先铺开。
