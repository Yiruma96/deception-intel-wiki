# [sample] APT_Boogr_SystemUpdate_AndroidService_WhatsAppMessengerSpy_96de80ed（定向 IM 间谍样本 System Update：电池白名单强迫授权、图标隐藏与定向窃取 WhatsApp/Messenger）

* **攻击类型**：APT 定向即时通讯监控（Android）· 假系统更新伪装、电池优化白名单死循环强迫、桌面图标自隐藏及定向无障碍聊天明文窃取
* **活跃时间与地区**：2021 年样本（`MalRadar_2014_2021` / `Pool02_UTG_NoA11y`）；Zimperium 披露（`boogr` 家族，原文未披露具体感染数量与区域分布）
* **涉事软件与样本**：
  * **伪装应用**：`System Update`（包名 `com.update.system.important`，TargetSDK `21`，含 1 个未加壳 DEX 共 `3,105,724` 字节，Manifest 实测声明 `32`–`35` 项权限）
  * **签名证书**：泄露的 AOSP 测试密钥（Subject：`Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: California, Country: US`）
  * **无障碍服务组件**：`com.update.system.important.collector.socialmessages.accessibility.MyAccessibilityService`（列表显示名 `accessibility_service_label` 为中性词 `"Android Service"`，未声明 `android:description` 与 `android:settingsActivity`；`canRetrieveWindowContent=True`、`canPerformGestures=False`、`isAccessibilityTool=False`，限定监听包名 `com.facebook.orca,com.whatsapp`）
  * **恶意家族**：`Boogr-IMSpy`
  * **高危权限与能力**：`BIND_ACCESSIBILITY_SERVICE`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`SYSTEM_ALERT_WINDOW`、`MediaProjection`、`CALL_PHONE`、`CAMERA`、`PROCESS_OUTGOING_CALLS`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`RECORD_AUDIO`；DEX 命中 `a11y_find_by_id`、`a11y_find_by_text`、`a11y_window_content`、`keyguard_pin_check`、`package_installer_session`、`type_accessibility_overlay`
  * **SHA-256**：`96de80ed5ff6ac9faa1b3a2b0d67cee8259fda9f6ad79841c341b1c3087e4c92`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Boogr-IMSpy_96de80ed5ff6ac9f.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假系统更新伪装与透明无界冷启动

* **行为序列与强迫交互**：
  1. 样本以 `System Update`（系统更新）名义与泄露的 AOSP 平台测试密钥签名分发，配置 `LAUNCHER` 与 `LEANBACK_LAUNCHER` 双桌面入口。
  2. 用户点击图标冷启动 `com.update.system.important.MainActivity` 后，该 Activity 采用全屏无标题半透明主题（`Theme.Translucent.NoTitleBar.Fullscreen`）且设置 `excludeFromRecents=true`，屏幕上不绘制任何应用自绘引导或说明页，仅呈现短暂空白闪烁。
* **真实诱骗原话 / 界面文案**：

> **【桌面应用图标名称】**
> * `"System Update"`（“系统更新”）

#### 阶段 2：电池优化白名单 500ms 死循环强迫授权

* **行为序列与强迫交互**：
  1. 应用刻意不在冷启动阶段弹窗引导或跳转无障碍设置（全包未构造任何 `ACTION_ACCESSIBILITY_SETTINGS` 跳转），仅针对低戒心权限 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 发起强迫。
  2. `MainActivity.checkBattery()` 检测到尚未加入电池优化白名单时，立即通过 `startActivityForResult(intent, 23)` 拉起系统电池优化设置页要求点击允许。
  3. 同时启动 `Timer` 以 1000ms 初始延迟、500ms 周期反复执行 `MainActivity$1.run` 回调检查授权标记；若用户拒绝或返回且未授予权限，每 500ms 再次强制拉起系统授权页，无任何跳过或取消按钮。
* **真实诱骗原话 / 界面文案**：本阶段系统页文本由 Android OS 原生提供，应用自身未绘制任何引导文字。

#### 阶段 3：假更新前台常驻通知与桌面入口隐藏

