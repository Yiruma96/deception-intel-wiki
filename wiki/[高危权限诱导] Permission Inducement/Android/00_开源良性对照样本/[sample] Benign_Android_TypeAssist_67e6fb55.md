# [sample] Android TypeAssist 良性合规无障碍权限按需引导实证分析

* **攻击类型**：高危权限诱导（良性防误报对照样本 · 无障碍输入辅助应用透明设置开关引导）
* **活跃时间与地区**：2025–2026 年（F-Droid 开源构建版本 `com.typeassist.app_12.apk`） · 开源通用分发 · 良性防误报基准样本（`残障辅助与无障碍支持` 品类 1 例，真机复现无障碍引导序列）
* **涉事软件与样本**：应用名 `TypeAssist`（GitHub `estiaksoyeb/TypeAssist` 开源无障碍输入辅助工具，无身份伪装） · 包名 `com.typeassist.app` · 系统无障碍列表服务名 `TypeAssist AI` · 无障碍服务类 `com.typeassist.app.service.MyAccessibilityService` · 共现权限 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`SYSTEM_ALERT_WINDOW` · SHA-256 `67e6fb55895c6033faacfa9efd56e19372806a8b74464d2e429d6d4020a86e14` · 本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-残障辅助与无障碍支持_67e6fb55895c6033.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动欢迎页与引导进入

* **行为序列与强迫交互**：
  1. 用户点击桌面图标启动 `com.typeassist.app.MainActivity`（单 Activity 单栈 Compose 应用），呈现欢迎页「Welcome to TypeAssist!」，演示输入触发与本地 AI 改写预览。
  2. 欢迎页无冷启动强制跳转、无阻塞式无障碍弹窗，用户点击底部 `Next` 后进入应用内权限说明页。
* **真实诱骗原话 / 界面文案**（本样本为良性开源对照应用，以下为应用自身真实合规界面文案）：

> **【应用冷启动欢迎页文案（MainActivity）】**
> * `"Welcome to TypeAssist!"`（欢迎使用 TypeAssist！）
> * `"Type anywhere, add a trigger, and let AI handle the rest."`（在任意位置输入、添加触发词，其余交由 AI 处理。）

![阶段 1 实景（本机实拍真机单帧）：TypeAssist 冷启动欢迎页展示核心输入辅助功能演示与底部 Next 按钮，未触发无障碍弹窗或强迫跳转](../../../assets/samples/android/67e6fb55895c_raw_frame.png)

#### 阶段 2：应用内设置与权限分区透明说明

* **行为序列与强迫交互**：
  1. 在应用内设置/引导页 `ye1.b` 的「Permissions」分区中，以可滚动列表展示所需权限，不弹出不可取消的阻断对话框。
  2. 「REQUIRED」子区明确展示「Accessibility Service」条目，副标题如实说明其用途为「Required to read and replace text.」（用于读取并替换文本）；「RECOMMENDED FOR STABILITY」子区列出通知、忽略电池优化（「Ignore Battery Opt.」）与小米自启动稳定性建议，并提供「Skip Stability Settings?」显式跳过选项。
  3. 仅当用户主动点击无障碍条目开关（`ve1(context, 1).invoke()`），或在未授权时手动开启依赖无障碍的功能开关（`j7.invoke` case 2 触发一次性 `Toast` 提示）后，应用才拉起系统无障碍设置。
* **真实诱骗原话 / 界面文案**：

> **【应用内权限分区与触发提示文案（ye1#b / j7#invoke）】**
> * `"Permissions"`（权限）
> * `"TypeAssist works best with these permissions."`（搭配这些权限时 TypeAssist 运行效果最佳。）
> * `"Accessibility Service"` / `"Required to read and replace text."`（无障碍服务 / 用于读取并替换文本。）
> * `"Skip Stability Settings?"`（跳过稳定性设置？）
> * `"Please Enable Accessibility Service first"`（请先启用无障碍服务）

#### 阶段 3：跳转系统无障碍设置与拒权状态回显

* **行为序列与强迫交互**：
  1. 用户点击后，应用执行 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))` 跳转至真实系统无障碍服务列表。列表项显示 `TypeAssist AI`（描述为 `TypeAssist`），未在系统页上方叠放 `TYPE_APPLICATION_OVERLAY` 引导遮罩、未渲染高仿开关页，也未包含 Android 13+ 受限设置绕过教学。
  2. 当用户在系统 `Allow TypeAssist AI to have full control of your device?` 警告弹窗点击 `Deny` 并返回应用后，`MainActivity#f` 仅只读检查 `Settings.Secure.enabled_accessibility_services` 刷新开关状态，不发生 `onResume` 自动重跳或定时器拉起，用户仍可自由浏览配置、历史与备份恢复等其余页面。
  3. 设置页排障说明区（`is#c` case 3）另提供中性文字提示，说明若应用失效可能是无障碍处于“幽灵”状态，可手动开关重置。
