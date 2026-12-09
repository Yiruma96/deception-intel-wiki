# [sample] 俄罗斯 STC APT Monokle 木马化 Signal（79 权限、伪 Microsoft 证书与 AndroidSecurity 后台连续拉权实样）

* **攻击类型**：APT 移动间谍软件 · 官方加密通讯应用重打包木马化、伪造系统安全组件名与后台线程无提示连续拉起系统授权页
* **活跃时间与地区**：2019 年 Lookout 公开披露并收录于 MalRadar 样本集 · 归因关联俄罗斯特种技术中心（STC）定向监控活动 · 具体发案数、受害地区与感染规模原始记录未披露
* **涉事软件与样本**：伪装宿主应用 `Signal`（盗用官方包名 `org.thoughtcrime.securesms`，`2019`，`targetSdk 26`，APK 体积 `40,632,703` 字节，含 `3` 个未加壳 DEX、共计 `3,592` 条目） · 恶意内部模块包名 `com.system.security_update` · 伪造自签证书（`META-INF/MY.RSA`）：`Common Name: Devid Mur, Organizational Unit: Devoloper, Organization: Microsoft, Locality: CA, State/Province: CA, Country: 01`（`Devoloper` 存在拼写错误） · 恶意家族 `Monokle`（`Monokle-STC-APT`） · 伪装无障碍服务 `com.system.security_update.accessibility.services.AccessibilityService`（系统列表显示标签 `AndroidSecurity`，`android:description` 缺失） · 伪装通知监听服务 `com.system.security_update.data.NotificationListener`（系统列表显示标签 `AndroidNotificationSecure`） · 声明权限计 `79` 项，高危权限含 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`PACKAGE_USAGE_STATS`、`WRITE_SETTINGS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`RECORD_AUDIO`、`CAMERA`、`CALL_PHONE`、`PROCESS_OUTGOING_CALLS` 及 `MediaProjection` 录屏能力 · SHA-256：`61f9f376728b19a992d6ea5bddb907eaeabf5fa85aaf97bd4c5d4030b523d9a7` · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Monokle-STC-APT_61f9f376728b19a9.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：主流加密通讯客户端重打包与伪造签名投递

* **行为序列与强迫交互**：
  1. 攻击者将 Monokle 间谍模块（`com.system.security_update`）植入开源加密通讯应用 Signal 外壳中，盗用官方包名 `org.thoughtcrime.securesms`、桌面显示名 `Signal` 与完整聊天业务外壳，构成跨四大主流加密通讯客户端（Skype、Telegram、BBM、Signal）的木马化投递体系。
  2. 样本在 `AndroidManifest.xml` 中累计声明 `79` 项权限，涵盖短信收发、通讯录、通话记录、录音、拍照、悬浮窗与无障碍服务，并使用伪造 `Organization: Microsoft`、拼写错乱为 `Organizational Unit: Devoloper`、`Common Name: Devid Mur` 的自签证书重打包分发。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：后台服务受控唤醒并无提示连续拉起三项受限设置页

* **行为序列与强迫交互**：
  1. 应用不在前台展示任何说明弹窗、WebView 教学页或悬浮引导遮罩。当独立进程后台服务 `com.system.security_update.BackgroundService` 启动执行 `onCreate()` 时，先在 `App.reInit` 后广播 `CLIENT_SERVICE_START` 并读取 `wQuqU` 加密配置；若 `wQqKkQm().wQBu` 为假，则启动后台线程 `wQLKWN.INSTANCE`。
  2. 后台线程回调 `BackgroundService.wQqpwMU()` 后，仅在远端/加密配置开关 `wQuqU.getInstance().wQlkkq()` 为真时，调用 `wQqBQ.wQnm()` 依次触发多个系统授权跳转（包括 `wQUWQp`、`wQvQmN`、`wQlMupM`、`wQuiNB`、`wQQiP`、`wQNILMU`）：
     * **悬浮窗授权页**：`wQlMupM()` 在 `SDK >= 23` 且 `Settings.canDrawOverlays()` 为 `false` 时，直接发起 `android.settings.action.MANAGE_OVERLAY_PERMISSION`（定向 `package:org.thoughtcrime.securesms`），应用未附加任何前置解释，且无取消或跳过出口。
     * **无障碍设置列表**：`wQQiP()` 判定 `AccessibilityService.wQqp(App.getContext())` 为 `false` 时，直接执行 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS").addFlags(FLAG_ACTIVITY_NEW_TASK))`。
     * **通知使用权页面**：`wQNILMU()` 在 `SDK >= 22` 且 `NotificationListener.wQMwn()` 为 `false` 时，直接拉起 `android.settings.ACTION_NOTIFICATION_LISTENER_SETTINGS`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：系统列表伪装系统安全组件名与拒权反馈重跳循环

