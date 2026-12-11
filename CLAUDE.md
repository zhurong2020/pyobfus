# pyobfus 的 Claude Code 项目说明

@AGENTS.md

## 冷启动

- 本地已有接续记录时，先查看 `docs/internal/SESSION_STATUS.txt` 和 `git status`。
- [TODO](docs/TODO.md) 给出下一项任务，[执行台账](docs/ROADMAP_EXECUTION_2026-11-16.md)
  记录完成状态及证据，[当前计划](docs/CURRENT_PLAN_ZH.md) 记录已经发布的版本和运维状态。
- Core 0.17.0 与 MCP 0.3.18 已于 2026-12-11 发布，证据见
  [发布核验](docs/CORE_0_17_0_RELEASE_2026-12-11.md)。
- 每次合并和正式发布分别由维护者批准。开发、测试和发布约定见
  [AGENTS.md](AGENTS.md)。

## Claude 专属入口

- 查看项目周检时核对仓库进度、`scripts/download_snapshot.py` 和收件箱。
  账号与外部分发渠道的待处理事项见[维护者动作清单](docs/MAINTAINER_ACTIONS.md)。
- Claude 插件目录重提取决于现有仓库锁解除。支持记录保存在本地
  `docs/internal/CLAUDE_PLUGIN_RESUBMISSION_2026-09-22.md`。
- 与许可 Worker 新路由配套的客户端发布须先确认生产端点可用。
  激活排障见[许可激活指南](docs/LICENSE_ACTIVATION_GUIDE.md)。

## 工作区与历史资料

- 以 [PROJECT_STRUCTURE.md](docs/PROJECT_STRUCTURE.md) 为源码和独立发布边界的入口。
  专利材料在仓库外的 `pyobfus-legal/`，早期开发证据在只读归档 `pyobfus-pro-dev/`。
- 旧的 Claude 开发交接见 [CLAUDE.md 历史档案](docs/archive/progress/CLAUDE_MD_HISTORY.md)。
