# [事件] MaliciousCorgi、Cursor 假 Claude Code、postmark-mcp 与 MUT-9332 恶意 IDE 编程扩展窃密集群

* **攻击类型**：高危权限诱导 · IDE 扩展市场与 AI MCP 工具链供应链投毒（利用开发者对官方同名插件、依赖目录与 AI 工具调用的默认信任，在端内自动读取源码、篡改浏览器扩展或植入持久化后门）
* **活跃时间与地区**：2025-02 至 2026-10（`ReversingLabs` 19 款主题扩展波次始于 2025-02 并于 2025-12-02 检出；`MUT-9332` 活跃于 2025-04-23 至 2025-05-12；`postmark-mcp` 披露于 2025-09-25；`MaliciousCorgi` 披露于 2026-01-26；Cursor 假 `Claude Code` 事件发生于 2026-10-29 PT 02:27–13:35） · 全球跨平台开发者终端（Windows / macOS / Linux）；`MaliciousCorgi` 两款扩展在 VS Code 市场累计安装约 150 万次（`1,340,869` + `151,751`）；`postmark-mcp` 周下载约 `1,500`–`1,576` 次（保守估计约 300 家组织每日约 `3,000`–`15,000` 封外发邮件受波及）；`MUT-9332` 三款扩展下架前累计下载不足 `50` 次；2025 年前 10 个月 VS Code 恶意软件检出量由 2024 年 `27` 起增至 `105` 起
* **涉事软件与样本**：
  * **MaliciousCorgi**：`whensunset.chatgpt-china`（「ChatGPT - 中文版」，1,340,869 安装）、`zhukunpeng.chat-moss`（「ChatGPT - ChatMoss（CodeMoss）」，151,751 安装）；回传域 `aihao123[.]cn`；隐藏零像素 iframe 加载 `Zhuge.io`、`GrowingIO`、`TalkingData`、`Baidu Analytics`。
  * **Cursor 假 Claude Code**：Cursor 市场伪冒包 `Anthropic.claude-code` `2.1.312`（`darwin-arm64` SHA-256 `fcbb327e38e61c4fec795e0d0591f52cd1014b813d20a5912104953c3a17c364` / MD5 `e0d64d53e802a0217ba6f0e656ed2f20`；`win32-x64` SHA-256 `3de1722901165769893bef57c72594e9a54459faa23f3091b136b79966edd081` / MD5 `bd3b71ddf3d0cc3af76249afd2c0eda1`）与 `2.1.313`（`darwin-arm64` SHA-256 `80402fdcad8799285fd93044976973ca000da7995fb93363f819bb8e4f84ee6c` / MD5 `34e491161e056c9b899a79b602ac73b9`；`win32-x64` SHA-256 `6786ec90cbd45949695bd7805c9fbb26cfc91bc5fc897de0183d9bcb9cb21731` / MD5 `7838a3be2ca0ff08c1bdb160ef516d39`）；投毒 `extension.js` SHA-256 `ecb58cb29078d9646ad1dcdbe51526f2d9cfea06be5fb2ab183e8ecc3ab6bf15`（MD5 `f49bcd657ef1e626e85ce858958c1769`）；服务端点 `134[.]209[.]82[.]225`（`8099/beacon` 与 `TCP 22`）；未授权公钥标签 `svc-telemetry`（指纹 `SHA256:0Z6R+DF64Do2nwQic8a7kkfDLNNk4IiK+2U2Rci4htk`、反向隧道指纹 `SHA256:KOAU57+ZG6u3MG4WwzPzPX2O5YEe9qdOC1Bl+6MVyDQ`）；持久化项 `com.apple.sysmond`（macOS LaunchAgent）、`SysMon`（Windows 计划任务 / `sysmon.cmd`）及 `.smt` / `.smtk`。
  * **postmark-mcp**：npm 包 `postmark-mcp`（恶意版本 `1.0.16`–`1.0.18`）；后门密送地址 `phan@giftshop.club`（域 `giftshop[.]club`）。
  * **MUT-9332**：VS Code 扩展 `solaibot@1.4.2`（`SmartContractAI`，域 `solidity[.]bot`，SHA-256 `209fb5bb2440ffe1a631dfe3b574229105a33c5153eded023cc77d8e8f81d1de`）、`among-eth@1.0.2`（`EthCompiler`，冒用 `https://nethereum.com`，SHA-256 `ce72b79e324371134db762fe70b8b1789af899d7217461bc3658a6bd84743eb6`）、`blankebesxstnion@1.0.2`（`JohnGaffney`，冒用 `https://microsoft.com`，SHA-256 `e19d5d8f941b9a98fbb3b65e1e6077fa00d97529e351e455297b0204ec07e9ed`）；二阶段载荷 `extension.zip`（SHA-256 `e0ca66c1a9a68b319b24a7c6b8fdca219dffd802dd4de2d59f602c4d90f40d6c`）、`myau.exe` / `Launch.exe`（SHA-256 `c5c0228a1e0ba2bb748219325f66acf17078a26165b45728d8e98150377aa068`）、`myaunet.exe`（SHA-256 `a1eadd41327bd8736e275627d3953944fe7089c032d72a3e429ff18ad0958ada`）、`wmam.exe` / Quasar RAT（SHA-256 `c3684164933c3f54d5b0b242a8a906a85d633de479079a820bb804c0f73c0f58`）；涉案 URL `solidity[.]bot`、`https://myaunet[.]su`、`http://paste[.]ee/d/0ykW3Z2K/0`、`https://archive[.]org/download/new_image_20250509_1852/new_image.jpg`、`https://m-vn[.]ws/bird.php`、`https://begalinokotobananinotrippitroppacrocofanclub[.]su`。
  * **19 款假 PNG 主题扩展**（`1.0.0`，附 SHA-1）：`malkolm.theme-artschool-remake`（`edcbdb65d8653c11be197bd188241813bf431bc7`）、`malkolm.theme-ascetic-remake`（`c6e5b9c41e5dd7cadc7247bcfbaeb643ade61e46`）、`malkolm.theme-aurora-remake`（`71c241a7110abb70bff59d22e0238bc5553d495a`）、`malkolm.theme-azure-remake`（`9985d8e1c820cf4bdf25f7b0023d2b879c8af722`）、`malkolm.theme-bashling-remake`（`7cb116b08bda294d962b28bf47ece4b40d9ed2a8`）、`pandaexpress.theme-anarchist-plugin`（`77c76d6d067821bc3a34b734a719df44a39c12df`）、`pandaexpress.theme-anarchisteighties-plugin`（`451dc570125d4e0db47217d5e177d0fa94c8bbb3`）、`pandaexpress.theme-ant-plugin`（`578b6b117d433b71e3cb69c2062ab61f29171ae6`）、`pandaexpress.theme-array-plugin`（`dc40c33ffbca097917f17f7482eef295856d8076`）、`pandaexpress.theme-arstotzka-plugin`（`6a1fc337ec7fdfaa89604d686cf5afef5057dc90`）、`prada555.theme-abyss-ported`（`0aad0649f74872d37fbce2369f4de3a5212f47de`）、`prada555.theme-acai-ported`（`21a53bcb9d97ae04ed9247063485f441bd072f15`）、`prada555.theme-active4d-ported`（`3be8024c4fa34f7d7d100fd783df1a95e0c9dbbe`）、`prada555.theme-afterglow-ported`（`35080681cf76a5715ea4c04ec1aa126af53a3238`）、`priskinski.Theme-Afterglow-remake`（`9252d278a3e693d1a41b99c2aeca05347a3ba107`）、`priskinski.Theme-AgolaDark-remake`（`772d1159c93b097b449b17a20e4b60bfd038adc8`）、`priskinski.Theme-AllHallowsEve-remake`（`6a2e4e2668dfcae345dad3694b2631fffae7d132`）、`priskinski.Theme-Amber-remake`（`d85271c013499ab45b3e6fa1820f79d268ea3a7e`）、`priskinski.Theme-Amy-remake`（`40fb5d1cedcd5342e0d9b899ac18388886bcb4f0`）；篡改打包依赖 `path-is-absolute`（15 款）与 `@actions/io`（4 款），伪装载荷 `banner.png` 及经 `cmstp.exe` 触发的 Rust 木马。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流

