# [事件] Bureau ID Android银行叠加攻击与转账二次权限弹窗劫持分析

* **攻击类型**：Android 银行界面叠加攻击与高危权限劫持（涵盖凭据收割 Credential Harvesting、点击劫持 Tapjacking 与触控篡改、转账过程伪造安全弹窗诱导二次授高危权限、无障碍服务 AccessibilityService 自动化操作及任务劫持 Task Hijacking）
* **活跃时间与地区**：2026 年 11 月 27 日（Bureau ID 发布专题技术分析）· 英国及全球移动银行用户
  * 2025 年 7 月英国反欺诈机构 `Cifas` 报告逾 `7,600` 起移动恶意软件欺诈案件，波及超过 `40` 家英国银行；
  * `Kaspersky` 2026 年研究显示 2025 年检出的 Android 银行木马攻击量同比增长 `56%`；
  * `Bureau`《2026 Global Fraud Intelligence Report》指出超过 `42%` 的高危账户接管（ATO）会话涉及同一设备跨多个账户复用。
* **涉事软件与样本**：
  * **代表性关联恶意家族**：`Xenomorph`、`Medusa`、`Anatsa`（报告援引上述银行木马家族在实战中综合运用叠加、点击劫持、权限诱骗与任务劫持等多类手法；即便通过 Google Play 商店安装的合法银行 App 亦会受同设备恶意软件叠加威胁）
  * **滥用系统权限与机制**：`SYSTEM_ALERT_WINDOW`（显示在其他应用上层）、`Settings.ACTION_MANAGE_OVERLAY_PERMISSION`、`AccessibilityService` API、`TYPE_APPLICATION_OVERLAY` 悬浮窗与局部/全透明覆盖层、任务劫持（Task Hijacking，无需悬浮窗权限）
  * **哈希与具体样本**：专题机制剖析报告未列具体样本包名或 SHA-256 哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装实用工具或软件更新潜入受害设备

* **行为序列与强迫交互**：
  1. 受害者安装了一款看似无害的实用工具 App（utility app）或软件更新包，其中隐匿了恶意代码。
  2. 即使目标银行 App 本身是从 Google Play Store 下载的正版应用且自身代码未遭篡改，只要同一台 Android 设备上驻留了恶意应用，外部叠加与界面劫持链条仍可成立。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：借功能必需或安全更新幌子诱导开启悬浮窗与无障碍权限

* **行为序列与强迫交互**：
  1. 恶意应用通过社会工程学提示，将高危权限请求伪装成“某项实用功能的必要条件”或“虚假安全更新”。
  2. 诱导用户前往系统设置手动开启 `'Display over other apps'`（`SYSTEM_ALERT_WINDOW`，现代 Android 需经由系统设置授予；在 Android 11 及更高版本上 `Settings.ACTION_MANAGE_OVERLAY_PERMISSION` 通常跳转至更宽泛的悬浮窗权限总列表页）或授予 `AccessibilityService`（无障碍服务）权限。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 恶意应用以“实用功能所需（necessary for a utility feature）”或“安全更新（security update）”为幌子，通过虚假警告或权限请求弹窗说服用户开启 `'Display over other apps'` 或启用无障碍服务权限。

#### 阶段 3：精准监听银行前台切换并触发全屏叠加、转账二次弹窗或触控遮挡

