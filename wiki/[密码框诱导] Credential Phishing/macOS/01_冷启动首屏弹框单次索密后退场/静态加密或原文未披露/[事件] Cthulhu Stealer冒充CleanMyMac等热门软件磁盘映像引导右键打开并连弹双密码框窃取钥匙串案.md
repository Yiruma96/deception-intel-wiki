# [事件] Cthulhu Stealer冒充CleanMyMac等热门软件磁盘映像引导右键打开并连弹双密码框窃取钥匙串案

* **攻击类型**：macOS 窃密即服务木马（MaaS）/ 热门软件磁盘映像（DMG）伪装与连续系统及加密钱包密码弹窗诱导
* **活跃时间与地区**：2023 年底开始在地下黑产市场推广，二进制时间戳显示主要活跃于 2024 年前几个月（Cado Security / Darktrace 于 2024 年 8 月 22 日公开披露；后因运营方涉嫌拖欠分成与退场跑路被黑产市场永久封禁） · 全球 macOS 用户 · 以 500 美元/月向关联分发者出租
* **涉事软件与样本**：
  * **恶意家族与运营团伙**：`Cthulhu Stealer`（Go 语言编写，未签名 `Not signed`、去符号 `Stripped`，支持 `x86_64` 与 `arm64` 多架构 Mach-O 二进制；由 "Cthulhu Team" 及账号 "Cthulhu" / `Balaclavv` 通过 Telegram 与两家地下恶意软件市场运营）
  * **伪装软件与涉案 DMG 样本**：冒充 CleanMyMac、Grand Theft Auto IV（报告指出疑似 VI 之笔误）、Adobe GenP；涉案 DMG 及 SHA-256：
    * `Launch.dmg`（`6483094f7784c424891644a85d5535688c8969666e16a194d397dc66779b0b12`）
    * `GTAIV_EarlyAccess_MACOS_Release.dmg`（`e3f1e91de8af95cd56ec95737669c3512f90cecbc6696579ae2be349e30327a7`）
    * `AdobeGenP.dmg`（`f79b7cbc653696af0dbd867c0a5d47698bcfc05f63b665ad48018d2610b7e97b`）
    * `Setup2024.dmg`（`de33b7fb6f3d77101f81822c58540c87bd7323896913130268b9ce24f8c61e24`）
    * `CleanMyMac.dmg`（`96f80fef3323e5bc0ce067cd7a93b9739174e29f786b09357125550a033b0288`）
    * YARA 规则标注二进制 MD5：`897384f9a792674b969388891653bb58`
  * **C2 与网络基础设施**：`http://89.208.103.185:4000`、`89[.]208.103.185`、`89[.]208.103.185:4000/autocheckbytes`、`89[.]208.103.185:4000/notification_archive`；使用 `ipinfo.io` 查询受害者 IP 详情
  * **调用组件与窃取范围**：调用 `osascript` 与 `Chainbreak`（Keychain 导出工具）；窃取 Keychain 密码、SafeStorage 密码、浏览器 Cookie（含 Firefox Cookies）、Chrome 扩展钱包、MetaMask、Coinbase Wallet、Wasabi Wallet、Daedalus Wallet、Electrum Wallet、Atomic Wallet、Binance Wallet（原文拼作 Binanace Wallet）、Harmony Wallet、Enjin Wallet、Hoo Wallet、Dapper Wallet、Coinomi Wallet、Trust Wallet、Telegram Tdata 账号信息、Minecraft 用户信息及 Battle.net 游戏、缓存与日志数据

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：热门软件磁盘映像伪装与分发

* **行为序列与强迫交互**：
  1. 运营方将 Go 语言编写的 Cthulhu Stealer 出租给关联分发者（每名分发者自行负责传播投递）。
  2. 分发者将未签名的双架构（`x86_64` 与 `arm64`）恶意二进制打包进 Apple 磁盘映像（DMG），伪装成 CleanMyMac、Adobe GenP、GTA 游戏抢先版或通用安装程序（`CleanMyMac.dmg`、`AdobeGenP.dmg`、`GTAIV_EarlyAccess_MACOS_Release.dmg`、`Setup2024.dmg`、`Launch.dmg`）诱骗 macOS 用户下载。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 恶意 DMG 文件名与伪装主题直接冒充 CleanMyMac、Grand Theft Auto IV（报告指出疑似 VI 之笔误）及 Adobe GenP 等常见软件或激活工具，利用知名软件安装包外观诱使目标下载。

#### 阶段 2：挂载 DMG 并提示用户打开软件

* **行为序列与强迫交互**：
  1. 受害者双击下载的 `.dmg` 文件将其挂载为磁盘映像卷，窗口中同时捆绑对应系统架构的恶意二进制文件。
  2. 磁盘映像挂载后界面向用户展示打开操作提示，诱导用户主动触发并执行其中的未签名程序。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 报告指出，用户挂载 DMG 磁盘映像后，界面会提示用户打开其中伪装为正版应用的软件（"Once the user mounts the dmg, the user is prompted to open the software."）。

#### 阶段 3：调用 `osascript` 连环弹出系统密码与 MetaMask 密码框

