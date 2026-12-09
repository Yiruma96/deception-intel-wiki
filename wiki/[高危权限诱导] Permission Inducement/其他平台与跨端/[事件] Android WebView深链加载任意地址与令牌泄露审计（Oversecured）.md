# [事件] Android WebView深链加载任意地址与令牌泄露审计（Oversecured）

* **攻击类型**：高危权限诱导 · Android WebView 深链未校验加载、URL 验证绕过、UXSS、JS 桥接暴露、文件选择器劫持与认证令牌泄露
* **活跃时间与地区**：2021-10-29（Oversecured 发布全面审计清单） · 全球（Android 生态） · 原文系统剖析 Android WebView 十余类高危漏洞模式并以 OVAA 靶场应用展示自动化扫描检出结果，未披露单一商业案例的感染规模或涉案金额
* **涉事软件与样本**：演示与扫描实测样本为 OVAA（Oversecured Vulnerable Android App，涉及组件 `oversecured.ovaa.activities.DeeplinkActivity`、`oversecured.ovaa.activities.WebViewActivity`，自定义深链 `oversecured://ovaa`）；通用风险模式涉及组件包括 `DeeplinkActivity`（`myapp://deeplink`）、`WebActivity`（`com.victim`）、`CustomClient`（`shouldOverrideUrlLoading`）、`JSInterface`、`WebChromeClient.onShowFileChooser()`、`ContentProvider.openFile()` 与 `CookieManager`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借助外部深链或同机应用唤醒导出的 WebView 载体页面

* **行为序列与强迫交互**：
  1. 宿主应用在 `AndroidManifest.xml` 中将处理深链的 `DeeplinkActivity` 声明为可由浏览器或外部应用通过 `android.intent.action.VIEW` 唤起（如 `myapp://deeplink` 或 OVAA 中的 `oversecured://ovaa`）。
  2. 远程场景下，用户在外部网页或消息中点击包含自定义深链的跳转链接；本地场景下，同设备恶意应用亦可直接构造 `Intent` 拉起该导出 Activity。
  3. 宿主应用直接从 `Intent` 提取 `url` 查询参数并送入内置 WebView 加载，部分实现甚至直接调用 `webView.loadUrl(url, getAuthHeaders())`，在初始 HTTP 请求头中自动附加用户 `Authorization` 令牌。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 1 实景（报告原图）：Oversecured 报告中总结的 Android WebView 安全核查四大维度示意图（URL 校验、文件访问、JS 接口、Cookies）](../../assets/report_screenshots/p1_perm/oversecured-com-1bad28941f_d373e4b5.png)

#### 阶段 2：绕过存在逻辑缺陷的 URL 白名单校验

* **行为序列与强迫交互**：
  1. **仅校验 Host 忽略 Scheme**：部分应用仅检查 `uri.getHost()` 是否等于受信任域名，攻击者可使用非 HTTP 协议（如脚本协议、本地文件协议或内容提供者协议）且把受信任域名置于 Authority 位置，从而在通过主机名校验后直接执行脚本、打开公共目录文件或触发恶意 Content Provider。
  2. **后缀与子串逻辑错误**：使用 `uri.getHost().endsWith("legitimate.com")` 或 `String.contains()` 进行判断时，攻击者只需注册以目标字符串结尾或包含目标子串的域名即可绕过。
  3. **`HierarchicalUri` 反射构造绕过**：由于 `android.net.Uri` 为抽象类，同机恶意应用可通过反射实例化内部子类 `android.net.Uri$HierarchicalUri`（Android 9 起受隐藏 API 限制但可被绕过），使宿主读取到的 `getScheme()`、`getUserInfo()` 与 `getHost()` 均满足校验，而 `uri.toString()` 实际指向攻击者域名。
  4. **低版本反斜杠解析差异**：在 API 1–24（Android 7.0 及以下）设备中，`android.net.Uri` 与 `java.net.URL` 对反斜杠及 `@` 符号解析不一致，导致校验函数判定主机为合法域而 WebView 实际请求外部恶意主机。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（报告原图）：Oversecured 扫描 OVAA 靶场应用检出 DeeplinkActivity 与 WebViewActivity 跨站脚本与深链传递缺陷的源码报告](../../assets/report_screenshots/p1_perm/oversecured-com-1bad28941f_9962e165.png)

#### 阶段 3：在宿主 WebView 容器内执行脚本、滥用原生桥接或读取本地文件

* **行为序列与强迫交互**：
  1. **Universal XSS（UXSS）与 JS 注入**：若应用允许外部控制 `loadDataWithBaseURL()` 参数，或导出的 `WebActivity` 同时在 `onCreate` 与 `onNewIntent` 中加载外部 `Intent` 数据，攻击者可先引导其加载高价值合法网站，再经 `onNewIntent` 注入脚本协议在目标网站上下文中执行任意 JS；此外将外部参数未做 JSON 转义直接拼接进 `evaluateJavascript()` 或 `loadUrl("javascript:...")` 也会导致脚本注入。
  2. **内部 URL 处理器劫持**：在 `WebViewClient.shouldOverrideUrlLoading()` 中若将特定链接直接转为 `Intent` 启动且未重置 `component` 与 `selector` 字段或未检查目标 Activity 导出与权限级别，网页可诱发越权组件调用。
  3. **JavaScript 接口暴露**：宿主通过 `addJavascriptInterface` 暴露的 `@JavascriptInterface` 方法在 WebView 内对加载的任意页面可用，一旦脚本获得执行权限，即可调用返回认证令牌或触发拍照/接口请求等敏感操作的方法。
  4. **文件与文件域跨源访问开启**：若开启 `setAllowFileAccessFromFileURLs(true)` 或 `setAllowUniversalAccessFromFileURLs(true)`（如 OVAA `WebViewActivity` 实测配置），受控页面即可读取宿主私有文件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 3 实景（报告原图）：Oversecured 扫描 OVAA WebViewActivity 检出开启 setAllowFileAccessFromFileURLs 的配置告警](../../assets/report_screenshots/p1_perm/oversecured-com-1bad28941f_7b87f320.png)

