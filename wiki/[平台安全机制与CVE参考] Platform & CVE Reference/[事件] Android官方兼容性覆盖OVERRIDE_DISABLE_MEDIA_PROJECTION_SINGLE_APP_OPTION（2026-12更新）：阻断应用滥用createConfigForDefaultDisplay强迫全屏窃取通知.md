# [事件] Android官方兼容性覆盖OVERRIDE_DISABLE_MEDIA_PROJECTION_SINGLE_APP_OPTION（2026-12更新）：阻断应用滥用createConfigForDefaultDisplay强迫全屏窃取通知

* **攻击类型**：高危权限诱导与屏幕捕获隐私滥用 · 滥用 `MediaProjectionConfig.createConfigForDefaultDisplay()` 屏蔽 Android 14+ 单应用投屏选择权、强迫整屏捕获以暴露通知与后台应用内容
* **活跃时间与地区**：Android 14（API 34）起默认引入单应用投屏选择行为，原始档案更新于 2026-12（原始网页抓取于 2026-12-08） · 全球 Android 设备（官方兼容模式文档未披露具体涉案数量、感染规模或金额统计）
* **涉事软件与样本**：涉事系统 API 与兼容覆盖项包括 `MediaProjectionConfig.createConfigForDefaultDisplay()`（高危滥用触发点）、`createScreenCaptureIntent()`、`createScreenCaptureIntent(MediaProjectionConfig)`、`createConfigForUserChoice()`、系统级不可绕过覆盖开关 `OVERRIDE_DISABLE_MEDIA_PROJECTION_SINGLE_APP_OPTION` 及多窗口属性 `resizeableActivity="true"`（官方技术规范文档，无具体恶意软件包名、开发者、C2 或样本哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：API 显式禁用单应用屏幕共享选项

* **行为序列与强迫交互**：
  1. 自 Android 14（API level 34）起，系统默认的媒体投影（Media Projection）行为允许用户在共享屏幕时自主决定仅共享单个应用窗口或共享整个设备屏幕（通过默认 `createScreenCaptureIntent()` 或传入 `createConfigForUserChoice()` 返回的 `MediaProjectionConfig` 实现）。
  2. 滥用该机制的应用在发起媒体投影请求时，刻意调用 `MediaProjectionConfig.createConfigForDefaultDisplay()`，从代码层强制退出（opt out）单应用屏幕共享选项，强制系统仅走整屏捕获路径。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：剥夺投屏隔离选择权并强迫用户授权整屏捕获

* **行为序列与强迫交互**：
  1. 当应用诱导用户启动屏幕共享或远程协助并弹出系统媒体投影授权流程时，因 `createConfigForDefaultDisplay()` 屏蔽了“单应用窗口共享”分支，用户无法将捕获范围限制在目标应用窗口内。
  2. 用户若要继续使用相关功能，被迫授予针对整个设备显示屏（full-screen capture）的媒体投影权限，覆盖范围囊括所有窗口模式下的全部应用。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：借整屏捕获暴露系统通知内容与跨应用画面

* **行为序列与强迫交互**：
  1. Android 官方文档明确指出：系统通知内容（contents of notifications）及设备上的所有其他应用界面在**整屏捕获**模式下会被一并捕获，而在**单应用屏幕共享**模式下不会被捕获。
  2. 借助强迫开启的全屏捕获会话，攻击方或违规应用可在后台持续获取系统顶部弹出的敏感通知内容及其他前台/多窗口应用的屏幕画面，严重危害用户隐私。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：系统级兼容性强制覆盖与不可退出约束

* **行为序列与强迫交互**：
  1. 针对滥用 `createConfigForDefaultDisplay()` 强迫全屏捕获以危害用户隐私的应用，Android 在设备兼容模式中引入系统级覆盖标识 `OVERRIDE_DISABLE_MEDIA_PROJECTION_SINGLE_APP_OPTION`，用于阻止应用退出单应用屏幕共享选项，恢复用户自由选择部分/单应用共享的权利。
  2. 由于涉及严重的用户隐私风险（"Because of the seriousness of user privacy"），Android 官方明确规定：**应用无法通过任何清单属性或代码设置来禁用或退出该系统级覆盖（`How to disable or opt out of override`: `Property flags to adjust override: None.`）**。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

*(注：该源网页附带的示意图为通用大屏 Letterboxing 布局示意图，与 `OVERRIDE_DISABLE_MEDIA_PROJECTION_SINGLE_APP_OPTION` 媒体投影隐私保护机制无直接界面关联，故未在此内嵌。)*

---

### 真实样本静态逆向与代码对抗特征

Android Developers《Device compatibility mode》文档披露的合规 API 对照与 ADB 测试覆盖命令如下：

1. **高危滥用 API vs 合规替代 API**：
   * 风险滥用调用：`MediaProjectionConfig.createConfigForDefaultDisplay()`（强迫整屏捕获，屏蔽单应用选项，暴露通知与全部应用界面）。
   * 官方合规替代：使用默认 `createScreenCaptureIntent()`，或调用 `createScreenCaptureIntent(MediaProjectionConfig)` 并传入 `createConfigForUserChoice()`；同时配置 `resizeableActivity="true"` 以良好支持多窗口模式。

2. **系统级强制恢复单应用投屏选项的 ADB 调试命令**：
   * 临时启用覆盖（取消应用对部分屏幕共享的退出，即强制允许用户选择单应用共享）：
```shell
adb shell am compat enable OVERRIDE_DISABLE_MEDIA_PROJECTION_SINGLE_APP_OPTION <package>
```
   * 临时移除覆盖（恢复允许应用退出部分屏幕共享，仅用于测试）：
```shell
adb shell am compat disable OVERRIDE_DISABLE_MEDIA_PROJECTION_SINGLE_APP_OPTION <package>
```
   *(注：`am compat` 命令仅临时生效或移除该覆盖状态；应用层无权通过 Manifest 属性退出该安全覆盖。)*

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Device compatibility mode - Android Developers](https://developer.android.com/guide/practices/device-compatibility-mode)
