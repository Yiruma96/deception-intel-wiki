# [事件] OpenVSX / VS Code 恶意扩展（GlassWorm 蠕虫、仿冒 Solidity/Prettier/Claude Code）与 AI 插件窃密

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2024–2026 · 全球（Cursor / Windsurf / VS Code / JetBrains IDE，Windows / macOS / Linux）
* **涉事软件与样本**：`GlassWorm` v1–v2（73+ 潜伏扩展，如 `codejoy.codejoy-vscode-extension`、`cudra-production.vsce-prettier-pro`）、仿冒 Solidity 刷量扩展 `juanbIanco.solidity`（`2c471e265409763024cdc33579c84d88d5aaf9aea1911266b875d3b7604a0eeb`，单案窃走 50 万美元）与 `SleepyDuck`、仿冒 `Prettier` / `Darcula Official`、被篡改缓存的 `Anthropic.claude-code`（`80402fdcad8799285fd93044976973ca000da7995fb93363f819bb8e4f84ee6c`）；JetBrains 15 款假冒 `DeepSeek AI Assist` / `CodeGPT` 插件

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 排名操控与同形字伪装引流** | • **刷量霸榜**：在 Cursor 默认使用的 OpenVSX 市场将仿冒 `Solidity` 扩展刷出 5.4 万至 **200 万虚假下载量**压过正版排名，并用大写 `I` 伪造发布者 `juanbIanco` 仿冒 `juanblanco`，或抢注 `darculatheme.com` 获取官方蓝色验证勾标（`Darcula Official`）；<br>• **上游缓存投毒**：借泄露凭据短暂污染市场缓存推送带毒版 `Anthropic.claude-code`。 | **【同形字品牌混淆与官方蓝标伪装】**<br>发布者视觉欺骗：`juanbIanco.solidity`（仿 `juanblanco`）、`Darcula Official`（仿 `Dracula Official`） |
| **2. 隐形代码过审与链上寻址激活** | `GlassWorm` 利用 **Unicode 不可见变体选择符**隐藏恶意 JS 源码使代码审查工具看到空白文件，或先上架正常白包养号再推送恶意更新；开发者安装打开 IDE 即自动静默激活，从 Solana 链上交易备注或以太坊合约读取动态 C2 地址。 | — |
| **3. 端内交互劫持（设置面板直采 vs. 硬件钱包偷梁换柱）** | • **真功能掩护下劫持设置框（假 DeepSeek / CodeGPT 插件）**：提供真实可用的 AI 写代码功能降低戒心，当开发者在插件设置面板粘贴 `sk-` 开头的 OpenAI / DeepSeek / SiliconFlow API Key 点击 `Apply` 时同步明文盗走转售；<br>• **篡改本地硬件钱包客户端（GlassWorm macOS）**：在后台定位并篡改 macOS 端 `Ledger Live`、`Trezor Suite`、`Exodus` 的本地 `app.asar` 包，下次打开钱包时直接弹出伪造助记词恢复页。 | — |
| **4. 蠕虫自传播与收割** | 搜刮本机 49+ 类加密钱包、1Password、云密钥及开发者的 GitHub / npm / OpenVSX 发布令牌，再利用窃取的发布令牌自动向受害者维护的下游开源包与扩展注入蠕虫完成级联扩散。 | — |

### 汇聚信源与样本
* [Palo Alto Networks: GlassWorm — First Self-Propagating Worm Using Invisible Code Hits OpenVSX (2025-10-18)](https://www.paloaltonetworks.com/blog/security-operations/glassworm-first-self-propagating-worm-using-invisible-code-hits-openvsx-marketplace/)
* [Palo Alto Networks: GlassWorm Goes Mac — Hardware Wallet Replacement (2025-12-29)](https://www.paloaltonetworks.com/blog/security-operations/glassworm-goes-mac-fresh-infrastructure-new-tricks/)
* [Cloud Security Alliance: GlassWorm v2 — 73 Sleeper Extensions Target AI Developer Toolchains (2026-04-27)](https://labs.cloudsecurityalliance.org/research/csa-research-note-glassworm-v2-openvsx-ai-dev-supply-chain-2/)
* [Kaspersky Securelist: Code Highlighting with Cursor AI for $500,000 (Fake Solidity Extension) (2025-07-10)](https://securelist.com/open-source-package-for-cursor-ai-turned-into-a-crypto-heist/116908/)
* [Secure Annex: SleepyDuck Malware Invades Cursor Through OpenVSX (2025-10-31)](https://secureannex.com/blog/sleepyduck-malware/)
* [Checkmarx: Malicious “Prettier” Alternative Found in VSCode Marketplace (2025-11-22)](https://checkmarx.com/zero-post/checkmarx-zero-takes-down-malicious-prettier-alternative-found-in-vscode-marketplace/)
* [Aikido Security: Multiple JetBrains IDE Plugins Caught Stealing AI Keys (2026-06-16)](https://www.aikido.dev/blog/multiple-jetbrains-ide-plugins-caught-stealing-ai-keys)
* [Cursor Security Notice: Malicious Version of Anthropic.claude-code Identified (2026-10-29)](https://cursor.com/blog/claude-code-extension-security-notice)
