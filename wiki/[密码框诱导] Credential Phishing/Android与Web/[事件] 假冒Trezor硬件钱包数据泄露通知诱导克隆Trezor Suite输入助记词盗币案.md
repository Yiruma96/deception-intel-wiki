# [事件] 假冒 Trezor 硬件钱包数据泄露通知诱导克隆 Trezor Suite 输入助记词盗币案

* **攻击类型**：密码框诱导（第三方邮件/工单系统失陷定向钓鱼 + Punycode 同形字域名 + 开源客户端克隆木马诱骗输入 12–24 词助记词）
* **活跃时间与地区**：
  * **2022 年 4 月 3 日波次（MailChimp 营销列表失陷）**：全球 Trezor 硬件钱包用户（钓鱼邮件谎称涉及 **106,856** 名客户数据泄露）
  * **2024 年 1 月 17–20 日波次（第三方客服工单门户失陷）**：全球曾自 2021 年 12 月起联系过 Trezor 客服的客户，潜在波及 **66,000** 名联系人（含试用讨论平台 **8** 名用户），攻击者已直接向其中 **41** 名用户发送索要助记词的钓鱼邮件（Trezor 官方一小时内预警该 41 名用户，本次工单泄露中未确认助记词外泄与资金损失）
  * **2025–2026 年在野 macOS 木马化延续实样**：MacSync 家族伪造 `Trezor Suite` 硬件钱包桌面载荷持续活跃
* **涉事软件与样本**：
  * **伪装软件与官方网站**：Trezor Suite 桌面客户端与官方门户 `trezor[.]io`（正版 Windows 签名证书为 `"Satoshi Labs, s.r.o."`）
  * **钓鱼域名与恶意安装包**：Punycode 同形异义字钓鱼域 `suite.xn--trzor-o51b[.]com`（视觉伪装为 `suite.trezor.com`）、`http://trezorwallet[.]org/`、`trezor[.]us`、`http://suite.trezoriovpjcahpzkrewelclulmszwbqpzmzgub37gbcjlvluxtruqad[.]onion/`（Tor 暗网站点）；Windows 假安装包 `Trezor-Suite-22.4.0-win-x64.exe`（签发证书为 `"Neodym Oy"`，SHA-256 `bfb45d952f8849153e41475adaf57ac886ffd794991c1c39339ff97e5fd2129a`）
  * **关联本地实样（1 份已归档）**：`3dafc00c3c65b1abe74a9933c3ff94455fee4e982e16f4378748997664facb6c`（macOS Universal Fat Mach-O，139,120 B，Ad-Hoc 伪造 `signing_id = io.trezor.TrezorSuite`，内嵌 C2 `hxxps://jmpbowl[.]space/trezor/start/a754c9073f856dcf16d203da41a9418b8f09dfa8e2e54592009b01bc9610d4df`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：入侵第三方邮件/工单平台并定向群发数据泄露通知

* **行为序列与强迫交互**：
  1. **2022 年 4 月 MailChimp 内部人员入侵波次**：攻击者（据 MailChimp 事后向 Trezor 确认系针对加密货币企业的“内部人员”事件）控制 Trezor 托管于 MailChimp 的官方订阅邮件通道，向大量 Trezor 硬件钱包用户群发伪造安全事件通知，谎称公司发生涉及 106,856 名客户的数据泄露且尚无法评估波及范围，并嵌入收件人真实邮箱地址以增强可信度。
  2. **2024 年 1 月第三方客服工单门户入侵波次**：2024 年 1 月 17 日 20:20 CET，攻击者未授权访问 Trezor 使用的第三方客服工单门户（暴露自 2021 年 12 月以来联系过客服的最多 66,000 名用户的姓名/昵称与邮箱），并直接向其中 41 名用户发送邮件索取恢复助记词（Recovery Seed）敏感信息。

* **真实诱骗原话 / 界面文案**：

> **【伪造数据泄露通知邮件原话（2022-04 BleepingComputer 披露）】**
> * `"We regret to inform you that Trezor has experienced a security incident involving data belonging to 106,856 of our customers, and that the wallet associated with your e-email address [email here] is within those affected by the breach."`（“我们遗憾地通知您，Trezor 发生了一起涉及 106,856 名客户数据的安全事件，且与您的电子邮箱地址 [收件人邮箱] 关联的钱包也在受本次泄露影响之列。”）
> * `"Download Latest Version"`（邮件内行动按钮：“下载最新版本”，谎称需下载新版 Trezor Suite 为硬件钱包设置新 PIN 码）
>
> **【原文转述话术（2024-01 Trezor 官方安全通报）】**
> * 2024 年 1 月工单门户事件中，恶意行为者直接向 41 名用户发送电子邮件，索取与其恢复助记词相关的敏感信息。

#### 阶段 2：Punycode 同形字高仿站点引流与克隆版客户端下载

* **行为序列与强迫交互**：
  1. **同形异义字域名欺骗**：受害者点击邮件中的 `'Download Latest Version'` 按钮后，跳转至基于 Punycode 编码的高仿站点 `suite.xn--trzor-o51b[.]com`（浏览器地址栏视觉呈现为接近 `suite.trezor.com` 的重音/西里尔字符变体，另有 `trezorwallet[.]org`、`trezor[.]us` 及 `.onion` 站点配合分发），而 Trezor 唯一官方网站为 `trezor.io`。
  2. **下载第三方错误签名或 Ad-Hoc 伪造客户端**：
     * **Windows 端（2022-04）**：钓鱼站点诱导下载 `Trezor-Suite-22.4.0-win-x64.exe`。与正版由 `"Satoshi Labs, s.r.o."` 数字签名不同，恶意安装包携带 `"Neodym Oy"` 签发的数字证书；由于 Trezor Suite 本身开源，攻击者直接基于官方源码魔改打包，界面外观与正版如出一辙，甚至在顶部同样保留了 Trezor 官方的防钓鱼警告横幅以降低受害者戒心。
     * **macOS 端（关联本地实样 `3dafc00c`）**：分发双架构 Universal Fat Mach-O 伪造客户端，代码目录强行将 `signing_id` 填写为官方标识 `io.trezor.TrezorSuite`，但实为无开发者证书链的 Ad-Hoc 临时签名，并集成 `WebKit` 组件对接远程节点 `jmpbowl[.]space`。

