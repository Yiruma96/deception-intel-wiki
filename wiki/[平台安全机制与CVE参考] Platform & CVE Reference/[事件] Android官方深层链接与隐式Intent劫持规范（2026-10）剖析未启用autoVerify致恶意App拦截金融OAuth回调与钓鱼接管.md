# [事件] Android官方深层链接与隐式Intent劫持规范（2026-10）剖析未启用autoVerify致恶意App拦截金融OAuth回调与钓鱼接管

* **攻击类型**：高危权限诱导与平台组件交互劫持 · 未启用 `android:autoVerify` 的深层链接劫持（Deep Link Hijacking）与未限定目标组件/包名的隐式 Intent 盗用（Implicit Intent Hijacking）
* **活跃时间与地区**：2026-10（原始权威规范文档发布/采集时间节点；机制覆盖 Android 全版本及 Android 12+ Web Intent 严格解析边界） · 全球 · 规范归类于 OWASP `MASVS-PLATFORM`（平台互动），覆盖金融、身份认证、OAuth 回调、文档创建等跨应用导航与组件通信场景
* **涉事软件与样本**：Android 平台深层链接（HTTP/HTTPS URI 及自定义 Scheme）与隐式 `Intent` 调用方应用及第三方恶意拦截应用（无特定单一样本哈希）；涉及 `AndroidManifest.xml` 中 `<intent-filter>`、`android:autoVerify`、`<action android:name="android.intent.action.VIEW" />`、`<category android:name="android.intent.category.BROWSABLE" />`、`android.intent.action.CREATE_DOCUMENT`、`setPackage()`、可变 `PendingIntent` 与 `Binder` 对象

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：恶意过滤器抢注与隐式路由布局

* **行为序列与强迫交互**：
  1. 攻击者开发并在终端部署第三方恶意应用，利用 Android 默认允许多个应用为同一深层链接 URI 或隐式 `Intent` 注册过滤器的设计特性，在恶意应用的 `AndroidManifest.xml` 中声明与合法金融、身份认证或目标业务应用相同的 `<intent-filter>`（匹配目标域名的 `http`/`https` 深层链接 URI、自定义 Scheme 或特定 `Intent` Action）。
  2. 当目标合法应用未在 `<intent-filter>` 中显式配置 `android:autoVerify="true"`（Android App Links 域名所有权验证），或在发起跨组件调用时构建了未通过 `setPackage()` 或完全限定组件类名绑定的隐式 `Intent` 时，恶意应用即具备在系统路由分发阶段竞争甚至抢占该调用的资格。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导用户触发深层链接或跨应用隐式 Intent

* **行为序列与强迫交互**：
  1. 受害者在外部网页、消息、浏览器或调用方应用内点击包含业务参数（如魔法链接、OAuth 授权回调参数或导航指令）的深层链接，或者目标应用触发了未指定目标包名/组件类名的隐式 `Intent`（例如携带敏感 `Extra` 数据、可变 `PendingIntent` 或 `Binder` 对象）。
  2. 在 Android 12 之前的系统版本中，若存在多个匹配的应用，系统可能直接弹出应用选择器或按默认设置交由恶意应用解析；即使在引入更严格 Web Intent 处理机制的 Android 12 及更高版本中，若目标应用未通过 Android App Links（`android:autoVerify="true"`）完成域名验证，也无法确保链接自动唯一路由至官方应用，若用户曾在系统设置中误选或系统触发隐式组件匹配，链路仍可被恶意应用接入。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：组件截获与端内伪装/特权路径接管

* **行为序列与强迫交互**：
  1. 恶意应用注册的 `<intent-filter>` 成功取代预期目标应用，拦截到用户点击的深层链接 URI 或调用方发出的隐式 `Intent`。
  2. 一旦拦截成功，恶意应用即可直接读取 `Intent` 中附带的全部传入数据、URL 参数、OAuth 令牌、会话凭据或敏感状态信息；若被劫持的是隐式 `Intent`，攻击者还可访问或篡改其中包含的可变 `PendingIntent` 或 `Binder` 对象，或由攻击者控制的组件直接向用户呈现界面。
  3. 另一种逆向利用面在于目标合法应用自身的深层链接处理缺陷：若合法应用未对深层链接传入参数进行白名单清理与内部身份验证/授权前置校验（例如未校验前提条件即直接响应深层链接操作），恶意应用或外部链接即可借合法应用自身的权限环境实施主机验证绕过、跨应用脚本注入或远程代码执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：令牌窃取、未授权操作与隐私外泄

* **行为序列与强迫交互**：
  1. 恶意应用利用截获的深层链接参数或隐式 `Intent` 载荷窃取敏感数据（如身份认证凭据、魔法链接/OAuth 令牌），或借可变的 `PendingIntent`/`Binder` 以调用方上下文权限执行未授权操作。
  2. 在未严格校验深层链接输入与状态的应用场景下，攻击者进一步利用深层链接参数注入实现数据泄露、隐私权侵犯以及在有漏洞应用的权限边界内触发非预期特权功能。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

Android Developers 官方安全文档指出了两类核心配置与调用缺陷及其对应的代码级判定特征：

1. **深层链接域名验证缺失与入参校验特征（`Unsafe Use of Deep Links`）**：
   * 风险形态：`<intent-filter>` 仅声明 `VIEW`、`DEFAULT`、`BROWSABLE` 与目标域名 `<data>`，但缺失 `android:autoVerify="true"`，导致无法通过 Android App Links 校验，从而允许第三方应用注册同构过滤器拦截相同深层链接；同时若未针对 `http` 流量委托 `https` 或未对传入深层链接参数对照预期值许可名单（allowlist）校验，以及未在公开敏感信息前检查身份验证/授权内部状态，即可被构造参数绕过主机验证。
   * 官方规范给出的安全配置基线（启用 `android:autoVerify="true"`）：
```xml
<intent-filter android:autoVerify="true">
    <action android:name="android.intent.action.VIEW" />
    <category android:name="android.intent.category.DEFAULT" />
    <category android:name="android.intent.category.BROWSABLE" />
    <data android:scheme="http" />
    <data android:scheme="https" />
    <data android:host="..." />
</intent-filter>
```

2. **隐式 Intent 未显式绑定目标包名/组件特征（`Implicit Intent Hijacking`）**：
   * 风险形态：调用 `startActivity()` 等组件通信方法时，构造的 `Intent` 仅设置了 `Action`、`Category` 与 `Extra`（甚至包含敏感数据、可变 `PendingIntent` 或 `Binder`），却未通过 `setPackage()` 或显式组件类名锁定接收方，导致恶意应用注册对应过滤器即可取代预期接收方读取或修改 `Intent` 内容。
   * 官方规范给出的显式包名绑定基线：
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

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Unsafe Use of Deep Links - Android Developers](https://developer.android.com/privacy-and-security/risks/unsafe-use-of-deeplinks?hl=zh-cn)
  * [Implicit Intent Hijacking - Android Developers](https://developer.android.com/privacy-and-security/risks/implicit-intent-hijacking?hl=zh-cn)
