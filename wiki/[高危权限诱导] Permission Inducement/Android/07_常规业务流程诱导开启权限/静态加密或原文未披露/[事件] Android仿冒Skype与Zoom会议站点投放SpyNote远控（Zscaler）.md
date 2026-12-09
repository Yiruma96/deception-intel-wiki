# [事件] Android仿冒Skype与Zoom会议站点投放SpyNote远控（Zscaler）

* **攻击类型**：品牌仿冒钓鱼分发与多平台远控木马投递 · 高仿视频会议落地页精准分流投递 Android **SpyNote RAT** 与 Windows **DCRat / NjRAT**
* **活跃时间与地区**：2023 年 12 月初起持续至 2024 年 1 月底及之后（2024 年 3 月 5 日由 Zscaler ThreatLabz 公开披露） · 面向俄语用户群体（所有仿冒钓鱼网站页面均采用**俄语**编写） · 单台共享主机 IP 同时托管全部仿冒站点，覆盖 Skype、Google Meet、Zoom 三大主流会议品牌
* **涉事软件与样本**：
  * **仿冒品牌与钓鱼域名 / URL**：
    * 仿冒 Skype（2023 年 12 月初）：`join-skype[.]info`
    * 仿冒 Google Meet（2023 年 12 月底）：`online-cloudmeeting[.]pro/gry-ucdu-fhc/`
    * 仿冒 Zoom（2024 年 1 月底）：`us06webzoomus[.]pro/l/62202342233720Yzhkb3dHQXczZG1XS1Z3Sk9kenpkZz09/`
  * **Android 恶意家族与载荷文件名**：**SpyNote RAT** —— `Skype.apk`、`meet.apk`、`Zoom02.apk`
  * **Windows 恶意家族与载荷文件名**：**DCRat**（`Win32.Backdoor.DCRat`）与 **NjRAT**（`Win32.Backdoor.NjRat`）—— `Skype8.exe`、`updateZoom20243001bit.bat`、`ZoomDirectUpdate.exe`（含 Eziriz .NET Reactor 加壳的 DCRat 的 WinRAR 自解压归档）、开放目录中的 `driver.exe` 与 `meet.exe`（位于 `gry-ucdu-fhc.zip` 内，为 NjRAT）
  * **关联官方跳转（非目标平台）**：iOS 端点击 Apple App Store 按钮重定向至正版 `https://go.skype.com/skype.download.for.phone.iphone`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：搭建俄语高仿线上会议域名与逼真参会落地页

* **行为序列与强迫交互**：
  1. 自 2023 年 12 月初起，攻击者租用共享 Web 主机，在同一个 IP 地址上批量搭建高仿 Skype、Google Meet 与 Zoom 官方界面的俄语钓鱼网站，且域名刻意模仿官方域名形态。
  2. 2023 年 12 月初率先上线仿冒 Skype 站点 `join-skype[.]info`，伪装为官方 Skype 客户端下载页面。
  3. 2023 年 12 月底部署仿冒 Google Meet 站点 `online-cloudmeeting[.]pro/gry-ucdu-fhc/`，其子路径 `gry-ucdu-fhc` 严格模仿真实 Google Meet 邀请码格式（`[a-z]{3}-[a-z]{4}-[a-z]{3}`）。
  4. 2024 年 1 月底进一步上线仿冒 Zoom 站点 `us06webzoomus[.]pro/l/62202342233720Yzhkb3dHQXczZG1XS1Z3Sk9kenpkZz09/`，路径长度与编码格式均高度模拟真实 Zoom 会议 ID 链接。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 全部仿冒网站均以俄语呈现，页面视觉与域名高度仿冒 Skype、Google Meet 与 Zoom 官方入会及客户端下载界面，并构造与真实会议 ID 规则一致的子路径（如 `gry-ucdu-fhc` 与 `62202342233720Yzhkb3dHQXczZG1XS1Z3Sk9kenpkZz09`），借用户点击会议链接急于参会的场景诱导下载对应系统的假冒客户端。（报告正文未以文本转录页面内的具体俄语按钮或提示原文。）

#### 阶段 2：按访问终端平台精准分流投递恶意 APK 与 BAT 下载器

* **行为序列与强迫交互**：
  1. 受害者访问上述任意仿冒会议网页后，页面提供面向不同终端的下载按钮，并按平台实施差异化投放：
  2. **Android 端路径**：点击网页上的 **Google Play / Android** 按钮时，站点并不跳转 Google Play 商店，而是直接触发恶意 APK 下载——仿冒 Skype 页面指向 `Skype.apk`，仿冒 Google Meet 页面指向 `meet.apk`，仿冒 Zoom 页面指向 `Zoom02.apk`，其载荷均为 Android 远控木马 **SpyNote RAT**。
  3. **Windows 端路径**：点击 **Windows** 按钮时，仿冒 Skype 页面指向 `Skype8.exe`；仿冒 Google Meet 与 Zoom 页面则下载批处理脚本（如 `updateZoom20243001bit.bat`），运行后静默拉取并执行最终载荷 `ZoomDirectUpdate.exe`（经 Eziriz .NET Reactor 加壳保护的 DCRat）。此外，仿冒 Google Meet 与 Zoom 站点的开放目录中还存放有用于其他活动的 `driver.exe` 及压缩包 `gry-ucdu-fhc.zip`（内含 `meet.exe`），经分析为 NjRAT。
  4. **iOS 端路径**：点击 `join-skype[.]info` 上的 Apple App Store 按钮会跳转至官方链接 `https://go.skype.com/skype.download.for.phone.iphone`，表明该团伙未针对 iOS 用户投递恶意载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体文本话术。

