# Phorion macOS ClickFix 终端粘贴无隔离属性绕过 Gatekeeper 与 osascript 假密码框剖析

- **追踪批次**：`Hop 213B`（v8.3.5）
- **涉及地区**：全球（macOS 桌面终端）
- **披露/更新时间**：2026-01-01
- **所属子类**：`M3/M4（Terminal 写入免 quarantine 标志绕过 Gatekeeper + osascript 假密码框）`（macOS）
- **§0 准入自检**：通过（具备明确 App/界面诱骗或端侧授权边界突破环节、完整四阶段交互链及端侧四层检测落地）

## 1. 机制与诱骗面综述

Phorion 针对 macOS ClickFix 粘贴攻击的技术剖析，精准拆解了该手法在 2025–2026 年全面取代传统假 DMG 成为 macOS 窃密主流入口的底层机制：攻击者以伪造 CAPTCHA 人机验证、常见报错“一键修复”或单行安装器为诱饵，诱导用户将命令复制并粘贴至 Terminal 运行。由于载荷是由 Apple 合法签名的命令行工具（`curl`、`bash`）在终端内直接写入磁盘，落盘文件**天然不携带 `com.apple.quarantine` 隔离扩展属性**，从而彻底跳过下载提示、Gatekeeper 检查与 Apple 公证校验；脚本随即通过 `osascript` 弹出高仿系统密码框骗取开机口令并拉起最终窃密载荷。

## 2. 端侧四阶段交互链

1. 【阶段1·假 CAPTCHA/一键修复页诱骗复制命令】受害者访问钓鱼页或投毒搜索结果，页面弹出伪造人机验证或错误修复框，诱导点击“复制命令”并按步骤打开 macOS 终端（Terminal）。
2. 【阶段2·Apple 签名终端工具执行免隔离落盘】用户在 Terminal 粘贴并回车后，由 Apple 官方签名的 `curl` 与 `bash` 下载并运行远程脚本，写入本地的文件因非浏览器下载而不带 `com.apple.quarantine` 标志。
3. 【阶段3·零 Gatekeeper 拦截 + osascript 假密码框】绕过 Gatekeeper 签名与公证检查后，脚本立即调用 `osascript` 弹出伪造系统管理员密码框诱骗用户输入 macOS 登录密码。
4. 【阶段4·拉起二阶段窃密与钥匙串收割】凭捕获的口令与无阻执行环境下载并启动最终窃密二进制，窃取钥匙串、浏览器凭据与加密钱包。

## 3. 核心要点提炼

- 一针见血地指出了 macOS 安全模型在“浏览器下载（强制打 `quarantine` 标志）vs 终端 `curl` 写入（无 `quarantine` 标志）”之间的结构性落差。
- 整个首跳执行链完全借由 Apple 签名原生工具（`Terminal`、`curl`、`bash`、`osascript`）完成，无任何未签名二进制落地即已突破 Gatekeeper 并捕获密码。
- 防御重心必须前移至浏览器剪贴板劫持检测、终端粘贴远程管道命令拦截以及 `osascript` 非系统密码框实时阻断。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（静态/安装前置风控）**：在浏览器安全插件与终端策略层拦截网页自动向剪贴板写入含 `curl`/`base64`/`bash`/`osascript` 的一键复制脚本；对企业非研发岗位限制 Terminal 随意执行远程管道脚本。
- **HSDR（端侧运行时行为审计）**：基于 ESF 关联检测 `Terminal`/`zsh` 启动 `curl` 管道传入 `bash`/`sh`，紧随 `osascript` 弹出隐藏输入密码对话框及从 `/tmp` 执行新写入 Mach-O 的四步特征链。
- **page-tagger（界面与话术语义识别）**：精准识别“打开 Spotlight/Terminal → 按 Command+V 粘贴 → 按回车完成验证/修复”的典型 macOS ClickFix 图文诱导模板。
- **3B Agent（端侧交互拦截与实时提示）**：3B Agent 在检测到用户刚从浏览器复制包含远程下载与 `bash`/`osascript` 的命令并粘贴至 Terminal 时，立即阻断回车执行并弹出白话诈骗警示。

## 5. 一手验证来源

- [Phorion — What Is ClickFix? How Paste Attacks Work on macOS and How to Stop Them](https://phorion.io/threats/clickfix/)（收录日期：2026-12-08）
