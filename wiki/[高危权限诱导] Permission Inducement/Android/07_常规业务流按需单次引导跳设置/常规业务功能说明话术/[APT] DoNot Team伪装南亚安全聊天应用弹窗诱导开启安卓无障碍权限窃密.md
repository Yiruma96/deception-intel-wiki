# [APT] DoNot Team伪装南亚安全聊天应用弹窗诱导开启安卓无障碍权限窃密

* **攻击类型**：APT 移动间谍软件投递 · 高危权限诱导（伪装安全聊天工具、系统更新及开源宗教阅读应用，弹窗诱导受害者在系统设置中开启无障碍服务 `AccessibilityService` 及通知监听权限，随后隐藏桌面图标并持续窃取社交通讯、VoIP 通话录音与设备隐私）
* **活跃时间与地区**：2016 年起持续活跃（覆盖 Cyble 2021-07 披露样本、2023-04 至 2023-10/2023-11 演进变体，以及 CYFIRMA 于 2024-10、2024-12 采集并于 2025-01-17 披露的最新 `Tanzeem` 样本） · 南亚地区（重点针对印度、克什米尔地区、巴基斯坦及周边南亚国家政府、军事、外交使领馆与特定组织/个人，亦曾波及阿根廷） · 原文披露定量指标：CYFIRMA 剖析 2 个近乎一致的 `Tanzeem` 样本（2 个 SHA-256、4 个 C2 域名/子域、7 项 MITRE ATT&CK 技术）；Cyble 2021 剖析 `Mecaller.apk`（声明 14 项权限、2 个 Activity、10 个 Service）；Cyble 2023 追踪至少 4 个关联变体（`acerchat.apk`、`AppsUpdate.apk`、`NapChat App 1.0.apk`、`Quran pro.apk`），目标覆盖 7 款通讯/社交应用，创建 22 个独立 SQLite 数据库存储窃密数据，并通过 FCM 支持 15 类远程控制指令
* **涉事软件与样本**：
  * **威胁组织**：DoNot APT（又名 APT-C-35，被归因于服务印度国家情报利益的南亚 APT 组织）
  * **伪装应用与载体名称**：`Tanzeem` / `Tanzeem App` 与 `Tanzeem Update`（乌尔都语意为“组织”，CYFIRMA 2025-01 披露的仿冒聊天应用，两版仅界面配色微调）；`Mecaller.apk`（包名 `com.chat.nsgnest`，Cyble 2021-07 披露）；`acerchat.apk`（Cyble 2023-11 引述 2023-04 针对克什米尔地区的仿冒聊天应用）；`AppsUpdate.apk`（伪装系统设置或应用更新程序，包名含中文字符）；`NapChat App 1.0.apk`（2023-10-09 从印度上传至 VirusTotal）；`Quran pro.apk`（应用名 `QuranApp`，包名 `com.syster.serviceapp`，2023-10-10 从印度上传至 VirusTotal，基于 GitHub 开源项目 `QuranApp: Read and Explore` 植入恶意代码武器化改装）
  * **第三方推送与 C2 基础设施**：滥用合法推送库 **OneSignal** 推送含钓鱼链接的诱导通知；使用 **Firebase Cloud Messaging (FCM)** 作为初始 C2 指令信道；C2 域名与 IP 包括 `toolgpt[.]buzz`、`Updash[.]info`、`Solarradiationneutron[.]appspot[.]com`、`saturn789454[.]appspot[.]com`（CYFIRMA 2025-01）；`hxxp[:]//tinyshort[.]icu/` 与 IP `45.61.137[.]7`（Cyble 2021-07）；`hxxps://capsup[.]buzz`（IP `162.33.178[.]209`，注册商 `Namesilo LLC`）与 `hxxps://toolgpt[.]buzz`（Cyble 2023-11）
  * **高危权限**：`BIND_ACCESSIBILITY_SERVICE`（无障碍服务）、`NotificationListenerService`（通知监听服务，用于监听 VoIP 通话通知触发录音）、`READ_CALL_LOG`、`PROCESS_OUTGOING_CALLS`、`CALL_PHONE`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`READ_EXTERNAL_STORAGE`、`WRITE_EXTERNAL_STORAGE`、`STORAGE`、`ACCESS_FINE_LOCATION`、`ACCESS_COARSE_LOCATION`、`GET_ACCOUNTS`、`AUTHENTICATE_ACCOUNTS`、`RECORD_AUDIO`、`READ_CALENDAR`、`READ_PHONE_STATE`、`INTERNET`
  * **样本哈希（SHA-256 / SHA-1 / MD5）**：
    * `8689D59AAC223219E0FDB7886BE289A9536817EB6711089B5DD099A1E580F8E4`（SHA-256，CYFIRMA 2025-01 `Tanzeem` 系列样本之一）
    * `D512664DF24B5F8A2B1211D240E3E767F5DD06809BB67AFA367CDC06E2366AEC`（SHA-256，CYFIRMA 2025-01 `Tanzeem` 系列样本之二）
    * `fdb67688d92900226bf834ce67f4112f03e981611ee50e9c3102636574b05280`（SHA-256，Cyble 2021-07 `Mecaller.apk` / `com.chat.nsgnest`）
    * `a6d97b2f28b02193fc16d00447085c5c1338bad51ad1e20271e0f2a8d1002351`（SHA-256，`acerchat.apk`）
    * `b2b857553e0bbf098d35198a6dead03798fcf786c086e9f50e4e1f5eaeaad5e8`（SHA-256，`AppsUpdate.apk`）
    * `a4d6c718a5978643439f9373630a72f738b763b535fa7e945e4adb5c1b75ab89` / SHA-1 `ea614dc5d898dbe71c080aefb3f74316d3a704ea` / MD5 `26850d7b5e900b2e00c8c610c1294a78`（`NapChat App 1.0.apk`）
    * `63879938fa7a8058d1a2d30446d0ad3b819b7f7661478ebb6f4505c456b91cc1` / SHA-1 `14d96fb29e40d737998e9d7622627bebda82fdc3` / MD5 `1445e89f793c6f9881ce11432fe8a3ce`（`Quran pro.apk` / `com.syster.serviceapp`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：定向社工投递与伪装应用侧载安装

