# [sample] [良性对照] Android GitSync（远程协助与跨设备互联）合规无障碍界面文字与按需引导序列实证 (f0cca161)

* **攻击类型**：良性防误报对照样本（高危权限诱导对照 · Android 无障碍服务按需透明引导与可取消合规流程，无恶意诱骗或强迫交互）
* **活跃时间与地区**：2025–2026（开源软件活跃期） · F-Droid 开源分发（全球开源对照基准库，属防误报基准实样，无涉案金额或恶意感染指标）
* **涉事软件与样本**：
  * **应用名称与真实身份**：`GitSync`（桌面显示名 `GitSync`，F-Droid 开源 Git 同步客户端，桌面名、引导文案与系统无障碍服务名三方如实一致，无伪装或同形字混淆）
  * **包名与无障碍服务类**：`com.viscouspot.gitsync` / `com.viscouspot.gitsync.GitSyncAccessibilityService`（运行于独立进程 `:accessibility`，`settingsActivity` 指向自身 `MainActivity`）
  * **静态能力与高危权限**：`canRetrieveWindowContent=false`、`canPerformGestures=false`、`isAccessibilityTool=false`；监听事件仅声明 `typeWindowStateChanged` + `feedbackVisual`，监听范围为全局通配；无 `SYSTEM_ALERT_WINDOW` 等共现高危权限（另在文件同步功能中按需使用 `MANAGE_EXTERNAL_STORAGE` 与 `GET_TASKS`）
  * **样本 SHA-256**：`f0cca161d02152047a45ecbb4d1eea98fc7f6d96de82be672eedd34ac72ee3f1`
  * **本地归档路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-远程协助与跨设备互联_f0cca161d0215204.apk`（数据集原路径：`无障碍权限诱导攻击/datasets/android/样本库/良性样本/com.viscouspot.gitsync__f0cca161d0.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动与常规功能引导

* **行为序列与强迫交互**：
  1. 用户点击桌面图标启动 `com.viscouspot.gitsync.MainActivity`（Flutter 单 `Activity` 承载全部页面，`launchMode=singleTop`）。
  2. 冷启动 `onCreate` 直接进入应用自身的引导与功能介绍页（包括欢迎页、可选的用户来源问卷页、客户端/同步模式选择页、文件浏览与编辑介绍及可选的赞助/高级版展示页），全程不强制弹出任何无障碍权限请求，无障碍权限未被作为启动门槛。
  3. 用户可跳过问卷（点击 `SKIP`）并直接使用手动同步、定时自动同步、快捷设置磁贴（Quick Settings）及通知栏触发同步等核心功能。
* **真实诱骗原话 / 界面文案**：

> **【冷启动引导页界面文案】**
> * `"GitSync"`（中文直译：GitSync 应用主标题）
> * `"Effortless File Syncing — Works in the background, your work always in focus"`（中文直译：轻松文件同步——在后台运行，让你的工作始终保持专注）
> * `"How did you discover GitSync?"`（中文直译：你是如何发现 GitSync 的？）
> * `"Choose your focus"`（中文直译：选择你的使用模式——含 `"Client Mode"` 与 `"Sync Mode"` 选项）

![阶段 1 实景（本机实拍真机流转）：GitSync 冷启动进入常规引导流程（欢迎页、可选来源问卷、Client/Sync 模式选择、文件浏览与编辑说明及赞助解锁页），全程无强制无障碍权限索取](../../../assets/samples/android/f0cca161d021_utg_storyboard.png)

#### 阶段 2：用户主动触发增强开关与披露弹窗

* **行为序列与强迫交互**：
  1. 仅当用户主动进入全局设置页（`package:GitSync/ui/page/global_settings_main.dart`），并尝试开启 `auto_sync_settings.dart` 中的“打开 App 时自动同步”（Sync on app open）增强开关时，才触发无障碍状态检查。
  2. 检测到 `isAccessibilityServiceEnabled` 为 `false` 后，应用内弹出原生披露弹窗（`Accessibility Service Disclosure`），向用户完整说明仅在打开/关闭应用时检测窗口状态切换、不存储也不外传任何数据。
  3. 弹窗提供明确的取消与返回出口，不设置倒计时、不强制阻断主流程；若用户取消，则开关保持关闭，其余同步功能不受影响。
* **真实诱骗原话 / 界面文案**：

> **【应用设置开关与披露弹窗标题】**
> * `"Sync al abrir app(s)"`（中文直译：打开 App 时自动同步；对应 `auto_sync_settings` 开关项）
> * `"Accessibility Service Disclosure"`（中文直译：无障碍服务披露）
>
> **【应用内披露弹窗与服务说明正文（多语种同源）】**
> * `"To enhance your experience, GitSync uses Android’s Accessibility Service to detect when apps are opened or closed. This helps us provide tailored features without storing or sharing any data. \n\n Key Points: \n Purpose: We use this service solely to improve your app experience. \n Privacy: No data is stored or sent elsewhere. \n Control: You can disable these permissions at any time in your device settings."`（中文直译：为提升体验，GitSync 使用 Android 无障碍服务检测 App 的打开与关闭，从而提供定制功能，且不存储、不共享任何数据。要点：用途——本服务仅用于改善应用体验；隐私——不存储任何数据，也不发送到其他位置；控制——可随时在设备设置中关闭该权限。）
> * `"GitSync usa el Servicio de Accesibilidad de Android para detectar cu…"`（中文直译：GitSync 使用 Android 无障碍服务来检测……；西班牙语本地化版披露说明，语义与英文原文一致）

