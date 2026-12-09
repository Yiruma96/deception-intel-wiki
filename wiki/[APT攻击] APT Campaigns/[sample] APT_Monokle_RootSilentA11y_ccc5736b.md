# [sample] APT_Monokle_RootSilentA11y_ccc5736b（俄罗斯 STC Monokle APT：XOR 二阶段开机先试 Root 静默写库自授 AndroidSecurity 无障碍）

* **攻击类型**：APT 定向移动间谍木马 · Android 伪装工具应用搭载 XOR 二阶段载荷，采用“Root Shell 静默写库自授权优先 + 无 Root 时零引导直跳系统无障碍设置页”双模提权架构
* **活跃时间与地区**：2019 年 · 俄罗斯特种技术中心（STC）关联样本（隶属 MalRadar 同池 25 个 Monokle 样本之一；具体受害地区与感染数量本样本档案未单独披露）
* **涉事软件与样本**：伪装桌面应用名 `Ultra GPS Logger` · 包名 `com.flashlight.ultra.gps.logger` · 伪装系统命名空间 `com.system.security_update` 与 `com.smartagents.system_service` · 恶意家族 `Monokle` · 系统无障碍列表伪装服务名 `AndroidSecurity`（`com.system.security_update.accessibility.services.AccessibilityService`，`android:description` 缺失） · 系统通知监听伪装服务名 `AndroidNotificationSecure`（`com.system.security_update.data.NotificationListener`） · 共现高危权限：`BIND_ACCESSIBILITY_SERVICE`、`CALL_PHONE`、`CAMERA`、`PACKAGE_USAGE_STATS`、`PROCESS_OUTGOING_CALLS`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`RECORD_AUDIO`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`（`AndroidManifest.xml` 共声明 35 项权限） · APK 体积 `11,702,097` 字节 · SHA-256：`ccc5736b1eb71a7783bc9fc62a5d16fabda33a306e9a842403ba24c3aac679cd` · 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Monokle_ccc5736b1eb71a77.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：应用外壳伪装与二阶段 DEX 解密加载

* **行为序列与强迫交互**：
  1. 样本以正常工具应用 `Ultra GPS Logger`（`com.flashlight.ultra.gps.logger`）作为外壳，在 `res/raw/hlp_bluetooth.html`、`hlp_provider.html`、`hlp_layout.html` 中保留 GPS 功能帮助页面用于正常业务掩护。
  2. 任意组件冷启动时，`com.flashlight.ultra.gps.logger.MyApplication_`（继承 `com.system.security_update.LoaderApp`）在 `Application.onCreate()` 静默调用 `LoaderApp.bDDiagonalsB(java.io.File)`，使用 `assets/data.e`（512 字节）作为循环密钥对 `assets/data.d`（2,588,572 字节）进行 XOR 解密，写出二阶段载荷 `payload_stage2.dex`（`dex\n035`），随后通过 `DexClassLoader.findClass("com.system.security_update.App").getMethod("init", Context.class).invoke(...)` 反射拉起核心间谍框架，全程无任何 UI 展示。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：开机/解锁广播唤醒与 Root Shell 静默自授权

* **行为序列与强迫交互**：
  1. 广播接收器 `com.system.security_update.receivers.StartBroadcastReceiver`（配置最大优先级 `priority=2147483647`）监听 `BOOT_COMPLETED`、`QUICKBOOT_POWERON`、`MY_BOOT_COMPLETED` 与 `USER_PRESENT`（屏幕解锁）广播，收到后调用 `BackgroundService.ULAbstinence_theoryje` 启动后台服务。
  2. `BackgroundService.onCreate()` 调用 `ULCabEmpty_string.ULEquiprobableaL()`，先经 `ULMedicationtK()` 轮询检测设备是否具备 Root 权限（最多轮询 30×200ms）。
  3. 若检测到 Root 权限，则直接执行 shell 命令 `settings put secure enabled_accessibility_services %accessibility:com.flashlight.ultra.gps.logger/com.system.security_update.accessibility.services.AccessibilityService` 与 `accessibility_enabled 1` 完成静默自授权，并同步写入 `enabled_notification_listeners` 及批量执行 `appops` 命令静默授予短信、通话、通讯录、录音、相机、悬浮窗（`appops set android:system_alert_window allow`）与 `WRITE_SETTINGS` 等高危权限，用户全程无感知且无需确认。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（纯后台 Root Shell 执行，未向用户展示弹窗）。

#### 阶段 3：降级零引导直跳系统设置与系统组件身份伪装

* **行为序列与强迫交互**：
  1. 若无 Root 权限导致静默写入失败，`BackgroundService$1.run` 调用 `ULCongregateZf()` 检查 `AccessibilityService.ULCatalogingVE()`；判定无障碍尚未开启时，由 `ULProduct_portabilitywB(context)` 直接调用 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))` 强行跳转系统无障碍设置页。
  2. 应用自身不提供任何前置说明弹窗、`AlertDialog`、引导 `WebView`、悬浮窗遮罩或取消/跳过按钮；若用户拒绝开启并返回，下一次 `BOOT_COMPLETED` 或 `USER_PRESENT` 解锁广播到来时将再次拉起 `BackgroundService` 重复跳转，形成跨会话反复骚扰拉起。
  3. 在系统无障碍服务列表与通知使用权列表中，样本将自身标签分别伪装为系统安全组件名称 `AndroidSecurity` 与 `AndroidNotificationSecure`，且刻意省略 `android:description` 描述字段，与桌面名 `Ultra GPS Logger` 形成错位误导用户勾选。
