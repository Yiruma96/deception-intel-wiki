# [事件] Old National Bank发布RatHat AI辅助安卓木马预警（2026-10）：无障碍实时AI控屏与触控轨迹还原PIN图案链

* **攻击类型**：高危权限诱导与自适应银行木马（借恶意广告、短信钓鱼及假冒应用商店侧载 APK，诱导授予 Android 无障碍权限，结合仿冒金融覆盖界面、触控轨迹还原及远端 AI 实时控屏实施金融凭据窃密与欺诈操作）
* **活跃时间与地区**：2026 年 9 月（Zimperium 首次检出并披露）至 2026 年 10 月 14 日（Old National Bank 发布面向客户的专项安全预警） · 面向北美零售银行及全球 Android 移动端用户（Zimperium 将该威胁归因于中国境内的威胁行为体） · 原文未披露具体感染数量或涉案金额统计
* **涉事软件与样本**：
  * **恶意家族**：`RatHat`（AI-assisted Android banking malware）
  * **分发起点**：恶意广告（malicious advertisements）、短信钓鱼（text message phishing）、欺诈性网站与非官方应用商店（illegitimate app stores）
  * **仿冒目标**：合法零售银行与移动支付应用登录界面
  * **高危权限与敏感开关**：Android 无障碍权限（`accessibility permissions`）；预警同时指出需重点防范异常诱导开启开发者选项（Developer Options）或无线调试（Wireless Debugging）的操作请求
  * **包名与哈希**：原始银行预警未公开具体样本包名、C2 域名或 SHA-256/MD5 哈希

---

### 攻击链路完整还原

#### 阶段 1：恶意广告、短信钓鱼与非官方商店引流侧载

* **行为序列与强迫交互**：
  1. 攻击者通过恶意广告、短信钓鱼链接或欺诈性网页接触潜在受害者，诱导其绕过官方 Google Play Store 渠道。
  2. 受害者被引导至非官方应用商店或陌生页面下载并侧载安装携带 `RatHat` 载荷的恶意 APK 安装包。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导授予 Android 无障碍权限及调试类高危设置

* **行为序列与强迫交互**：
  1. 恶意应用在设备端完成安装并启动后，引导受害者进入系统设置授予特殊的 Android 无障碍权限（accessibility permissions），借此获得操控合法设备功能与深入访问系统的能力。
  2. 在相关安全处置指引中，机构亦特别提醒警惕要求开启设备开发者选项（Developer Options）或无线调试（Wireless Debugging）的异常诱导步骤。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：仿冒银行界面钓鱼与触控轨迹还原解锁凭据

* **行为序列与强迫交互**：
  1. 获得高危权限后，`RatHat` 在端侧部署高度逼真的仿冒登录界面，伪装为合法银行与移动支付应用，诱骗受害者输入金融账户登录凭据。
  2. 与此同时，木马持续监测屏幕触控活动（monitor touch activity），以此重建用户的设备 PIN 码、登录密码及九宫格锁屏解锁图案（screen-unlock patterns）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：服务端 AI 实时自适应控屏与抗常规卸载存活

* **行为序列与强迫交互**：
  1. `RatHat` 将社会工程、无障碍权限滥用与远端服务端 AI 实时决策融合为单一自动化流水线：与逻辑写死在本地的传统固定脚本木马不同，其通过服务端 AI 实时理解并智能导航操控设备界面，从而在面对不同 UI 布局时保持高度自适应并显著增加安全软件检测难度。
  2. 该木马具备抗普通卸载的持久化驻留机制，能够逃避常规应用移除操作；一旦确认感染，安全专家建议必须执行彻底的设备恢复出厂设置（complete factory reset），并使用另一台受信任设备修改关键密码及联系发卡行止损。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [New AI-assisted malware being used to compromise bank info on Android phones: How to protect yourself - Old National Bank](https://www.oldnational.com/resources/insights/new-ai-assisted-malware-being-used-to-compromise-bank-info-on-android-phones-how-to-protect-yourself)
