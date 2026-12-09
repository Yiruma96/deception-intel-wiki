# [事件] RatOn木马借虚假安装页诱开无障碍并结合NFC中继与勒索锁屏盗转

* **攻击类型**：金融欺诈 / 移动银行木马与复合端侧诱骗（仿冒商店落地页投递 Dropper + WebView 诱开无障碍/设备管理器 + 假勒索锁屏覆盖层 + 自动化转账 ATS + NFC 中继盗刷 + 加密钱包助记词窃取）
* **活跃时间与地区**：样本最早编译于 **2025 年 7 月 5 日**，最新样本编译于 **2025 年 8 月 29 日**，ThreatFabric 于 **2025 年 9 月 9 日** 公开披露（Broadcom 于 9 月 10 日跟进通报） · 中欧（**捷克、斯洛伐克**，目标钱包同时适配英语、俄语、捷克语、斯洛伐克语） · 原文未披露具体感染数量与涉案金额，但证实该团伙持续开发新恶意软件至少两个月，部分关联样本在 VirusTotal 上仅触发极少检测
* **涉事软件与样本**：
  * **攻击团伙与恶意家族**：`NFSkate`（亦关联群聊代号 `RAT-ON`）研发的 `RatOn`（Symantec 检测名 `Android.Reputation.2`）及三阶段关联载荷 `NFSkate`（NFC 中继木马）
  * **伪装应用与开发者名义**：仿冒 Google Play 安装页伪装为 `TikTok 18+ - Opravdu krátká videa`（开发者栏伪装为 `TikTok 18+ Pte. Ltd.`）
  * **受攻击目标应用与包名**：捷克银行应用 `George Česko`（自动转账 ATS 目标）；加密货币钱包 `MetaMask`（`io.metamask`）、`Trust`（`com.wallet.crypto.trustapp`）、`Blockchain.com`（`piuk.blockchain.android`）、`Phantom`（`app.phantom`）
  * **C2 与钓鱼分发域名**：`marvelcore[.]top`、`evillab[.]world`、`www-core[.]top`、`tiktok18[.]world`（成人主题含 `TikTok18+` 域名直接托管 Dropper）
  * **高危权限与接口**：未知来源应用安装权限（Install from unknown sources）、无障碍服务权限（Accessibility Service）、设备管理器权限（Device Admin）、读写联系人权限、修改系统设置权限（用于修改铃声）、屏幕录制/投屏权限（Screen-casting）及 `WebView` JS 桥接接口（`window.Android.installApk()`、`askAccessibility`）
  * **关联样本 SHA-256 哈希**：
    * `bf82609c55304c468996244d3ecc16348d9bea0891482ca724ffefcfaded8b66`
    * `bba15ecc8404698530761a122d3f03310b5e775f2e1552b645135fefd27e625c`
    * `98c711801e9b89b4d0b4fb6c6fc5e8310ef3da226c7ac7261f04505384cd488a`
    * `98e09a8f01980d11177549eea9598ffd573e1be355a05ef7d31b85c6be9a38ce`
    * `bbc7f2b5c17f90e4c054bc525d85cb96a791a9fe8c8295894fac50a9722fc908`
    * `ec3b852ffbede9fa4a5402bb0242df4955660b8b67ae3d21a12cd25ad40b3bb2`
    * `13f4b05abe78f7a5714f32ecddc9b5b463803c62cd8355f493b42af8cb4fa9db`
    * `01f746d75be3e744f78ad6a9f908bf6fc42b951caf58feb62a0369ffbc5ad836`
    * `ce2b382ab6633a6bafee6f002c0ea94ab747cf4c98670fad437e5c5ca387a082`
    * `6bce8f9c3ff27ba6348595898ef898262f853789cdbe96c5fa8a147c0f3b42b9`
    * `979d0331041d33d4af469f7daf7c5c5d268d1de0c231bdf7994229f00ad7a6a0`
    * `49c29e87ba849a6afc82eb8a494d94123ebd70d04c43aebbe9f79d2572c2fecc`
    * `98cb893449ec52efe5b77286a66394f5627b070b7ec3bed715f14bc1b79c87db`
    * `ccb725738cded7e2380355a899475dcdd0fae29f77d8998b43cc1bb1bb600494`
    * `7867e5c24f2ac72f3762c3acd31ffa0a931aac2377a4e6554a20963987dcedee`
    * `9a52126de022ea4d2fa065fbf368a8a08296f524d172e02e24ccf61f49eb7ad9`
    * `15734c54d25341317a2f58bbc3c9ed3f8efa73af50fb5feb1ef46b6c3e02cab9`
    * `ea23506d4e1dd97b01b52d41e4f474f2dffa096b279f4e982073cad3e90f0bae`
    * `3578222693be106eac90343c12f06454b6de6e19a50d31ae5105218c36514bbd`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒成人短视频商店页引流与 Dropper 投放

