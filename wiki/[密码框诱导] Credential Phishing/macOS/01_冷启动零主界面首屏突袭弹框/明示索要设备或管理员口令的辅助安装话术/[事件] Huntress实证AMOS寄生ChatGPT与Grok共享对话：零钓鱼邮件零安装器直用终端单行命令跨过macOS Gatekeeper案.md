# [事件] Huntress实证AMOS寄生ChatGPT与Grok共享对话：零钓鱼邮件零安装器直用终端单行命令跨过macOS Gatekeeper案

* **攻击类型**：高危权限诱导 · AI 共享对话 SEO 投毒与零安装器终端指令诱骗
* **活跃时间与地区**：2025 年 12 月（2025-12-05 应急分诊确认） · 地区未披露 · 1 起实网终端感染案例（并在多个 Mac 磁盘清理检索词的 Google 顶部结果中复现出跨平台投毒链路）
* **涉事软件与样本**：寄生合法平台 `chatgpt.com`（ChatGPT 共享对话）、`grok.com`（Grok 共享对话）；伪装/覆写应用 `/Applications` 下的 `Ledger Wallet.app` 与 `Trezor Suite`（临时签名木马版）；恶意家族 `Atomic macOS Stealer (AMOS)`；首阶段下载脚本 URL `hxxps://putuartana[.]com/cleangpt`（另有 2 个在用交付 URL）；Gate IP `45.94.47[.]205`；C2 IP `45.94.47[.]186`；`botUrl` `hxxps://wbehub[.]org`；钱包助记词外传域名 `hxxps://sanchang[.]org`；样本路径与 SHA-256：`update`（首阶段载荷，`340c48d5a0c32c9295ca5e60e4af9671c2139a2b488994763abe6449ddfc32aa`、`68017DF4A49E315E49B6E0D134B9C30BAE8ECE82CF9DE045D5F56550D5F59FE1`）、`.helper`（`/Users/$USER/.helper` 临时签名 Mach-O，`ab60bb9c33ccf3f2f9553447babb902cdd9a85abce743c97ad02cbc1506bf9eb`）、`.agent`（AppleScript 守护脚本，`e1ca6181898b497728a14a5271ce0d5d05629ea4e80bb745c91f1ae648eb5e11`）、`com.finder.helper.plist`（LaunchDaemon，`276db4f1dd88e514f18649c5472559aed0b2599aa1f1d3f26bd9bc51d1c62166`），以及本地隐藏凭据/标识文件 `.pass`、`.username`、`.id` 与外传归档 `/tmp/out.zip`。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：搜索引擎投毒与 AI 共享对话入口引流

* **行为序列与强迫交互**：
  1. 攻击者预先在合法 AI 平台 `ChatGPT` 与 `Grok` 构造“macOS 磁盘空间清理教程”对话并生成公开共享链接，结合 SEO 投毒将其推升至 Google 搜索结果前列（Huntress 在 `"Clear disk space on macOS"`、`"how to clear data on iMac"`、`"clear system data on iMac"`、`"free up storage on Mac"` 等常见排障查询词下均复现了该投毒结果）。
  2. 受害者因日常磁盘空间不足发起检索，点击排在页面最上方、托管于 `chatgpt.com` 的真实共享对话链接。
* **真实诱骗原话 / 界面文案**：

> **【Google 搜索结果展示的恶意 AI 共享对话标题】**
> * `"How to delete system data on Mac - How to clear storage on Mac?"`（如何在 Mac 上删除系统数据——如何清理 Mac 存储空间？）
> * `"How to clear storage on Mac? - Guide Clear Space - Clear space safely."`（如何清理 Mac 存储空间？——空间清理指南——安全清理空间。）

#### 阶段 2：借 AI 权威界面消除戒心并绕过 Gatekeeper

* **行为序列与强迫交互**：
  1. 受害者进入托管于官方域名下的共享对话页面，看到编号步骤、Emoji 提示、语法高亮代码块与温和安全承诺（Grok 页面排版与话术高度一致，仅内嵌的 Base64 编码载荷地址不同）。
  2. 受害者直接复制页面中的单行系统清理命令粘贴至 macOS `Terminal` 执行；因 Gatekeeper 不审查终端直接输入的内联 Shell 指令且无软件安装包落地，全程未弹出任何安全拦截或警告框。
