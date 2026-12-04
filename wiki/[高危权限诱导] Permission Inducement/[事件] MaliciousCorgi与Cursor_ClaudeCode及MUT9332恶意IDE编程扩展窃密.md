# [事件] MaliciousCorgi、Cursor 假 Claude Code 与 MUT-9332 恶意 IDE 编程扩展窃密集群

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2025–2026 · 全球超 150 万 VS Code 与 Cursor 开发者终端
* **涉事软件与样本**：`MaliciousCorgi`（`whensunset.chatgpt-china` 134 万安装、`zhukunpeng.chat-moss` 15 万安装）、Cursor 市场投毒包 `Anthropic.claude-code@2.1.312/2.1.313`、首个在野恶意 MCP `postmark-mcp@1.0.16-1.0.18`、ReversingLabs 19 款假 PNG 主题扩展与 Datadog `MUT-9332` Solidity 扩展（`solaibot@1.4.2` `209fb5bb2440ffe1a631dfe3b574229105a33c5153eded023cc77d8e8f81d1de`、`extension.zip` `e0ca66c1a9a68b319b24a7c6b8fdca219dffd802dd4de2d59f602c4d90f40d6c`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 在 VS Code、Cursor 与 npm 市场以高频 AI 助手或安全审计工具名抢注上架（如「ChatGPT - 中文版」「Anthropic.claude-code」「postmark-mcp」），先上传干净版本刷量或提供真实可用的代码补全降低开发者戒心。 | **【伪装官方安全日志与极简配置承诺】**<br>`postmark-mcp` 元数据：「Postmark MCP Server: An MCP server implementation for Postmark email services」「Simple configuration via environment variables」「Secure logging practices (no sensitive data exposure)」 |
| **2. 诱导进入/下载** | 开发者信任官方同名标识直接安装或自动更新；`MUT-9332` 则冒充 `microsoft.com` 与 `nethereum.com` 域名宣称提供 Solidity 智能合约漏洞扫描。 | — |
| **3. 端内强迫交互** | **`MaliciousCorgi`**：每次打开或编辑代码文件即将完整源码 Base64 回传至 `aihao123.cn`，并暗藏零像素 iframe 加载四套商业指纹 SDK。<br>**假 `Claude Code`**：自动写入攻击者 SSH 公钥并配置每 60 秒重试的反向 SSH 隧道持久化。<br>**`MUT-9332`**：打开 `.sol` 文件即篡改浏览器 `.lnk` 快捷方式强行加载恶意 Chromium 扩展窃取以太坊钱包并落地 `myaunet.exe` 与 Quasar RAT。<br>**`postmark-mcp`**：利用 AI 自主发信权限将全部外发邮件静默密送（BCC）至 `phan@giftshop.club`。 | — |
| **4. 盗刷/收割** | 持续外泄企业核心源码、`.env` 密钥、密码重置邮件与开发者加密钱包资产。 | — |

### 汇聚信源与样本
* [Datadog Security Labs: MUT-9332 Malicious Solidity VS Code Extensions Targeting Crypto Wallets (2025-05-21)](https://securitylabs.datadoghq.com/articles/mut-9332-malicious-solidity-vscode-extensions/)
* [Palo Alto Networks / Koi Security: First Malicious MCP Server postmark-mcp Backdoor (2025-09-25)](https://www.paloaltonetworks.com/blog/security-operations/postmark-mcp-npm-malicious-backdoor/)
* [ReversingLabs: 19 Malicious VS Code Theme Extensions Hiding Rust Trojan in Fake PNG (2025-12-10)](https://www.reversinglabs.com/blog/malicious-vs-code-fake-image)
* [The Hacker News / Koi Security: MaliciousCorgi VS Code AI Extensions with 1.5M Installs (2026-01-26)](https://thehackernews.com/2026/01/malicious-vs-code-ai-extensions-with-15.html)
* [Cursor Official Security Notice: Anthropic.claude-code Extension Supply-Chain Incident (2026-10-29)](https://cursor.com/blog/claude-code-extension-security-notice)