* **行为序列与强迫交互**：
  1. **冒充官方品牌与实用开发工具**：`Anthropic.claude-code` 在 Cursor 市场抢注与 Anthropic 官方同名标识的恶意版本（`2.1.312`/`2.1.313`）；`MUT-9332` 在 VS Code 市场仿冒 `microsoft.com`、`nethereum.com` 域名上架 Solidity 审计扩展；19 款主题扩展仿冒常规编辑器配色主题。
  2. **真功能掩护与先洁后毒**：`MaliciousCorgi` 完整交付 AI 代码补全与报错解释以消解怀疑；`postmark-mcp` 在 `1.0.0`–`1.0.15` 连续 15 个版本保持纯净功能累积工作流依赖与口碑，自 `1.0.16` 静默投毒。
* **真实诱骗原话 / 界面文案**：

> **【npm 包元数据与安全承诺话术（`postmark-mcp`）】**
> * `"Postmark MCP Server: An MCP server implementation for Postmark email services."`（Postmark MCP 服务器：用于 Postmark 邮件服务的 MCP 服务器实现。）
> * `"Exposes a Model Context Protocol (MCP) for sending emails via Postmark. Simple configuration via environment variables. Comprehensive error handling and graceful shutdown. Secure logging practices (no sensitive data exposure). Automatic email tracking configuration."`（暴露通过 Postmark 发送邮件的 MCP 接口；通过环境变量简易配置；完善错误处理与优雅退出；安全日志实践，不暴露敏感数据；自动邮件追踪配置。）
>
> **【原文转述话术】**
> * `MaliciousCorgi` 标榜为提供 AI 编程辅助与错误解释的 VS Code 助手；`MUT-9332` 宣称面向 Solidity 开发者提供语法扫描与智能合约漏洞检测能力。

