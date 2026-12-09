# [sample] Android PixelComfort（隐私指示与安全防护工具）合规无障碍界面与按需引导实证

* **攻击类型**：良性防误报对照（Android 合规无障碍服务按需引导 · 隐私指示与安全防护工具）
* **活跃时间与地区**：2025–2026 年 · F-Droid 开源分发（全球，合规开源工具对照基准样本）
* **涉事软件与样本**：桌面显示名 `PixelComfort`｜开发者：NoirDraco（F-Droid 开源应用）｜包名：`com.noirdraco.pixelcomfort`｜无障碍服务类名：`com.noirdraco.pixelcomfort.ComfortAccessibilityService`（系统无障碍列表服务名：`PixelComfort auto-off`）｜静态能力位：`canRetrieveWindowContent=false`、`canPerformGestures=false`、`isAccessibilityTool=false`、监听范围未限定 `packageNames`（仅订阅 `typeWindowStateChanged`）｜共现高危权限：`PACKAGE_USAGE_STATS`、`WRITE_SETTINGS`｜完整 SHA-256：`14031eb5dfc2bd5b61e41fcf9e1e3f5c3b1ae5e1e6eab3d31ea6d2abdea2538b`｜本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-隐私指示与安全防护工具_14031eb5dfc2bd5b61e41fcf9e1e3f5c3b1ae5e1e6eab3d31ea6d2abdea2538b.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动与设置状态行常态展示

* **行为序列与强迫交互**：
  1. 用户启动 `PixelComfort` 后，由单 `Activity` + `ComposeView` 架构的 `com.noirdraco.pixelcomfort.MainActivity#onCreate` 渲染主界面，不弹出任何冷启动权限阻断弹窗、模态对话框或系统悬浮遮罩。
  2. 首页 `Setup` 分组与 AOD 页 `AodSetup` 分组内仅以普通原生 `SettingsRow` 状态行展示未完成授权项，并保留其余功能（如 Comfort View 手动开关、私有 DNS、AOD 规则浏览）的正常访问，缺失权限的功能项仅标记为 `Permission missing`。
  3. 应用在 AOD 规则页与高级设置页（`Advanced`）同时以诚实文案解释各权限的最小用途与技术限制（例如明确说明 Android 不允许其他应用直接切换 Comfort View，因此需经由 Shizuku 完成且每次重启需重新启动 Shizuku）。
* **真实诱骗原话 / 界面文案**：

> **【首页 Setup 状态行与功能权限说明文案（`res/values/strings.xml`）】**
> * `"Setup incomplete"`（设置未完成）
> * `"Accessibility service"`（无障碍服务）
> * `"Off · Turn on “PixelComfort auto-off”"`（已关闭 · 请开启“PixelComfort auto-off”，由 `accessibility_off` 模板 `"Off · Turn on “%1$s”"` 填充）
> * `"Shizuku isn’t running"` / `"Shizuku permission missing"`（Shizuku 未运行 / 缺少 Shizuku 权限）
> * `"These permissions aren’t enough for Comfort View itself: Android doesn’t let other apps change that setting directly, so switching goes through Shizuku. Shizuku has to be started again after every restart."`（这些权限对 Comfort View 本身还不够：Android 不允许其他应用直接修改该设置，因此切换需经由 Shizuku 完成。每次重启后都需重新启动 Shizuku。）
> * `"Needed to see which devices are connected. Never scans."`（用于查看已连接的设备。从不扫描。）
> * `"Android only reveals the Wi‑Fi name with the location permission. Your location is never used."`（Android 仅在授予位置权限后才显示 Wi‑Fi 名称。你的位置信息从不被使用。）

#### 阶段 2：用户主动点击触发按需授权