#### 阶段 4：利用文件选择器、Content Provider 与 Cookie 共享完成凭据收割

* **行为序列与强迫交互**：
  1. **文件选择器（File Chooser）Intent 劫持**：当网页中的 `<input type="file" ... />` 触发 `WebChromeClient.onShowFileChooser()` 时，宿主（含默认 `FileChooserParams`）常发出隐式 Intent 且不校验 `ValueCallback.onReceiveValue()` 回调结果；同设备恶意应用可注册高优先级导出组件拦截该隐式 Intent 并返回受害应用私有文件 URI，使网页获得目标私有文件内容。
  2. **Content Provider 副作用触发**：由于 `setAllowContentAccess` 默认开启，WebView 可访问应用可见的 `content://` 提供者（包括未导出的提供者）；若某些提供者在 `openFile()` 中包含敏感操作（如响应特定路径后将内部文件转储到公共外部存储），即可被 WebView 触发读取。
  3. **跨页面共享 Cookie 泄露**：部分应用在未校验域名合法性前即调用 `CookieManager.getInstance().setCookie(url, "token=" + getUserToken())`，导致认证 Cookie 被写入非可信域（同一应用下默认共享同一 Cookie 存储，即使未立即加载该域仍存在后续泄露风险）。
  4. **综合防御基线**：Oversecured 建议为每个 WebView 关闭地理位置（`setGeolocationEnabled(false)`）、关闭内容访问（`setAllowContentAccess(false)`）、视 `minSdkVersion` 关闭 `setAllowFileAccess(false)` 与 `FileURLs` 相关开关、严格校验外部 URL 的 scheme 与 host（建议使用 `Uri.parse(uri.toString())` 与 `java.net.URI`）、使用 JSON 方法清洗 JS 动态参数、重置转发 `Intent` 的 `component` 与 `selector`、限制 `WebResourceResponse` 文件边界、关闭发布版调试并仅对白名单域预置认证 Cookie。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **未校验深链直接附加认证头加载 WebView（脆弱代码模式）**：
```xml
<!-- AndroidManifest.xml -->
<activity android:name=".DeeplinkActivity">
    <intent-filter>
        <action android:name="android.intent.action.VIEW" />
        <category android:name="android.intent.category.DEFAULT" />
        <data android:scheme="myapp" android:host="deeplink" />
    </intent-filter>
</activity>
```
```java
private void handleDeeplink(Intent intent) {
    Uri deeplink = intent.getData();
    if ("/webview".equals(deeplink.getPath())) {
        String url = deeplink.getQueryParameter("url");
        handleWebViewDeeplink(url);
    }
}

private void handleWebViewDeeplink(String url) {
    WebView webView = ...;
    setupWebView(webView);
    webView.loadUrl(url, getAuthHeaders());
}
```
* **OVAA 实测 `WebViewActivity` 脆弱配置（摘自扫描器截图）**：
```java
private void setupWebView(WebView webView) {
    webView.setWebChromeClient(new WebChromeClient());
    webView.setWebViewClient(new WebViewClient());
    webView.getSettings().setJavaScriptEnabled(true);
    webView.getSettings().setAllowFileAccessFromFileURLs(true);
}
```
* **典型 URL 校验绕过缺陷与加固对比**：
  * 仅校验 Host（忽略 Scheme）或后缀校验（`endsWith`）：
```java
private boolean isValidUrl(String url) {
    Uri uri = Uri.parse(url);
    return "legitimate.com".equals(uri.getHost());
}
```
  * 针对 `HierarchicalUri` 反射伪造的加固方式（重新序列化解析，而非直接信任外部传入的 `Uri` 实例）：
```java
Uri uri = Uri.parse(intent.getData().toString());
```
  * 针对低版本（`minSdkVersion < 25`）反斜杠解析偏差的加固建议：提升 `minSdkVersion` 至 `25` 以上、使用 `java.net.URI` 捕获 `URISyntaxException`，或直接校验 `authority` 而非 `host`。
* **敏感 JS 接口与 Cookie 误设特征**：
  * 危险原生接口示例（暴露于所有加载页面的全局对象）：
```java
class JSInterface {
    @JavascriptInterface
    public String getAuthToken() { //... }
    @JavascriptInterface
    public void takePicture(String callback) { //... }
}
```
  * 未校验域名即写入认证 Cookie 特征：
```java
String attackerControlledUrl = getIntent().getDataString();
CookieManager manager = CookieManager.getInstance();
manager.setCookie(attackerControlledUrl, "token=" + getUserToken());
webView.loadUrl(attackerControlledUrl);
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Oversecured (2021-10-29) — Android Security Checklist: WebView](https://oversecured.com/blog/android-security-checklist-webview)
