# [事件] Android官方createPackageContext与跨应用脚本注入（Cross-App Scripting）规范（2026-10更新）封堵借高权宿主动态加载越权链

* **攻击类型**：高危权限诱导 / 借高权宿主上下文动态代码加载（`createPackageContext` 结合 `CONTEXT_IGNORE_SECURITY`、`CONTEXT_INCLUDE_CODE` 与包名抢注 Package Squatting）及 `WebView` 跨应用脚本注入（Cross-App Scripting）（OWASP 分类：`MASVS-CODE: Code Quality`）
* **活跃时间与地区**：2026 年 10 月（规范更新） · 全球（Android 生态代码安全通用风险；`WebSettings.setAllowFileAccess` 在 API 级别 29 及更低版本默认 `true`、API 级别 30 及以上默认 `false`，`setAllowContentAccess` 默认 `true`；官方规范未披露具体发案数、感染量或涉案金额）
* **涉事软件与样本**：Android 跨包上下文与 `WebView` 核心 API（`Context.createPackageContext(String packageName, int flags)`、`CONTEXT_IGNORE_SECURITY`、`CONTEXT_INCLUDE_CODE`、`getClassLoader()`、`android:appComponentFactory`、`WebView`、`shouldOverrideUrlLoading()`、`loadUrl()`、`evaluateJavascript()`、`WebSettings.javaScriptEnabled` / `setJavaScriptEnabled`、`setAllowFileAccess` / `allowFileAccess`、`setAllowContentAccess` / `allowContentAccess`、`domStorageEnabled`、`android.webkit.WebView.EnableSafeBrowsing`）；原文为官方安全风险规范，未指向单一特定恶意家族、包名、签名证书、域名或哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高权宿主存在不安全跨包加载或未校验的 WebView 脚本入口

* **行为序列与强迫交互**：
  1. **分支 A（`createPackageContext` 跨包加载路径）**：受害宿主应用需要从第三方应用读取资源或调用方法，但错误地在调用 `createPackageContext(packageName, flags)` 时同时传入 `CONTEXT_IGNORE_SECURITY` 与 `CONTEXT_INCLUDE_CODE` 标志，且后续对返回的上下文调用 `getClassLoader()`，同时未校验目标包的签名或真实身份。
  2. **分支 B（Cross-App Scripting 脚本注入路径）**：受害宿主应用内嵌 `WebView` 用于渲染 HTML、CSS 与 JavaScript，并在 `WebSettings` 中启用了脚本执行，同时未对传入 `shouldOverrideUrlLoading()`、`loadUrl()` 或 `evaluateJavascript()` 的 URL 及脚本参数实施严格校验与净化（或保留了 `setAllowFileAccess`、`setAllowContentAccess` 的默认开启状态）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：恶意应用实施包名抢注或向宿主 WebView 传入恶意脚本

* **行为序列与强迫交互**：
  1. **分支 A（包名抢注 Package Squatting）**：恶意应用抢注并声明了宿主应用预期设备中应当存在的未认领目标包名（unclaimed package name），并在清单中导出 `android:appComponentFactory`（参考 OverSecured 关于 `createPackageContext` 代码执行的披露条件）。
  2. **分支 B（跨应用输入投递）**：攻击者通过外部跨应用调用或不受信任的输入渠道，将受攻击者控制的恶意 JavaScript 内容或恶意 URL 传递给易受攻击应用的 `WebView`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：恶意代码在受害应用上下文中静默加载与执行

* **行为序列与强迫交互**：
  1. **分支 A**：宿主应用执行 `createPackageContext(..., CONTEXT_IGNORE_SECURITY | CONTEXT_INCLUDE_CODE)` 并调用 `getClassLoader()` 时，未加签名校验即把抢注包名的恶意代码加载进自身进程。
  2. **分支 B**：由于宿主应用未对传入 `WebView` 的 JavaScript 或 URL 进行充分验证与净化，恶意 JavaScript 代码直接在受害应用的 `WebView` 上下文中执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：继承受害应用权限完成任意代码执行、数据窃取与账号劫持

* **行为序列与强迫交互**：
  1. 在 `createPackageContext` 漏洞场景下，恶意应用直接在易受攻击的高权宿主应用上下文中获得任意代码执行能力（Arbitrary Code Execution）。
  2. 在 Cross-App Scripting 场景下，恶意 JavaScript 拥有与受害应用相同的权限（并可在开启文件/内容访问时触及本地文件或系统 `content://` 提供器内容），进而导致用户敏感数据被盗与账号劫持（Account Hijacking）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **`createPackageContext` 漏洞判定必要条件与 API 签名**：
  * 方法签名：`public abstract Context createPackageContext(String packageName, int flags)`
  * **易受攻击应用条件**：调用 `createPackageContext` 时传入 `CONTEXT_IGNORE_SECURITY` 与 `CONTEXT_INCLUDE_CODE`，并在返回的上下文上调用 `getClassLoader()`，且未验证目标包签名。
  * **恶意应用利用条件**：能够抢注宿主传给 `createPackageContext` 的目标 `packageName`（package squatting），并在自身清单中导出 `android:appComponentFactory`。
* **Cross-App Scripting 防御与 `WebView` 加固代码模式**：
  * 不需要脚本时显式禁用 `WebView` JavaScript：
```kotlin
// Get the WebView Object
val webView = findViewById<WebView>(R.id.webView)
val webSettings = webView.settings
// Disable JavaScript
webSettings.javaScriptEnabled = false
```
```java
// Get the WebView Object
WebView webView = (WebView) findViewById(R.id.webView);
WebSettings webSettings = webView.getSettings();
// Disable JavaScript for the WebView
webSettings.setJavaScriptEnabled(false);
```
  * 关闭非必要的文件系统与 ContentProvider 访问权限（`setAllowFileAccess` 在 API <= 29 默认 `true`，API >= 30 默认 `false`；`setAllowContentAccess` 默认 `true`）：
```kotlin
webView.settings.javaScriptEnabled = false
webView.settings.domStorageEnabled = true
webView.settings.allowFileAccess = false
webView.settings.allowContentAccess = false
```
```java
webView.getSettings().setJavaScriptEnabled(false);
webView.getSettings().setDomStorageEnabled(true);
webView.getSettings().setAllowFileAccess(false);
webView.getSettings().setAllowContentAccess(false);
```
  * 在 `AndroidManifest.xml` 中启用安全浏览（Safe Browsing）以扫描传入 `WebView` 的钓鱼或恶意域名：
```xml
<meta-data
    android:name="android.webkit.WebView.EnableSafeBrowsing"
    android:value="true" />
```
  * 对传入 `shouldOverrideUrlLoading()`、`loadUrl()` 与 `evaluateJavascript()` 的所有 URL 进行严格域名校验，确保仅加载并执行开发者自有或受控域名的脚本；对不可避免的 `createPackageContext` 调用必须校验目标包签名。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [createPackageContext | Security - Android Developers](https://developer.android.com/privacy-and-security/risks/create-package-context)
  * [Cross-app scripting | Security - Android Developers](https://developer.android.com/privacy-and-security/risks/cross-app-scripting)
