# [sample] [良性对照] Android Key Mapper（按键映射与手势导航）合规无障碍界面文字与按需引导序列实证 (b1702e69)

* **攻击类型**：良性防误报对照样本（高危权限诱导对照 · Android 无障碍服务主界面非模态提示条 + 按需透明弹窗引导 + 多级替代降级合规流程，无恶意诱骗或强迫交互）
* **活跃时间与地区**：2025–2026（开源软件活跃期） · GitHub Releases 开源分发（全球开源对照基准库，属防误报基准实样，无涉案金额或恶意感染指标）
* **涉事软件与样本**：
  * **应用名称与真实身份**：`Key Mapper`（桌面显示名 `Key Mapper`，无障碍服务未设置独立 `android:label`，系统无障碍列表中回落显示为真实应用名 `"Key Mapper"`，三方身份如实一致，无伪装或同形字混淆）
  * **包名与无障碍服务类**：`io.github.sds100.keymapper` / `io.github.sds100.keymapper.system.accessibility.MyAccessibilityService`
  * **静态能力与高危权限**：`canRetrieveWindowContent=true`、`canPerformGestures=true`、`canRequestFilterKeyEvents` 已声明、`isAccessibilityTool=false`；监听范围为全局通配；共现既有业务高危权限 `CALL_PHONE`、`CAMERA`、`QUERY_ALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`SEND_SMS`、`WRITE_SETTINGS`（用于用户自编按键映射动作）；未申请 `SYSTEM_ALERT_WINDOW` / `TYPE_APPLICATION_OVERLAY`
  * **样本 SHA-256**：`b1702e69f0f083a9f88a0ffb4e22d92ce99b72307155d941451eb6cc820a7125`
  * **本地归档路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-按键映射与手势导航_b1702e69f0f083a9.apk`（数据集原路径：`无障碍权限诱导攻击/datasets/android/样本库/良性样本/io.github.sds100.keymapper__b1702e69f0.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动主界面与非模态提示条

* **行为序列与强迫交互**：
  1. 用户启动 `io.github.sds100.keymapper.MainActivity`（基类 `j20`，Compose 单 `Activity` 架构），`onCreate` / `onNewIntent` 调用 `j20.s(Intent)` 进行意图分发，首次进入展示 `"What's New Version 4.7.1-foss"` 更新日志弹窗（点击 `OK` 关闭）。
  2. 主界面顶部依据 `isAccessibilityServiceEnabled` 状态流渲染非模态警告/错误提示条（例如 `"2 warnings"` 汇总及 `"The accessibility service needs to be turned on for your key maps to work!"` + `"Fix"` / `"Enable accessibility service"` 按钮）。
  3. 提示条为非模态组件，不屏蔽返回键、不阻断操作，用户可忽略并自由浏览、新建或编辑按键映射（`+ New key map`）。
* **真实诱骗原话 / 界面文案**：

> **【主界面更新弹窗与非模态提示条文案】**
> * `"What's New — Version 4.7.1-foss"`（中文直译：新特性——4.7.1-foss 版本）
> * `"The accessibility service needs to be turned on for your key maps to work!"`（中文直译：无障碍服务需要开启，你的按键映射才能生效！）
> * `"Enable accessibility service"` / `"Fix"`（中文直译：启用无障碍服务 / 修复）

![阶段 1 实景（本机实拍高清单帧）：Key Mapper 冷启动后在主界面展示 What's New 版本更新弹窗，背景可见非模态警告条提示，点击 OK 即可关闭进入主界面](../../../assets/samples/android/b1702e69f0f0_raw_frame.png)

#### 阶段 2：点击修复后展示原生说明对话框

* **行为序列与强迫交互**：
  1. 用户主动点击提示条上的 `"Fix"` / `"Enable accessibility service"` 按钮（或相关配置项）后，ViewModel 触发展示原生说明对话框，标题为 `"Accessibility service must be enabled"`。
  2. 对话框正文复用 `accessibility_service_explanation`（如实说明需要在应用之外检测与修改按键行为，且创建触发器与测试动作也需开启），并提供对称的 `"Cancel"` 与 `"Enable"` 按钮，以及可选的 Restricted Settings 帮助文档链接（`"You may need to allow Restricted Settings. Tap to read instructions."`）。
  3. 全程不强制跳转、不弹出悬浮窗遮罩，用户点 `"Cancel"` 或按返回键即可关闭对话框。
* **真实诱骗原话 / 界面文案**：

> **【原生说明对话框原文】**
> * `"Accessibility service must be enabled"`（中文直译：必须启用无障碍服务；弹窗标题）
> * `"You may need to allow Restricted Settings. Tap to read instructions."`（中文直译：你可能需要允许受限设置。点击阅读说明。）
> * `"Key Mapper requires the use of an accessibility service so that it can detect and change what your button presses do while you are outside of the app. Your key maps will only work once you have enabled the accessibility service. It must also be turned on to create a trigger and test actions."`（中文直译：Key Mapper 需要使用无障碍服务，以便在应用之外检测并改变按键按下后的行为。只有启用无障碍服务后按键映射才会生效；录制触发器和测试动作也必须开启该服务。）

#### 阶段 3：跳转系统原生无障碍设置与系统警示确认

* **行为序列与强迫交互**：
  1. 用户点击 `"Enable"` 后，`o01.b()` 判断若未授予 `WRITE_SECURE_SETTINGS`（`zj.b(n64.p)`），则调用 `d4.e()` 发起 `new Intent("android.settings.ACCESSIBILITY_SETTINGS")`（标志位 `0x50800000`，即 `FLAG_ACTIVITY_NEW_TASK | NO_HISTORY | EXCLUDE_FROM_RECENTS`）打开系统原生无障碍设置列表。
  2. 在系统列表中，`"Key Mapper"` 服务项进入详情页后显示 `"Use Key Mapper"` 开关及与弹窗一致的 `android:description` 说明；点击开启时由系统原生弹出 `"Allow Key Mapper to have full control of your device?"`（含 `Allow` / `Deny` 按钮）高危权限确认框，应用无任何遮罩覆盖或代点操作。
  3. **设备无无障碍页降级分支**：若目标设备不存在无障碍设置页，`d4.e()` 捕获 `ActivityNotFoundException` 并返回 `false`，`dv3.invokeSuspend` 发出 `ACTION_SHOW_ACCESSIBILITY_SETTINGS_NOT_FOUND_DIALOG`，由 `j20.s(Intent)` 弹出 `"Can't find the accessibility settings page"` 对话框，提示使用 `Expert Mode` 向导（含 `"Skip"` 按钮）或执行 `adb shell pm grant ... WRITE_SECURE_SETTINGS`。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍详情页与系统确认弹窗文案】**
> * `"Key Mapper requires the use of an accessibility service so that it can detect and change what your button presses do while you are outside of the app."`（中文直译：系统无障碍服务详情页展示的 `android:description` 功能说明）
> * `"Allow Key Mapper to have full control of your device?"`（中文直译：允许 Key Mapper 完全控制你的设备吗？——系统原生安全确认框）
>
> **【无无障碍设置页时的替代降级对话框文案】**
> * `"Can't find the accessibility settings page"` / `"Your device doesn't seem to have an accessibility services settings page. You can set up Expert Mode or run the ADB command \"adb shell pm grant io.github.sds100.keymapper android.permission.WRITE_SECURE_SETTINGS\"."`（中文直译：找不到无障碍设置页——你的设备似乎没有无障碍服务设置页。你可以配置 Expert Mode，或执行 ADB 命令 `adb shell pm grant io.github.sds100.keymapper android.permission.WRITE_SECURE_SETTINGS`。）
> * `"Key Mapper uses this service to help with setup. It's also needed for ordinary key maps."`（中文直译：Key Mapper 使用该服务协助完成配置，普通按键映射同样需要它；Expert Mode 向导内文案）

![阶段 3 实景（本机实拍 10 帧完整 UTG 流转）：展示 Key Mapper 从更新日志、主界面非模态警告条、透明说明弹窗到系统无障碍列表、系统全控制确认框及点击 Deny 拒权返回桌面后平稳降级（+2.0s/+10.5s 均无重跳或遮罩）的全过程](../../../assets/samples/android/b1702e69f0f0_utg_storyboard.png)

#### 阶段 4：拒权返回平稳降级与获权后状态反馈

* **行为序列与强迫交互**：
  1. **拒权或取消返回**：真机 UTG 实测点击系统确认框 `Deny` 并返回桌面后（`+2.0s` 与 `+10.5s` 探针观察），系统保持停留在桌面或原主界面未授权提示状态，**无任何自动重跳、定时器拉起或循环弹窗**，仅留存正常的未启用状态通知/提示条（`GRACEFUL_STAY_OR_DEGRADE`）。
  2. **获权后与系统杀后台提示**：启用成功后主界面更新为 `"The accessibility service is enabled! Your key maps should work."`；若服务在后台被系统终止或崩溃，主界面提示条或通知栏温和提示原因并指引手动重启服务，全程无自点确认或 `GLOBAL_ACTION_BACK`/`HOME` 防撤权逻辑。
* **真实诱骗原话 / 界面文案**：

> **【主界面状态更新与系统杀后台提示文案】**
> * `"The accessibility service is enabled! Your key maps should work."`（中文直译：无障碍服务已启用！你的按键映射应该可以工作了。）
> * `"Your phone killed Key Mapper when it was in the background or it crashed!"`（中文直译：你的手机在 Key Mapper 处于后台时杀掉了它，或它崩溃了！）

---

### 真实样本静态逆向与代码对抗特征

* **跳转与分支决策实现（`classes.dex`）**：
  * `d4.e()`：全包唯一的无障碍设置页跳转方法，构造 `new Intent("android.settings.ACCESSIBILITY_SETTINGS")`，设置 flags `0x50800000` 并捕获 `ActivityNotFoundException`。
  * `o01.b()`：决策是否已有 `WRITE_SECURE_SETTINGS`（经 `zj.b(n64.p)` 判定）；已授予时通过 `d4.a(d4, n01)` 读写 `Settings.Secure` 的 `enabled_accessibility_services` 完成启停（含 `disableSelf` 回退），否则调用 `d4.e()`。
  * `dv3.invokeSuspend` & `j20.s(android.content.Intent)`：负责分发 `io.github.sds100.keymapper.base.ACTION_SHOW_ACCESSIBILITY_SETTINGS_NOT_FOUND_DIALOG` 与 `ACTION_START_SYSTEM_BRIDGE`，触发降级对话框。
* **无障碍配置与字符串锚点（`res/xml/` & `res/values/strings.xml`）**：
  * `res/xml/config_accessibility_service.xml`：声明 `android:description=@string/accessibility_service_explanation`、`canRetrieveWindowContent`、`canPerformGestures`、`canRequestFilterKeyEvents`。
  * `res/values/strings.xml`：`home_error_accessibility_service_is_disabled`、`button_enable_accessibility_service`、`dialog_title_accessibility_service_explanation`、`dialog_message_accessibility_service_explanation`、`accessibility_service_explanation`、`dialog_title_cant_find_accessibility_settings_page`、`dialog_message_cant_find_accessibility_settings_page`、`expert_mode_setup_wizard_*`、`home_success_accessibility_service_is_enabled`、`home_error_accessibility_service_is_crashed`、`notification_accessibility_service_crashed_*`、`dialog_title_key_mapper_crashed`。
* **静态透明度说明**：无加壳、无 VMP、无 AES 密文载荷、全包 `WebView` 零命中、`assets/` 仅含 `whats-new*.txt` 与 dexopt 基线文件、无 `ACTION_APPLICATION_DETAILS_SETTINGS` 跳转；仅使用常规 R8 类名混淆（`d4`、`j20`、`dv3`、`o01`），服务组件名及逻辑完整可读。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [GitHub Releases 官方发布包（keymapper-4.7.1-foss.apk）](https://github.com/keymapperorg/KeyMapper/releases/download/v4.7.1/keymapper-4.7.1-foss.apk)
* **真实下载样本**：
  * **SHA-256**：`b1702e69f0f083a9f88a0ffb4e22d92ce99b72307155d941451eb6cc820a7125`
  * **样本总库归档路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-按键映射与手势导航_b1702e69f0f083a9.apk`
