# [事件] Android官方点按劫持（Tapjacking）攻防规范剖析完全遮盖0.8透明度阈值与部分遮盖缺失默认防护边界

* **攻击类型**：高危权限诱导与屏幕叠加层诱骗 · 点按劫持（Tapjacking）— 完全遮盖（Full Occlusion，含 `SYSTEM_ALERT_WINDOW` 低于 `0.8` 不透明度绕过）、部分遮盖（Partial Occlusion）、后台自定义消息框（`Toast.setView()` / 消息框爆发）与 Activity Sandwich 夹层劫持
* **活跃时间与地区**：Android 6（API 23）至 Android 12（SDK 31）及以上持续演进边界（文档归档时间节点：2023-12） · 全球 · 规范归类于 OWASP `MASVS-PLATFORM`（平台互动），针对所有 Android 确认弹窗与与安全相关的控件（Confirmation Buttons 等）
* **涉事软件与样本**：Android 系统窗口叠加层与第三方恶意应用（无特定单一样本哈希）；涉及高危权限 `android.Manifest.permission.SYSTEM_ALERT_WINDOW`（系统提醒窗口 SAW），以及关键 API/属性 `View.setFilterTouchesWhenObscured(true)`、`android:filterTouchesWhenObscured="true"`、`FLAG_WINDOW_IS_PARTIALLY_OBSCURED`、`Window.setHideOverlayWindows(true)`、`Toast.setView()` 与 `android:exported`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：权限获取或界面夹层准备

* **行为序列与强迫交互**：
  1. 在 Android 6（API 级别 23）及更高版本中，恶意应用首先需要用户明确授予 `android.Manifest.permission.SYSTEM_ALERT_WINDOW` 权限，以获得在其他所有应用上层绘制悬浮叠加窗口的能力。
  2. 若恶意应用未持有悬浮窗权限，也可通过两种替代路径构建叠加环境：一是在 Android 10（API 级别 29）及更低版本中利用 `Toast.setView()` 从后台启动自定义外观的消息框（或在目标为 Android 11 / API 30 的环境中趁应用位于前台时将多个消息框列入队列，在进入后台后继续触发“消息框爆发”）；二是采取“Activity Sandwich”手法——先诱使用户打开恶意应用，再由恶意应用启动受害应用中的已导出 `Activity`，随即在其上方立即叠加启动恶意应用自身的透明或局部遮罩 `Activity`，形成夹层结构。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：构建完全遮盖（<0.8 不透明度）或部分遮盖布局

* **行为序列与强迫交互**：
  1. **完全遮盖变体（Full Occlusion）**：恶意应用在目标应用（如安全确认页或授权弹窗）上方绘制覆盖触摸区域的叠加层，企图劫持用户对底层敏感控件的触摸事件。针对 Android 12（SDK 31）及更高版本默认屏蔽跨 UID 不受信任叠加层触摸事件的限制，若攻击者使用已获用户授权的系统提醒窗口（SAW）或窗口动画，系统仅会默认屏蔽不透明度不低于 `0.8` 的叠加层触摸事件；因此低于 `0.8` 不透明度的半透明 SAW 叠加层仍可穿透传递触摸事件。
  2. **部分遮盖变体（Partial Occlusion）**：恶意应用刻意避开底层真实的敏感交互按钮（触摸区域保持完全不被遮盖），仅在按钮周围或上下文说明区域绘制叠加层遮挡原有风险提示，从而绕过完全遮盖检测；Android 系统对该情景没有提供默认保护机制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：端内强迫交互与上下文认知误导

* **行为序列与强迫交互**：
  1. 当受害者面对屏幕上的提示界面进行正常点击操作时，在完全遮盖场景下，其触摸事件穿透叠加层落入底层被遮挡的确认按钮；在部分遮盖场景下，受害者直接点击未受遮盖的真实触摸区域，但由于周围说明文字被恶意叠加层覆盖替换，受害者对正在确认的操作产生错误认知。
  2. 若受害应用未在关键控件上启用 `View.setFilterTouchesWhenObscured(true)`（或 XML 属性 `android:filterTouchesWhenObscured="true"`）、未手动忽略带有 `FLAG_WINDOW_IS_PARTIALLY_OBSCURED` 标志的触摸事件，且在 Android 12+ 上未调用 `Window.setHideOverlayWindows(true)` 隐藏非系统叠加窗口，触摸动作即会被底层窗口正常接收并执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：安全敏感操作误触发

* **行为序列与强迫交互**：
  1. 受害者在不知情或被误导的情况下点击了与安全相关的控件（如确认按钮、权限授权或敏感业务操作），完成攻击者预期的特权动作或业务确认。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

Android Developers《点按劫持》技术规范明确了点按劫持的两类核心形态及其系统层版本边界特征：

1. **完全遮盖与 `0.8` 不透明度例外阈值**：
   * 控件级防穿透属性：`View.setFilterTouchesWhenObscured(true)` 与声明式属性 `android:filterTouchesWhenObscured="true"` 可屏蔽叠加层传递的触摸事件。
   * 系统默认策略边界：Android 12（SDK 31）及以上虽默认屏蔽来自其他 UID 的不受信任叠加层触摸事件，但出于 SAW 需用户显式授权以及避免限时窗口动画破坏用户体验的考虑，系统针对 `SYSTEM_ALERT_WINDOW` 与窗口动画仅屏蔽不透明度 `>= 0.8` 的叠加层触摸事件。
2. **部分遮盖无默认防护与主动检测标志**：
   * 风险特征：叠加层绕开按钮触摸区域，使 `filterTouchesWhenObscured` 无法直接拦截。
   * 显式防护接口：应用需在触摸处理逻辑中手动检测并忽略携带 `FLAG_WINDOW_IS_PARTIALLY_OBSCURED` 标志的触摸事件（需权衡合法悬浮应用对正常用户体验的影响），并在 Android 12（API 31）及更高版本对高敏窗口调用 `Window.setHideOverlayWindows(true)`。
3. **衍生叠加层通道演进边界**：
   * **自定义消息框（`Toast.setView()`）**：Android 11（API 30）起屏蔽后台自定义消息框，但前后台切换期队列化的“消息框爆发”可形成残余绕过；自 Android 12（API 31）起后台消息框及消息框爆发攻击已得到彻底缓解。
   * **Activity Sandwich**：若目标应用的 `Activity` 非必要地设置 `android:exported="true"`，恶意应用即使无悬浮窗权限，也可先拉起受害 `Activity` 再在其上叠加自身 `Activity` 实现部分遮盖。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Tapjacking (点按劫持) - Android Developers Security Risks](https://developer.android.com/privacy-and-security/risks/tapjacking?hl=zh-cn)
