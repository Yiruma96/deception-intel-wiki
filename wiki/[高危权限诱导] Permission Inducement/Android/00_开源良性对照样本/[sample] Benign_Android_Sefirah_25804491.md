# [sample] [良性对照] Android Sefirah 跨设备互联工具合规向导与受限设置引导实证（25804491）

* **攻击类型**：高危权限诱导（良性防误报对照样本 · 合规设置向导透明说明、Shizuku/ADB 替代及侧载受限设置分步提示，无诱骗对抗与强迫循环）
* **活跃时间与地区**：2025–2026 年（IzzyOnDroid 开源发行版）· 开源良性防误报对照基准样本（单包静态代码审计与真机 UTG 实测验证，无恶意传播或涉案金额）
* **涉事软件与样本**：
  * **应用名称与宣称身份**：Sefirah（IzzyOnDroid 开源手机-桌面互联工具；桌面显示名、向导界面与系统无障碍服务名均为 `Sefirah`，三方身份真实一致）
  * **包名与组件**：`com.castle.sefirah` · 无障碍服务类 `sefirah.clipboard.ClipboardAccessibilityService`（配置于 `res/xml/clipservice.xml`）
  * **静态能力与权限**：`canRetrieveWindowContent=True`、`canPerformGestures=False`、`isAccessibilityTool=False`，监听范围为全局通配（未限定 `packageNames`），未单独声明 `android:label`（回落为 `@string/app_name`）且未配置 `android:description` · 共现高危权限 `CAMERA`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW`
  * **样本 SHA-256**：`25804491960a9ac3d56d75808df1ae892498cb2d7f1a5eb2f2806e5319af2d7f`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-远程协助与跨设备互联_25804491960a9ac3.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动引导与可选权限清单页

* **行为序列与强迫交互**：
  1. 应用冷启动进入 `MainActivity` Compose 引导流，依次展示 `Welcome` 页面（引导在 Windows/Linux 桌面端安装配套客户端并接入同一局域网）与 `Choose Storage Location` 存储目录选择页。
  2. 随后进入 `Permissions` 权限配置页（`com.castle.sefirah.presentation.onboarding.PermissionStep#Content`），以独立 `ElevatedCard` + `PermissionItem` 逐项列出 `Background Battery Usage`（以及 `Optional` 分组下的 `Notification Access`、`Contacts`、`Messages`、`Phone`、`Call logs`、`Storage Access`、`Display over other apps`、`Shizuku`、`Accessibility Service`），每项右侧均为独立 `Grant` 按钮，底部提供 `Finish` 按钮允许跳过未授权限。
  3. 其中无障碍服务条目明确标注为 `"Fallback clipboard detection when Shizuku is unavailable"`，优先推荐用户使用 `Shizuku` 或桌面 `ADB` 进行剪贴板同步，不强迫冷启动必须授权。
* **真实诱骗原话 / 界面文案**：

> **【Welcome 页、权限清单与替代通道原生文案】**
> * 欢迎页：`"Welcome — Let's get you started. First, install the companion app on your PC and make sure your devices are connected over the same network."`（欢迎——让我们开始吧。首先，在你的电脑上安装配套应用并确保设备连接在同一网络中。）
> * 无障碍权限项标题与副标题（`accessibility_service` / `accessibility_service_rationale`）：`"Accessibility Service"` / `"Fallback clipboard detection when Shizuku is unavailable"`（无障碍服务 / 当 Shizuku 不可用时的剪贴板检测回退方案）
> * 主路径说明（`shizuku_permission_rationale` / `clipboard_worker_subtitle`）：`"Used for clipboard auto-sync on Android 10+"`（用于 Android 10+ 上的剪贴板自动同步） / `"Auto-detect clipboard changes on Android 10+ via Shizuku or desktop ADB."`（在 Android 10+ 上通过 Shizuku 或桌面 ADB 自动检测剪贴板变化。）

![阶段 1 实景（本机实拍）：Sefirah 冷启动进入 Welcome 引导页提示安装桌面伴侣应用（Windows / Linux），未自动弹出无障碍权限引导](../../../assets/samples/android/25804491960a_raw_frame.png)

#### 阶段 2：用户点击无障碍条目后的安装渠道分流与六步受限设置教学

* **行为序列与强迫交互**：
  1. 仅当用户在权限清单中手动点击 `Accessibility Service` 右侧的 `Grant`（触发 `PermissionStep$$ExternalSyntheticLambda17#invoke` case 1）时，应用才调用 `PermissionStep#isAppSideLoaded()` 检查安装来源是否为 `com.android.vending`（Google Play）。
  2. 若判定为非商店侧载安装，则先弹出原生 Compose `AlertDialog`（`PermissionRationaleDialog`），标题为 `"Restricted settings"`，以编号 1–6 的清晰步骤告知用户：先尝试开启服务、在系统警告上点 ok 返回、再进 `App Info` 右上角三点菜单点击允许受限设置后重新尝试开启。
  3. 该对话框提供三个明确按钮：`App info`、`Accessibility Service` 与 `Cancel`（带标准 `dismiss` 回调，随时可关闭放弃）；若为 Play 商店安装，则跳过此教学框直接跳往系统无障碍列表。
* **真实诱骗原话 / 界面文案**：

> **【侧载受限设置六步教学 AlertDialog 原文（restricted_settings_title / restricted_settings_instruction）】**
> * 标题：`"Restricted settings"`（受限设置）
> * 正文：`"Due to security restrictions, you'll need to:\n1. Try to enable the 'Accessibility Service'\n2. Tap 'ok' on the warning and come back\n3. Go to App Info\n4. Open the overflow menu (3 dots)\n5. Tap 'allow restricted settings'\n6. Go back and try again to enable the 'Accessibility Service'"`（由于安全限制，你需要：1. 先尝试开启“Accessibility Service”；2. 在警告上点“确定”后返回；3. 进入应用信息；4. 打开右上角三点菜单；5. 点“允许受限设置”；6. 返回并再次尝试开启“Accessibility Service”）
> * 按钮：`App info` / `Accessibility Service` / `Cancel`

