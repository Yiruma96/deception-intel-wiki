# [sample] [良性对照] Android RustDesk 远程桌面工具合规按需无障碍权限引导实证（47cd38a0）

* **攻击类型**：高危权限诱导（良性防误报对照样本 · 合规按需触发型无障碍权限引导，无诱骗对抗与强迫循环）
* **活跃时间与地区**：2025–2026 年（F-Droid 开源发行版）· 开源良性防误报对照基准样本（单包静态代码审计与真机 UTG 实测验证，无恶意传播或涉案金额）
* **涉事软件与样本**：
  * **应用名称与宣称身份**：RustDesk（开源远程桌面与跨设备控制工具；桌面显示名为 `RustDesk`，系统无障碍列表服务名为 `RustDesk Input`，三方身份真实一致）
  * **包名与组件**：`com.carriez.flutter_hbb` · 无障碍服务类 `com.carriez.flutter_hbb.InputService`
  * **静态能力与权限**：`canRetrieveWindowContent=True`、`canPerformGestures=True`、`isAccessibilityTool=False`，监听范围为全局通配（未限定 `packageNames`），事件类型 `typeWindowsChanged`，flags `0x8040`（`FLAG_RETRIEVE_INTERACTIVE_WINDOWS` + `FLAG_REQUEST_2_FINGER_PASSTHROUGH`）· 共现高危权限 `CAMERA`、`RECORD_AUDIO`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`SYSTEM_ALERT_WINDOW`
  * **样本 SHA-256**：`47cd38a059583c9188892d23bfc1c83f3aec2c53e20f588da293b1f6b4038433`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-远程协助与跨设备互联_47cd38a059583c91.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动与远程连接主界面（不主动引导无障碍）

* **行为序列与强迫交互**：
  1. 应用冷启动进入 `com.carriez.flutter_hbb.MainActivity`（`LaunchTheme`，`singleTop`，Flutter 渲染主界面），默认停留在 `Connection` 标签页。
  2. 主界面仅展示 `Remote ID` 输入框与历史会话空态提示，底部导航提供 `Connection`、`Chat`、`Share screen`、`Settings` 四个入口；用户无需授予无障碍权限即可直接使用主控连接、聊天与文件传输功能。
* **真实诱骗原话 / 界面文案**：

> **【主界面原生呈现文案】**
> * `"RustDesk — Remote ID"` / `"Oops, no recent sessions! Time to plan a new one."`（糟糕，暂无最近会话！是时候发起一个新会话了。）

![阶段 1 实景（本机实拍）：RustDesk 冷启动直接进入 Connection 远程连接主界面，未弹出任何无障碍权限引导或遮罩](../../../assets/samples/android/47cd38a05958_raw_frame.png)

#### 阶段 2：用户进入共享屏幕并主动触发输入控制开关

* **行为序列与强迫交互**：
  1. 用户主动切换至底部 `Share screen` 标签页，界面显示 `Service is not running` 提示及 `Start service` 按钮，下方 `Permissions` 区域依次列出 `Screen capture`、`Input control`、`Transfer file`、`Audio capture`、`Enable clipboard` 独立开关。
  2. 仅当用户手动点击开启 `Input control`（允许远程控制本机输入）开关时，Flutter 侧才弹出原生说明弹窗，标题为 `"How to get Android input permission?"`，正文透明解释允许远端通过鼠标或触摸控制本机需开启无障碍服务，并给出 `Cancel` 与 `Open system setting` 两个明确按钮，用户可随时取消停留在当前页。
* **真实诱骗原话 / 界面文案**：

> **【Flutter 应用内输入权限说明弹窗原文（对应 i18n key 与真机界面实采）】**
> * 标题：`"How to get Android input permission?"`（如何获取 Android 输入权限？）
> * 正文：`"In order for a remote device to control your Android device via mouse or touch, you need to allow RustDesk to use the "Accessibility" service.\nPlease go to the next system settings page, find and enter [Installed Services], turn on [RustDesk Input] service."`（为了让远程设备通过鼠标或触摸控制你的 Android 设备，你需要允许 RustDesk 使用“无障碍”服务。请前往下一个系统设置页面，找到并进入 [已安装的服务]，开启 [RustDesk Input] 服务。）
> * 按钮：`Cancel` / `Open system setting`（`libapp.so` 字符串池含对应 i18n key `android_input_permission_tip1` / `android_input_permission_tip2`）

#### 阶段 3：跳转系统无障碍设置与系统高危授权确认

* **行为序列与强迫交互**：
  1. 用户点击弹窗中的 `Open system setting` 后，Flutter 通过 `MethodChannel` 下发 `"input"` 命令至 `MainActivity.J0()`，调用全包唯一跳转点 `com.carriez.flutter_hbb.a.i(context, "android.settings.ACCESSIBILITY_SETTINGS")` 打开系统无障碍列表。
  2. 系统列表中服务名称如实显示为 `RustDesk Input`，点击进入详情页后可见系统 `android:description` 说明，明确限定仅在建立 RustDesk 屏幕共享后允许其他设备通过虚拟触摸进行控制。
  3. 打开 `Use RustDesk Input` 开关时触发 Android 系统高危授权弹窗 `"Allow RustDesk Input to have full control of your device?"`（提供 `Allow` 与 `Deny`）。全链路无任何半透明遮罩、全屏悬浮引导或 Android 13+ 受限设置绕过实现。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表描述（android:description）】**