* **真实诱骗原话 / 界面文案**：

> **【系统设置列表伪装服务名称（`AndroidManifest.xml`）】**
> * `"AndroidSecurity"`（中文直译：安卓安全 —— 冒充系统安全组件名，且 `android:description` 留空无任何功能说明）
> * `"AndroidNotificationSecure"`（中文直译：安卓通知安全 —— 冒充系统通知安全组件，出现在系统通知使用权列表中）

#### 阶段 4：全量界面事件采集与全局窗口读取

* **行为序列与强迫交互**：
  1. 一旦授权成功，系统回调 `com.system.security_update.accessibility.services.AccessibilityService.onServiceConnected()` 启动后台事件消费线程。
  2. 依托 `res/xml/accessibility_service_config.xml` 声明的 `typeAllMask`、`flagIncludeNotImportantViews`、`flagReportViewIds` 与 `canRetrieveWindowContent=true` 全局通配能力，`onAccessibilityEvent()` 将所有触发的 `AccessibilityEvent` 与 `getRootInActiveWindow()` 节点树成对入队，用于后续界面控件文本读取与自动化操控。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **外层结构与二阶段 XOR 解密加载**：
  * 经本地 ZIP/AXML/DEX 取证核验，外层 APK 含 1 个未加壳主 DEX（`5,617,840` 字节），无商用加壳特征；`AndroidManifest.xml` 声明 35 项权限，包内含 15 份 HTML/JS 资产（含 GPS 工具帮助页）。
  * 真实恶意逻辑封装于 `assets/data.d`（`2,588,572` 字节），使用 `assets/data.e`（`512` 字节）循环 XOR 加密，解密及反射加载入口位于 `com.system.security_update.LoaderApp.onCreate` / `LoaderApp.bDDiagonalsB(java.io.File)`，解密头部为 `dex\n035`（`payload_stage2.dex`）。
* **双套仿系统命名空间与组件隐匿**：
  * 包内混用 `com.system.security_update` 与 `com.smartagents`（含 `com.smartagents.system_service.BackgroundService` 动作）两套仿系统命名空间。
  * 无障碍相关广播接收器 `AccessibilityReceiver` 使用伪 action `"just.a.filter"`，且支持通过 `setComponentEnabledSetting` 动态禁用。
* **关键硬编码命令与内部日志锚点**：
  * `com.system.security_update.ULCabEmpty_string.ULEquiprobableaL` 内置命令与日志串：`"Try to enable accessibility"`、`"settings put secure enabled_accessibility_services %accessibility:com.flashlight.ultra.gps.logger/com.system.security_update.accessibility.services.AccessibilityService"`。
  * `com.system.security_update.ULCabEmpty_string.ULMedicationtK` 内置字符串：`"Can't check root"`。
  * 关键方法锚点：`com.system.security_update.BackgroundService.onCreate`、`ULCabEmpty_string.ULProduct_portabilitywB`、`com.system.security_update.accessibility.services.AccessibilityService.onServiceConnected`、`res/xml/accessibility_service_config.xml`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Lookout Discovers Monokle Threat Report](https://www.lookout.com/documents/threat-reports/lookout-discovers-monokle-threat-report.pdf)
  * 归属父级事件档案：`wiki/[APT攻击] APT Campaigns/[APT] Monokle俄罗斯STC定向安卓间谍框架：Root静默写入与Xposed钩子免注册劫持无障碍.md`
* **真实下载样本**：
  * 完整 SHA-256：`ccc5736b1eb71a7783bc9fc62a5d16fabda33a306e9a842403ba24c3aac679cd`
  * 本地 `样本总库_All_Samples` 路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Monokle_ccc5736b1eb71a77.apk`
  * 其他本地留存路径：[Monokle__ccc5736b1e.apk](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/android/%E6%A0%B7%E6%9C%AC%E5%BA%93/%E6%81%B6%E6%84%8F%E6%A0%B7%E6%9C%AC/Monokle__ccc5736b1e.apk) · [静态审计报告.md](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/02_%E8%B7%91%E9%80%9A%E6%9C%89UTG%E4%BD%86%E6%9C%AA%E8%A7%A6%E5%8F%91%E6%97%A0%E9%9A%9C%E7%A2%8D/Monokle__ccc5736b1e/%E9%9D%99%E6%80%81%E5%AE%A1%E8%AE%A1%E6%8A%A5%E5%91%8A.md)