* **行为序列与强迫交互**：
  1. 攻击者注册带有 `TikTok18+` 字样的成人主题钓鱼域名（如 `tiktok18[.]world`），页面面向捷克语和斯洛伐克语受众，在网页上高仿 Google Play 应用详情页布局。
  2. 仿冒页面展示“TikTok 18+”图标、虚假评分（`3.7 ★`、`66,8 mil. recenzí`）、安装包大小（`25 MB`）与虚假开发者名义 `TikTok 18+ Pte. Ltd.`，诱导受害者点击蓝色 `Instalovat`（安装）按钮，直接从网页侧载下载第一阶段 Dropper APK。
* **真实诱骗原话 / 界面文案**：

> **【仿冒商店应用详情页文案（捷克语）】**
> * `"TikTok 18+ - Opravdu krátká videa"`（TikTok 18+ —— 真正短的视频）
> * `"Opravili jsme pár chyb a aktualizovali funkce, abychom zlepšili tvou zkušenost při používání TikToku. Bezpečnost začíná pochopením toho, jak vývojáři shromažďují a sdílejí vaše data. Postupy ochrany soukromí a zabezpečení dat se mohou lišit podle způsobu používání, oblasti a věku. Tyto informace poskytl vývojář a může je průběžně aktualizovat."`（我们修复了一些错误并更新了功能，以改善你使用 TikTok 的体验。安全始于了解开发者如何收集和分享你的数据。隐私保护和数据安全措施可能因使用方式、地区和年龄而异。以上信息由开发者提供并可能持续更新。）

![阶段 1 实景（报告原图）：仿冒 Google Play 的 TikTok 18+ 捷克语钓鱼安装页面](../../../../assets/report_screenshots/p3_ff/www-threatfabric-com-2dad976aa0_8ab97e08.png)

#### 阶段 2：第三方安装器绕过系统限制并释放二阶段载荷

* **行为序列与强迫交互**：
  1. Dropper 被设计为第三方软件安装器，启动后首先向受害者请求「安装未知来源应用」权限，借此绕过 Android 系统对直接侧载应用滥用无障碍服务的受限设置（Restricted Settings）保护。
  2. 一旦获得安装其他应用的权限，Dropper 加载内置硬编码 URL 的 WebView，向页面导出 `window.Android.installApk` 接口，并以「应用版本过时、需要更新」为由展示安装/更新按钮。
  3. 受害者点击按钮后，网页 JavaScript 触发 `window.Android.installApk()`，在系统安装会话中从 Dropper 的 `assets` 目录释放并安装第二阶段 RatOn 主载荷 APK；安装完成后 Dropper 按硬编码包名与 Activity 启动主载荷（后续也可接收 `finish` 指令停止 Dropper 并跳转至 `google.com` 等正常网页掩护）。
* **真实诱骗原话 / 界面文案**：

> **【Dropper 内置 WebView 强制更新诱导文案（捷克语）】**
> * `"Aktualizace aplikace"`（应用更新）
> * `"Tato verze aplikace je zastaralá, prosíme o aktualizaci aplikace"`（此应用版本已过时，请更新应用）