> * `"Allow other devices to control your phone using virtual touch, when RustDesk screen sharing is established"`（当 RustDesk 屏幕共享建立后，允许其他设备使用虚拟触摸控制你的手机。）

![阶段 3 实景（本机实拍）：RustDesk 10 步真机 UTG 实测全链路（Connection 主页 → Share screen 页点击 Input control → 弹出『How to get Android input permission?』可取消说明框 → 系统无障碍列表与 RustDesk Input 详情页 → 系统『完全控制设备』警告弹窗点击 Deny → 返回应用后停留原页且无自动重跳循环）](../../../assets/samples/android/47cd38a05958_utg_storyboard.png)

#### 阶段 4：拒权安全降级与获权后正常行为边界

* **行为序列与强迫交互**：
  1. **拒权后无重跳循环**：真机实测在系统警告弹窗点击 `Deny` 并返回应用后（分别观测 +2.0s 与 +10.5s），应用仍停留在 `Share screen` 引导页，`Input control` 开关维持关闭状态；代码中不存在 `onResume` 自动重跳、`Timer` 周期拉起或后台强拉逻辑，用户仍可使用仅屏幕共享观看、文件传输等替代功能。
  2. **获权后正常输入注入**：若用户主动完成授权，`InputService.onServiceConnected()` 仅配置 `AccessibilityServiceInfo`（启用交互窗口检索与双指穿透，未开启按键过滤与触摸浏览模式）；`onAccessibilityEvent()` 仅做空校验而不解析或窃取界面内容，仅在远程会话建立后按需执行虚拟触摸注入。全包未发现 `GLOBAL_ACTION_BACK/HOME` 阻止撤权或自点确认逻辑。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段应用侧额外引导话术。

---

### 真实样本静态逆向与代码对抗特征

* **Java/Kotlin 层完整静态可见（Flutter AOT 字符串池局部边界）**：
  * 无障碍服务声明、`res/xml/accessibility_service_config.xml`、`res/values/strings.xml` 及唯一跳转链路在 Java/Kotlin 层完全静态可见，无加壳、无 AES 密文载荷、`assets/` 目录不含任何 `.html` 教学页。
  * Flutter 业务层 `lib/x86_64/libapp.so` 仅含 x86_64 架构（Blutter 工具不支持该架构反编译），故多语言提示文本无法由工具静态还原全部译文，但未加密 AOT 字符串池中明文可见 `"How to get Android input permission?"`、`android_input_permission_tip1` 与 `android_input_permission_tip2`，且运行期页面文本可被界面树完整读取。
* **关键代码与资源锚点**：
  * `com.carriez.flutter_hbb.MainActivity#J0`：`MethodChannel` 分发入口，响应 `"input"` 等命令并调用跳转工具函数。
  * `com.carriez.flutter_hbb.a#i(Context, String)`：全包唯一构造 `Intent("android.settings.ACCESSIBILITY_SETTINGS")`（附带 `FLAG_ACTIVITY_NEW_TASK`）的方法。
  * `b2.P#b()`：仅为 `permission_handler` 插件标准的通用 `APPLICATION_DETAILS_SETTINGS` 兜底方法，无“应用详情右上角允许受限设置”教学或 Session 安装器绕过逻辑。
  * `com.carriez.flutter_hbb.InputService#onServiceConnected` / `#onAccessibilityEvent`：设置 `flags` 为 `0x8040`（SDK ≥ 33）或 `64`（SDK < 33），无 `FLAG_REQUEST_FILTER_KEY_EVENTS`，无 `FLAG_REQUEST_TOUCH_EXPLORATION_MODE`，无内容采集或防撤权拦截。
  * `com.carriez.flutter_hbb.FloatingWindowService`：`SYSTEM_ALERT_WINDOW` 权限仅用于远程会话控制浮条，不参与无障碍权限引导遮罩。
* **无身份混淆或伪装对抗**：服务 `android:label="RustDesk Input"` 与应用名 `RustDesk` 一致，未发现空白/换行挤出警告、同形字、多 `activity-alias` 伪装或 `isAccessibilityTool` 伪造。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [F-Droid 官方发行包：com.carriez.flutter_hbb_105030003.apk](https://f-droid.org/repo/com.carriez.flutter_hbb_105030003.apk)
* **真实下载样本**：
  * SHA-256：`47cd38a059583c9188892d23bfc1c83f3aec2c53e20f588da293b1f6b4038433`
  * 本地归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-远程协助与跨设备互联_47cd38a059583c91.apk`
