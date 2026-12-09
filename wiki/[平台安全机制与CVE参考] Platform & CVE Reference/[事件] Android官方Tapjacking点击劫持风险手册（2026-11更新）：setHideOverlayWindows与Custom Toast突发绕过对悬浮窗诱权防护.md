# [事件] Android官方Tapjacking点击劫持风险手册（2026-11更新）：setHideOverlayWindows与Custom Toast突发绕过对悬浮窗诱权防护

* **攻击类型**：高危权限诱导 · Tapjacking 点击劫持（全遮挡 Full Occlusion、部分遮挡 Partial Occlusion、`SYSTEM_ALERT_WINDOW` 悬浮窗、Custom Toast Burst 与 Activity Sandwich，归属 OWASP `MASVS-PLATFORM: Platform Interaction`）
* **活跃时间与地区**：2026-11（档案记录更新日期） · 全球（覆盖 Android 6 / API 23 至 Android 16 / API 36 平台演进机制；官方未披露具体发案数、感染量或涉案金额）
* **涉事软件与样本**：涉事 Android 权限与机制：`android.Manifest.permission.SYSTEM_ALERT_WINDOW`、`Toast.setView()`（Toast burst）、Activity 任务栈覆盖（Activity sandwich）；相关系统标识与防护接口：`View.setFilterTouchesWhenObscured(true)`、`android:filterTouchesWhenObscured="true"`、`FLAG_WINDOW_IS_PARTIALLY_OBSCURED`、`Window.setHideOverlayWindows()`、`accessibilityDataSensitive`、`android:isAccessibilityTool="true"`、`AccessibilityService.dispatchGesture`、`android:exported`；无具体恶意样本哈希、包名或域名。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：获取浮层权限或构造替代遮挡窗口

* **行为序列与强迫交互**：
  1. **悬浮窗途径**：在 Android 6（API 23）及更高版本上，恶意应用首先需诱导用户显式授予 `SYSTEM_ALERT_WINDOW` 权限，以获得在所有应用之上绘制悬浮窗的能力。
  2. **自定义 Toast 途径**：在 Android 10（API 29）及更低版本中，恶意应用可直接在后台调用 `Toast.setView()` 弹出自定义外观的 Toast；即便在针对 Android 11（API 30）及以上版本拦截后台自定义 Toast 后，攻击者仍可通过 **Toast burst**（在前台阶段预先排队多个 Toast，使应用切入后台后仍持续弹出）规避限制（该路径自 Android 12 / API 31 起被系统完全封堵）。
  3. **Activity Sandwich 途径**：若恶意应用诱导用户打开自身界面，还可主动拉起受害应用的导出 Activity，随后立即用恶意应用自身的 Activity 覆盖其上，构造“Activity 三明治（Activity sandwich）”。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：叠加全遮挡或部分遮挡视觉诱骗层

* **行为序列与强迫交互**：
  1. **全遮挡（Full occlusion）**：恶意浮层直接覆盖在目标敏感控件（如安全确认按钮）的触控区域上方，劫持即将落入该区域的触摸事件。
  2. **部分遮挡（Partial occlusion）**：如在 Activity sandwich 场景中，攻击者让目标敏感控件的触控区域本身保持未遮挡状态，仅遮蔽周围上下文信息以误导用户判断。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：利用触摸透传或未防护局部遮挡触发点击

* **行为序列与强迫交互**：
  1. 在全遮挡场景下，尽管 Android 12（API 31）及以上版本默认拦截来自其他 UID 非可信浮层的触摸事件，但官方指出存在特定豁免边界：对于 `SYSTEM_ALERT_WINDOW` 浮层及窗口动画，系统仅阻断不透明度 `opacity >= 0.8` 的图层触摸透传（低透明度浮层仍可能透传）；若目标 `View` 未设置 `setFilterTouchesWhenObscured(true)`，触摸事件将穿透击中底层敏感控件。
  2. 在部分遮挡场景下，系统默认没有任何内置拦截机制，需目标应用主动丢弃携带 `FLAG_WINDOW_IS_PARTIALLY_OBSCURED` 标志的触摸事件；否则用户点击未遮挡敏感区时交互直接生效。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：用户非知情完成安全敏感操作

* **行为序列与强迫交互**：
  1. 受害者在界面误导下完成安全敏感控件点击（具体危害取决于被攻击目标界面承载的敏感操作）。
  2. 针对伴随无障碍窃听与点击注入的部分遮挡风险，Android 14（API 34）引入 `accessibilityDataSensitive` 标记（仅声明 `android:isAccessibilityTool="true"` 的无障碍服务可读取或操作），Android 16（API 36）进一步阻断未声明该属性的服务通过 `AccessibilityService.dispatchGesture` 注入模拟手势。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

依据 Android Developers 官方《Tapjacking》安全风险指南，关键 API 与清单配置特征如下：

* **全遮挡与无障碍敏感防护**：
  * 代码动态设置 `View.setFilterTouchesWhenObscured(true)`，或在 XML 布局中声明 `android:filterTouchesWhenObscured="true"`（在 Android 14+ 中同时隐式启用 `accessibilityDataSensitive`）。
  * 对登录、交易确认等敏感视图显式配置 `accessibilityDataSensitive`，并在高版本系统限制未声明 `android:isAccessibilityTool="true"` 的无障碍服务访问与 `dispatchGesture` 注入。
* **部分遮挡与悬浮窗/任务栈对抗**：
  * 校验并忽略带有 `FLAG_WINDOW_IS_PARTIALLY_OBSCURED` 标志的触摸事件。
  * 在 Android 12（API 31）及以上版本调用 `Window.setHideOverlayWindows(true)` 隐藏覆盖窗口。
  * 对非必要暴露的组件严格限制 `android:exported`，阻断外部应用发起 Activity sandwich 穿插攻击。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Tapjacking | Security - Android Developers](https://developer.android.com/privacy-and-security/risks/tapjacking)
