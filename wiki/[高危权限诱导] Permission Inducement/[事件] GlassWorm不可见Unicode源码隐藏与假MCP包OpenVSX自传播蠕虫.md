# [事件] GlassWorm 不可见 Unicode 源码隐藏与假 MCP 包 OpenVSX 自传播蠕虫

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2025–2026 · 全球 VS Code / Cursor / OpenVSX 开发者与 AI MCP 生态
* **涉事软件与样本**：`GlassWorm`（Wave 1 劫持扩展 `codejoy.codejoy-vscode-extension@1.8.3`、`cline-ai-main.cline-ai-agent@3.1.3`；Wave 5 假 MCP npm 包 `@iflow-mcp/watercrawl-watercrawl-mcp@1.3.0-1.3.4`、`@aifabrix/miso-client@4.7.2` 及 72+ 款仿冒 OpenVSX 扩展如 `gvotcha.claude-code-extension`、`mswincx.antigravity-cockpit`）、远控载荷 `ZOMBI RAT`

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | Wave 1 劫持合法高下载量扩展账号推送静默更新；Wave 5 在 npm 完整克隆合法 `watercrawl-mcp` 并附带开箱即用的 MCP JSON 配置，同时在 OpenVSX 仿冒 Prettier、ESLint、Claude Code、Codex 等热门插件并刷高虚假下载量。 | **【克隆官方工具名与现成配置诱导安装】**<br>（一手报告未披露商店逐字营销文案） |
| **2. 诱导进入/下载** | 开发者一键搜索安装或触发 IDE 自动更新；Wave 5 更利用合法的 `extensionPack` 与 `extensionDependencies` 字段，在看似无害的后续小版本更新中自动拉取恶意依赖扩展。 | — |
| **3. 端内强迫交互** | 恶意源码使用**不可见 Unicode 变体选择器（Variation Selectors）**编码，在编辑器和人工代码审查视图中完全呈现为空白，运行时动态解码执行恶意 JS；从 Solana 链上交易 memo（或备用 Google Calendar 事件标题 Base64）拉取加密载荷并从 HTTP 响应头取解密密钥。 | — |
| **4. 盗刷/收割** | 窃取 NPM、GitHub、OpenVSX、Git 凭据以及 MetaMask/Phantom/Coinbase 等 **49 款**加密钱包扩展数据，植入 `ZOMBI RAT`（SOCKS 代理、HVNC 隐蔽远控），并利用被盗开发者令牌自动蠕虫式感染更多扩展与 **150+ 个** GitHub 仓库。 | — |

### 汇聚信源与样本
* [Palo Alto Networks / Koi Security: GlassWorm — First Self-Propagating Worm Using Invisible Code Hits OpenVSX (2025-10-18)](https://www.paloaltonetworks.com/blog/security-operations/glassworm-first-self-propagating-worm-using-invisible-code-hits-openvsx-marketplace/)
* [Palo Alto Networks / Koi Security: GlassWorm Wave 5 — Malicious MCP Servers and 72+ Extensions (2026-03-16)](https://www.paloaltonetworks.com/blog/security-operations/glassworm-wave-5-malicious-mcp-servers/)