* **行为序列与强迫交互**：
  1. DoNot APT 针对印度、克什米尔地区及南亚其他国家的目标群体开展定向社工投递：除通过鱼叉式钓鱼邮件投递恶意文档外，在移动端围绕目标语境与日常需求制作伪装 APK——包括以乌尔都语名词命名的仿冒聊天软件 `Tanzeem` / `Tanzeem Update`、仿冒聊天软件 `Mecaller.apk`、`acerchat.apk`、`NapChat App 1.0.apk`，伪装系统设置或应用更新的 `AppsUpdate.apk`，以及基于 GitHub 开源项目 `QuranApp: Read and Explore` 二次植入恶意代码并伪装为 Google Play 正版读经软件的 `Quran pro.apk`。
  2. 攻击者经社交媒体（Cyble 曾通过 Twitter OSINT 线索捕获样本）或定向渠道诱导目标侧载安装上述 APK；在 2024 年 10 月与 12 月采集的 `Tanzeem` 样本中，攻击者还集成第三方客户消息服务 **OneSignal** 库，借助合法推送通道向受感染设备推送含钓鱼链接的通知，持续诱导用户安装额外恶意应用。
* **真实诱骗原话 / 界面文案**：

> **【应用伪装命名与主题话术】**
> * `"Tanzeem"` / `"Tanzeem Update"`（乌尔都语意为“组织”，CYFIRMA 指出该词常被部分武装组织与南亚执法机构使用，以此锁定境内外特定目标）
> * `"QuranApp"`（`Quran pro.apk` 复用 Google Play 正版开源阅读项目名称与外壳）
>
> **【原文转述话术】**
> * CYFIRMA 指出该组织首次在双样本中滥用 OneSignal 库，通过推送含有钓鱼链接的通知诱导用户安装附加的 Android 恶意软件，以增强在目标设备上的持久化能力。

#### 阶段 2：伪造聊天入口与弹窗强迫引导开启无障碍服务

* **行为序列与强迫交互**：
  1. 在 `Tanzeem` 系列样本中，受害者安装并首次打开应用后，首先看到显示 `"Tanzeem App"` 的启动页，随后进入一个展示虚假聊天功能的页面。
  2. 受害者点击页面上的 `"START CHAT"` 按钮试图发起聊天时，应用不提供任何实际通讯功能，而是立刻弹出提示窗口，要求用户为 `Tanzeem App` 开启无障碍访问权限；用户点击弹窗中的 `"ok"` 按钮后，应用直接跳转至 Android 系统的“无障碍设置（Accessibility Settings）”页面引导用户勾选授权。
  3. 在 `Mecaller.apk`（`com.chat.nsgnest`）样本中，应用会先检测运行环境（检查设备指纹、硬件与型号是否属于模拟器或 VirtualBox，若命中分析环境则报错且不执行恶意逻辑）；在真机环境中通过界面 Activity 诱导用户激活无障碍服务，并在开启后向用户展示相应提示文本。在 `Quran pro.apk` 中，除无障碍权限外还注册了通知监听服务（`NotificationListenerService`），并支持通过 FCM 远程指令 `1` 再次主动弹出无障碍设置界面催促授权。
