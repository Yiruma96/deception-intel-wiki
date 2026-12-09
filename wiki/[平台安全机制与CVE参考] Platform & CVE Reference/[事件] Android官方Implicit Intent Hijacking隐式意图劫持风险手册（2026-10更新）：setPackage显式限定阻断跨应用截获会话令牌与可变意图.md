# [事件] Android官方Implicit Intent Hijacking隐式意图劫持风险手册（2026-10更新）：setPackage显式限定阻断跨应用截获会话令牌与可变意图

* **攻击类型**：平台组件交互劫持（OWASP MASVS-PLATFORM: Platform Interaction）—— 隐式 Intent 劫持（Implicit Intent Hijacking）致会话令牌窃取、敏感数据篡改与任意组件拉起
* **活跃时间与地区**：2026-10 更新（既有档案记录为 2026-10-23） · 全球 · 适用于所有通过隐式 Intent 传递敏感信息或可变对象的 Android 应用（原文未披露具体发案数、感染量或涉案金额）
* **涉事软件与样本**：未指定完整组件类名或目标包名的脆弱 Android 应用、以及在清单中注册匹配 `<intent-filter>` 的同机恶意应用；涉及平台机制包括隐式 `Intent`、`Intent Filter`、`setPackage()`、可变 `PendingIntent`（mutable `PendingIntents`）、`Binders` 及携带会话令牌（Session Token）的 extra URL 字符串；无特定恶意家族、包名、域名或哈希披露

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：恶意应用注册匹配的 Intent Filter

* **行为序列与强迫交互**：
  1. 恶意应用安装至目标设备，并在其配置中注册能够匹配其他应用业务场景的隐式 `<intent-filter>`（例如拦截用于打开 WebView 或处理文档的意图动作）。
  2. 攻击者无需预先知晓受害应用的内部私有结构，仅通过声明恰当的 Intent Filter 即可获得系统分发的竞争资格。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：受害应用发起未显式限定的隐式 Intent

* **行为序列与强迫交互**：
  1. 受害应用在调用 `Intent`（如启动组件或传递任务）时，未指定全限定组件类名（Fully-Qualified Component Class Name），也未调用 `setPackage()` 限定目标应用包名。
  2. 该隐式 Intent 中携带了敏感数据或高权限对象，例如用于在 WebView 中打开页面的 extra URL 字符串内嵌的会话令牌（Session Token）、个人身份信息（PII），或者可变对象（如可变的 `PendingIntents` 或 `Binders`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：跨应用截获意图并篡改可变对象

* **行为序列与强迫交互**：
  1. 恶意应用替代原本的目标应用（Intended Application）截获该隐式 Intent。
  2. 恶意应用读取 Intent 携带的敏感 extras 内容（如 extra URL 字符串中的会话令牌或 PII），或进一步修改传输数据、并与其中附带的可变 `PendingIntents` 或 `Binders` 进行交互。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：敏感凭据外泄与任意受控组件执行

* **行为序列与强迫交互**：
  1. 攻击者将截获到的个人身份信息（PII）或会话令牌外传（Exfiltrate），实现对用户会话与身份数据的窃取。
  2. 借助劫持得到的 Intent 与可变对象，攻击者还可执行任意操作，包括拉起由攻击者控制的恶意组件（Attacker-controlled Components）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **高危特征与攻击面（OWASP MASVS-PLATFORM）**：
  * 触发根因：发起 `Intent` 时未指定全限定组件类名且未调用 `setPackage()`，同时在 Intent 中附带含 `session token` 的 extra URL、`PII`、可变 `PendingIntents` 或 `Binders`。
  * 合法豁免边界：仅当应用确实无法预先知晓处理动作的目标应用时（如撰写邮件、拍照等通用系统协作），才可使用隐式 Intent，且此时必须剥离所有不希望暴露的敏感信息与可变对象。
* **官方推荐的 `setPackage()` 显式限定代码示例**：

```kotlin
val intent = Intent("android.intent.action.CREATE_DOCUMENT").apply {
    addCategory("android.intent.category.OPENABLE")
    setPackage("com.some.packagename")
    setType("*/*")
    putExtra("android.intent.extra.LOCAL_ONLY", true)
    putExtra("android.intent.extra.TITLE", "Some Title")
}
startActivity(intent)
```

```java
Intent intent = new Intent("android.intent.action.CREATE_DOCUMENT");
intent.addCategory("android.intent.category.OPENABLE");
intent.setPackage("com.some.packagename");
intent.setType("*/*");
intent.putExtra("android.intent.extra.LOCAL_ONLY", true);
intent.putExtra("android.intent.extra.TITLE", "Some Title");
startActivity(intent);
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Implicit intent hijacking | Security - Android Developers](https://developer.android.com/privacy-and-security/risks/implicit-intent-hijacking)
