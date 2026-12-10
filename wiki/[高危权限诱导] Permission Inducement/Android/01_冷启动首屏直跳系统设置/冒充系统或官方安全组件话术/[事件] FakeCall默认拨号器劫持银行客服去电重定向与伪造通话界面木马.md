# [事件] FakeCall默认拨号器劫持银行客服去电重定向与伪造通话界面木马

* **攻击类型**：高危权限诱导 · 移动语音钓鱼（Vishing / Mishing）、系统默认电话应用（Default Call Handler）劫持、去电号码在线篡改重定向、高仿原生通话界面欺诈与远程屏幕交互控机
* **活跃时间与地区**：2024 年 10 月 30 日 Zimperium zLabs 专项披露，并作为代表性「上下文劫持（Context Hijacking）」威胁纳入《2026 Mobile Banking Heist Report》 · 韩国（明确监控 SK Telecom 原生拨号器 `com.skt.prod.dialer`）及全球 90 个受银行木马波及的国家与地区 · 2024 专项捕获 13 个恶意 APK 与 2 个动态 `.dex` 文件；Zimperium 2026 年度银行木马全景统计显示：2025 年共追踪 34 个活跃家族攻击 90 国 1,243 个金融品牌（1,131 款传统银行 App + 112 款金融科技/支付/加密 App，覆盖逾 30 亿次下载），Android 银行木马攻击增长 56%，独立木马安装包飙升 271% 至 255,090 个，Android 恶意交易同比增长 67%，其中 38%（13 个家族）具备包含「来去电拦截与语音欺诈」在内的上下文劫持能力
* **涉事软件与样本**：
  * **核心家族与样本数量**：`FakeCall`（13 个新变体 APK 及 2 个内存加载 `.dex` 文件；行为结构与历史样本 `com.secure.assistant` 高度同源）
  * **高仿目标与监控组件**：仿冒原生 Android 拨号器 `com.android.dialer` 通话屏幕；专门监控韩国运营商拨号器 `com.skt.prod.dialer`、系统权限管理器 `com.google.android.permissioncontroller` 及系统界面 `com.android.systemui`
  * **关键恶意组件与开源库**：`OutgoingCallReceiver`、`PhoneListenerService`、`AccessibilityService`（原生层实现 `onAccessibilityEvent()` / `onCreate()`）、`BluetoothReceiver`、`ScreenReceiver`、RTMP 推流封装 `LiveMuxer`（基于 GitHub 开源库 `LibRtmp-Client-for-Android`）及 `MediaProjection` 录屏接口
  * **IoC 归档仓库**：`https://github.com/Zimperium/IOC/tree/master/2024-10-FakeCall` 及 `https://github.com/Zimperium/IOC/tree/master/2026-Banking-Heist`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（移动钓鱼投放两阶段 Dropper 并隐藏二阶段图标）

* **行为序列与强迫交互**：
  1. **多渠道移动钓鱼（Mishing）投递**：攻击者借助 SMS 短信钓鱼（Smishing）、二维码钓鱼（Quishing）、移动端钓鱼邮件或诱导性网页，诱骗受害者下载伪装为一阶段释放器（Dropper）的 Android APK 文件。
  2. **释放核心载荷并隐藏桌面图标**：Dropper 安装运行后在端侧投放并激活二阶段 FakeCall 恶意载荷；为躲避用户发觉与系统桌面清理，二阶段载荷不在应用启动器（Launcher）中显示应用图标（Suppress Application Icon）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导进入与授权（强迫引导设为默认通话应用与无障碍自授权）

* **行为序列与强迫交互**：
  1. **强迫弹窗诱导切换系统默认拨号器**：FakeCall 启动后向受害者弹出请求提示，诱导用户点击确认将其设为 Android 系统的「默认通话处理程序（Default Call Handler）」（并支持后续通过 C2 指令 `Request_phoneManager` 查询当前默认拨号器及 `Request_phone_call` 再次诱导抢占）。
  2. **无障碍服务监听系统 UI 并静默批权**：一旦取得无障碍服务（Accessibility Service）权限，木马通过监测 `com.google.android.permissioncontroller` 与 `com.android.systemui` 产生的 `TYPE_WINDOW_STATE_CHANGED` 窗口事件，在后台自动点击同意各类后续高危权限请求，绕过用户人工知情审批。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * **默认通话应用请求提示**：木马启动后主动提示用户将其设置为系统默认拨号与通话管理应用（"When launched, the app prompts the user to set it as the default call handler"）。

#### 阶段 3：通话拦截与去电篡改（监听去电意图并渲染银行真实号码假 UI）

* **行为序列与强迫交互**：
  1. **全程监听来电、去电与第三方拨号器动态**：成为默认通话处理程序后，FakeCall 借助 `OutgoingCallReceiver` 拦截系统广播 `android.intent.action.NEW_OUTGOING_CALL`，使用 `getResultData()` 提取用户拨出的原始号码并实时回传 C2；同时利用无障碍服务持续监视 `com.skt.prod.dialer` 等官方/运营商拨号应用，防止用户绕过劫持拨打电话。
  2. **静默篡改外呼目标并伪造银行真实号码通话屏**：当受害者主动拨打发卡行或金融机构官方客服电话核实交易或账户安全时，FakeCall 通过 `setResultData()` 在后台将实际呼出号码替换为攻击者控制的诈骗坐席号码；与此同时，恶意应用在前台拉起高仿原生 `com.android.dialer` 的虚假通话界面，并在界面上清晰渲染**银行真实的官方电话号码**（同时在呼入场景下亦可为攻击者来电套上虚假 UI 掩盖真实来电号码）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * **伪造银行官方通话屏幕**：受害者向银行发起核实去电时，手机屏幕上呈现高度逼真的假冒 Android 原生通话界面，显示真实银行的官方客服电话号码，掩盖底层已经被重定向至诈骗号码的事实（"displaying a convincing fake UI that appears to be the legitimate Android’s call interface showing the real bank’s phone number"）。