* **行为序列与强迫交互**：
  1. 获得电池白名单或满足条件后，`MainActivity.runApp()` 启动 `GoogleServices` 前台服务，在系统通知栏持续展示伪装为系统更新检查的常驻通知。
  2. `runApp()` 与 `GoogleServices.onCreate()` 随即调用 `Utility.hideIcon()`，通过 `setComponentEnabledSetting(COMPONENT_ENABLED_STATE_DISABLED, DONT_KILL_APP)` 禁用 `MainActivity` 与 `LeanbackLauncherActivity`，使桌面图标立即消失，切断用户回查应用详情或撤销权限的直观入口。
* **真实诱骗原话 / 界面文案**：

> **【通知栏伪装系统更新前台通知】**
> * 标题：`"System Update"`（“系统更新”）
> * 正文：`"Searching for update"`（“正在搜索更新”）

#### 阶段 4：系统设置隐蔽标签与定向 IM 聊天界面明文窃密

* **行为序列与强迫交互**：
  1. 系统“无障碍 → 已安装服务”列表中，样本服务仅以通用中性名 `"Android Service"` 示人，且 `accessibility_service_config.xml` 刻意省略 `android:description` 与 `android:settingsActivity`，导致详情页说明完全留白，掩盖与桌面名 `"System Update"` 的身份错配。
  2. 一旦用户在系统设置中开启该服务，每当打开 `WhatsApp`（`com.whatsapp`）或 `Facebook Messenger`（`com.facebook.orca`）时，`MyAccessibilityService.onAccessibilityEvent()` 立即异步执行 `MyAccessibilityService$1.run()` 抓取 `getRootInActiveWindow()` 节点树，分别分流至 `WhatsProcessManager` 与 `MessagesProcessManager` 解析端到端加密聊天的明文界面内容。
  3. 后台通过 `GoogleServices.checkForCommands` 接收 Firebase/FCM 远程命令，配合亮灭屏与充电广播每 120 秒节流拉起 `Main2Activity` 维持活跃，并将窃取数据回传至以字符数组拼接混淆的后端接口（`ConstantAppString.MAIN_URL_WAL/ABD/OTH`）。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务列表项名称】**
> * `"Android Service"`（“安卓服务”，功能说明字段留白）

---

### 真实样本静态逆向与代码对抗特征

* **反检测与隐匿设计**：
  * 未加壳单 DEX（`3,105,724` 字节），无 `assets/` 目录与本地教学布局，采用 `char` 数组逐字符拼接后端 URL（`ConstantAppString.MAIN_URL_*`）规避静态字符串检索。
  * 双启动入口互斥隐藏（`Utility.hideIcon`）与半透明不可见 `MainActivity` 消除用户感知。
* **无障碍与核心控制代码锚点**：
  * `res/xml/accessibility_service_config.xml`：声明 `canRetrieveWindowContent="true"`、`packageNames="com.facebook.orca,com.whatsapp"`、`typeAllMask`，刻意缺省 `android:description`。
  * `com.update.system.important.MainActivity#checkBattery` & `MainActivity$1#run`：500ms 定时周期轮询重拉系统电池优化白名单页。
  * `com.update.system.important.utility.Utility#hideIcon`：禁用桌面组件实现图标隐藏。
  * `com.update.system.important.collector.socialmessages.accessibility.MyAccessibilityService#onAccessibilityEvent`：异步读取 `getRootInActiveWindow()` 并由 `WhatsProcessManager` / `MessagesProcessManager` 提取即时通讯会话明文。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [New Advanced Android Malware Posing as "System Update" (Zimperium Blog)](https://blog.zimperium.com/new-advanced-android-malware-posing-as-system-update/)
  * （关联本地主事件档案：`[APT] 木马化Telegram官方包名与区域定向Kodular间谍应用的免无障碍静默窃密行动.md`）
* **真实下载样本**：
  * **来源池**：`MalRadar_2014_2021` / `Pool02_UTG_NoA11y`
  * **SHA-256**：`96de80ed5ff6ac9faa1b3a2b0d67cee8259fda9f6ad79841c341b1c3087e4c92`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Boogr-IMSpy_96de80ed5ff6ac9f.apk`
  * **本地实测 APK 路径**：[boogr__96de80ed5f.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/boogr__96de80ed5f.apk)
  * **本地静态审计档案**：[静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/boogr__96de80ed5f/静态审计报告.md)
