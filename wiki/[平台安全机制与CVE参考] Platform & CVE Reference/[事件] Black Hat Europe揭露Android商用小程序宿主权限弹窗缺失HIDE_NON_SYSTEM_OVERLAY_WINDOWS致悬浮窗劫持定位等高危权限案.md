# [事件] Black Hat Europe揭露Android商用小程序宿主权限弹窗缺失HIDE_NON_SYSTEM_OVERLAY_WINDOWS致悬浮窗劫持定位等高危权限案

* **攻击类型**：高危权限诱导与界面点击劫持 · 商用超级 App 小程序（App-in-app）宿主权限代理缺失（New Overlay Hazard、System Resource Exposure、Sub-window Deception 与 Sub-app Lifecycle Hijacking）
* **活跃时间与地区**：2020 年 12 月公开披露（Black Hat Europe 2020，研究团队 Haoran Lu、Luyi Xing、Xiaojing Liao / Indiana University Bloomington） · 全球 Android 与 iOS 移动生态 · 实测覆盖 **11 款**商用超级 App 宿主（累计 **26 亿+** 下载量与 **1,000,000+** 个小程序）：检出 **39 个**逃逸小程序 API、**5 项**暴露系统资源及 **6 款**受影响宿主；Android 端受测 **10 款**宿主**全部**存在悬浮窗权限劫持漏洞
* **涉事软件与样本**：受测及受影响宿主平台包括 WeChat（微信，`W`）、QQ（`Q`）、Baidu（百度，`B`）、DingTalk（钉钉，`D`）、Alipay、TikTok、Facebook、Snapchat、iMessage、Kodi、Chrome（`C`）、Firefox（`F`）、Opera（`O`）、Safari（`S`）及匿名宿主 `HostApp A`（`A`）/`J`/`T`；涉及系统关键标志 `HIDE_NON_SYSTEM_OVERLAY_WINDOWS`、高危权限 `ACCESS_FINE_LOCATION`、`RECORD_AUDIO`、Camera、Microphone、External storage、Contacts；涉及逃逸小程序 API 如 `wx.getWifiList`、`wx.getBluetoothDevices` 及侧信道缓存路径 `tencent/MicroMsg/wxacache`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：权限体系错配与恶意共谋环境准备

* **行为序列与强迫交互**：
  1. **跨平台与系统策略错配（System Resource Exposure）**：由于 Android/iOS 与小程序平台缺乏统一安全标准，部分跨平台小程序 API 直接映射高危系统接口却未强制要求对应小程序权限。例如 `wx.getWifiList`（调用 Android `WifiManager` / iOS `NEHotspotHelper`）和 `wx.getBluetoothDevices`（调用 `BluetoothLeScanner` / `CBCentralManager`）在 Android 底层均受 `ACCESS_FINE_LOCATION` 保护，但在小程序侧无权限校验即可调用。
  2. **宿主权限高度集中与防覆盖缺口**：Android 超级 App 宿主通常已获用户授予相机、麦克风、精准定位、外部存储与通讯录等全套高危权限，并通过自绘弹窗向小程序转授；同时，Android 系统级防遮挡标志 `HIDE_NON_SYSTEM_OVERLAY_WINDOWS` 仅开放给系统应用，第三方超级 App 宿主无法用于保护自身小程序权限弹窗。
  3. 攻击者在 Android 端部署恶意应用（申请悬浮窗绘制权限），并在宿主平台内发布或关联共谋小程序（Colluding Sub-app），建立剪贴板（clipboard）或 WebSocket 协同通道；若实施生命周期劫持，恶意应用同步监测外部存储 `tencent/MicroMsg/wxacache` 目录的文件变更作为侧信道，实时捕捉用户在宿主内启动小程序的时机。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：后台拉起小程序与触发宿主授权窗口