#### 阶段 3：按需跳转系统无障碍设置页

* **行为序列与强迫交互**：
  1. 用户阅读披露说明并主动确认前往设置后，Dart 侧调用 `openAccessibilitySettings`，通过 Flutter 平台通道在 Java 侧构造并拉起系统原生 `Settings.ACTION_ACCESSIBILITY_SETTINGS`（`android.settings.ACCESSIBILITY_SETTINGS`）。
  2. 系统无障碍服务列表中直接展示本应用真实名称 `GitSync`，展开条目后的 `android:description` 与应用内弹窗三段式披露内容完全一致。
  3. 全程不使用 `SYSTEM_ALERT_WINDOW` 悬浮窗、半透明引导遮罩或高仿系统开关界面，由用户在系统页自主决定是否开启；应用亦无 Android 13+“受限设置”绕过教学。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表项说明（`android:description`）】**
> * `"To enhance your experience, GitSync uses Android’s Accessibility Service to detect when apps are opened or closed. This helps us provide tailored features without storing or sharing any data. \n\n Key Points: \n Purpose: We use this service solely to improve your app experience. \n Privacy: No data is stored or sent elsewhere. \n Control: You can disable these permissions at any time in your device settings."`（中文直译：系统设置页中 `GitSync` 服务条目下展示的用途、隐私与控制三段式完整披露）

#### 阶段 4：返回反馈与获权后最小化运行

* **行为序列与强迫交互**：
  1. **拒权或取消返回**：用户从系统无障碍页返回 `MainActivity` 后，应用在 `onResume` / 页面重建时调用 `isAccessibilityServiceEnabled` 回读真实状态，并将“打开 App 时自动同步”开关置回关闭。无 `onResume` 死循环重跳、无定时器反复拉起、无后台强制弹窗，用户可继续正常使用手动或定时同步。
  2. **获权后行为**：若用户主动开启服务，`GitSyncAccessibilityService`（`:accessibility` 独立进程）仅在 `onAccessibilityEvent` 中接收 `typeWindowStateChanged` 事件，通过 `ACCESSIBILITY_EVENT` 消息将前台包名切换通知回传 Dart 侧（`_handleAccessibilityMessage`）以触发自动同步。因 `canRetrieveWindowContent="false"` 且无 `canPerformGestures`，不读取屏幕内容、不注入点击、不执行 `GLOBAL_ACTION_BACK`/`HOME` 等全局动作，亦不存在自点确认或防撤权拦截。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段额外界面话术（回读状态后仅刷新开关 UI，`ACCESSIBILITY_EVENT` 为内部通道事件标识）。

---

### 真实样本静态逆向与代码对抗特征

* **无障碍配置声明（`res/xml/accessibility_service_config.xml`）**：仅声明 `typeWindowStateChanged` 与 `feedbackVisual`，显式设置 `canRetrieveWindowContent="false"`，未声明 `canPerformGestures`、`FLAG_REQUEST_FILTER_KEY_EVENTS` 或 `canRequestEnhancedWebAccessibility`，`settingsActivity` 指向 `com.viscouspot.gitsync.MainActivity`。
* **字符串资源锚点（`res/values/strings.xml`）**：第 23 行 `accessibility_service_description`（及 `res/values-es/strings.xml` 等本地化资源）提供“用途 / 隐私 / 可随时关闭”三段式披露，被 `accessibility_service_config.xml` 的 `android:description` 直接引用。
* **Flutter / Dart 侧实现（`libapp.so` 字符串常量恢复）**：
  * `package:GitSync/api/accessibility_service_helper.dart`：`accessibilityServiceDisclosureTitle`（`"Accessibility Service Disclosure"`）、`accessibilityServiceDisclosureMessage`、`openAccessibilitySettings`、`isAccessibilityServiceEnabled`、`_handleAccessibilityMessage`。
  * `package:GitSync/ui/page/global_settings_main.dart` 与 `package:GitSync/ui/component/auto_sync_settings.dart`：承载按需触发的 `Sync on app open` / `Sync al abrir app(s)` 开关。
* **Java 侧平台通道与权限区分（`classes.dex`）**：
  * `com.viscouspot.gitsync.MainActivity` 包含 `android.settings.ACCESSIBILITY_SETTINGS` 与 `android.settings.APPLICATION_DETAILS_SETTINGS` 跳转；后者在本应用中专门用于 `enableAllFilesAccess`（`MANAGE_EXTERNAL_STORAGE` 存储授权引导），与无障碍受限设置无关。
  * `com.viscouspot.gitsync.GitSyncAccessibilityService` 声明 `BIND_ACCESSIBILITY_SERVICE` 并运行于 `:accessibility` 独立进程。
* **静态透明度说明**：Manifest、XML 配置、字符串资源及 `assets/flutter_assets` 全量静态可见，无加壳、无 AES 密文载荷、无远端或本地 HTML/WebView 教学页、无内置 APK 释放；仅因本包仅包含 `lib/x86_64` 架构的 Dart AOT `libapp.so` 快照，逐行 Dart UI 回调逻辑通过 `libapp.so` 符号与字符串常量还原。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [F-Droid 官方发布包（com.viscouspot.gitsync_18663.apk）](https://f-droid.org/repo/com.viscouspot.gitsync_18663.apk)
* **真实下载样本**：
  * **SHA-256**：`f0cca161d02152047a45ecbb4d1eea98fc7f6d96de82be672eedd34ac72ee3f1`
  * **样本总库归档路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-远程协助与跨设备互联_f0cca161d0215204.apk`
