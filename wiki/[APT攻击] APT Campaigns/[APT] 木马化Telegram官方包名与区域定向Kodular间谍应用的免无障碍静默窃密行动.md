# [APT] 木马化Telegram官方包名与区域定向Kodular间谍应用的免无障碍静默窃密行动

* **攻击类型**：定向移动监控与即时通讯间谍软件（Android）· 官方客户端全功能重打包、低权限低代码社群诱饵封装、电池优化白名单死循环强迫、桌面入口隐藏及免无障碍声明窃密
* **活跃时间与地区**：2021 年（`Boogr-IMSpy` 实样）至 2025–2026 年（`MalwareBazaar_Live` 捕获实样） · 重点波及南亚区域特定宗教/社会社群（印度喀拉拉邦）及定向即时通讯监控目标；在野具体感染数量与波及设备总数未公开披露
* **涉事软件与样本**：
  * **样本 1（重打包官方 Telegram）**：`Telegram` · 包名 `org.telegram.messenger` · SDK `31` · 体积 `89,981,574` 字节 · Manifest 声明 `35`–`60` 项权限（含 `READ_CONTACTS`、`REQUEST_INSTALL_PACKAGES`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`），**零无障碍服务声明** · 伪造极简自签名证书 `Common Name: je, Organizational Unit: 1, Organization: 1, Locality: 1, State/Province: 1, Country: 1` · 恶意家族 `Trojanized-Telegram-APT` · 能力含 `MediaProjection` 屏幕录制（`createVirtualDisplay`）、`DeviceAdmin` 重置锁屏密码（`device_admin_reset_pwd`）、`PackageInstaller` 静默会话安装（`package_installer_session`）、动态 DEX 加载（`dynamic_dex_loader`）及锁屏 PIN 检查（`keyguard_pin_check`） · SHA-256 `4f2de912db0bed6a882b61766e45a5f07003c040505456d36135a9d61c4a7e42`（本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Trojanized-Telegram-APT_4f2de912db0bed6a.apk`；归档包：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/Trojanized-Telegram-APT_4f2de912db0b_4f2de912db0bed6a882b61766e45a5f07003c040505456d36135a9d61c4a7e42.zip`）
  * **样本 2（区域定向 Kodular 低代码间谍应用）**：`ExMuslims of Kerala` · 包名 `io.kodular.medialiveindia.ExMuslims_Of_Kerala` · SDK `30` · 体积 `5,938,157` 字节 · Manifest **仅声明 5 项常规权限且零无障碍服务注册** · 签名证书 `Common Name: medialiveindia@gmail.com, Organization: AppInventor for Android, Country: US` · 恶意家族 `Targeted-KodularSpy` · DEX 实测命中 `dynamic_dex_loader`、`type_accessibility_overlay`、`keyguard_pin_check`、`webview_js_interface`、`a11y_find_by_id`、`a11y_find_by_text` · SHA-256 `3d1ef5f0be8b278f033b80e11b939a6640390597fae885325fa7e91479028a98`（本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Targeted-KodularSpy_3d1ef5f0be8b278f.apk`；归档包：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/Targeted-KodularSpy_3d1ef5f0be8b_3d1ef5f0be8b278f033b80e11b939a6640390597fae885325fa7e91479028a98.zip`）
  * **样本 3（假系统更新定向 IM 监控组件）**：`System Update` · 包名 `com.update.system.important` · TargetSDK `21` · 体积含单 DEX `3,105,724` 字节 · Manifest 声明 `32`–`35` 项权限（含 `BIND_ACCESSIBILITY_SERVICE`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`SYSTEM_ALERT_WINDOW`、`CALL_PHONE`、`CAMERA`、`PROCESS_OUTGOING_CALLS`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`RECORD_AUDIO`） · 签名证书为泄露的 AOSP 测试密钥（`Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: California, Country: US`） · 无障碍服务组件 `com.update.system.important.collector.socialmessages.accessibility.MyAccessibilityService`（列表显示名 `"Android Service"`，缺省 `android:description` 与 `android:settingsActivity`，限定监听 `com.facebook.orca,com.whatsapp`） · 恶意家族 `Boogr-IMSpy`（Zimperium 披露 `boogr`） · SHA-256 `96de80ed5ff6ac9faa1b3a2b0d67cee8259fda9f6ad79841c341b1c3087e4c92`（本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Boogr-IMSpy_96de80ed5ff6ac9f.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：精准伪装投放与低戒心入口诱导

* **行为序列与强迫交互**：
  1. **重打包官方包名变体（`Trojanized-Telegram-APT`）**：攻击者直接沿用 Telegram 官方包名 `org.telegram.messenger` 与完整 `89.9 MB` 客户端界面进行重打包，但使用极简伪造证书（`CN=je, O=1, C=1`）签名分发，借真实可用的即时通讯功能降低目标人群核查意愿。
  2. **区域宗教社群低代码诱饵变体（`Targeted-KodularSpy`）**：针对印度喀拉拉邦特定宗教与社会社群（Ex-Muslims of Kerala），利用 `AppInventor / Kodular` 低代码平台构建 `ExMuslims of Kerala`（`io.kodular.medialiveindia.ExMuslims_Of_Kerala`），仅在 Manifest 中声明 5 项普通权限，规避基于“高危权限堆叠”的安全审查。
  3. **假系统更新变体（`Boogr-IMSpy`）**：以 `"System Update"` 名义与泄露的 AOSP 平台测试密钥签名分发，注册 `LAUNCHER` 与 `LEANBACK_LAUNCHER` 双桌面入口；冷启动 `MainActivity` 采用全屏无标题半透明主题（`Theme.Translucent.NoTitleBar.Fullscreen`）且设置 `excludeFromRecents=true`，屏幕上不绘制任何应用自绘引导页，仅呈现短暂空白闪烁。
* **真实诱骗原话 / 界面文案**：

> **【桌面应用图标与展示名称】**
> * `"Telegram"`（冒用官方包名 `org.telegram.messenger`）
> * `"ExMuslims of Kerala"`（面向喀拉拉邦特定宗教与社会社群定制）
> * `"System Update"`（`Boogr-IMSpy` 桌面入口显示名）

#### 阶段 2：规避无障碍主路径或通过低戒心系统框循环强迫

* **行为序列与强迫交互**：
  1. **免无障碍声明路径（`Trojanized-Telegram-APT` 与 `Targeted-KodularSpy`）**：两类在野实样均在 `AndroidManifest.xml` 中保持**零 `AccessibilityService` 服务声明**，全包不构造冷启动跳转无障碍设置页面的强迫循环，绕过常规针对无障碍服务的静态检测与用户弹窗警觉。
  2. **电池优化白名单 500ms 死循环强迫（`Boogr-IMSpy`）**：样本同样不在冷启动阶段引导或跳转 `ACTION_ACCESSIBILITY_SETTINGS`，而是仅针对低戒心系统权限 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 发起强迫。`MainActivity.checkBattery()` 检测到未加入白名单时立即通过 `startActivityForResult(intent, 23)` 拉起系统电池优化页，并启动 `Timer`（初始延迟 `1000ms`、周期 `500ms`）在 `MainActivity$1.run` 中持续轮询授权标记；一旦用户拒绝或返回，每 500ms 强制再次拉起系统授权框，无任何跳过或取消按钮。
* **真实诱骗原话 / 界面文案**：本阶段系统授权弹窗文本由 Android 系统原生提供，各样本未在应用界面中绘制自研文字引导。

#### 阶段 3：前台常驻掩护、桌面图标自隐藏与静默权限沉淀

* **行为序列与强迫交互**：
  1. **前台更新通知掩护与桌面入口消除（`Boogr-IMSpy`）**：获取电池优化豁免后，`MainActivity.runApp()` 启动 `GoogleServices` 前台服务并在通知栏持续悬挂更新检查通知；紧接着 `runApp()` 与 `GoogleServices.onCreate()` 调用 `Utility.hideIcon()`，通过 `setComponentEnabledSetting(COMPONENT_ENABLED_STATE_DISABLED, DONT_KILL_APP)` 禁用 `MainActivity` 与 `LeanbackLauncherActivity`，使桌面图标立即消失，切断用户回查或卸载路径。
  2. **中性化无障碍服务标签隐藏（`Boogr-IMSpy`）**：在系统“无障碍 → 已安装服务”列表中，该样本的无障碍组件将其名称设为通用中性词 `"Android Service"`，且在 `accessibility_service_config.xml` 中刻意省略 `android:description` 与 `android:settingsActivity`，令系统详情页描述彻底留白，掩盖其与 `"System Update"` 的身份错配。
  3. **低代码/动态加载隐蔽落地（`Trojanized-Telegram-APT` & `Targeted-KodularSpy`）**：重打包 Telegram 与 Kodular 间谍应用则保持正常应用表层交互，在后台通过内置 `dynamic_dex_loader`（及 Kodular 内嵌 WebView JS 接口 `webview_js_interface`）按需加载后续恶意载荷，无需预先暴露可疑的无障碍服务条目。
* **真实诱骗原话 / 界面文案**：

> **【通知栏伪装系统更新前台通知（`Boogr-IMSpy`）】**
> * 标题：`"System Update"`（“系统更新”）
> * 正文：`"Searching for update"`（“正在搜索更新”）
>
> **【系统无障碍服务列表项名称（`Boogr-IMSpy`）】**
> * `"Android Service"`（“安卓服务”，功能说明字段刻意留白）

#### 阶段 4：免无障碍屏幕/密码收割与定向 IM 聊天明文窃密

* **行为序列与强迫交互**：
  1. **屏幕录制、设备改密与静默装包（`Trojanized-Telegram-APT`）**：重打包 Telegram 实样在 DEX 层面内嵌 `MediaProjection`（`createVirtualDisplay`）屏幕捕获能力与 `device_admin_reset_pwd`、`keyguard_pin_check`、`package_installer_session`、`a11y_find_by_text` 模块，配合官方通讯录读取（`READ_CONTACTS`）、悬浮窗覆盖（`SYSTEM_ALERT_WINDOW`）及动态加载 DEX 实现持久监控与远程指令落地。
  2. **低权限覆盖层与动态载荷窃密（`Targeted-KodularSpy`）**：仅声明 5 项权限的 `ExMuslims of Kerala` 实样通过动态 DEX 加载器（`dynamic_dex_loader`）在运行时下发并执行隐蔽模块，DEX 字节特征命中 `type_accessibility_overlay` 覆盖层、`keyguard_pin_check` 锁屏凭证校验及 `webview_js_interface` JS 桥交互窃密。
  3. **定向劫持端到端加密聊天明文（`Boogr-IMSpy`）**：一旦目标设备中的 `"Android Service"` 无障碍服务处于启用状态，每当用户打开 `WhatsApp`（`com.whatsapp`）或 `Facebook Messenger`（`com.facebook.orca`），`MyAccessibilityService.onAccessibilityEvent()` 立即触发异步任务读取 `getRootInActiveWindow()` 节点树，并分别交由 `WhatsProcessManager` 与 `MessagesProcessManager` 提取端到端加密聊天界面的明文会话内容；同时通过 `GoogleServices.checkForCommands` 监听 Firebase/FCM 远程命令，配合亮灭屏与充电广播每 120 秒节流拉起 `Main2Activity` 维持保活，将窃取数据回传至以字符数组拼接混淆的后端接口（`ConstantAppString.MAIN_URL_WAL/ABD/OTH`）。
* **真实诱骗原话 / 界面文案**：本阶段均为后台静默截屏、节点解析或动态加载执行，原文与实样未披露额外的终端诱骗对话文案。

---

### 真实样本静态逆向与代码对抗特征

* **本地未加壳实样确定性字节特征**：
  * **`Trojanized-Telegram-APT`（`4f2de912db0bed6a882b61766e45a5f07003c040505456d36135a9d61c4a7e42`）**：含 4 个未加壳 DEX（总计 `23,434,252` 字节），无商用加壳特征；内嵌 HTML/JS 资产 1 份；`AndroidManifest.xml` **零无障碍服务注册**却保留全量官方 Telegram 界面与逻辑，签名证书伪造为单字符极简主体（`CN=je, OU=1, O=1, L=1, ST=1, C=1`），DEX 命中 `MediaProjection`、`createVirtualDisplay`、`AccessibilityNodeInfo`、`device_admin_reset_pwd`、`package_installer_session`、`dynamic_dex_loader`。
  * **`Targeted-KodularSpy`（`3d1ef5f0be8b278f033b80e11b939a6640390597fae885325fa7e91479028a98`）**：含 2 个未加壳 DEX（总计 `10,828,756` 字节），无商用加壳特征；Manifest 仅声明 5 项普通权限且零无障碍声明；基于 `Kodular / AppInventor` 低代码框架封装却在 DEX 中内置 `dynamic_dex_loader`、`type_accessibility_overlay`、`keyguard_pin_check`、`webview_js_interface`、`a11y_find_by_id`、`a11y_find_by_text`。
  * **`Boogr-IMSpy`（`96de80ed5ff6ac9faa1b3a2b0d67cee8259fda9f6ad79841c341b1c3087e4c92`）**：含 1 个未加壳 DEX（`3,105,724` 字节），无 `assets/` 目录与本地教学引导页；采用 `char` 数组逐字符拼接后端 URL（`ConstantAppString.MAIN_URL_*`）规避静态字符串检索；关键代码锚点包括：
    * `res/xml/accessibility_service_config.xml`：声明 `canRetrieveWindowContent="true"`、`packageNames="com.facebook.orca,com.whatsapp"`、`typeAllMask`，刻意缺省 `android:description` 与 `android:settingsActivity`。
    * `com.update.system.important.MainActivity#checkBattery` 与 `MainActivity$1#run`：500ms 定时周期轮询并重拉系统电池优化白名单页。
    * `com.update.system.important.utility.Utility#hideIcon`：禁用 `MainActivity` 与 `LeanbackLauncherActivity` 实现双桌面入口互斥隐藏。
    * `com.update.system.important.collector.socialmessages.accessibility.MyAccessibilityService#onAccessibilityEvent`：异步抓取 `getRootInActiveWindow()` 并交由 `WhatsProcessManager` / `MessagesProcessManager` 解析聊天明文。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [New Advanced Android Malware Posing as "System Update" (Zimperium Blog)](https://blog.zimperium.com/new-advanced-android-malware-posing-as-system-update/)
* **真实下载样本**：
  * **样本 1（`Trojanized-Telegram-APT` · `MalwareBazaar_Live`）**：SHA-256 `4f2de912db0bed6a882b61766e45a5f07003c040505456d36135a9d61c4a7e42` · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Trojanized-Telegram-APT_4f2de912db0bed6a.apk`（原始加密归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/Trojanized-Telegram-APT_4f2de912db0b_4f2de912db0bed6a882b61766e45a5f07003c040505456d36135a9d61c4a7e42.zip`）
  * **样本 2（`Targeted-KodularSpy` · `MalwareBazaar_Live`）**：SHA-256 `3d1ef5f0be8b278f033b80e11b939a6640390597fae885325fa7e91479028a98` · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Targeted-KodularSpy_3d1ef5f0be8b278f.apk`（原始加密归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/Targeted-KodularSpy_3d1ef5f0be8b_3d1ef5f0be8b278f033b80e11b939a6640390597fae885325fa7e91479028a98.zip`）
  * **样本 3（`Boogr-IMSpy` · `MalRadar_2014_2021` / `Pool02_UTG_NoA11y`）**：SHA-256 `96de80ed5ff6ac9faa1b3a2b0d67cee8259fda9f6ad79841c341b1c3087e4c92` · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Boogr-IMSpy_96de80ed5ff6ac9f.apk`（本地实测副本：[boogr__96de80ed5f.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/boogr__96de80ed5f.apk)）