* **行为序列与强迫交互**：
  1. **悬浮窗劫持前导**：恶意 Android 应用在占据屏幕前端的同时，后台拉起目标超级 App 内的共谋小程序，令共谋小程序调用敏感子应用 API，从而迫使宿主 App 弹出其自绘的小程序权限授权窗口。
  2. **生命周期劫持前导**：在最近任务（Recents）列表中，宿主为每个小程序创建独立任务并限制并发数量（如启动第 6 个小程序时第 1 个小程序会被静默强制回收）。恶意应用通过 `wxacache` 侧信道识别刚被静默回收的目标小程序名称与时间窗口。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：悬浮窗点击劫持与子窗口界面仿冒

* **行为序列与强迫交互**：
  1. **New Overlay Hazard（悬浮窗覆盖劫持）**：由于宿主小程序授权弹窗未受 `HIDE_NON_SYSTEM_OVERLAY_WINDOWS` 保护，恶意 Android 应用直接在该授权弹窗上方绘制诱导性透明或伪装悬浮窗，遮蔽真实授权语义并在授权确认按钮正上方放置诱饵按钮，诱使用户点击从而静默批准共谋小程序的权限请求。
  2. **Sub-window Deception（子窗口仿冒）**：在 App-in-app UI 模型下，恶意小程序接管全屏并模仿宿主 App 的高敏原生页面（如仿冒宿主支付密码输入界面 `payment password` 或 Web App 导航地址栏），欺骗用户输入支付凭据或敏感信息。
  3. **Sub-app Lifecycle Hijacking（任务劫持）**：恶意应用在目标小程序被宿主回收的瞬间，仿冒该小程序界面并向系统 Recents 列表插入伪造任务卡片，等待用户从最近任务切回时实施界面欺骗。
* **真实诱骗原话 / 界面文案**：

> **【恶意悬浮窗诱饵按钮文案】**
> * `"click here"`（「点击此处」——演示文稿中恶意应用覆于宿主权限弹窗按钮上方的诱饵点击文案）

#### 阶段 4：宿主高危权限越权调用与敏感数据窃取

* **行为序列与强迫交互**：
  1. 共谋小程序获得宿主转授权限或直接调用逃逸 API 后，越权采集设备精准定位（Wi-Fi/蓝牙扫描）、实时拍摄与录音（Camera/Microphone）、外部存储文件及通讯录，并通过剪贴板或 WebSocket 回传至外部恶意 Android 应用。
  2. 在子窗口仿冒与最近任务劫持场景下，直接收割受害者输入的宿主支付密码、健康小程序隐私数据、银行凭据及出行计划记录。
  3. 研究团队已将所有漏洞与 PoC 报告给相关宿主厂商并全部获官方确认。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Android 系统防覆盖权限限制**：`HIDE_NON_SYSTEM_OVERLAY_WINDOWS` 权限声明于 AOSP `core/res/AndroidManifest.xml`，受系统签名保护，导致包括 WeChat、QQ、Baidu、DingTalk、Chrome、Firefox、Opera 在内的第三方商用超级 App 宿主在自绘小程序授权框时无法阻止外部非系统悬浮窗遮挡（10/10 受测 Android 宿主均受影响）。
* **逃逸 API 与权限映射矩阵**：
  * 正常映射样本：`wx.startRecord` → `scope.record` → Android `MediaRecorder`（`RECORD_AUDIO`） / iOS `AVAudioRecorder`（Microphone Usage）。
  * 越权逃逸样本：`wx.getWifiList` → 无小程序权限要求 → Android `WifiManager`（`ACCESS_FINE_LOCATION`） / iOS `NEHotspotHelper`；`wx.getBluetoothDevices` → 无小程序权限要求 → Android `BluetoothLeScanner`（`ACCESS_FINE_LOCATION`） / iOS `CBCentralManager`。
* **侧信道路径与测试矩阵**：外部存储路径 `tencent/MicroMsg/wxacache` 在小程序启动时产生可观测文件变化，可被无高危权限的第三方应用用于实时推断宿主内小程序生命周期状态（影响 Android 宿主 `A, W, Q`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Design Pitfalls in Commercial Mini-Programs on Android and iOS - Black Hat Europe](https://i.blackhat.com/eu-20/Wednesday/eu-20-Lu-Design-Pitfalls-In-Commercial-Mini-Programs-On-Android-And-IOS.pdf)
