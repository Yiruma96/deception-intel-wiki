# [事件] Android特殊应用访问权限规范（Special app access，2026-11更新）：悬浮窗、全盘存储与精准闹钟的设置跳转诱导与降级边界

* **攻击类型**：高危权限诱导与强迫设置跳转 · Android 特殊应用访问权限（`Special app access`）违规引导、上下文缺失强迫阻断与拒绝后循环强跳对抗分析
* **活跃时间与地区**：2026-11（Android Developers 官方文档《Request special permissions》与《Permission Denials | App quality》规范边界对照） · 全球
* **涉事软件与样本**：Android Developers 官方《Request special permissions》与《Permission Denials | App quality》规范文件，未关联特定单一恶意软件哈希；涉及核心特殊权限、系统路径与核验 API：`SYSTEM_ALERT_WINDOW`（悬浮窗 / Displaying and drawing over other apps）、`MANAGE_EXTERNAL_STORAGE`（所有文件访问权限 / Accessing all storage data，核验方法 `Environment#isExternalStorageManager()`）、`SCHEDULE_EXACT_ALARMS`（精准闹钟调度 / Scheduling exact alarms，核验方法 `AlarmManager#canScheduleExactAlarms()`、跳转 Action `ACTION_REQUEST_SCHEDULE_EXACT_ALARM`、降级接口 `alarmManager.setWindow(...)`）、系统设置路径 `Settings > Apps > Special app access`（设置 > 应用 > 特殊应用访问权限）、生命周期校验入口 `onResume()`、常规权限说明判断 `shouldShowRequestPermissionRationale()` 以及 Google Play 质量指标 `Android vitals (Permission Denials)`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：特权能力清单声明与无标准系统弹窗的机制差异

* **行为序列与强迫交互**：
  1. 在 Android 权限体系中，特殊权限（Special permissions）用于保护尤为敏感或与常规用户隐私无直接关联的系统资源（如悬浮窗覆盖 `SYSTEM_ALERT_WINDOW`、全盘存储读写 `MANAGE_EXTERNAL_STORAGE` 以及精准闹钟后台调度 `SCHEDULE_EXACT_ALARMS`），独立于安装态权限与运行时权限。
  2. 与常规运行时权限不同，系统**不会**在应用内弹出标准授权对话框；用户必须暂离当前应用，进入系统设置路径 `Settings > Apps > Special app access`（设置 > 应用 > 特殊应用访问权限）手动开启对应开关。
  3. 银行木马、借贷催收与间谍软件常在 `AndroidManifest.xml` 中组合声明非业务必需的悬浮窗与全盘存储/精准闹钟权限，利用“必须跳转系统设置页面手动勾选”的机制复杂度来掩盖越权意图。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：脱离业务上下文的首屏全屏阻断与无拒绝出口诱导

* **行为序列与强迫交互**：
  1. 按照 Android 官方规范，合规应用应将特定特殊权限绑定到用户主动触发的具体操作上（例如仅当用户预约定时发送邮件时才请求 `SCHEDULE_EXACT_ALARMS`），且在发起设置跳转前，必须在应用内说明界面中明确告知用户待访问的数据与收益、提供设置操作指引，并**必须为用户提供清晰的退出/拒绝选项**（“The rationale UI should provide a clear option for the user to opt-out of granting the permission”）。
  2. 《Permission Denials》同时指出，用户拒绝授权通常源于认为权限非核心功能所需、不使用对应功能、担心影响设备性能或隐私顾虑；无故申请非必要权限不仅会导致拒权率飙升并被 `Android vitals` 追踪，还会影响应用在 Play Store 的可见性。
  3. 与之相对，恶意清理工具、假文档阅读器或网贷催收等涉诈应用通常在首次启动、未展示任何基础核心功能之前，即弹出不可关闭的全屏诱导界面，隐去或剥离拒绝/跳过按钮（违反提供明确 opt-out 选项的规范），强迫用户点击跳转系统设置页。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】（依据旧档案与规范对照整理）**
> * 恶意应用常在首次启动时以“开启安全权限以继续”“保护文件”“同步通知”等未绑定真实功能的模糊借口，伪装前置引导页并屏蔽取消按钮，胁迫用户点击前往“设置 > 应用 > 特殊应用访问权限”。

#### 阶段 3：设置页面手动开启与 `onResume()` 返回强跳死循环

