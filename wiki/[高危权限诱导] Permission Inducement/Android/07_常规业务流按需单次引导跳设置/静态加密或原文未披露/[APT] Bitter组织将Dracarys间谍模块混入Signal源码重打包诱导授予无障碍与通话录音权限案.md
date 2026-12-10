# [APT] Bitter组织将Dracarys间谍模块混入Signal源码重打包诱导授予无障碍与通话录音权限案

* **攻击类型**：APT 开源通讯客户端源码级木马化重打包、高仿官网钓鱼分发与无障碍服务自动提权窃密
* **活跃时间与地区**：2022 年 8 月（Cyble Research Labs 披露；Bitter 组织自 2013 年起持续活跃） · **南亚与亚太地区**（报告明确指出该组织长期针对**中国、印度、巴基斯坦及其他南亚国家**发动桌面端与移动端网络攻击） · 报告未披露具体感染设备数量或涉案金额，但披露了 **3 份关联恶意 APK 样本哈希**及对应的钓鱼分发站与 C2 服务器
* **涉事软件与样本**：
  * **威胁组织与恶意家族**：`Bitter` APT（亦称 `T-APT-17`）投放的 Android 间谍软件 `Dracarys`（混入正版源码的恶意包名 `org.zcode.dracarys`，反编译工程中亦包含 `org.bgworker`、`org.threeten.bp` 以及 `AlfredService`、`AdminHelper`、`WynkHelper`、`DracarysReceiver` 等组件）
  * **仿冒目标应用与包名**：重点剖析木马化 `Signal`（应用显示名 `Signal`，包名 **`org.thoughtcrime.securesms.app`**），同系列钓鱼活动亦仿冒 `Telegram`、`WhatsApp`、`YouTube` 及其他聊天应用
  * **钓鱼分发域名与 C2 服务器**：
    * 钓鱼分发站：`hxxps://signalpremium[.]com/`（实景下载页 `signalpremium.com/home/download.html`）
    * C2 服务器：`hxxps://signal-premium-app[.]org`、`hxxp://94[.]140.114[.]22:41322`、`hxxps://youtubepremiumapp[.]com/`，并结合 **Firebase** 服务器下发远程指令与事件广播
  * **完整样本哈希（IOCs，共 3 份 APK）**：
    1. 剖析样本（木马化 Signal `org.thoughtcrime.securesms.app`）：SHA-256 `d16a9b41a1617711d28eb52b89111b2ebdc25d26fa28348a115d04560a9f1003` ｜ SHA-1 `2c60fbb9eb22d0eb5e62f15d1e49028944c3ff51` ｜ MD5 `761705bd1681b94e991593bdcf190743`
    2. 关联 APK 样本 2：SHA-256 `43e3a0b0d5e2f172ff9555897c3d3330f3adc3ac390a52d84cea7045fbae108d` ｜ SHA-1 `a35653c3d04aaaa76266db6cd253f086872a5d27` ｜ MD5 `d9a39c41e9f599766b5527986e807840`
    3. 关联 APK 样本 3：SHA-256 `220fcfa47a11e7e3f179a96258a5bb69914c17e8ca7d0fdce44d13f1f3229548` ｜ SHA-1 `04ec835ae9240722db8190c093a5b2a7059646b1` ｜ MD5 `07532dea34c87ea2c91d2e035ed5dc87`
  * **高危权限（清单声明 24 项权限，重点滥用 10 项 + 无障碍服务）**：`READ_CONTACTS`、`RECEIVE_SMS`、`READ_SMS`、`CAMERA`、`READ_CALL_LOG`、`READ_EXTERNAL_STORAGE`、`RECORD_AUDIO`、`WRITE_EXTERNAL_STORAGE`、`CALL_PHONE`、`ACCESS_FINE_LOCATION`，以及在 `AndroidManifest.xml` 中注册的 `AccessibilityService`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高仿官网构建与钓鱼触达

* **行为序列与强迫交互**：
  1. Bitter APT 长期结合鱼叉式钓鱼邮件与漏洞利用投递木马；在本轮移动端行动中，攻击者架设了高度模仿正版即时通讯软件官网的钓鱼下载站点（如 `hxxps://signalpremium[.]com/`），同步针对 `Signal`、`Telegram`、`WhatsApp` 与 `YouTube` 打造所谓“高级/增强版（Premium）”下载门户。
  2. 钓鱼页面完整复刻正版 Signal 网站的蓝色纸气泡 Logo、双手机展示主视觉图以及顶部官方导航栏目（`Get Signal`、`Blog`、`Developers`、`Careers`、`Donate`），并以“更安全、更易用”作为核心卖点，使目标用户误以为访问了官方升级页面。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼官网主页标题与卖点文案（`signalpremium.com/home/download.html`）】**
