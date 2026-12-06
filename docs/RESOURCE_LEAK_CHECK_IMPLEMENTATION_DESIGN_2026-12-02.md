# 显式资产指纹检查：实现设计草案（2026-12-02）

> **2026-12-06 更新：维护者接受本设计（含 12-03 评审意见全部建议）并授权实现**；实现见 `--sensitive-assets-manifest`（CLI 与 MCP `check_delivery`）。以下为当时的设计记录，状态描述以本行为准；合并与发版仍分别需要批准。

**状态：仅设计草案；未实现、未运行测试。** 本文把[范围评估](RESOURCE_LEAK_CHECK_SCOPE_2026-12-02.md)收敛成可评审接口和验收方案。维护者接受设计后，仍需另行授权实现、review 和发布。

## 决策建议

在现有 `--check-delivery` 中新增一个 opt-in 的“禁止交付资产”manifest。它仅用于检测用户自己明确声明的文件是否以**完全相同字节**进入可见交付物。默认不扫描、不猜测普通资源的敏感性；未知容器不透明时继续给出 unknown/warn。

目标用户是发放 Python 包、目录应用或冻结程序的开发者；核心问题是避免把已知的私有规则／源资源误打进公开交付物。其价值属于 Community 的本地交付校验，与 `--embed-data` 加密或 Pro 运行时保护是两种独立手段。

## 命令与 manifest（候选）

候选调用：

```text
pyobfus --check-delivery dist/ --sensitive-assets-manifest private-assets.json --json
```

候选 JSON：

```json
{
  "format": "pyobfus-sensitive-assets",
  "version": 1,
  "assets": [
    {"id": "pricing-rules", "sha256": "<64 lowercase hex characters>"}
  ]
}
```

约束：

- `id` 是用户提供的短标签，要求唯一且不含路径；避免把原始路径带进交付检查日志。
- hash 来自用户本地受限文件，manifest 与私有资产保持在仓库／发布树之外。hash 不是加密；低熵小文件可被猜测，因此不要把 manifest 公开或把 hash 当秘密存储。
- 只匹配文件的原始 bytes SHA-256。不尝试解压任意格式、解析文本、扫描任意字符串或运行文件。
- 初版不生成 manifest。用户可用本地标准工具计算 hash；将来若需要 manifest 生成器，须单独评估如何避免误将私有文件内容或路径输出。

输入校验建议：限制 manifest 字节数、资产条目数和 ID 长度；拒绝未知 schema/version、重复 ID/hash、非规范 hex、空列表、额外路径字段和类型错误。无效输入属于检查错误（CLI exit 2），不能忽略并继续报告干净。

## 检查范围与结果

复用 `delivery_check.py` 已读取并计数的 entry bytes 与现有有界扫描，不另外展开容器：

| 目标 | 初版可检查范围 | 不作的声明 |
|---|---|---|
| 目录 | 当前目录遍历已安全读取的普通文件 | 不检查目录外、链接外或超限内容 |
| wheel | zip 成员逐项检查，遵守现有 zip 路径与大小限制 | 不推断成员二次编码后仍含相同资产 |
| PyInstaller | 已解析的 CArchive 顶层可见成员 | PYZ／marshal／未识别 payload 保持 unknown |
| 其他单独可执行文件／嵌套容器 | 沿用现有识别结果 | 不新增格式解析器 |

精确命中时建议增加 finding code `delivery.sensitive_asset`、severity `high`，报告 delivery-relative path 和 manifest `id`，不报告源路径、文件内容或 hash。命中表示“与用户声明的受限文件逐字节相同”，不声称发现所有副本。

已检查的 entry 均未命中时，报告 `checked_no_match` 计数／状态，文案限定为“在已检查字节中未找到精确副本”。若交付中另有现有 unknown（例如冻结 payload），整体 status 保持 warn，并在 JSON 中保留 unknown 的数量／范围；不能让 asset scan 的无命中覆盖其他检查的 unknown。

新增 JSON 字段前须审查 mode-specific contract。选择一项并在实现 PR 冻结：

1. 若消费者接受 additive fields 且旧消费者忽略未知字段，保留 format version 并为字段写兼容测试；或
2. 若 schema version 表示严格字段集，则提升 delivery-check format version 并同步 MCP/Agent 文档、catalog 与版本说明。

不能让相同 `--json` 模式按是否传 manifest 返回互不兼容的 status/exit 语义。沿用现有规则：high finding exit 1；无 high 的 warn/pass exit 0；输入或遍历错误 exit 2。文本模式与 JSON 模式 findings 必须一致。

## 实现拆分

1. 新模块解析并验证 manifest；最多读取一次，严格限额、无路径访问。
2. 将 `assets_by_digest` 传入目录／wheel entry 分类和 `_check_frozen_members()`；复用现有 entry digest，避免二次读取与不必要副本。
3. 汇总检查数、精确命中数、unknown payload 情况；保持未知容器状态和原有 findings 不变。
4. CLI 仅在 `--check-delivery` 时接受新选项；其他模式传入时清晰报错。更新 `--help`、README、`llms.txt` 镜像、Agent skill、AI catalog 和 CHANGELOG（若进入正式实现）。
5. Community 本地功能，不增加网络、托管服务、许可证门槛或 runtime 依赖。

