# [事件] Google Play Protect增强型侧载反诈保护落地马来西亚实时阻断浏览器与聊天侧载索取短信OTP敏感权限案

* **攻击类型**：高危权限诱导 · 互联网侧载（Internet-sideloaded apps）投递仿冒工具 APK 并索取读取短信与拦截一次性验证码（OTP）等金融欺诈高敏运行时权限（配合平台侧实时拦截防线披露）
* **活跃时间与地区**：2026年4月14日（于 Google 2026 Online Safety Dialogue 宣布全量上线）· 马来西亚全体 Android 用户（由 Google 联合马来西亚国家网络安全局 NACSA 与国家安全委员会 NSC 及通信部支持推进，呼应马来西亚“Kempen Internet Selamat”全国数字安全行动；同步配套 Google.org 资助 500 万美元的 Scam Ready ASEAN 区域计划，未来两年在马来西亚覆盖超 20 万名民众，并定于 2026 年第三季度上线马来语版“Be Scam Ready”互动防诈游戏）
* **涉事软件与样本**：
  * **高危仿冒侧载样本示例（官方三步拦截图谱展示）**：`WiFi Booster.apk`（35.10 MB，下载列表中伴随 `Homify.apk` 20.94 MB 与 `Melody Maker.apk` 88.17 MB 作为对照应用出现）
  * **高危权限特征**：声明金融欺诈高频滥用的运行时敏感权限，包括读取短信（reading SMSes）与拦截一次性验证码（OTPs）权限
  * **关联平台治理红线**：2026 年 4 月 14 日起要求在 Google 平台投放金融服务广告的广告主须先经马来西亚国家银行（Bank Negara Malaysia）或马来西亚证券委员会（Securities Commission Malaysia）等监管机构核验；2027 年前马来西亚所有经认证的 Android 设备上的应用均须来自已验证开发者（Android Developer Verification）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：互联网侧载渠道投递与下载落地

* **行为序列与强迫交互**：
  1. 涉诈团伙绕过 Google Play 官方商店审核机制，通过 Web 浏览器、即时通讯聊天应用（messaging apps）或本地文件管理器（file managers）等互联网侧载入口向马来西亚 Android 用户投递恶意 APK 安装包。
  2. 以 Google 官方三步拦截演示图谱为例，用户在设备本地下载管理列表（`Downloads`）中获取到伪装为网络提速工具的安装包 `WiFi Booster.apk`（体积 35.10 MB）。
* **真实诱骗原话 / 界面文案**：

> **【涉诈侧载安装包伪装名称】**
> * `"WiFi Booster.apk"`（直译：WiFi 增强器安装包，以常见实用工具名义掩饰恶意载荷）

#### 阶段 2：诱导点击安装并触发高敏金融欺诈权限请求

* **行为序列与强迫交互**：
  1. 用户在下载列表中点击 `WiFi Booster.apk` 尝试安装，系统随即弹出常规安装确认弹窗（提示 `"Do you want to install this app?"`，提供 `Cancel` 与 `Install` 按钮）等待用户确认。
  2. 该侧载 APK 在安装包清单中声明了金融欺诈高度关联的敏感运行时权限（如读取用户短信或拦截一次性验证码 OTP），试图在安装完成后窃取银行/支付认证凭据并实施身份盗窃或金融盗刷。
* **真实诱骗原话 / 界面文案**：

> **【安装确认界面中展示的伪装应用名】**
> * `"WiFi Booster"`（直译：WiFi 增强器——利用常见网络工具名称伪装，配合安装确认弹窗诱导用户点击安装）

#### 阶段 3：Google Play Protect 实时权限核查与自动阻断拦截

* **行为序列与强迫交互**：
  1. 当用户点击确认安装来自 Web 浏览器、即时通讯软件或文件管理器的互联网侧载应用时，Google Play Protect 增强型反诈保护（Enhanced Fraud Protection）在安装阶段实时扫描该 APK 声明的权限列表（Real-time inspection）。
  2. 一旦检出目标 APK 请求读取短信或拦截 OTP 等常被金融诈骗分子滥用的敏感运行时权限，系统立即自动硬阻断安装流程（Automatic block）。
  3. 界面随即弹出 Google Play Protect 阻断警告弹窗（标题 `"App blocked by Play Protect"`），向用户明确提示 `"This app can request access to sensitive data. This can increase the risk of identity theft or financial fraud."`（该应用可能会请求访问敏感数据，从而增加身份盗窃或金融欺诈的风险），仅提供 `"Got it"` 与 `"How Play Protect works"` 选项，切断后续端内窃密链条。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（本阶段由系统安全组件接管并完成硬阻断）。

![阶段 3 实景（报告原图）：Android 下载管理器中出现 WiFi Booster.apk、系统弹出安装确认框及 Google Play Protect 实时拦截高危侧载弹窗的三步界面序列](../../../../assets/report_screenshots/p1_perm/blog-google-937472d9a4_bb8b7707.png)

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Google launches enhanced protection in Google Play Protect to better protect Android mobile users from scams - Google Blog Malaysia](https://blog.google/intl/en-my/company-news/technology/google-launches-enhanced-protection-in-google)