![阶段 2 实景（报告原图）：Dropper WebView 内展示应用更新诱导文案并调用 window.Android.installApk() 的前端代码](../../../../assets/report_screenshots/p3_ff/www-threatfabric-com-2dad976aa0_ba26919d.png)

#### 阶段 3：WebView 诱骗开启无障碍、设备管理器与自动吞权

* **行为序列与强迫交互**：
  1. 第二阶段 RatOn 主载荷启动后，立即索取两项核心高危权限：**无障碍服务（Accessibility Service）**与**设备管理器（Device Admin）**。
  2. 为诱导开启无障碍权限，RatOn 打开另一个指向路径结尾为 `/access` 的 WebView 页面，页面上的引导按钮调用载荷导出的 `askAccessibility` 函数，诱导受害者在系统设置中授予无障碍权限。
  3. 随后，木马继续请求读写联系人及修改系统设置（用于篡改铃声等）等敏感权限，并直接滥用刚刚获取的无障碍服务权限**自动点击同意**后续所有权限弹窗。
  4. 权限就绪后，RatOn 在后台利用无障碍 API 持续解析当前前台屏幕状态并回传至 C2，同时准备由二阶段释放或从网络下载第三阶段 `NFSkate` APK，将受害者银行卡接入 NFC 中继攻击链路。
* **真实诱骗原话 / 界面文案**：原文未披露 `/access` 引导页的逐字捷克语提示文本，仅确认其通过路径结尾为 `access` 的 WebView 页面按钮触发 `askAccessibility` 诱导开启无障碍服务。

#### 阶段 4：假勒索锁屏覆盖、密码降级与自动转账/钱包洗劫

* **行为序列与强迫交互**：
  1. **覆盖层与假勒索锁屏诱捕 PIN 码**：收到操作员下发的 `block`（URL 加载）或 `overlay`（HTML 片段）命令后，RatOn 通过 WebView 展示服务器下发的多语言覆盖层模板（支持捷克语与英语）。模板伪装成勒索通知（Ransom note），既可用于直接勒索受害者付款，也用于逼迫受害者打开加密货币钱包应用，从而让木马按键记录器截获解锁 PIN 码；此外木马还可通过 `disable_keyguard` 禁用生物识别强制输入锁屏 PIN/密码，或通过 `expire_password` 强制锁屏密码过期以截获新密码。
  2. **银行应用自动化转账（ATS）**：针对捷克银行应用 `George Česko`，操作员先下发 `check_limit` 与 `limit` 指令检查并调高转账限额，随后下发携带收款人姓名、捷克本地收款账号（`Domácí číslo účtu`）、地址与金额 JSON 数据的 `transfer` 指令；RatOn 自动启动银行 App 并依据界面文字或硬编码坐标依次点击 `Nová platba` → `Zadat platbu` → `Nový příjemce` → `Domácí číslo účtu` → `Další` → `Odeslat` → `Ano, pokračovat` → `Zaplatit` → `Hotovo`，并在最后步骤自动输入先前截获的数字 PIN 码完成转账（推测配合捷克本地钱骡网络收款）。
  3. **加密货币钱包助记词窃取**：针对 `MetaMask`（`io.metamask`）、`Trust`（`com.wallet.crypto.trustapp`）、`Blockchain.com`（`piuk.blockchain.android`）与 `Phantom`（`app.phantom`），操作员发送对应命令（支持英语、俄语、捷克语、斯洛伐克语界面），由木马自动打开钱包、填入窃取的 PIN 码/密码、点击进入安全设置并展示恢复助记词（Secret phrases），随即由键盘记录器回传服务器供攻击者在自有设备接管钱包。
  4. **NFC 中继与全控远控**：通过 `nfs` / `nfs_inject` 下发或启动 `NFSkate` 并挂载对应钓鱼 HTML 覆盖层，结合 `screen_live`（实时状态流）、`txt_screen`、`record`（诱开投屏）、`send_sms`、`replace_buffer`（替换剪贴板）、`lock`（设备管理器锁机）等指令实现完全控制。