* **真实诱骗原话 / 界面文案**：

> **【系统列表标识与排障说明文案】**
> * `"TypeAssist AI"` / `"TypeAssist"`（系统无障碍列表服务名与服务描述）
> * `"If the app is not working, the Accessibility Service might be in a 'ghost' state.\n\nTry turning the Accessibility Service OFF and then ON again to reset it."`（若应用不工作，无障碍服务可能处于“幽灵”状态。请将无障碍服务关闭再重新开启以重置。）

![阶段 3 实景（本机实拍 9 帧真机流转全景）：完整展示 Welcome 页、Permissions 透明说明页、系统无障碍列表 TypeAssist AI、系统全控制警告弹窗点击 Deny 后返回权限页的合规交互](../../../assets/samples/android/67e6fb55895c_utg_storyboard.png)

#### 阶段 4：获权后输入辅助运行与无防撤权特征

* **行为序列与强迫交互**：
  1. 系统绑定 `com.typeassist.app.service.MyAccessibilityService` 后，`onServiceConnected` 创建通知渠道 `typeassist_service`（「TypeAssist Service」）并展示后台运行通知（「TypeAssist is Active」）。
  2. 当用户触发本地 AI 文本生成时，通过 `Handler.post(ab1.run)` 调用 `fb1` 悬浮窗管理器展示包含 `FrameLayout`、`ProgressBar` 与中止 `Button` 的进度悬浮窗（对应 `SYSTEM_ALERT_WINDOW` 权限的正常用途），不遮挡或劫持系统设置。
  3. 服务未声明手势模拟或按键拦截权限，未发现获权后自动点击授权确认或使用 `GLOBAL_ACTION_BACK` 阻止用户关闭无障碍服务的逻辑。
* **真实诱骗原话 / 界面文案**：

> **【获权后运行时通知文案（MyAccessibilityService）】**
> * `"TypeAssist Service"`（TypeAssist 服务）
> * `"Keeps TypeAssist running in the background"`（保持 TypeAssist 后台运行）
> * `"TypeAssist is Active"`（TypeAssist 运行中）

---

### 真实样本静态逆向与代码对抗特征

* **声明范围与实际能力匹配**：桌面名 `TypeAssist`、系统无障碍标签 `TypeAssist AI`（`@string/app_name_service`）与服务描述 `TypeAssist`（`@string/app_name`）语义一致，无 `activity-alias` 多重身份、无空白/换行挤出、无同形字伪装，未伪造 `isAccessibilityTool`。`res/xml/accessibility_service_config.xml` 仅配置 `typeViewFocused|typeViewTextChanged|typeWindowContentChanged|typeWindowStateChanged` 与 `canRetrieveWindowContent="true"`（服务于“读取并替换输入框文本”的声明功能），`canPerformGestures="false"`、`isAccessibilityTool="false"`，未声明越权手势或按键过滤标志。
* **Compose 引导界面与跳转锚点**：
  * 权限分区渲染位于 `ye1#b`（`w72.b("Permissions")`、`nm2.k("Accessibility Service", "Required to read and replace text.")`）。
  * 设置页跳转入口位于 `ve1#invoke` case 1、`wi0#invoke` case 1 及功能缺失触发 `j7#invoke` case 2（均直接调用 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))`）。
  * 授权状态回读位于 `com.typeassist.app.MainActivity#f`（读取 `Settings.Secure.enabled_accessibility_services`）。
* **原生推理库与无对抗特征**：全包仅存在 R8 常规类名压缩混淆（`r8-map-id-641ba7da...`），`assets/` 仅含 `dexopt` 基线 profile，无本地/远端 HTML/JS 引导页或加密载荷。原生库 `libtypeassist.so` 为 `llama.cpp` 本地大模型推理引擎，JNI 导出函数为 `loadModel`、`generateResponseNative`、`stopGenerationNative`、`stringFromJNI`，未发现动态加载外部 dex 或 APK 的入口。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [F-Droid 官方发布包：TypeAssist（com.typeassist.app_12.apk）](https://f-droid.org/repo/com.typeassist.app_12.apk)
* **真实下载样本**：
  * SHA-256：`67e6fb55895c6033faacfa9efd56e19372806a8b74464d2e429d6d4020a86e14`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-残障辅助与无障碍支持_67e6fb55895c6033.apk`