* **行为序列与强迫交互**：
  1. 用户打开恶意文件后，程序立即调用 macOS 命令行工具 `osascript`（用于执行 AppleScript 与 JavaScript）弹出第一个伪造密码输入对话框，索要受害者的 macOS 本机账户密码。
  2. 受害者输入本机密码后，恶意程序紧接着弹出第二个 `osascript` 提示框，要求用户输入 MetaMask 加密钱包密码。
  3. 报告对比指出，Cthulhu Stealer 使用 `osascript` 弹窗索密的逻辑与 Atomic Stealer 高度相似，甚至连弹窗文本中的拼写错误都保持一致，推测其开发者基于 Atomic Stealer 代码修改而成。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 报告指出，程序启动后利用 `osascript` 先向用户弹出系统密码输入框索要账户密码，随后弹出第二个提示框专门索要用户的 MetaMask 钱包密码（"a second prompt requests the user's MetaMask password"），其提示文本沿用了与 Atomic Stealer 相同的拼写错误。

#### 阶段 4：钥匙串导出、系统指纹采集与打包外传

* **行为序列与强迫交互**：
  1. 获取输入密码后，恶意程序在 `/Users/Shared/NW` 下创建暂存目录并将窃取凭据写入文本文件，同时借助 `Chainbreak` 工具转储 macOS Keychain 钥匙串密码并保存至 `Keychain.txt`。
  2. 主函数调用多个 `Checker` 函数检查目标应用的安装目录（通常位于 `Library/Application Support/[file store]`），将浏览器 Cookie、Chrome 扩展钱包、十余款桌面加密钱包、Telegram Tdata、Minecraft 及 Battle.net 数据转储至 `/Users/Shared/NW` 下的对应文本文件。
  3. 程序访问 `ipinfo.io` 解析受害者 IP 归属详情，并收集系统名称、操作系统版本及软硬件信息写入 `Userinfo.txt`。
  4. 恶意程序将上述窃密产物打包为 `/Users/Shared/NW/[CountryCode]Cthulhu_Mac_OS_[date]_[time].zip`，回传至 C2 服务器 `89[.]208.103.185:4000` 并向运营方推送新日志到达告警。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---


![阶段 2 实景（报告原图）：伪装 GTA IV 的 DMG 安装引导界面与伪造 System Preferences 密码弹窗](../../../../assets/report_screenshots/p1_perm/thehackernews-com-365c8504e8_4c98d1eb.png)

### 真实样本静态逆向与代码对抗特征

* **二进制属性与路径痕迹**：
  * 语言与架构：Go 语言编译，未签名（Not signed）、已剥离符号表（Stripped），含 `x86_64`（Mach-O 魔数 `CF FA ED FE 07 00 00 01 ...`）与 `arm64`（Mach-O 魔数 `CF FA ED FE 0C 00 00 01 ...`）双架构。
  * 硬编码构建与暂存路径：`/Users/admin/Desktop/adwans/Builder/6987368329/generated_script.go`、`/Users/Shared/NW`、图标资源 `ic.png`。
  * 外传压缩包标识头：`@====)>>>>>>>>> CTHULHU STEALER - BOT <<<<<<<<<(====@\n`。
* **关键函数与 YARA 检测规则（引自 Cado Security / Darktrace 报告）**：
  * 关键 Go 函数名：`copyKeychainFile`、`grabberA1`、`grabberA2`、`decodeIPInfo`、`battlenetChecker`、`binanceChecker`、`daedalusChecker`、`CCopyFFolderContents`、`electrumChecker`。

```yara
rule MacoOS_CthulhuStealer {
meta:
 Description = "Detects Cthulhu MacOS Stealer Binary"
 author = "Cado Security"
 date = "14/08/2024"
 md5 = "897384f9a792674b969388891653bb58"
strings:
 $mach_o_x86_64 = {CF FA ED FE 07 00 00 01 00 00 00 00 00 00 00 00}
 $mach_o_arm64 = {CF FA ED FE 0C 00 00 01 00 00 00 00 00 00 00 00}
 $c2 = "http://89.208.103.185:4000"
 $path1 = "/Users/Shared/NW" fullword
 $path2 = "/Users/admin/Desktop/adwans/Builder/6987368329/generated_script.go" fullword
 $path3 = "ic.png" fullword
 $zip = "@====)>>>>>>>>> CTHULHU STEALER - BOT <<<<<<<<<(====@\n" fullword
 $func1 = "copyKeychainFile"
 $func2 = "grabberA1"
 $func3 = "grabberA2"
 $func4 = "decodeIPInfo"
 $func5 = "battlenetChecker"
 $func6 = "binanceChecker"
 $func7 = "daedalusChecker"
 $func8 = "CCopyFFolderContents"
 $func9 = "electrumChecker"
condition:
 ($mach_o_x86_64 or $mach_o_arm64) and (any of ($func*) or any of ($path*) or $c2 or $zip)
}
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [From the Depths: Analyzing the Cthulhu Stealer Malware for macOS](https://www.darktrace.com/blog/from-the-depths-analyzing-the-cthulhu-stealer-malware-for-macos)
* [New macOS Malware "Cthulhu Stealer" Targets Apple Users' Data - The Hacker News](https://thehackernews.com/2024/08/new-macos-malware-cthulhu-stealer.html)