> * 页面主标题：`"Signal Premium for Android"`（中文直译：“Signal 安卓高级版”）
> * 副标题宣传语：`"More Secure & More User-Friendly"`（中文直译：“更安全、更易用”）
> * 顶部仿冒导航栏：`"Signal"` / `"Get Signal"` / `"Blog"` / `"Developers"` / `"Careers"` / `"Donate"`

#### 阶段 2：诱导从钓鱼下载页侧载源码级重打包 APK

* **行为序列与强迫交互**：
  1. 受害者进入 `signalpremium.com/home/download.html` 后，页面提示下载将在几秒内自动开始，同时提供蓝色高对比度的 `"Download for Android"` 下载按钮与备用超链接，诱使受害者手动下载并侧载安装木马化 APK。
  2. 不同于常见的反编译 DEX 简单插桩，攻击者直接获取开源 Signal 客户端的完整源代码，将自定义间谍模块 `org.zcode.dracarys` 直接编译进正版源码工程（包名为 `org.thoughtcrime.securesms.app`），以此规避安全软件与人工肉眼甄别。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼下载页触发提示与按钮文案（`signalpremium.com/home/download.html`）】**
> * 下载引导文案：`"Thanks! Your download will start in few seconds... If not, please click here or"`（中文直译：“感谢！您的下载将在几秒后开始……若未开始，请点击此处或”）
> * 核心下载按钮：`"Download for Android"`（中文直译：“下载 Android 版”）

![阶段 2 实景（报告原图）：Cyble 捕获的 Bitter 组织钓鱼下载页 signalpremium.com/home/download.html，完整仿冒 Signal 官网界面并展示 Signal Premium for Android 下载按钮](../../../../assets/report_screenshots/p1_perm/cyble-com-ac9f69b327_d5309c40.png)

#### 阶段 3：真实通讯功能掩护索权与无障碍自动点击自提权

* **行为序列与强迫交互**：
  1. 受害者安装后，应用提供与正版 Signal 一致的加密通讯交互体验，借日常发送消息、同步通讯录、语音通话与音视频拍摄需求，顺理成章地获取 `READ_CONTACTS`、`RECEIVE_SMS`、`READ_SMS`、`CAMERA`、`READ_CALL_LOG`、`READ_EXTERNAL_STORAGE`、`RECORD_AUDIO`、`WRITE_EXTERNAL_STORAGE`、`CALL_PHONE` 与 `ACCESS_FINE_LOCATION` 共 10 项核心高危权限。
  2. 恶意应用同时在 `AndroidManifest.xml` 中注册了无障碍服务（代码日志标识 `AlfredService`）。一旦用户开启无障碍服务，木马立即在后台遍历当前窗口控件树，调用 `findAccessibilityNodeInfosByText` 检索特定系统授权按钮文本并执行 `performAction(16)` 自动点击，完成三项关键静默提权：
     * **自动开启后台弹窗权限（MIUI 适配）**：通过 `navigateToMIUIBackgroundPopupPermission()` 检索包含 `"Display pop-up windows while running in the background"` 的节点并向父节点逐级查找可点击项自动点击允许；
     * **静默激活设备管理器（Device Admin）**：通过 `handleAdmin()` 与 `AdminHelper` 检索 `"Activate"`（在 MIUI 设备上额外匹配 `"Next"`）自动完成设备管理员激活；
     * **自动放行录屏/系统确认弹窗**：通过 `handleWynk()` 与 `WynkHelper` 检索 `"Start now"`、`"allow"` 及系统字符串资源 ID `17039370`，自动点击确认放行。
* **真实诱骗原话 / 界面文案**：原文未逐字摘录应用内引导用户开启无障碍服务的自定义弹窗文案；但在其逆向源码中硬编码了以下用于无障碍自动点击劫持的系统弹窗目标文本：

> **【无障碍自动点击劫持的系统授权弹窗文本（反编译源码硬编码）】**
> * MIUI 后台弹窗权限界面目标文本：`"Display pop-up windows while ru..."`（完整系统项为“在后台弹出界面 / Display pop-up windows while running in the background”）
> * 设备管理器激活界面目标文本：`"Activate"`（中文直译：“激活”）及 MIUI 兼容分支 `"Next"`（中文直译：“下一步”）
> * 录屏/授权确认界面目标文本：`"Start now"`（中文直译：“立即开始”）及 `"allow"`（中文直译：“允许”）