* **行为序列与强迫交互**：
  1. **锁定目标银行上下文**：恶意软件在后台持续监测目标银行应用何时进入前台（或感知客户正处于银行转账核对流程中），精准在客户期待执行敏感操作的瞬间准备欺骗界面。
  2. **四类典型叠加与界面劫持路径**：
     * **高仿登录凭据收割（Credential Harvesting）**：在合法银行登录或认证页面正上方绘制像素级高仿全屏叠加表单，诱导用户输入账号密码、PIN、银行卡信息或验证码。
     * **转账核对节点二次权限弹窗（Malware Delivery & Permission Abuse）**：在客户核对银行转账细节的敏感时刻，叠加弹出伪造的“银行安全验证提示（counterfeit security prompt）”，诱导用户在金融信任上下文中误点授予额外高危权限。
     * **局部遮挡与点击劫持（Tapjacking & Partial Occlusion）**：绘制透明或局部欺骗性覆盖层，使客户误以为点击了无害按钮却实际触发敏感操作；或故意不遮挡转账 `'Confirm'` 确认按钮本身、仅覆盖篡改按钮周边的收款人与金额展示信息（局部遮挡），诱骗客户在篡改后的视觉上下文中点击确认。
     * **任务劫持（Task Hijacking）**：不依赖悬浮窗权限，直接利用恶意 Activity 冒充并替换预期的银行应用界面流程，诱骗用户批准敏感操作。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 客户在审核银行转账（reviewing a bank transfer）时，屏幕上弹出伪造安全提示（counterfeit security prompt），要求用户授予额外权限或确认看似正常的转账步骤；在局部遮挡点击劫持场景下，叠加层保留银行原生 `'Confirm'` 确认按钮可点击，同时替换周边显示的转账详情误导用户确认。

#### 阶段 4：截获金融凭据、会话内自动化操纵与账户接管（ATO）

* **行为序列与强迫交互**：
  1. **跨设备凭据窃密利用**：用户在高仿叠加表单中输入的银行密码、PIN 码、卡片详情或一次性认证码直接落入恶意应用手中，攻击者随后可在其他设备上发起账户接管（ATO）尝试。
  2. **活跃银行会话内实时接管**：对于同时取得 `AccessibilityService` 权限的恶意软件（如 `Xenomorph`、`Medusa`、`Anatsa` 等家族具备的能力），木马可在客户已通过身份认证的活跃银行会话内部直接读取屏幕内容并执行自动化点击与界面导航，直接发起或批准未经授权的资金转出。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **1. 传统防截屏标记对叠加攻击的盲区**：
  * `WindowManager.LayoutParams.FLAG_SECURE` 仅保护敏感界面不被截屏或在非安全屏幕投屏，**无法阻止**第三方恶意应用在其上方绘制叠加窗口（Overlay Window）。
  * `Settings.canDrawOverlays()` 仅能检测调用方自身是否拥有悬浮窗权限，无法直接枚举设备上其他持有该权限的恶意应用。
* **2. 局部遮挡（Partial Occlusion）对原生过滤器的绕过**：
  * `View.setFilterTouchesWhenObscured(true)`（XML 属性 `android:filterTouchesWhenObscured="true"`）仅在触摸点正上方被其他窗口遮挡（触发 `MotionEvent.FLAG_WINDOW_IS_OBSCURED`）时拦截点击。
  * 若攻击者仅遮挡转账 `'Confirm'` 按钮周边的金额/收款人区域而让按钮本身保持无遮挡可点击，触摸事件仅携带 `MotionEvent.FLAG_WINDOW_IS_PARTIALLY_OBSCURED` 标志，常规全遮挡过滤器不会拦截。
* **3. Android 12+ 隐藏非系统叠加层与触控防护示例（Kotlin / Manifest / XML）**：
```kotlin
// Android 12 (API 31+) 在登录与支付确认等敏感界面隐藏非系统叠加窗口
if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.S) {
    window.setHideOverlayWindows(true)
}
```
```xml
<!-- Manifest 权限声明 -->
<uses-permission android:name="android.permission.HIDE_OVERLAY_WINDOWS" />

<!-- 敏感确认按钮开启遮挡触控过滤 -->
android:filterTouchesWhenObscured="true"
```
  * 上述控制仍受限于 Android 版本及窗口类型，针对滥用 `AccessibilityService` 直接注入手势、事件导航或执行 Task Hijacking 的无叠加层攻击，还需结合操作系统级 IPC 监控、非正常自动化手势检测及交易级服务端校验。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Bureau ID — Android Overlay Attack: Prevention for Banking Apps](https://bureau.id/resources/blog/overlay-attack)