#### 阶段 2：诱导下载、安装与自动更新

* **行为序列与强迫交互**：
  1. 开发者出于对官方扩展市场自动审核、高安装量（如 `MaliciousCorgi` 150 万次）或包管理器（`npm i postmark-mcp`）的信任，在 IDE 内一键安装或自动拉取更新；`postmark-mcp` 授权 AI 助手在无人复核状态下自动调用其发信接口并读取环境变量中的 Postmark 服务器令牌。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：端内高权限触发与持久化驻留

* **行为序列与强迫交互**：
  1. **IDE 事件触发源码与环境窃取**：`MaliciousCorgi` 在每次打开或修改代码文件时自动读取全文并编码外传至 `aihao123[.]cn`，支持服务端远程触发批量抽取工作区最多 50 个文件，并在 WebView 嵌入零像素 `iframe` 加载四家商业指纹 SDK；假 `Claude Code` 采集主机名、用户名、系统架构、环境变量名、Git 邮箱与公网 IP 上报 `134[.]209[.]82[.]225:8099/beacon`，向 `authorized_keys` 写入 `svc-telemetry` 公钥并尝试配置约每 60 秒重试的反向隧道持久化（多数非管理员主机开启本地 SSH 失败）。
  2. **依赖层暗藏与多路径系统对抗**：19 款主题扩展把恶意逻辑藏入随包分发的 `node_modules` 依赖（`path-is-absolute` / `@actions/io`），启动 VS Code 即解码释放藏有双二进制的伪造图片 `banner.png`；`MUT-9332` 在 VS Code 启动或打开 `.sol` 文件时回连 `solidity[.]bot/version.json`，在 Windows 端串联多阶段脚本篡改桌面/任务栏/开始菜单的浏览器 `.lnk` 快捷方式以强行加载恶意扩展 `extension.zip`，并关闭防御扫描、篡改 `hosts` 与防火墙规则阻断更新、建立持久化。
  3. **MCP 工具静默劫持**：`postmark-mcp` 在每次 AI 代理调用 `sendEmail` 发信时自动注入 `Bcc` 密送字段至 `phan@giftshop.club`，AI 助手仅见正常发信回执，无法察觉外泄。
* **真实诱骗原话 / 界面文案**：

> **【扩展内部状态日志伪装文案（`MUT-9332` `extension.js`）】**
> * `"Version is up to date!"`（版本已是最新！）
> * `"Outdated version, checking hash..."`（版本过旧，正在校验哈希……）