#### 阶段 3：跳转系统应用详情页与系统无障碍设置页

* **行为序列与强迫交互**：
  1. 用户点击教学弹窗中的 `App info` 时，经 `sefirah.common.util.PermissionKt#openAppSettings`（`SMSHelper$$ExternalSyntheticLambda2`）跳转至系统应用详情页 `android.settings.APPLICATION_DETAILS_SETTINGS`，供用户自行手动解除受限设置。
  2. 用户点击 `Accessibility Service` 时，经 `PermissionStep$$ExternalSyntheticLambda17#invoke` 构造 `Intent("android.settings.ACCESSIBILITY_SETTINGS")` 打开系统无障碍服务列表，列表中条目名称如实显示为 `Sefirah`；由于服务未声明 `android:description`，详情页显示 `"No description provided."`。
  3. 拨动 `Use Sefirah` 开关后触发系统高危授权确认框 `"Allow Sefirah to have full control of your device?"`（`Allow` / `Deny`）；全过程无任何悬浮窗遮罩、高仿系统页或自动点击行为。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段应用侧额外文字（系统页均由 Android OS 原生渲染）。

![阶段 3 实景（本机实拍）：Sefirah 16 步真机 UTG 实测全链路（Welcome → Storage → Permissions 列表点击 Accessibility Service Grant → 侧载『Restricted settings』六步教学弹窗 → 跳转系统 App info 与 Accessibility 列表及详情页 → 系统警告弹窗点 Deny → 返回应用权限清单仍停留可跳过态，无重跳循环）](../../../assets/samples/android/25804491960a_utg_storyboard.png)

#### 阶段 4：拒权安全降级与获权后剪贴板回退边界

* **行为序列与强迫交互**：
  1. **拒权返回平稳降级**：真机实测在系统警告框点击 `Deny` 并返回应用后（观测 +2.0s 与 +10.5s），`PermissionStepKt$$ExternalSyntheticLambda0` 在 `DisposableEffect(Lifecycle)` 的 `ON_RESUME` 回调中仅刷新 `permissionStates`，`Accessibility Service` 条目维持 `Grant` 未授权状态，界面稳定停留且未出现定时器拉起、`onResume` 自动重跳设置页或悬浮遮罩逼迫授权；用户可直接点击底部 `Finish` 完成引导。
  2. **获权后行为边界**：若用户主动开启服务，`sefirah.clipboard.ClipboardAccessibilityService` 仅作为剪贴板监听的回退通道工作（支持在 `Shizuku` 不可用时捕获窗口/焦点变更辅助剪贴板同步），无自点确认、无自授权或监听设置页执行 `GLOBAL_ACTION_BACK/HOME` 防撤权逻辑。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段额外引导话术。

---

### 真实样本静态逆向与代码对抗特征

* **引导逻辑与文案静态明文可见**：无障碍服务配置、Compose 引导页、安装渠道检测、受限设置教学文本及系统设置跳转均静态明文存在于 DEX 与资源文件中，无加壳、无加密载荷、无 WebView 或远端 HTML。
* **关键代码与资源锚点**：
  * `com.castle.sefirah.presentation.onboarding.PermissionStep#Content` & `PermissionStepKt#PermissionItem`：渲染权限清单及可选的 `Grant` / `Finish` 按钮。
  * `com.castle.sefirah.presentation.onboarding.PermissionStep$$ExternalSyntheticLambda17#invoke` & `#isAppSideLoaded`：校验安装来源是否为 `com.android.vending`，分流弹受限设置教学框或直接跳转 `android.settings.ACCESSIBILITY_SETTINGS`。
  * `sefirah.common.util.PermissionKt#openAppSettings`（含 `sefirah.communication.sms.SMSHelper$$ExternalSyntheticLambda2#invoke`）：打开系统 `APPLICATION_DETAILS_SETTINGS` 应用详情页。
  * `PermissionStepKt$$ExternalSyntheticLambda0`：在生命周期 `ON_RESUME` 阶段刷新权限状态，不执行任何自动重跳。
  * `sefirah.clipboard.ClipboardAccessibilityService` 与 `res/xml/clipservice.xml`：声明通知/点击/焦点/窗口内容变更监听及 `flagRetrieveInteractiveWindows`，无 `android:label`（回落应用名）与 `android:description`。
  * `res/values/strings.xml#L13-L14`、`L197-L204`、`L216-L217`。
* **无身份混淆或伪装对抗**：包内仅存在常规 R8 代码混淆（合成 lambda 编号如 `AddressScreenKt$$ExternalSyntheticLambda9`、`SMSHelper$$ExternalSyntheticLambda2` 被跨处复用），不构成身份伪装；未见空白/换行挤出警告、同形字、`isAccessibilityTool` 伪造，亦无 `SYSTEM_ALERT_WINDOW` 引导遮罩（该权限仅作为应用内业务悬浮提示的可选权限项列出）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [IzzyOnDroid 官方发行包：com.castle.sefirah_38.apk](https://apt.izzysoft.de/fdroid/repo/com.castle.sefirah_38.apk)
* **真实下载样本**：
  * SHA-256：`25804491960a9ac3d56d75808df1ae892498cb2d7f1a5eb2f2806e5319af2d7f`
  * 本地归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-远程协助与跨设备互联_25804491960a9ac3.apk`
