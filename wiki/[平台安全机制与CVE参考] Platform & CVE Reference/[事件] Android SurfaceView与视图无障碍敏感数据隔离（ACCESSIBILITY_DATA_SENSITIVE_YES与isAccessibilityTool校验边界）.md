# [事件] Android SurfaceView与视图无障碍敏感数据隔离（ACCESSIBILITY_DATA_SENSITIVE_YES与isAccessibilityTool校验边界）

* **攻击类型**：Android 视图层无障碍敏感数据隔离与屏幕捕获防护边界 · 非辅具无障碍服务（`isAccessibilityTool=false`）受阻机制与未设防视图/表面内容暴露面（`ACCESSIBILITY_DATA_SENSITIVE_*`、`CONTENT_SENSITIVITY_*` 与 `SurfaceView.setSecure`）
* **活跃时间与地区**：Android 平台 API 规范（含 API 1 起引入的 `SurfaceView`、API 17 引入的 `SurfaceView.setSecure` 及后续 `View` 敏感无障碍与媒体投影防护机制） · 全球 Android 生态 · 原文为官方 API 参考文档，未披露具体在野案件数或涉案金额
* **涉事软件与样本**：涉及 Android 原生视图类 `android.view.SurfaceView` 及其父类 `android.view.View`、`android.accessibilityservice.AccessibilityService` / `AccessibilityServiceInfo#isAccessibilityTool`、`AccessibilityEvent`、`WindowManager.LayoutParams#FLAG_SECURE` 及 `Display#FLAG_SECURE`；原文未涉及特定恶意应用包名、域名或样本哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高敏界面通过视图与表面属性声明无障碍及截屏隔离边界

* **行为序列与强迫交互**：
  1. 宿主应用在包含敏感交互内容的 `View` 或 `SurfaceView` 上调用 `setAccessibilityDataSensitive(ACCESSIBILITY_DATA_SENSITIVE_YES)`，或将其保持为 `ACCESSIBILITY_DATA_SENSITIVE_AUTO` 并开启 `getFilterTouchesWhenObscured()`（或令其父视图的 `isAccessibilityDataSensitive()` 返回 `true`）。
  2. 针对视频、加密或敏感渲染表面，应用在包含 `SurfaceView` 的窗口附着至窗口管理器（WindowManager）之前调用 `SurfaceView.setSecure(true)`，以阻止表面内容出现在截屏中或在非安全显示器上显示；对于包含用户名、密码、信用卡号、安全码、有效期等敏感字段的视图，还可通过 `CONTENT_SENSITIVITY_SENSITIVE` 或 `CONTENT_SENSITIVITY_AUTO` 启发式识别 Autofill Hints，使宿主窗口在媒体投影（media projection）会话期间自动标记为等效于 `WindowManager.LayoutParams#FLAG_SECURE` 的安全窗口。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：非辅具无障碍服务读取或交互敏感视图遭到系统阻断

* **行为序列与强迫交互**：
  1. 当未将 `AccessibilityServiceInfo#isAccessibilityTool` 设为 `true` 的第三方无障碍服务尝试与标记为敏感（`isAccessibilityDataSensitive()` 为 `true`）的视图或 `SurfaceView` 进行无障碍交互时，Android 框架依据策略直接禁止其访问。
  2. 在事件填充阶段（`dispatchPopulateAccessibilityEvent`），当视图 `isAccessibilityDataSensitive()` 返回 `true` 时，系统规范要求仅向同样标记 `AccessibilityEvent.isAccessibilityDataSensitive()` 的无障碍事件追加敏感文本信息，防止敏感节点内容经常规无障碍事件外泄。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：未隔离配置与内容捕获通道上的潜在绕过暴露面

* **行为序列与强迫交互**：
  1. 若目标视图被配置为 `ACCESSIBILITY_DATA_SENSITIVE_NO`，系统将允许所有 `AccessibilityService` 交互，无论其 `AccessibilityServiceInfo#isAccessibilityTool` 属性是否为 `true`。
  2. 若应用仅配置无障碍隔离而未正确应用窗口级 `WindowManager.LayoutParams.FLAG_SECURE` 或未在窗口附着前调用 `SurfaceView.setSecure(true)`，则在非安全显示或屏幕捕获/Content Capture Version 2（所有视图均会被报告，仅可通过窗口级 `FLAG_SECURE` 禁用整个窗口的内容捕获）场景下仍存在表面内容暴露风险。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Android 官方 API 核心隔离常量与校验接口（源自 Android Developers `SurfaceView` 参考文档）**：
  * **无障碍敏感数据控制常量（继承自 `View`）**：
    * `ACCESSIBILITY_DATA_SENSITIVE_YES`：仅允许 `android.accessibilityservice.AccessibilityServiceInfo#isAccessibilityTool` 为 `true` 的无障碍服务交互。
    * `ACCESSIBILITY_DATA_SENSITIVE_AUTO`：当本视图启用 `getFilterTouchesWhenObscured()` 或任一父视图 `isAccessibilityDataSensitive()` 返回 `true` 时，自动禁止 `isAccessibilityTool` 非 `true` 的无障碍服务交互。
    * `ACCESSIBILITY_DATA_SENSITIVE_NO`：允许所有无障碍服务交互，无视其 `isAccessibilityTool` 属性。
  * **无障碍敏感状态读写接口**：
    * `isAccessibilityDataSensitive(): Boolean`
    * `setAccessibilityDataSensitive(accessibilityDataSensitive: Int): Unit`（对应 XML 属性 `android:accessibilityDataSensitive`）
  * **媒体投影与表面内容防捕获接口**：
    * `open fun setSecure(isSecure: Boolean): Unit`（Added in API level 17）：控制 `SurfaceView` 内容是否按安全内容处理，防止出现在截屏或非安全显示器上，必须在包含该 `SurfaceView` 的窗口附着到 WindowManager 之前设置（参见 `android.view.Display#FLAG_SECURE`）。
    * `CONTENT_SENSITIVITY_AUTO` / `CONTENT_SENSITIVITY_SENSITIVE` / `CONTENT_SENSITIVITY_NOT_SENSITIVE`：当视图显示敏感内容或 `getAutofillHints()` 命中 `AUTOFILL_HINT_USERNAME`、`AUTOFILL_HINT_PASSWORD`、`AUTOFILL_HINT_CREDIT_CARD_NUMBER`、`AUTOFILL_HINT_CREDIT_CARD_SECURITY_CODE`、`AUTOFILL_HINT_CREDIT_CARD_EXPIRATION_DATE` 等提示时，宿主窗口在活跃媒体投影会话期间会被自动标记为安全（等效施加 `WindowManager.LayoutParams#FLAG_SECURE`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [SurfaceView | API reference - Android Developers](https://developer.android.com/reference/kotlin/android/view/SurfaceView)
