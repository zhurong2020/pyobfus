# 跨文件 L3 类方法与自包含嵌套函数

设计 v0.3，Core 0.18.0 未发布预览。实施与发布分别审批。
沿用[基础设计](CROSSFILE_OPACITY_DESIGN.md)的许可、密钥、报告和交付契约。

## 1. 用户与产品边界

交付多模块 Python 应用的用户可用现有应用密钥保护类或外层函数中的算法。
Community 提供定义身份、改名对应、交付检查和本地调试。Pro 负责 TOML 分层、
L3 资格、编译加密及密钥装配。首次调用后进程可读取解密代码。应用共用密钥，
没有模块或函数级 AAD，未提供密文替换防护或已解密代码撤销能力。

## 2. 选择与范围

使用现有 Pro --crossfile-opacity、目录输入、--opacity-config、--bind-key-env、
--jobs 1、全新输出及私有 mapping。沿用 allowlist、解释器和 free-threaded 守卫。
原始点分名如 pkg.mod.C.run、pkg.mod.outer.inner，TOML 首个命中规则生效，
只对 encrypted 层生成 L3。手写标记、多 worker 与并发密钥缓存仍推迟。

首批允许稳定的普通同步函数、普通实例方法、最多一个可证明为内置的 classmethod
或 staticmethod（含已证明的 builtins 限定形式），以及无装饰器、自包含的嵌套函数。
裸名必须排除类局部绑定、外围函数参数和模块遮蔽。普通 slots 类、普通工厂函数中
定义的类可用。方法内定义的类排除。类装饰器、显式元类、自定义 __prepare__ 及
类创建挂钩导致整类排除。可识别的本地特殊基类也保守处理。

## 3. 运行语义

co_freevars 为空是必要条件之一。裸 super()、super(C, self)、直接读取自由
__class__ 通常需要类单元。判据为 '__class__' in code.co_freevars。
全局别名 s = super 后调用 s(C, self)、局部赋值 __class__ 或声明 global __class__
在没有自由变量时按普通代码判定。无需新桩形式，沿用 runtime >=0.1.1,<1 的
stub.__code__ 赋值。dispatch 紧贴 def、最先应用，外层描述符负责参数绑定。
默认参数、返回值和业务异常类型按普通调用验收。wrapper 增加 traceback 帧，
递归深度可能提前受限。只支持普通方法调用，依赖 __code__、__func__、__defaults__
身份的反射和任意 descriptor 元编程在支持范围外。

## 4. 拒绝与优先级

每目标返回单一主码，以下按优先级排列。若祖先和后代同时命中，优先报告重叠。

| 顺序 | 条件 | 理由码 |
| --- | --- | --- |
| 1 | 父子同时选、方法内类、外层含 def/class、条件或循环定义 | overlapping_encrypted_targets、unsupported_nested_class、nested_def_or_class、method_not_stable |
| 2 | 重复、重绑、删除、导入、global 写入 | duplicate_module_binding、rebound_at_module_level、deleted_at_module_level、shadowed_by_import、global_write_elsewhere |
| 2 | 其他函数 nonlocal 写入、别名、已知动态属性写入 | nonlocal_target、rebound_method_alias、dynamic_method_binding |
| 3 | 元类或自定义命名空间、__new__、__init_subclass__、__set_name__、__class_getitem__ | dynamic_method_binding、unsupported_class_creation_hook |
| 3 | property、functools、abc、未知或叠加装饰器、嵌套函数装饰器 | unsupported_method_decorator，模块级沿用 decorated_function |
| 4 | async、generator、泛型 | async_function、generator_function、generic_type_params |
| 5 | 需要 __class__ 单元 | unsupported_class_cell_usage |
| 6 | 其他自由变量 | closure_captures_locals |

同文件不同定义共享最终裸名时，构建以 ambiguous_traceback_identity 失败。
别名两端均拒绝。能识别的字面量 setattr、属性赋值和元类命名空间注入进入候选表。
请求不合格对象时整个构建失败。真正无匹配的规则产生警告，总目标数为零则失败。
任意动态拼接名称无法保证静态识别。

## 5. 身份和变换顺序

1. 完整编译原模块并检查作用域绑定、flags 和自由变量。nonlocal 写入者的目标可有空
   closure，须沿作用域查找绑定。dry-run 检查原文计划，不生成产物。
2. Core 在改名前记录原文件、作用域、定义位置与摘要，保留父作用域身份。
   改名后按发出 AST 验证最终路径、裸名、定义行和摘要，未改名也显式记录。
   缺失、重复、跨作用域移动或验证冲突中止构建。
3. 加密前预检全部最终文件。完整重新编译，逐级检查 code 常量、含装饰器的首行、
   函数类型、参数形态、flags 和自由变量。不依赖 co_qualname。
4. 提取已改名的原始函数 code，stamp 专用文件身份，加密并校验 marshal 往返及最终裸名，
   随后置桩。保留 docstring 和 future imports，依次初始化 guard、runtime、provider、
   cipher，再执行用户导入和初始化语句，覆盖循环导入和导入时调用外层函数。
5. 重解析和编译，逐目标验证桩、唯一最内层 dispatch、cipher/key 参数和外层装饰器，
   检查 closure 与 flags、额外 dispatch 和实际覆盖数。交付检查通过后才提交 staging。
6. 沿用原 mapping 和 reader，按文件身份及裸名恢复名称。原始行号未知时为 null。
   未匹配帧保留。详细计划仅放私有 mapping，公开报告只含汇总。

## 6. 验收

运行 tests/test_crossfile_opacity_{plan,adapter,build,debug}.py，验证正反例、重复调用、
继承、同名冲突、失败无交付、CLI JSON 到 MCP check_delivery、3.9/3.10 定位和
真实 3.15t 拒绝。完整 CI、平台矩阵及发布核验按仓库流程独立执行。