#### 阶段 3：诱导侧载安装伪装应用并完成提权与持久化驻留

* **行为序列与强迫交互**：
  1. 在 Android 端，受害者将浏览器直接下载的 `meet.apk`、`Zoom02.apk` 或 `Skype.apk` 侧载安装至手机。
  2. 结合 Zscaler ThreatLabz 给出的 MITRE ATT&CK Mobile 矩阵画像，该 SpyNote RAT 样本通过伪装合法应用（`T1444: Masquerade as Legitimate Application`）欺骗用户信任。
  3. 应用运行后触发权限提升控制机制滥用（`T1626/001: Abuse Elevation Control Mechanism`），并注册广播接收器实现事件触发持久化执行（`T1624: Event Triggered Execution: Broadcast Receivers`、`T1546/008`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体文本话术。

#### 阶段 4：全面窃取本地通讯录、短信、录音与定位信息

* **行为序列与强迫交互**：
  1. Android 端的 SpyNote RAT 完成提权与驻留后，依据 Zscaler 披露的 Mobile ATT&CK 收集行为，持续对受害设备实施本地系统数据窃取（`T1533: Data from Local System`）、音频录制（`T1429: Audio Capture`）、地理位置追踪（`T1430: Location Tracking`）以及通讯录与短信内容窃取（`T1636: Contact and SMS data`）。
  2. 在同期受感染的 Windows 端，DCRat 与 NjRAT 通过 PowerShell/脚本执行、注册表 Run 键持久化、反混淆/加壳规避，持续实施键盘记录（`T1056`）、浏览器/密码库凭据窃取（`T1555`）、剪贴板与音视频/屏幕捕获，并经加密及非标准端口回连 C2 实施远程控制甚至网络拒绝服务与关机重启操作（`T1498`、`T1529`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体文本话术。

---

### 真实样本静态逆向与代码对抗特征

* **仿冒站点与载荷映射关系**：
  * `join-skype[.]info`（2023-12 初）：Windows -> `Skype8.exe`；Google Play -> `Skype.apk`；App Store -> `https://go.skype.com/skype.download.for.phone.iphone`（正版跳转）。
  * `online-cloudmeeting[.]pro/gry-ucdu-fhc/`（2023-12 底）：Windows -> `updateZoom20243001bit.bat` -> `ZoomDirectUpdate.exe`（WinRAR 归档，内含 Eziriz .NET Reactor 加壳的 DCRat）；Android -> `meet.apk`（SpyNote RAT）。
  * `us06webzoomus[.]pro/l/62202342233720Yzhkb3dHQXczZG1XS1Z3Sk9kenpkZz09/`（2024-01 底）：Windows -> `.bat` 下载器 -> DCRat；Google Play -> `Zoom02.apk`（SpyNote RAT）。
  * **开放目录暴露遗留载荷**：`driver.exe` 与 `gry-ucdu-fhc.zip`（内含 `meet.exe`），均属 **NjRAT**（Zscaler 检测名 `Win32.Backdoor.NjRat`，DCRat 检测名 `Win32.Backdoor.DCRat`）。
* **MITRE ATT&CK Mobile 矩阵特征（Android 侧 SpyNote RAT）**：
  * **Persistence / Privilege Escalation**：`T1624`（Broadcast Receivers）、`T1444`（Masquerade as Legitimate Application）、`T1626/001`（Abuse Elevation Control Mechanism）、`T1546/008`（Event Triggered Execution）。
  * **Collection**：`T1533`（Data from Local System）、`T1429`（Audio Capture）、`T1430`（Location Tracking）、`T1636`（Contact and SMS data）。
* **MITRE ATT&CK Enterprise 矩阵特征（Windows 侧 DCRat / NjRAT）**：
  * **Execution / Persistence**：`T1064`、`T1059.001`（PowerShell）、`T1547.001`（Registry Run Keys）。
  * **Defense Evasion**：`T1140`、`T1027`、`T1027.002`（Software Packing）、`T1070.004`（File Deletion）、`T1036`（Masquerading）。
  * **Credential Access / Collection / C2 / Impact**：`T1056`、`T1555`、`T1123`、`T1115`、`T1113`、`T1125`、`T1219`、`T1573`、`T1571`、`T1095`、`T1071`、`T1498`、`T1529`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Zscaler ThreatLabz (2024-03-05) — RATs Distributed Through Skype, Zoom, & Google Meet Lures](https://www.zscaler.com/blogs/security-research/android-and-windows-rats-distributed-online-meeting-lures)