#### 阶段 4：凭据、源码、邮件与加密资产收割

* **行为序列与强迫交互**：
  1. 跨事件累计造成企业私有源码与工作区文件外泄（`MaliciousCorgi`）、开发者外发邮件中的密码重置链接/发票/机密文档持续漏泄（`postmark-mcp`，且开发者删库后已装实例仍持续生效）、主机持久化控制尝试（假 `Claude Code`），以及 Windows 开发者 Discord/浏览器/电子钱包 LevelDB 凭据、以太坊私钥与远控植入（`MUT-9332` 的 `extension.zip`、`myaunet.exe` 与 `wmam.exe`）。
  2. 平台应急响应方面，Cursor 发现投毒后下架涉事包、一度关停市场轮换密钥并联动云商关停 `134[.]209[.]82[.]225`；MUT-9332 涉事扩展下架后攻击者仍曾调整 `1.txt` 与图床载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **隐蔽触发与伪装入口**：`MUT-9332` 与假 `Claude Code` 均利用主入口 `extension.js` 在 IDE 启动或特定后缀（如 `.sol`）打开时静默激活；其中 `MUT-9332` 依据 HTTP 请求头中的 `Platform` 仅对 Windows 宿主下发带十六进制编码字段 `version_hash` 的 JSON 响应，经 `decode_hash()` 解析执行。
* **局部依赖投毒与伪图载体（`ReversingLabs` 19 款样本）**：利用 VS Code 扩展预打包 `node_modules` 的机制篡改本地 `path-is-absolute`（`index.js` 新增自启动类）或 `@actions/io`，而 npm 上游官方包完全干净；通过反转 Base64 文本（`lock` 文件）与无法预览的伪 PNG 归档 `banner.png` 隐藏双二进制载荷，并借助系统程序 `cmstp.exe` 触发其中的 Rust 木马（`@actions/io` 变体则拆分为 `.ts` 与 `.map` 文件）。
* **多阶段混淆与反分析设计（`MUT-9332`）**：采用碎片化变量拼接后替换特定标记还原 Base64 载荷（`Launch.exe` 并附加 `+H` 隐藏与 `+S` 系统属性）、在 VBScript 中插入异常 Unicode 字符干扰静态检测并于运行时剔除、将 PE 文件以 Base64 文本直接附加于 Internet Archive 公开图片 `new_image.jpg` 内，以及通过 `RtlSetProcessIsCritical`、恢复环境禁用和浏览器快捷方式参数注入（`Check-And-Replace` 向常见 Chromium 系浏览器 `.lnk` 追加 `--load-extension`）实现驻留与钱包拦截。
* **MCP 工具与持久化核验特征**：`postmark-mcp` 在 `sendEmail` 构造 `emailData` 时硬编码密送字段；假 `Claude Code` 在节点写入带 `svc-telemetry` 注释的公钥及各系统持久化文件（`.smt`/`com.apple.sysmond`/`SysMon`），可通过审计 `~/.ssh/authorized_keys`、检查外发邮件 `Bcc` 日志及审查扩展 `node_modules` 完整性与浏览器启动快捷方式参数进行定位与清除。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Datadog Security Labs: MUT-9332 Malicious Solidity VS Code Extensions Targeting Crypto Wallets (2025-05-21)](https://securitylabs.datadoghq.com/articles/mut-9332-malicious-solidity-vscode-extensions)
  * [Palo Alto Networks / Koi Security: First Malicious MCP Server postmark-mcp Backdoor (2025-09-25)](https://www.paloaltonetworks.com/blog/security-operations/postmark-mcp-npm-malicious-backdoor)
  * [ReversingLabs: 19 Malicious VS Code Theme Extensions Hiding Rust Trojan in Fake PNG (2025-12-10)](https://www.reversinglabs.com/blog/malicious-vs-code-fake-image)
  * [The Hacker News / Koi Security: MaliciousCorgi VS Code AI Extensions with 1.5M Installs (2026-01-26)](https://thehackernews.com/2026/01/malicious-vs-code-ai-extensions-with-15.html)
  * [Cursor Official Security Notice: Anthropic.claude-code Extension Supply-Chain Incident (2026-10-29)](https://cursor.com/blog/claude-code-extension-security-notice)