* **行为序列与强迫交互**：
  1. 进入系统设置后，用户无法在无障碍列表与通知使用权列表中看到宿主应用 `Signal` 或 `org.thoughtcrime.securesms` 的名称：样本在 `AndroidManifest.xml` 中将无障碍服务 `android:label` 伪装为 `AndroidSecurity`，且刻意在 `res/xml/accessibility_service_config.xml` 中完全省略 `android:description`（导致详情页功能描述区为空，用户难以察觉其全局读屏能力）；同模块通知监听服务 `NotificationListener` 则将 `android:label` 伪装为 `AndroidNotificationSecure`。
  2. 后台线程 `wQLKWN.run` 持续循环回调 `wQqpwMU()`，以 `AccessibilityService.wQqp()`（服务是否已启用）作为唯一判定条件；若用户未开启权限并按返回键退出系统设置页，应用不提供「暂不开启」或功能降级路径，而是再次通过 `startActivity` 强行拉回受限系统设置页直至全部获权。
* **真实诱骗原话 / 界面文案**：

> **【系统设置列表伪装服务名称（`AndroidManifest.xml` 声明）】**
> * `"AndroidSecurity"`（“安卓安全”——无障碍服务 `com.system.security_update.accessibility.services.AccessibilityService` 的系统列表显示名称，描述区留空以仿冒系统安全组件）
> * `"AndroidNotificationSecure"`（“安卓通知安全”——通知监听服务 `com.system.security_update.data.NotificationListener` 的系统列表显示名称，仿冒系统通知安全组件）

#### 阶段 4：全局无障碍事件入队采集与多维设备窃密

* **行为序列与强迫交互**：
  1. 一旦用户开启 `AndroidSecurity`，`com.system.security_update.accessibility.services.AccessibilityService` 触发 `onServiceConnected()` 并启动后台消费线程。
  2. 服务配置了 `typeAllMask`、`flagIncludeNotImportantViews` 与 `canRetrieveWindowContent="true"`，监听范围覆盖全设备所有应用（未限定 `packageNames`）；`onAccessibilityEvent()` 静默将全部无障碍事件及窗口节点内容持续写入阻塞队列 `wQii`（`LinkedBlockingQueue`），配合同包声明的短信读写（`READ_SMS`/`RECEIVE_SMS`/`SEND_SMS`）、通话/通讯录、录音、相机及 `MediaProjection`/`createVirtualDisplay` 录屏能力实现全方位监视。
  3. 该样本的 DEX 代码中未发现通过无障碍服务自点确认或使用 `GLOBAL_ACTION_BACK`/`HOME` 阻止撤权的界面对抗逻辑（同族样本的撤权对抗主要由 Root 侧静默改写系统 `settings` 数据库实现）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **样本物理指纹与未加壳取证（实样 `61f9f376...apk`）**：
  * APK 全长 `40,632,703` 字节，ZIP 容器内含 `3,592` 个条目及 `3` 个未加壳 DEX（未命中商用加壳特征）。
  * 签名文件为 `META-INF/MY.RSA`，证书主题字段伪造 `O=Microsoft`、`CN=Devid Mur`、`OU=Devoloper`、`L=CA`、`ST=CA`、`C=01`；宿主 `package="org.thoughtcrime.securesms"` 与真实代码命名空间 `com.system.security_update` 分离。
