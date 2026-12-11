# 2026-11-11 会话收尾

## 夜间最终状态（覆盖下文"未发版"描述）

维护者当晚批准并完成：#220 合并（`2127c0c`）；生产签发 key `ci-2026-11` 生成，私钥存 Worker secret 与私有凭证库，公钥入客户端信任表；Worker `13aaa4a8` 部署（回滚 `d8588738`）并线上配对通过；#221 在最终 revision 完整矩阵 47/47 通过后 squash 为 `96e6340`；**Core 0.14.0 发布**（tag `v0.14.0`，PyPI 带 attestation，3.12／3.15 全新安装与线上签名准入通过，GitHub Release 已建）。发布记录 #222 合并为 `e8a577b`，其 main CI 通过。已合并的本地／远程分支已清理，仓库只剩 main。核验见[发布记录](../releases/CORE_0_14_0_RELEASE_2026-11-11.md)。

下一步：Zenodo 归档后同步 `CITATION.cff`；Glama Build steps 改为 `pyobfus-mcp==0.3.17 pyobfus==0.14.0` 并测试（维护者手工）；决定是否补 #221 独立外部审阅；确认 `96e6340` 的 main CI 结束为成功；换 key 须先发带新公钥的客户端并约定升级窗口。GSC 示例、11-16 周检、专业许可审阅与 12 月观测照旧。

## 白天阶段记录

## 当前结果

公开版本仍为 Core 0.13.0／MCP 0.3.17／runtime 0.1.1／扩展 0.4.3／Action v1.1.0。本次未合并 PR、配置生产 key、部署或发版。

当前分支 `feat/ci-signed-lease-v1`，草稿 [#221](https://github.com/zhurong2020/pyobfus/pull/221) 依赖未合并的 [#220](https://github.com/zhurong2020/pyobfus/pull/220)。本次代码修订 `74769cd` 已推送：签名端点的拒绝响应统一禁止缓存，inactive 错误使用固定文本；旧端点兼容行为保留。

## 验收

- 正常 HOME 下分别运行各测试根：Core 5073 passed／55 skipped（7 条 warnings），MCP 167，integration 368 passed／10 skipped，runtime 24，基准 8。
- Worker 70 项通过；包含所有签名响应 no-store、私有状态不回显、存储及限流异常不回显／不记录日志。Python 授权定向 68 项通过；完整 `scripts/check.sh` 通过。
- `74769cd` 托管 48 success／2 skipped，Core／Worker（最低依赖与 3.15 互通）／CodeQL／Packaging／Dogfood 成功。[具体运行入口](../progress/OPERATIONS_REVIEW_2026-11-11.md)。不将该结果外推为后续 revision 已通过。
- #220 源码审阅未见阻塞，托管 42 success／1 skipped。此次源码审阅不代替 #221 的独立外部审阅。

## 文档与提交分类

1. 代码与回归修订：`74769cd`（含 Worker 操作说明及当时审阅记录），已推送，保留现有提交。
2. 接口与发布说明同步：`12c45ff`，CHANGELOG、CI 授权指南、Worker 轮换／回滚说明、llms 两组镜像、集成模板、两个 Skill 与 AI catalog；候选行为均标记为 unreleased。
3. 计划与交接同步：AGENTS／CLAUDE、CURRENT_PLAN、TODO、巡检验收与本收尾记录。

私有原始日志、审阅提示和密钥轮换草案保存在忽略目录 `docs/internal/f2-ci-implementation-2026-11-11/`，不加入公共提交。

## 下一步

1. 等 #220 明确合并决定；获准并合并后同步父依赖，再复核 #221。本次文档同步与 commit 不等于合并授权。
2. #221 进行独立外部审阅；确认公钥来源、生产 key 配对、轮换升级窗口及兼容回滚。当前单 signer 不协商客户端 key 能力，旧客户端无法自动信任新 key。
3. 生产配置、兼容服务部署、live pair 验证与客户端发布分别验收；空公钥表发布 gate 保留，最终 release revision 运行完整 21 格矩阵和维护的附加工作流。工作站／离线迁移继续延后。
4. 取得 GSC 重定向错误示例；11-16 周检复核下载、反馈、CI、搜索与新增私有材料备份。专利许可专业审阅及 12 月观测继续按 [TODO](../../TODO.md) 执行。

长期状态以 [当前计划](../../CURRENT_PLAN_ZH.md) 为准，待办以 [TODO](../../TODO.md) 为准。

## 最终关闭前同步检查

[复制用冷启动](COLD_START_PROMPT_2026-11-11.md)已补齐。项目README沿用已发布行为及CI指南入口；本轮未发版，不改产品版本、CITATION、Action/MCP/扩展发布说明。跨仓README、工作日志、仓库映射、工作区路由、home索引及Codex/Claude本机memory已同步，逐项范围与分支结果见工作区私有审计 `workspace-meta/archives/SESSION_FINAL_SYNC_20261111_PYOBFUS.md`。

本次非main工作区在分类提交后无未提交内容；12c45ff、3c15d0e及此次收尾文档提交保留本地，未推送。74769cd代码已推送。下一次按git状态复核准确差异；私有材料仍在忽略目录，新增内容的自然备份包含性尚待核对。