## 测试设计（待实现批准后）

- CLI schema：合法 manifest、重复 ID、错误 digest、超限、未知版本、malformed JSON；每类确认 stdout/stderr、JSON mode 与 exit code。
- 文件层：命中／未命中的正负例；不同路径同内容应命中；同路径不同 bytes 不命中；普通未标记资源永不新增敏感 finding。
- 目标层：目录、wheel、PyInstaller CArchive 可见成员各有正反例；已有 pyc/source/mapping/key findings 不回归。
- Unknown：不透明 payload 含有 manifest 原件时，只能报告既有 unknown，不能报告资产未泄漏；预算耗尽、危险路径和格式错误依旧 fail closed。
- 隐私：默认报告不输出 digest、私有源路径或内容；所有 fixture 使用合成无害文件。
- 同一合同分别验证人类文本与 JSON；若 version bump，验证 mode-specific JSON 字段、MCP 包装及文档镜像同步。

## 尚待评审

1. `id + sha256` 是否作为首版 manifest 最小字段；是否接受低熵文件 hash 可被离线猜测这一点。
2. 无命中摘要是否要显示 checked 数，还是只在 JSON 显示；文案如何区分“已扫描范围”与整体交付完整性。
3. 报告中的 delivery-relative path 对用户是否足够有用，是否需单独提供匿名 ID 映射。
4. 新增 JSON finding 与 summary 字段采取兼容扩展还是 version bump；需由下游消费者兼容性审查决定。
5. 是否把 T3 的 Nuitka unknown 继续只作提示；目前设计明确不解析 Nuitka，以免将一次范围评估扩成格式支持承诺。

## 评审意见（2026-12-03，对照 `pyobfus/core/delivery_check.py` 与 MCP server）

核实成立的前提：目录／wheel 与 CArchive 成员在现有分类中已计算 `hashlib.sha256(entry.data)`（独立成员与目录分类两处），可直接查表复用，不需二次读取；CArchive 成员先按现有上限解压，因此比较的是成员原始字节，与用户对原文件计算的 hash 一致。报告已有 `format`、`version`（`DELIVERY_CHECK_VERSION = 1`）与 `inputs` 字段，仓库既有设计惯例是 JSON 只做 additive 新增。

需在设计中补齐的点：

1. **空文件 hash 必须拒绝。** 现有原始源码检查用 `entry.data.strip()` 跳过空内容；若 manifest 收录空文件的 SHA-256（`e3b0c442…b855`），交付中每个空文件（如 `__init__.py`、`py.typed`）都会命中 high。manifest 校验应把空字节 hash 视为无效输入（exit 2），并为此加测试。
2. **与既有 findings 的关系要独立。** `_check_frozen_members()` 等处用 `if mapping / elif private key / elif original source` 链，同一 entry 只产生一条 finding。资产匹配应作为独立判定，不进入 `elif` 链；同一 entry 同时是 mapping 且是声明资产时两条都报，或明确规定去重优先级并测试。资产命中也不应因该 bytes 恰好记录为 build output（`_output_hashes` 的豁免）而被豁免——用户显式声明的禁止交付优先。
3. **MCP 工具是否同步要明确。** MCP `check_delivery` 当前签名为 `(path, build_report, provenance_manifest)`。建议首版 CLI 与 MCP 同时增加可选 `sensitive_assets_manifest`，复用 MCP 现有路径校验，否则 Agent 用户拿不到同一能力；若首版只做 CLI，需在 MCP 工具描述与 `llms-full.txt` 写明。
4. **JSON 合同建议选兼容扩展（选项 1）。** 保持 `version: 1`，新增 `inputs.sensitive_assets_manifest: bool`、`summary.sensitive_assets`（仅在传入 manifest 时出现：`declared`／`matched`／`checked_entries`）与 finding code `delivery.sensitive_asset`；未传 manifest 时输出逐字节不变，用快照测试锁定。不 bump version。

对“尚待评审”各项的建议：

| # | 建议 |
|---|---|
| 1 | 首版接受 `id + sha256` 最小字段；文档写明 hash 不是保密手段、manifest 不得随交付物发布，并在 manifest 被发现位于检查目标内时额外报 medium |
| 2 | checked 数文本与 JSON 都显示；文案固定为“在 N 个已检查条目中未见精确副本”，存在 unknown 时同行提示“另有 M 处未检查” |
| 3 | delivery-relative path + manifest `id` 已足够定位，首版不加匿名映射 |
| 4 | 兼容扩展，不 bump version（见上第 4 点） |
| 5 | Nuitka 继续只作 unknown 提示，不在本项内加解析 |

结论：设计方向可接受，补齐上面 1–3 点后可进入实现授权评审；实现仍需维护者单独批准。

**退出条件：**如果维护者不接受 manifest／隐私合同，或现有 `--check-delivery` 的 bounded unknown 告知已足以满足该需求，停止此项、不实现。否则，接受设计后再单独授权实施。