* **真实诱骗原话 / 界面文案**：

> **【伪造应用界面与按钮文案】**
> * `"Tanzeem App"`（启动着陆页标题）
> * `"START CHAT"`（伪造聊天界面主按钮，“开始聊天”）
> * `"ok"`（无障碍权限提示弹窗确认按钮，“确定”）
>
> **【原文转述话术】**
> * CYFIRMA 原文转述：受害者点击 `"START CHAT"` 后，弹窗提示用户为 `Tanzeem App` 开启无障碍访问权限（`asks the user to turn on accessibility access for the Tanzeem App`），点击 `"ok"` 后即被引导至系统无障碍设置页。
> * Cyble 2021 原文转述：`Mecaller.apk` 绕过模拟器检测并加载对应 Activity 后，向用户请求开启无障碍服务（`requests users to enable the accessibility service`），激活后会展示状态提示消息。

#### 阶段 3：获权后假关闭、桌面图标隐藏与防卸载驻留

* **行为序列与强迫交互**：
  1. 在 `Tanzeem` 样本中，一旦受害者在系统设置中授予无障碍服务以及通话记录、通讯录、短信、存储、定位、账号等所需权限，该伪装聊天应用并不会进入聊天会话，而是立即自行关闭前台界面（`shutting down after the necessary permissions are granted`），转入后台静默驻留。
  2. 在 `Mecaller.apk` 中，当检测到无障碍服务开启后，恶意代码立即从系统主屏幕移除并隐藏自身应用启动图标（`application launcher icon`），同时注册拦截开机广播（`BOOT_COMPLETED`）的接收器，确保设备重启后自动恢复后台服务。
  3. 在 `Quran pro.apk` 变体中，恶意软件注册了 4 个广播接收器以监听设备启动、来电与短信事件实现持久化（MITRE ATT&CK `T1624.001`），并进一步滥用已取得的无障碍服务阻止受害者卸载应用（MITRE ATT&CK `T1629.001`），同时借助 OneSignal 推送钓鱼链接诱导二次下载安装。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（获权后应用自行退出前台界面或直接隐藏桌面图标）。

#### 阶段 4：无障碍窃密、VoIP 通话录音与双通道 C2 回传

* **行为序列与强迫交互**：
  1. **滥用无障碍定向提取社交软件消息与按键**：`Quran pro.apk` 等新变体利用无障碍服务持续跟踪受害者与 7 款目标通讯/社交应用的交互——`com.whatsapp`、WhatsApp Business（`com.whatsapp.w4b`）、`com.gbwhatsapp`、Telegram（`org.telegram.messenger`）、Signal（`org.thoughtcrime.securesms`）、Facebook Messenger（`com.facebook.orca`）及 Instagram（`com.instagram.android`）。恶意代码通过定位应用界面元素对应的资源标识符（Resource ID），提取收件人姓名、消息正文、消息状态与时间戳，并结合键盘输入捕获与剪贴板监控窃取敏感凭据。
  2. **监听通知触发 VoIP 通话录音与屏幕监控**：在 `Quran pro.apk` 中，恶意软件借助注册好的 `NotificationListenerService` 实时观察上述社交/通讯应用的语音或视频来去电通知；一旦监测到来电通知即启动通话音频录制，待通话通知被移除时向录音服务发送 `"end"` 状态信号以结束录制并保存音频。同时样本还支持录屏（Screen recording）、静默截屏与调用摄像头拍照。
  3. **多维度本地隐私搜刮与分库暂存**：`Mecaller.apk` 将外呼与呼入电话号码写入 `CallLogs.txt`、拦截短信并构造 PDU 写入 `sms.txt`、采集通讯录写入 `contacts.txt`、抓取 Gmail/WhatsApp 等账号信息写入 `accounts.txt`，并窃取精准 GPS 经纬度与后台音频；`Quran pro.apk` 进一步收集日历日程、浏览器历史、ShareMe 活动、已安装及运行中应用列表与本地文件，并在本地建立 **22 个独立 SQLite 数据库**分类保存，同时通过 `GeoFlag` 数据库标志位控制各类数据回传。
  4. **FCM 与 Retrofit 双层 C2 通信及运行时载荷加载**：`Quran pro.apk` 通过 Firebase Cloud Messaging (FCM) 接收远控指令（共 15 类指令），可将动态 C2 地址写入本地文本文件 `KYLK00.txt`，并通过两个独立 Retrofit 实例分别向硬编码服务器（`hxxps://capsup[.]buzz`、`hxxps://toolgpt[.]buzz`）与 `KYLK00.txt` 中的地址上传数据；收到 `ccinst` 指令时下载 `Resource1.apk` 并利用 `DexClassLoader.loadClass` 在运行时加载新恶意模块，收到 `ccsmnd` 指令时可代受害设备发送短信。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体诱骗话术（完全在后台静默或由 FCM/C2 远程指令驱动）。