* **真实诱骗原话 / 界面文案**：

> **【AI 共享对话中的安全承诺与引导文案】**
> * `"safely removes"`（安全移除）
> * `"does not touch your personal data"`（不会触碰您的个人数据）
> * `"does not modify system settings"`（不会修改系统设置）
>
> **【原文转述话术】**
> * 对话内容模仿主流 AI 助手的分步排障口吻，将携带 Base64 编码恶意脚本地址的单行终端指令包装为无需担忧的“安全系统清理”维护命令。

#### 阶段 3：假口令弹窗静默校验与木马化钱包替换

* **行为序列与强迫交互**：
  1. 单行命令解码后从 `hxxps://putuartana[.]com/cleangpt` 拉取 `update` 加载脚本，弹出缺乏 macOS 原生认证样式的提示框索要 `"System Password"`。
  2. 脚本在后台通过目录服务校验口令有效性并将密码写入隐藏点文件用于提权，完成反虚拟机检查后在用户主目录落盘临时签名的原生 Mach-O 载荷 `.helper`，同时探测 `/Applications` 目录下是否存在 `Ledger Wallet.app` 与 `Trezor Suite`，若存在则覆写替换为带临时签名的木马化应用包。
* **真实诱骗原话 / 界面文案**：

> **【恶意脚本伪造的系统口令弹窗标签】**
> * `"System Password"`（系统密码）
>
> **【原文转述话术】**
> * 被替换的木马化 `Ledger Wallet` 与 `Trezor Suite` 会在运行时提示用户：出于安全原因需要重新输入钱包助记词（seed phrase），并在后台将助记词外传至攻击者控制域名 `sanchang[.]org`。

#### 阶段 4：GUI 上下文守护持久化与凭证钱包全量窃取

* **行为序列与强迫交互**：
  1. 攻击者部署系统启动守护项 `/Library/LaunchDaemons/com.finder.helper.plist` 定时调用 AppleScript 守护脚本 `.agent`，持续检测当前图形会话登录用户并以该用户上下文拉起或重启 `.helper`，确保载荷始终驻留在已解锁的用户 GUI 会话中。
  2. AMOS 载荷持续搜刮 Apple Keychain（应用口令、Wi-Fi 凭证与证书）、主流浏览器数据库（保存密码、Cookie、自动填充与会话令牌）、各类加密货币钱包（Electrum、Exodus、MetaMask、Ledger Live、Coinbase Wallet 等）及本地敏感文件，归档至 `/tmp/out.zip` 后外泄至 C2。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **零安装器入口与 Gatekeeper 盲区利用**：攻击链全程不投递 `.dmg` 或 `.pkg` 安装包，而是借高权重 AI 共享域名引导用户手动在终端粘贴执行 Base64 编码单行脚本，彻底规避下载隔离标志（quarantine）与 Gatekeeper 签名校验。
* **静默口令验证与隐藏点文件隐匿**：载荷利用 macOS 目录服务认证接口在无界面提示下核验用户输入密码的有效性，借助以 `.` 开头的隐藏文件（`.pass`、`.username`、`.id`、`.helper`、`.agent`）躲避 Finder 默认视图与常规目录列表排查，并通过硬件信息查询执行反虚拟化探测。
* **GUI 会话保活持久化机制**：不同于单纯的系统后台驻留，攻击者通过 `LaunchDaemon` 结合图形控制台状态轮询在当前桌面用户上下文中持续拉起 `.helper`，使其能够直接继承已解锁的钥匙串和浏览器会话数据而无需二次弹窗。
* **防御与检测要点**：针对该类无文件/低特征交付链，应在端侧重点审计非系统原生进程触发的口令采集框、脚本中异常调用 `dscl` 静默认证、管道非交互式 `sudo` 提权、硬件环境探测查询以及用户主目录内隐藏 Mach-O 可执行文件创建行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [AMOS Stealer Exploits AI Trust: Zero-Installer Malware Delivered Through ChatGPT & Grok Bypassing macOS Gatekeeper - Huntress](https://www.huntress.com/blog/amos-stealer-chatgpt-grok-ai-trust)
* [Decrypting AMOS (Atomic macOS Stealer) - HPE Threat Labs](https://community.hpe.com/t5/hpe-threat-labs/decrypting-amos-atomic-macos-stealer/ba-p/7271795)