* **后台连续拉起受限设置控制流与无障碍配置锚点**：
  * 核心代码路径：`com.system.security_update.BackgroundService.onCreate` → 线程 `wQLKWN.INSTANCE` → `BackgroundService.wQqpwMU` 校验加密开关 `wQuqU.getInstance().wQlkkq()` → `com.system.security_update.wQqBQ.wQnm` 顺序调用 `wQlMupM`（悬浮窗授权）、`wQQiP`（无障碍设置）、`wQNILMU`（通知使用权）。
  * 核心静态字符串与类特征：

```text
AndroidManifest.xml:
  package="org.thoughtcrime.securesms" (android:label="Signal", targetSdkVersion=26, 79 permissions)
  service: com.system.security_update.accessibility.services.AccessibilityService (android:label="AndroidSecurity")
  service: com.system.security_update.data.NotificationListener (android:label="AndroidNotificationSecure")

res/xml/accessibility_service_config.xml:
  accessibilityEventTypes="typeAllMask"
  accessibilityFlags="flagIncludeNotImportantViews"
  canRetrieveWindowContent="true"
  canPerformGestures="false"
  isAccessibilityTool="false"
  (android:description 缺失; 未限定 packageNames)

Code Anchors:
  com.system.security_update.wQqBQ.wQQiP   -> Intent("android.settings.ACCESSIBILITY_SETTINGS") + FLAG_ACTIVITY_NEW_TASK
  com.system.security_update.wQqBQ.wQNILMU -> Intent("android.settings.ACTION_NOTIFICATION_LISTENER_SETTINGS")
  com.system.security_update.wQqBQ.wQlMupM -> Intent("android.settings.action.MANAGE_OVERLAY_PERMISSION", "package:org.thoughtcrime.securesms")
```

* **静态对抗特征**：
  * **零应用侧文本规避**：全包仅存在 1 处 `ACCESSIBILITY_SETTINGS` 字面量且紧邻 `startActivity`，不包含任何 `Dialog`、`Toast`、`WebView` 或半透明引导遮罩，使纯依赖应用内诱导弹窗文本的检测逻辑无法在跳转前捕获线索。
  * **系统列表身份错配与空描述隐蔽**：宿主以 `Signal` 示人，而系统设置界面仅暴露 `AndroidSecurity` 与 `AndroidNotificationSecure`，且省略 `android:description` 隐藏读屏能力提示。
  * **类/方法名混淆与配置门控**：跳转调度类与方法采用混淆命名（`wQqBQ`、`wQnm`、`wQQiP`、`wQlMupM`、`wQNILMU`），并受下发加密配置 `wQuqU.wQlkkq()` 控制是否触发拉页循环。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Lookout Threat Report: Lookout Discovers Monokle (PDF)](https://www.lookout.com/documents/threat-reports/lookout-discovers-monokle-threat-report.pdf)
  * 关联父级事件档案：`wiki/[APT攻击] APT Campaigns/[APT] Monokle俄罗斯STC定向安卓间谍框架：Root静默写入与Xposed钩子免注册劫持无障碍.md`
* **真实下载样本**：
  * 所属数据集：`MalRadar_2014_2021` · 完整 SHA-256：`61f9f376728b19a992d6ea5bddb907eaeabf5fa85aaf97bd4c5d4030b523d9a7`
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Monokle-STC-APT_61f9f376728b19a9.apk`
  * 本地原始样本库路径：[Monokle__61f9f37672.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Monokle__61f9f37672.apk)