---

### 真实样本静态逆向与代码对抗特征

* **关键入口组件与权限清单（`Mecaller.apk` / `com.chat.nsgnest`）**：
  * 入口 Activity：`ime.serviceinfo.app.MainActivity`、`ime.serviceinfo.app.qsharehong.qsharelackhong`
  * 后台 Service：`ime.serviceinfo.app.qsynchong.qSyncServicehong`、`ime.serviceinfo.app.qsynchong.qAuthenticatorServicehong`、`ime.serviceinfo.app.qaleolehong.qdcerthong`、`ime.serviceinfo.app.qaleolehong.qnqwerhong`、`ime.serviceinfo.app.qstunthong.qSensorServicehong`、`ime.serviceinfo.app.qsharehong.qsttrServicehong`、`ime.serviceinfo.app.qsharehong.qServicehong`、`ime.serviceinfo.app.qaleolehong.qhepjshong`、`ime.serviceinfo.app.qhelphong.qgarohong`、`ime.serviceinfo.app.qaihihihong.tknnotify.sfsSr`
  * 核心敏感权限：`READ_CALENDAR`、`PROCESS_OUTGOING_CALLS`、`ACCESS_COARSE_LOCATION`、`ACCESS_FINE_LOCATION`、`INTERNET`、`READ_CALL_LOG`、`WRITE_EXTERNAL_STORAGE`、`RECEIVE_SMS`、`AUTHENTICATE_ACCOUNTS`、`CALL_PHONE`、`READ_PHONE_STATE`、`READ_SMS`、`RECORD_AUDIO`、`READ_CONTACTS`、`STORAGE`、`GET_ACCOUNTS`
* **反分析与对抗手段**：
  * **模拟器/沙箱检测**：`Mecaller.apk` 通过校验设备指纹（fingerprint）、硬件（hardware）及型号（model）判断是否运行于模拟器或 VirtualBox，仅在真实物理设备激活恶意行为（Cyble 研究人员需借助 Frida 脚本绕过校验）。
  * **加壳与混淆演进**：`Mecaller.apk` 使用加壳与 Base64 字符串加密保护类与方法内的 C2 链接（`hxxp[:]//tinyshort[.]icu/`）；`acerchat.apk` 采用双层字符串加密，后续 `AppsUpdate.apk`（包名含中文字符）、`NapChat App 1.0.apk` 与 `Quran pro.apk` 移除双层字符串加密但扩充了无障碍社交通讯读取、VoIP 录音、截屏/拍照及动态加载能力。
* **FCM 远控指令集与 C2 架构（`Quran pro.apk` / `com.syster.serviceapp`）**：
  * 15 类 FCM 指令及动作：`http`（下发动态 C2 URL）、`Ccdiss`（自卸载）、`ccqkupt`（回传设备与网络信息）、`ccsilent`（将 C2 更新为 `hxxps://toolgpt[.]buzz`）、`ccflupt`（清空本地数据库）、`ccsmnd`（代发短信）、`ccinst`（下载 `Resource1.apk` 并经 `DexClassLoader.loadClass` 运行时加载）、`WA`/`GB`/`IG`/`FB`（分别更新 WhatsApp / GB WhatsApp / Instagram / Facebook 的 SharedPreferences 配置）、`1`（主动拉起系统无障碍设置页面）、`cccont`（向 ContentProvider 添加联系人）、`ccclg`（向 ContentProvider 添加通话记录）、`ccdrp`（下载文件）。
  * 双 Retrofit 实例机制：第一个 Retrofit 实例专用于向 `hxxps://capsup[.]buzz` 上报设备信息并接收 FCM 同步响应；第二个 Retrofit 实例读取 `KYLK00.txt` 中的备选或动态 C2 地址，负责将 22 个 SQLite 数据库中的窃密数据按 `GeoFlag` 状态标志位分接口上传。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [CYFIRMA: Android Malware in DoNot APT Operations](https://www.cyfirma.com/research/android-malware-in-donot-apt-operations)
  * [Cyble: DoNot APT Group Delivers A Spyware Variant Of Chat App](https://cyble.com/blog/donot-apt-group-delivers-a-spyware-variant-of-chat-app)
  * [Cyble: DoNot APT expands its arsenal to spy on victim's VoIP calls](https://cyble.com/blog/donot-apt-expands-its-arsenal-to-spy-on-victims-voip-calls)