#### 阶段 4：窃密、控屏与收割（语音诱导套现与全能远控接管）

* **行为序列与强迫交互**：
  1. **Vishing 语音欺诈套取金融凭证**：受害者完全信任屏幕上显示的银行官方号码，在与「假冒银行客服」通话过程中主动报出网银账号、登录密码、信用卡信息及一次性验证码（OTP）。
  2. **双向远控接管与设备资产全量收割**：`PhoneListenerService` 通过 HTTPS 长连 C2 接收 32 项远控与窃密指令，包括利用 `Remote_wakeup` 唤醒并解除屏幕自动锁定、利用 `Remote_click` 经无障碍在指定坐标模拟点击操作银行 App、通过 `Remote_start` 调用 `MediaProjection` 实时捕获屏幕画面与输入内容、通过 `Live ON` / `Live Switch` 经 RTMP 直播前后摄像头、利用 `Start Record` 录制语音、以及批量窃取/篡改 SMS 短信、通讯录、通话记录、`DCIM` 相册缩略图与原图，最终在真实已认证会话内完成账户接管（ATO）与资金盗转（与 Zimperium 2026 报告披露的现代银行木马从“单纯窃密”演进至“全设备接管与上下文劫持”趋势完全吻合）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段诈骗坐席的逐字通话录音文本。

![阶段 4 实景（报告原图）：Zimperium 披露的 FakeCall 端到端攻击闭环流程图，涵盖 Dropper 安装、默认拨号器授权、去电拦截改号重定向、假 UI 掩盖真实号码与资金信息收割](../../../../assets/report_screenshots/p1_perm/zimperium-com-87527027b4_b2784ded.png)

---


![静态逆向实景（报告原图）：FakeCall 样本 AndroidManifest.xml 关键片段，展示 보안Security 标签、高危权限及未直接出现在主 DEX 中的高优先级通话劫持组件声明](../../../../assets/report_screenshots/p1_perm/zimperium-com-87527027b4_046eb6ea.png)

### 真实样本静态逆向与代码对抗特征

* **隐蔽载荷架构（Manifest 与内存动态 `.dex` 分离）**：
  * 样本加壳混淆并在 `AndroidManifest.xml` 中注册了大量 Activity、Service 与 BroadcastReceiver，但静态反编译包内并不存在对应类实现；恶意代码在运行时直接从内存解密释放隐藏 `.dex` 文件执行。
  * 无障碍服务关键方法 `onAccessibilityEvent()` 与 `onCreate()` 均已迁移至 Native 层（SO 动态库）实现以对抗静态检测。
* **去电重定向与原生拨号器监听机制**：
  * `OutgoingCallReceiver` 捕获 `android.intent.action.NEW_OUTGOING_CALL` 广播后，调用 `getResultData()` 获取外拨号码并用 `setResultData()` 替换为攻击者指定号码，同时加载高仿 `com.android.dialer` 的自定义通话界面；
  * 结合历史包名 `com.secure.assistant` 的还原代码，无障碍模块专门针对 `com.skt.prod.dialer`（韩国 SKT 拨号器）、`com.google.android.permissioncontroller` 与 `com.android.systemui` 进行事件过滤与自动化点击操作。
* **C2 协议核心字段与全量远控指令集（`PhoneListenerService`）**：
  * 上线心跳（`Connected`）向 C2 发送 JSON：包含 `imei`（取自 `Settings.System.getString(context0.getContentResolver(), android_id)`）、`mobileNo`、`signal`、`Battery`、`Network`、`Token`、`defaultPhoneApp`（布尔值，校验当前恶意包是否已占据默认拨号器角色）及 `version`。
  * 完整控制指令集覆盖通信与媒体窃密（`Send SMS`、`Delete SMS`、`Upload SMS`、`Upload Contacts`、`Add Contact`、`Delete Contact`、`Upload CallLogs`、`Delete CallLog`、`Start Record`、`End Call`、`Take Pictures`、`Live ON`/`Live Switch`/`Live OFF` 联动 `LibRtmp-Client-for-Android`）、相册与设备信息探测（`Upload AppInfo`、`Upload Location`、`get_thumbnail_list`、`upload_thumbnail_list`、`Upload_full_image`、`Delete_image`）、状态与角色控制（`turnoff_bluetooth`、`Request_phoneManager`、`Request_phone_call`）以及屏幕远控（`Remote_homekey`、`Remote_wakeup`、`Remote_click`、`Remote_start`、`Remote_stop`、`Remote_get_image`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Zimperium zLabs: Mishing in Motion — Uncovering the Evolving Functionality of FakeCall Malware (2024-10-30)](https://zimperium.com/blog/mishing-in-motion-uncovering-the-evolving-functionality-of-fakecall-malware)
  * [Zimperium: 2026 Mobile Banking Heist Report (PDF)](https://lp.zimperium.com/hubfs/MAPS/REPORT/FIN/2026%20Mobile%20Banking%20%20Report.pdf)