* **行为序列与强迫交互**：
  1. 应用通过 `startActivity(Intent(...))`（如 `ACTION_REQUEST_SCHEDULE_EXACT_ALARM`）暂停自身并拉起系统设置中的“特殊应用访问权限”对应子页，等待用户手动开启开关后返回应用。
  2. 根据官方流程，应用应在用户切回前台时于 `onResume()` 中通过各权限专用检查函数（如 `AlarmManager#canScheduleExactAlarms()`、`Environment#isExternalStorageManager()`）再次核验授权状态：若用户拒绝，合规应用必须执行**优雅降级**（`gracefully degrade your app experience`，例如从 `alarmManager.setExact(...)` 降级为窗口闹钟 `alarmManager.setWindow(...)`），在无该权限的情况下继续提供基础功能。
  3. 恶意应用则在 `onResume()` 检测到特殊权限仍未开启时拒绝降级或退出，立即再次弹窗阻断并循环触发 `startActivity()` 强跳系统设置页，直至受害者被迫手动打开开关。
* **真实诱骗原话 / 界面文案**：官方规范原文未披露恶意样本逐字话术（下图为 Android 官方《Permission Denials》给出的合规上下文权限引导正例对照：谷歌地图在用户上下文中弹出底部提示，清晰说明用途并提供明确的 `NO THANKS` 拒绝出口，与恶意应用的无退路强迫阻断截然相反）。

![阶段 3 实景（报告原图）：Android 官方《Permission Denials》合规上下文引导示例，明确提供 NO THANKS 拒绝选项，与恶意软件剥离取消按钮、循环强跳设置页形成对照](../assets/report_screenshots/p1_perm/developer-android-com-61242e22d1_1f266b17.png)

#### 阶段 4：跨应用界面覆盖、全盘文档扫描与精准后台保活

* **行为序列与强迫交互**：
  1. 一旦受害者在 `Settings > Apps > Special app access` 中手动放行组合特殊权限，恶意应用即摆脱常规运行时沙盒约束。
  2. 借助 `MANAGE_EXTERNAL_STORAGE` 全盘文件访问权扫描外置存储中的相册截图（如钱包助记词、身份证件照片）与本地敏感文档；借助 `SYSTEM_ALERT_WINDOW` 悬浮窗权限在金融或银行应用界面上方叠加高仿覆盖层窃取账户凭据；并依托 `SCHEDULE_EXACT_ALARMS` 维持精准后台定时唤醒与持久化保活。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **1. 官方规范定义的特殊权限请求与 `onResume()` 优雅降级模板（《Request special permissions》原文 Kotlin 示例）**：
```kotlin
val alarmManager = getSystemService<AlarmManager>()!!
when {
    // if permission is granted, proceed with scheduling exact alarms…
    alarmManager.canScheduleExactAlarms() -> {
        alarmManager.setExact(...)
    }
    else -> {
        // ask users to grant the permission in the corresponding settings page
        startActivity(Intent(ACTION_REQUEST_SCHEDULE_EXACT_ALARM))
    }
}
```
```kotlin
override fun onResume() {
    // ...
    if (alarmManager.canScheduleExactAlarms()) {
        // proceed with the action (setting exact alarms)
        alarmManager.setExact(...)
    } else {
        // permission not yet approved. Display user notice and gracefully
        // degrade your app experience.
        alarmManager.setWindow(...)
    }
}
```
  * **对抗判定特征**：正常合规实现必须在跳转设置前呈现带明确退出选项（opt-out）的上下文解释界面，并在 `onResume()` 返回未获权分支执行功能降级（如改用 `setWindow(...)`）；恶意诱权样本则在 `onResume()` 未获权分支反复重入 `startActivity(Intent(...))` 形成死循环强跳，或同时滥用 `Environment#isExternalStorageManager()` 与悬浮窗检测循环阻断用户操作。

* **2. 特殊权限核验接口与关联组件对照（规范原文提取）**：
  * `SCHEDULE_EXACT_ALARMS`：通过 `AlarmManager#canScheduleExactAlarms()` 核验，跳转 Action 为 `ACTION_REQUEST_SCHEDULE_EXACT_ALARM`。
  * `MANAGE_EXTERNAL_STORAGE`：通过 `Environment#isExternalStorageManager()` 核验全盘存储权限。
  * 常规运行时二次说明时机：通过 `shouldShowRequestPermissionRationale()` 判断用户此前是否已拒绝授权。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Request special permissions | Privacy - Android Developers](https://developer.android.com/training/permissions/requesting-special)
  * [Permission Denials | App quality - Android Developers](https://developer.android.com/topic/performance/issues/permissions)
