# 会话收尾 — 2026-12-06：敏感资产检查合并、路线改为自定优先级、产品站独立域名

## 已核实状态

- **#271 已合并**（`e82983e`）：Core 0.12.0 T+30d 观察补记（Bing 与可比模型测量记 unknown）、T6 关闭；
  Glama 渠道 **0.16.1**（维护者改 Build steps 为 `pyobfus-mcp==0.3.17 pyobfus==0.16.0` 后 Build & Release，
  测试 `01a24917-19fc-73be-8086-4fd473e301b0` 成功，九工具发现通过）。12-04 Auto-Release 的 0.16.0 仍装 Core 0.15.0，
  说明自动发布不改依赖版本，发 Core 后仍须手工改 Build steps。
- **#272 已合并**（`1c11fe8`，未发版）：`--check-delivery --sensitive-assets-manifest`（CLI＋MCP `check_delivery`），
  按 12-02 设计与 12-03 评审意见实现。无头 Codex 两轮实现，Claude 审核、对抗用例与全部测试根复跑；
  CI 修了两处只影响测试的 Windows 问题（Click CRLF 快照比较；1 MiB 参数作测试 id 超出 Windows 环境变量上限，仅旧 pytest／3.9 触发）。
  main 合并后 CI、CodeQL、Packaging、Dogfood、Pages 全部成功。
- **#273 待合并**：产品站迁到 `https://pyobfus.dev/` 的仓库侧改动（canonical／hreflang／JSON-LD／sitemap、根 `robots.txt`、
  IndexNow host、`llms.txt`、README、`[project.urls]` Product）。CI 46/46 通过，CLEAN。
- **域名已生效（仓库外设置）**：`pyobfus.dev` 已为 GitHub 账号验证，DNS-only 指向 GitHub Pages，仓库 Pages 自定义域名已设，
  证书覆盖 apex 与 www，强制 HTTPS；旧 `zhurong2020.github.io/pyobfus/...` 按路径 301 到新域名。域名不发邮件，已加 SPF `-all` 与 DMARC `reject`。
  Search Console 网域资源已验证，`sitemap.xml` 已提交（当日显示「无法抓取」：#273 合并前线上 sitemap 仍列旧主机网址，属预期）；Bing 已导入。
- 周检：Core 30 天安静日中位数 45，无自然增长信号；GitHub 无开放 issue；收件箱无待回复来信，政策通知暂无回信。

## 维护者决定（12-06）

- 敏感资产检查：选择实现（选项 A），已合并；**发版暂缓**，与后续功能一起发 Core 0.17.0／MCP 0.3.18。
- **路线不再「等需求触发」**：由我们自定优先级与发版节奏，约每月一个次版本（缺陷修复随时补丁）；每次合并与发版仍分别批准。
  已确认优先级：
  - P1 → 0.17.0（12 月底）：敏感资产检查（已合并）、Python 3.15t 正式支持、自动选择 mapping、产品站独立域名（基本完成）。
  - P2 → 0.18.0（1 月底）：L3 支持类方法／嵌套函数（Pro，先设计后实现）、Agent 工作流互通测试。
  - P3 → 0.19.0+：资源密钥提供器（Pro）、Nuitka 载荷检查（有限范围）。
  - 不由我们排期：F2 离线迁移与 Pro 专利条款（需专业审阅）、CI 签发密钥轮换（最早约 2027-05）；语义修复为常驻项。
- 不做全面联网调研：12-02 刚完成；改为 0.17.0 发版前轻量核查（竞品版本价格、MCP 规范、pycdc 3.15）与月度复盘。

## 下次接续（按顺序）

1. 合并 #273（需维护者指示），确认 Pages 部署后 `https://pyobfus.dev/robots.txt` 200、sitemap 只列 `pyobfus.dev`；数日后看 GSC sitemap 状态。
2. 文档 PR：把 `docs/ROADMAP.md` 的 Demand triggers 改写为上面的优先级与目标版本，同步 TODO、台账、`CURRENT_PLAN_ZH.md`，
   修正敏感资产检查与 T6 的过时状态行。
3. P1 实现：Python 3.15t 正式支持、自动选择 mapping（交无头 Codex，Claude 审核；提示词注明 EOL 无关的快照与避免超大测试参数）。
4. 0.17.0 发版前轻量核查与发版准备（版本号、CHANGELOG、README 横幅、Agent 文档、全 21 格矩阵、Glama Build steps、CITATION）。
5. 常规：每周政策通知回信、下载与收件箱。

## 边界

- 未发版，未部署 Worker，未发邮件；#273 未合并。
- 仓库外运维（openclaw COS 明文备份清理、Cloudflare 只读分析令牌与 findata 站点地图核查）记录在维护者私有记录与相关仓库。