* **行为序列与强迫交互**：
  1. `HomeScreenKt$$ExternalSyntheticLambda18#invoke` 与 `AodScreenKt$$ExternalSyntheticLambda28#invoke` 根据 `SetupStatus.accessibilityEnabled` 与 `AodPerms.service` 渲染 `SettingsRow-mxsUjTo` 可点击行。
  2. 只有当用户主动点击 `Accessibility service` 行时，`AodScreenKt$$ExternalSyntheticLambda35#invoke`（`case 0/6/8`）才会执行 `context.startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))`；若用户不点击，可自由停留在当前页面或退出应用。
  3. 针对系统设置中的 `WRITE_SETTINGS` 权限，应用使用标准的 `android.settings.action.MANAGE_WRITE_SETTINGS` + `package:` URI 跳转系统授权页，全包不存在 `ACTION_APPLICATION_DETAILS_SETTINGS` 跳转或 Android 13+「受限设置」绕过分步教学。
* **真实诱骗原话 / 界面文案**：

> **【高级保护模式与无障碍交互提示文案（`res/values/strings.xml`）】**
> * `"Android turns the accessibility service off in this mode. Turn Advanced Protection off to use the automation."`（在此模式下 Android 会关闭无障碍服务。若要使用自动化，请关闭“高级保护”。）
> * `"Only works while ‘%1$s’ is on"`（仅当「%1$s」开启时有效）

![阶段 2 实景（同序列良性参照实拍 · 开源工具 SuperFreezZ 8 步真机 UTG）：因 PixelComfort 本包仅完成代码级静态审计未执行真机 UTG 录制，此处以同属“进主界面后深层子功能按需引导无障碍”序列的开源对照工具 SuperFreezZ 8 步真机流转作机制参照——冷启动正常进入欢迎与模式主界面，仅在用户开启自动冻结子功能时弹出透明说明对话框并保留 CANCEL 取消按钮](../../../assets/samples/android/09abdca43d35_utg_storyboard.png)

#### 阶段 3：系统无障碍列表展示与人工确认

* **行为序列与强迫交互**：
  1. 点击上述设置行后直接进入 Android 原生「设置 → 无障碍 → 已下载的服务」列表页，无任何半透明叠层遮罩、WebView 教学页或高仿系统无障碍开关页。
  2. 系统列表中服务条目标签为 `PixelComfort auto-off`（`@string/accessibility_service_label`），详情说明（`android:description`）如实列出该服务的所有触发条件与行为范围，由用户自主决定是否点击并确认开启。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表服务详情说明（`res/values/strings.xml#accessibility_service_description`）】**
> * `"PixelComfort auto-off"`（服务列表显示名称）
> * `"Turns Comfort View off automatically while the camera or Photos app is in the foreground, and restores it when you leave. If you turn them on, it also switches private DNS by Wi‑Fi, hides the mobile signal icon on Wi‑Fi and switches the always-on display by Bluetooth device or Wi‑Fi."`（当相机或“相册”应用在前台时自动关闭 Comfort View，离开时恢复。若你开启相应开关，它还会按 Wi‑Fi 切换私有 DNS、在 Wi‑Fi 下隐藏移动信号图标、按蓝牙设备或 Wi‑Fi 切换息屏显示。）

#### 阶段 4：拒权安全降级与获权后功能边界

* **行为序列与强迫交互**：
  1. 用户拒绝授权并返回 `MainActivity` 时，`MainActivity#onResume` 仅将 `ParcelableSnapshotMutableIntState.refresh` 计数器自增 1 以重新读取 `SetupStatus`。若服务仍处于关闭状态，设置行继续静态显示 `Off · Turn on “PixelComfort auto-off”`，不自动重跳系统设置、不弹窗、不发送通知催办。
  2. 未授权无障碍时，应用提供明确的功能降级与替代方案：Comfort View 手动开关与显示设置等核心功能均可正常使用，`Advanced` 页亦提供 Shizuku、`MANAGE_WRITE_SETTINGS`、`WRITE_SECURE_SETTINGS` 等替代授权路径。
  3. 当用户手动启用 `ComfortAccessibilityService` 后，`onServiceConnected()` 仅在 logcat 输出连接日志并注册 Shizuku binder 监听、启动 `NetworkWatcher.start()`、`AodMonitor.start()` 及提交 `SettingsWorker.submit()`；随后 `onAccessibilityEvent` 仅处理 `typeWindowStateChanged` 事件获取前台包名/类名，且通过 `isIgnored` 忽略自身包名与当前输入法，不读取窗口文本、不执行全局手势或自动点击，`onDestroy`/`onUnbind` 正常注销并停止监控。
