# [事件] Android反欺诈敏感界面保护规范（FLAG_SECURE与HIDE_OVERLAY_WINDOWS，2026-10更新）：反制合法屏幕共享App诈骗与悬浮窗覆盖盲区

* **攻击类型**：高危权限诱导 · 敏感金融/登录界面后台截屏、投屏与合法屏幕共享软件欺诈滥用，以及基于 `SYSTEM_ALERT_WINDOW` 悬浮窗的“斗篷与匕首”（Cloak and Dagger）覆盖攻击防护规范
* **活跃时间与地区**：Android 11（API 30）及以下历史兼容性局限（约 70% 设备可靠）至 Android 12（API 31）新增 `HIDE_OVERLAY_WINDOWS` 权限（文档抓取校验日期 2026-12-08） · 全球 Android 生态 · 官方反欺诈指南明确披露在 Android 11 及更低版本上 `FLAG_SECURE` 仅在约 70% 的设备上可靠有效
* **涉事软件与样本**：受保护敏感应用类别：银行应用（banking apps）、密码管理器（password managers）、用户登录与在线支付页；滥用载体：合法屏幕共享应用（legitimate screen sharing apps）、后台截屏恶意应用、持有 `SYSTEM_ALERT_WINDOW` 的悬浮窗恶意软件；核心防护 API 与权限：`WindowManager.LayoutParams.FLAG_SECURE`、`HIDE_OVERLAY_WINDOWS`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高敏业务场景与远程屏幕共享/后台截屏威胁

* **行为序列与强迫交互**：
  1. 攻击者通过两类路径窥视用户在敏感 Activity（如用户登录页、在线购买支付页、银行 App、密码管理器）中的输入与界面信息：
     * **恶意后台截屏**：恶意应用或实体在目标应用切换至后台状态或运行期间静默抓取屏幕截图。
     * **合法屏幕共享 App 被用于欺诈（Fraudulent situations）**：官方指南明确指出，提取屏幕画面的并不总是恶意软件——**合法的屏幕共享应用同样常被用于远程欺诈场景**，诈骗者诱导受害者开启屏幕共享并打开网银或密码页，或将画面投射至电视、投影仪等非安全显示设备（Casting）。
* **真实诱骗原话 / 界面文案**：原文为 Android 官方反欺诈安全指南文档，未披露具体攻击者诱骗话术。

#### 阶段 2：部署 `FLAG_SECURE` 窗口标志阻断截屏与投屏画面

* **行为序列与强迫交互**：
  1. 开发者在包含敏感信息的窗口调用 `window?.setFlags(WindowManager.LayoutParams.FLAG_SECURE, WindowManager.LayoutParams.FLAG_SECURE)`，告知 Android 系统禁止对该窗口进行截屏，并禁止将该窗口视图显示在非安全显示器（如投屏、电视或投影仪）上。
  2. 当应用退入后台或被截屏、远程屏幕共享时，系统返回的图像变为空白，从而阻止未经授权的第三方查看窗口内展示的敏感信息。
* **真实诱骗原话 / 界面文案**：原文为 Android 官方反欺诈安全指南文档，未披露具体攻击者诱骗话术。

#### 阶段 3：`FLAG_SECURE` 的已知盲区——旧版本击键记录与悬浮窗覆盖

* **行为序列与强迫交互**：
  1. 官方“Best practices”章节明确指出 `FLAG_SECURE` 存在两项不可忽视的局限性：
     * **录屏检测与旧版系统覆盖率限制**：在某些情况下 `FLAG_SECURE` 无法准确判断屏幕录制是否处于活跃状态；更重要的是，在 **Android 11（API 30）及更低版本上，`FLAG_SECURE` 仅在约 70% 的设备上可靠有效**——因为在部分设备上，**键盘敲击轨迹（keyboard taps）仍可被记录**。
     * **无法抵御悬浮窗覆盖攻击**：仅靠 `FLAG_SECURE` 无法可靠防范悬浮窗覆盖（Overlay attacks）。具备 `SYSTEM_ALERT_WINDOW` 权限的第三方应用仍可在敏感窗口上方绘制覆盖层，实施“斗篷与匕首”（Cloak and Dagger）攻击，窃取用户输入的密码或读取消息内容。
* **真实诱骗原话 / 界面文案**：原文为 Android 官方反欺诈安全指南文档，未披露具体攻击者诱骗话术。

#### 阶段 4：叠加 `HIDE_OVERLAY_WINDOWS` 封堵第三方覆盖层

* **行为序列与强迫交互**：
  1. 自 **Android 12** 起，平台一方面收紧了 `SYSTEM_ALERT_WINDOW` 权限的获取难度，另一方面新增 `HIDE_OVERLAY_WINDOWS` 权限。
  2. 金融与高敏应用在项目的 `AndroidManifest.xml` 中声明启用 `HIDE_OVERLAY_WINDOWS` 后，即主动选择退出被第三方应用悬浮窗覆盖（opt-out of having application overlays drawn over it），系统将屏蔽来自其他应用的非可信悬浮窗，从而阻断基于悬浮窗覆盖的密码窃取与“斗篷与匕首”界面劫持攻击。
  3. 官方同时提醒：应用不应允许任何其他应用在自身界面上方绘制悬浮窗，除非明确确认该应用完全可信。
* **真实诱骗原话 / 界面文案**：原文为 Android 官方反欺诈安全指南文档，未披露具体攻击者诱骗话术。

---

### 真实样本静态逆向与代码对抗特征

Android Developers《Secure sensitive activities | Fraud prevention》官方规范提供的敏感窗口防截屏投屏与防悬浮窗覆盖实现方式如下：

* **敏感窗口防截屏、防后台快照与防非安全投屏（Kotlin / Java）**：
```kotlin
window?.setFlags(
    WindowManager.LayoutParams.FLAG_SECURE,
    WindowManager.LayoutParams.FLAG_SECURE
)
```
```java
window.setFlags(
    WindowManager.LayoutParams.FLAG_SECURE,
    WindowManager.LayoutParams.FLAG_SECURE
);
```

* **Manifest 声明防悬浮窗覆盖权限（Android 12+）**：
  * 在项目 `AndroidManifest.xml` 中添加 `HIDE_OVERLAY_WINDOWS` 权限，以拦截第三方持有 `SYSTEM_ALERT_WINDOW` 的覆盖层窗口绘制在敏感 Activity 之上。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Secure sensitive activities | Fraud prevention - Android Developers](https://developer.android.com/security/fraud-prevention/activities)