* **真实诱骗原话 / 界面文案**：原文未额外摘录假下载页的逐字正文文案；克隆版客户端顶部原封不动保留了 Trezor 官方防钓鱼提示横幅以混淆视听。

#### 阶段 3：连接硬件钱包后弹出高仿助记词输入框套取恢复短语

* **行为序列与强迫交互**：
  1. **设备接入触发虚假助记词校验**：在 2022 年 4 月案件中，受害者运行假冒 Trezor Suite 并插入物理硬件钱包后，应用立即弹出恢复短语录入界面，诱导用户在电脑键盘上手动输入其 12 至 24 个单词的冷钱包恢复助记词（Recovery Phrase / Seed）。
  2. **违背硬件钱包安全边界**：合法 Trezor 硬件钱包的助记词仅在物理设备机身屏幕与按钮上恢复，官方软件或客服永远不会要求用户在电脑应用或网页输入框中键入助记词。

* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（2022-04 BleepingComputer 披露）】**
> * `"once Trezor owners connect their device to the fake Trezor Suite app, it will prompt them to enter their 12 to 24-word recovery phrase, which is sent back to the threat actors."`（“一旦 Trezor 持有者将其设备连接到假冒的 Trezor Suite 应用，应用就会弹窗提示其输入 12 至 24 个单词的恢复助记词，并将其回传给威胁行为者。”）

#### 阶段 4：助记词实时回传与异地导入钱包盗空资产

* **行为序列与强迫交互**：
  1. **明文助记词实时回传**：受害者提交 12–24 词恢复助记词后，恶意客户端即刻将数据发回攻击者控制服务器（在本地实样 `3dafc00c` 中对应携带 64 位十六进制会话标识的端点 `hxxps://jmpbowl[.]space/trezor/start/a754c907...`）。
  2. **异地导入瞬间转移冷钱包资产**：任何掌握完整恢复助记词的人均可脱离物理硬件钱包，直接在自有钱包软件中导入恢复该地址并转移其中全部加密货币资产。

* **真实诱骗原话 / 界面文案**：本阶段以后台数据回传与链上资产转移为主，原文未披露额外面向用户的诱骗话术。

---

### 真实样本静态逆向与代码对抗特征

#### 1. Windows 克隆版客户端签名与哈希对比（BleepingComputer 2022-04）
* 恶意安装包名称：`Trezor-Suite-22.4.0-win-x64.exe`（SHA-256：`bfb45d952f8849153e41475adaf57ac886ffd794991c1c39339ff97e5fd2129a`）
* 签名主体比对：正版软件签名证书为 `"Satoshi Labs, s.r.o."`；恶意魔改版签名证书为 `"Neodym Oy"`。

#### 2. 本地落盘 macOS 实样 `3dafc00c` 静态逆向锚点
* **二进制架构与体量**：139,120 字节 Mach-O Universal Fat（魔数 `cafebabe00000002`，同时包含 `x86_64` 与 `arm64` 双架构，`ncmds=22`、`sym_count=62`）。
* **伪造官方标识的 Ad-Hoc 签名**：`code_sig.signing_id = "io.trezor.TrezorSuite"`，`signed=true` 但 `adhoc=true`、`certs=[]`、`entitlements=[]`，无任何 SatoshiLabs Apple Developer ID 证书链。
* **依赖框架与 ObjC 符号**：链接 `AppKit`、`Cocoa`、`CoreFoundation`、`Foundation`、`WebKit`、`libobjc.A`；符号表包含认证挑战与用户活动处理方法：
```text
webView:didReceiveAuthenticationChallenge:completionHandler:
webView:authenticationChallenge:shouldAllowDeprecatedTLS:
application:didUpdateUserActivity:
```
* **内嵌远控/回传端点**：二进制字符串明文提取出带 64 位十六进制追踪路径的 Trezor 专属通信端点：
```text
https://jmpbowl.space/trezor/start/a754c9073f856dcf16d203da41a9418b8f09dfa8e2e54592009b01bc9610d4df
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Fake Trezor data breach emails used to steal cryptocurrency wallets - BleepingComputer](https://www.bleepingcomputer.com/news/security/fake-trezor-data-breach-emails-used-to-steal-cryptocurrency-wallets/)
  * [Trezor security alert: Stay vigilant against a potential phishing attack - Trezor Blog](https://blog.trezor.io/trezor-security-update-stay-vigilant-against-potential-phishing-attack-bb05015a21f8)
* **真实下载样本**：
  * `3dafc00c3c65b1abe74a9933c3ff94455fee4e982e16f4378748997664facb6c`（[MalwareBazaar](https://bazaar.abuse.ch/sample/3dafc00c3c65b1abe74a9933c3ff94455fee4e982e16f4378748997664facb6c/) · 样本总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/MacSync-TrezorTrojan_3dafc00c3c65_3dafc00c3c65b1abe74a9933c3ff94455fee4e982e16f4378748997664facb6c.zip`；解包：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/MacSync-TrezorTrojan_3dafc00c3c65b1ab.macho`）