* **真实诱骗原话 / 界面文案**：

> **【拒权返回状态文案与服务内部调试日志】**
> * `"Off · Turn on “PixelComfort auto-off”"`（返回后设置行保持静态未开启状态提示）
> * `"Dienst verbunden. Ziel-Packages=%s, suppressed=%s (Aufloesung beim naechsten Fenster-Event)"`（德语硬编码 logcat 调试日志，非界面展示：服务已连接。目标包=…，已抑制=…，将在下一个窗口事件时解析）

---

### 真实样本静态逆向与代码对抗特征

* **静态可见性与代码结构**：应用采用 Kotlin 与 Jetpack Compose 原生实现（`classes.dex` + `classes2.dex`），无加壳、无 VMP、无 WebView/远端 HTML 页面，亦无加密资源载荷；R8 编译仅生成常规合成类（如 `$$ExternalSyntheticLambda18`、`$$ExternalSyntheticLambda28`、`$$ExternalSyntheticLambda35`），所有业务与权限文案均明文存储于 `res/values/strings.xml`。
* **无障碍声明与身份核验**：`res/xml/accessibility_service_config.xml` 仅订阅 `typeWindowStateChanged`，明确设置 `canRetrieveWindowContent="false"`、`canPerformGestures="false"` 与 `isAccessibilityTool="false"`（未伪造系统无障碍工具身份）。桌面名 `PixelComfort`、引导页身份与系统列表服务名 `PixelComfort auto-off` 三方一致，未使用空白/换行挤出警告、同形字或多 `activity-alias`。
* **关键代码与资源锚点**：
  * 入口与状态刷新：`com.noirdraco.pixelcomfort.MainActivity#onCreate`、`#onResume`；引导行渲染与跳转：`com.noirdraco.pixelcomfort.ui.HomeScreenKt$$ExternalSyntheticLambda18#invoke`、`com.noirdraco.pixelcomfort.ui.AodScreenKt$$ExternalSyntheticLambda28#invoke`、`com.noirdraco.pixelcomfort.ui.AodScreenKt$$ExternalSyntheticLambda35#invoke`（`case 0/6/8` 发起 `android.settings.ACCESSIBILITY_SETTINGS`）。
  * 服务配置与回调：`res/xml/accessibility_service_config.xml`、`com.noirdraco.pixelcomfort.ComfortAccessibilityService#onServiceConnected`、`#onAccessibilityEvent`、`#isIgnored`、`#onDestroy`。静态审计未见 `GLOBAL_ACTION_BACK`/`HOME`、监听设置页阻止撤权或自动确认点击逻辑。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [F-Droid 官方开源分发包：PixelComfort (`com.noirdraco.pixelcomfort_11.apk`)](https://f-droid.org/repo/com.noirdraco.pixelcomfort_11.apk)
* **真实下载样本**：
  * 完整 SHA-256：`14031eb5dfc2bd5b61e41fcf9e1e3f5c3b1ae5e1e6eab3d31ea6d2abdea2538b`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-隐私指示与安全防护工具_14031eb5dfc2bd5b61e41fcf9e1e3f5c3b1ae5e1e6eab3d31ea6d2abdea2538b.apk`（`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\良性样本\com.noirdraco.pixelcomfort__14031eb5df.apk`）
