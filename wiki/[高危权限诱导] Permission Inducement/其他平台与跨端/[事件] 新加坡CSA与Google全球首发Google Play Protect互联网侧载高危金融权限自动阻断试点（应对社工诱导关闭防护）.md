# [事件] 新加坡CSA与Google全球首发Google Play Protect互联网侧载高危金融权限自动阻断试点（应对社工诱导关闭防护）

* **攻击类型**：Android 互联网侧载恶意软件诈骗与高危金融权限诱导（应对社工诱导关闭系统安全防护及窃取 OTP/屏幕信息）
* **活跃时间与地区**：2024 年 2 月 7 日新加坡网络安全局（CSA）与 Google 新加坡联合宣布启动分阶段试点（基于双方 2023 年 10 月公布的长期反诈合作框架） · 新加坡（全球首个试点国家） · 关键披露指标：Google 新加坡 2024 年 2 月诈骗调研显示 **1/2 新加坡在线用户**曾遭遇网络诈骗；Google 分析显示针对敏感运行时权限的主流金融诈骗木马中 **超过 95%** 源自互联网侧载渠道；此前上线的 Google Play Protect 实时扫描已识别 **超过 51.5 万款**新型潜在有害应用并发出 **超过 310 万次**警告或阻断；同期联合项目 Project PRAISE 面向 **2,000 名**老年人开展防诈宣教
* **涉事软件与样本**：
  * **防御机制与载体**：Android 端 Google Play Protect 增强防诈功能（Enhanced Fraud Protection）；官方示意安装拦截示例涉及经“Downloads”侧载的 `WiFi Booster.apk`（示意界面同列 `Homify.apk`、`Melody Maker.apk`）
  * **高危侧载来源**：网页浏览器（web browsers）、即时通讯应用（messaging apps）与文件管理器（file managers）
  * **重点拦截的 4 项金融窃密敏感运行时权限**：读取短信（`READ_SMS`）、接收短信（`RECEIVE_SMS`）、无障碍服务（`Accessibility`）与通知监听服务（`BIND_Notifications`）
  * **样本哈希**：官方联合新闻公报，未披露具体在野样本哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：社工诱骗接触与防护弱化诱导

* **行为序列与强迫交互**：
  1. 诈骗分子面向高频使用移动设备进行数字与金融交易的 Android 用户发起社工接触，利用利益诱惑或制造紧迫感降低受害者戒心。
  2. 施害方进一步诱导受害者主动关闭端侧安全防护并忽略系统针对恶意软件、诈骗或钓鱼风险的主动警告。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 施害方以经济收益（financial gain）、省钱优惠（savings）或紧急解决某项问题（urgency to resolve an issue）等虚假借口，诱导移动用户关闭安全防护并忽略潜在恶意软件、诈骗与钓鱼的主动提示。

#### 阶段 2：诱导经互联网侧载渠道下载涉诈 APK

* **行为序列与强迫交互**：
  1. 在受害者放松警惕后，攻击者引导其绕过官方应用商店，改由网页浏览器、即时通讯软件或文件管理器等在线途径下载恶意 APK（即互联网侧载 / Internet sideloading）。
  2. Google 威胁分析表明，利用金融窃密敏感权限的主流诈骗木马家族中，超过 95% 的安装量来自上述互联网侧载来源；部分新型侧载恶意应用还利用包括 AI 在内的变异手法改变可识别特征以规避检测。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：安装阶段高危权限实时核验与自动硬阻断

* **行为序列与强迫交互**：
  1. 当受害者在文件管理器或下载列表中点击涉诈 APK（如官方示例中的 `WIFI Booster.apk`）并在系统安装确认框点击“Install”尝试落地时，增强防诈试点机制同步触发。
  2. Google Play Protect 实时检测该侧载应用声明的权限清单，一旦发现其申请常被金融诈骗滥用的 4 项核心敏感运行时权限（`READ_SMS`、`RECEIVE_SMS`、`Accessibility`、`BIND_Notifications`），即自动阻断安装并弹出风险说明，避免用户受社工诱导强行放行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段施害方具体话术。

![阶段 3 实景（报告原图）：用户尝试从下载列表侧载安装 WiFi Booster.apk 时，Google Play Protect 实时检出敏感权限请求并自动阻断安装的界面流转](../../assets/report_screenshots/p1_perm/www-csa-gov-sg-0373cde760_dceb3657.png)

#### 阶段 4：未拦截情形下的权限滥用与金融盗刷风险

* **行为序列与强迫交互**：
  1. 若无上述安装前自动阻断，诈骗木马落地并骗取前述四类敏感权限后，将通过短信与通知监听拦截一次性动态口令（OTP），并借助无障碍等能力窥视屏幕敏感内容。
  2. 最终导致受害者泄露个人敏感信息或在不知情状态下向诈骗分子转移资金。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Google partners with CSA Singapore to pilot enhanced Android anti-scam sideloading protection - CSA Singapore](https://www.csa.gov.sg/news-events/press-releases/google-partners-with-the-cyber-security-agency-of-singapore-to-pilot-a-new-enhanced-security-feature-to-better-protect-android-mobile-users-from-scams)