![阶段 3 实景（报告原图）：Dracarys 恶意样本反编译代码截图，展示 AlfredService 利用 findAccessibilityNodeInfosByText 与 performAction(16) 自动点击 MIUI 后台弹窗权限、Device Admin 激活与 Start now 弹窗](../../../../assets/report_screenshots/p1_perm/cyble-com-ac9f69b327_18d5f6cf.png)

#### 阶段 4：Firebase 远程指令驱动、持续录音截屏与 C2 回传

* **行为序列与强迫交互**：
  1. 恶意软件注册了名为 **`DracarysReceiver`** 的广播接收器，与远程 **Firebase 服务器**保持通信并接收控制指令，实时触发设备上的个人可识别信息（PII）采集任务。
  2. 按下发指令，木马全量收集感染设备上的**通讯录、短信记录、通话记录、已安装应用列表以及本地存储文件**。
  3. 同时，木马在后台持续执行**屏幕截图捕获（screenshots）与麦克风音频录制（audio recordings）**，并将所有窃取的隐私数据与录音截屏文件持续回传至 `hxxps://signal-premium-app[.]org` 等 C2 服务器端点（同批次其他变体分别回传至 `hxxp://94[.]140.114[.]22:41322` 与 `hxxps://youtubepremiumapp[.]com/`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的端内诱骗文案。

---

### 真实样本静态逆向与代码对抗特征

* **正版与木马化源码结构对比（报告 Figure 2）**：
  * 正版 Signal 应用的 `org` 命名空间下仅包含 `apache.http`、`codehaus.mojo.animal_sn...`、`conscrypt`、`greenrobot.eventbus`、`jsoup.helper`、`mp4parser`、`reactivestreams`、`signal`、`slf4j`、`sqlite.database`、`thoughtcrime.securesms`、`w3c.dom`、`webrtc`、`whispersystems` 与 `xbill.DNS`。
  * 木马化版本（`org.thoughtcrime.securesms.app`）在完全保留上述全部正版源码包的基础上，额外编译嵌入了 `org.bgworker`、`org.threeten.bp` 与核心间谍包 **`org.zcode.dracarys`**。

![真实样本静态对比（报告原图）：正版 Signal（左）与植入 org.zcode.dracarys 间谍模块的木马化 Signal（右）源码包目录对比](../../../../assets/report_screenshots/p1_perm/cyble-com-ac9f69b327_e3816c1c.png)

* **核心恶意组件与技术实现要点**：
  * **无障碍自提权与防杀逻辑**：核心方法包括 `navigateToMIUIBackgroundPopupPermission()`（日志标签 `AlfredService`）、`handleAdmin(AccessibilityEvent)`（调用 `AdminHelper` 与 `isMIUI()` 判断）、`handleWynk(AccessibilityEvent)`（调用 `WynkHelper` 与 `getString(17039370)`）以及统一点击辅助函数 `makeClick(List<AccessibilityNodeInfo>, AdminHelper)`，通过向上追溯父节点并检查 `isClickable()` 与 `isEnabled()` 后触发 `performAction(16)`。
  * **指令驱动与数据外传架构**：借助 Firebase 实时通道触发 `DracarysReceiver`，分模块采集通讯录、短信、通话日志、应用清单与本地文件，连同后台录制的音频与屏幕截图一并经 HTTP/HTTPS 接口外传至 C2 域名（`hxxps://signal-premium-app[.]org` 等）。
  * **MITRE ATT&CK 映射（Cyble 报告归类）**：`T1476`（非官方渠道投递恶意应用）、`T1444`（伪装合法应用）、`T1412`（捕获短信）、`T1432`（访问通讯录）、`T1433`（访问通话记录）、`T1517`（访问通知）、`T1533`（本地系统数据）、`T1429`（捕获音频）、`T1437`（标准应用层协议外传）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Bitter APT Group Using Dracarys Android Spyware Compiled into Trojanized Signal App - Cyble](https://cyble.com/blog/bitter-apt-group-using-dracarys-android-spyware)
* 本地真实样本总库归档（SHA-256 `220fcfa47a11e7e3f179a96258a5bb69914c17e8ca7d0fdce44d13f1f3229548`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Dracarys_220fcfa47a11e7e3f179a96258a5bb69914c17e8ca7d0fdce44d13f1f3229548.zip`；静态特征：BIND_ACCESSIBILITY_SERVICE, SYSTEM_ALERT_WINDOW, READ_SMS, RECEIVE_SMS, SEND_SMS, READ_CONTACTS