* **真实诱骗原话 / 界面文案**：原文提及覆盖层模板包含支持捷克语和英语的勒索通知（Ransom note）以逼迫受害者付款或解锁加密钱包，但未摘录勒索信正文文本；针对 `George Česko` 自动化点击的银行界面的捷克语元素原文为：`"Nová platba"`（新付款）、`"Zadat platbu"`（输入付款）、`"Nový příjemce"`（新收款人）、`"Domácí číslo účtu"`（国内账号）、`"Další"`（下一步）、`"Odeslat"`（发送）、`"Ano, pokračovat"`（是，继续）、`"Zaplatit"`（支付）、`"Hotovo"`（完成）。

---

### 真实样本静态逆向与代码对抗特征

* **纯原生重写与多阶段分离对抗**：ThreatFabric 确认 RatOn 完全从零编写，与既有银行木马家族无代码相似性；其将 Dropper（请求未知来源安装权）、RatOn 主控端（无障碍/ATS/钱包劫持/伪勒索覆盖层）与 `NFSkate`（NFC 中继）拆分为三阶段投递，专用于绕过 Android 针对侧载应用限制启用无障碍服务的系统安全策略。
* **WebView-to-Native 桥接与 JS 触发逻辑**：
  * **Dropper 端安装桥接**（基于报告截图还原的 JS 逻辑）：页面渲染更新提示后，按钮 `onClick` 校验 `window.Android && 'function' == typeof window.Android.installApk` 并调用 `window.Android.installApk()`，在原生侧创建安装会话读取 `assets` 内的二阶段 APK 安装，随后按硬编码包名与 Activity 拉起。
  * **主载荷端权限诱导桥接**：打开路径结尾为 `access` 的 WebView 页面，通过按钮触发载荷导出的 `askAccessibility` 接口发起无障碍授权请求。
* **核心 C2 JSON 指令集（按 `command ID` + `properties` 结构下发）**：
  * **状态与远控类**：`screen_live`（持续回传屏幕状态）、`txt_screen`（单次回传当前屏幕文本树）、`display` / `record`（启停及诱导开启投屏）、`touch` / `swipe` / `home` / `back` / `recents` / `power`（模拟点击/滑动/按键/唤醒）、`keypad`（支持 `del` 子命令输入 PIN）、`update_device`（回传已安装应用列表与设备指纹）、`get_name`（读取当前 Google 账号关联姓名）、`finish`（停止 Dropper 并打开 `google.com` 等正常页面）。
  * **系统锁控与欺骗类**：`lock`（设备管理器锁屏）、`expire_password`（强制锁屏密码过期迫使重置并截获）、`disable_keyguard`（强制禁用生物识别改用 PIN/密码解锁）、`screen_lock`（修改息屏超时）、`tint`（调亮/调暗屏幕）、`sound` / `set_sound` / `sound_mode`（下载播放 MP3 或修改系统铃声）、`send_push`（弹出伪造推送通知）、`replace_buffer`（篡改剪贴板文本）、`send_sms`（借助无障碍发送短信）、`add_contact`（写入联系人）。
  * **金融窃密与 NFC 中继类**：`app_inject` / `inject`（更新目标应用与覆盖层配置）、`block` / `overlay` / `block_off`（按 URL 或 HTML 片段启停覆盖层）、`access_tint`（检查并在未授权时拉起悬浮窗授权页）、`transfer` / `check_limit` / `limit`（针对 `George Česko` 查改限额与自动转账）、`metamask` / `trust` / `blockchain` / `phantom`（自动解锁对应钱包并提取助记词）、`nfs` / `nfs_inject`（部署运行 `NFSkate` APK 及对应 HTML 覆盖层）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ThreatFabric: The Rise of RatOn: From NFC heists to remote control and ATS](https://www.threatfabric.com/blogs/the-rise-of-raton-from-nfc-heists-to-remote-control-and-ats)
  * [Broadcom: NFSkate's RatOn Android Banking Trojan](https://www.broadcom.com/support/security-center/protection-bulletin/nfskate-s-raton-android-banking-trojan)
