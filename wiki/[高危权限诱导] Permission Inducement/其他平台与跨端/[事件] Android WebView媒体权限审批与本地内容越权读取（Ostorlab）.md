# [事件] Android WebView媒体权限审批与本地内容越权读取（Ostorlab）

* **攻击类型**：高危权限诱导 · WebView 生产调试暴露、JS 桥接全局暴露、媒体权限与本地文件/内容访问越权
* **活跃时间与地区**：2021-05-18（Ostorlab 发布研究报告） · 全球（Android 与 iOS 移动生态） · 原文涵盖多项真实应用静态/动态审计示例，未披露统一感染量或涉案金额
* **涉事软件与样本**：报告实测涉及 `com.microsoft.skydrive`（OneDrive 应用内 `com.microsoft.skydrive.reportabuse` 模块，加载 `https://www.onedrive.com/reportabuse`）、某隐藏包名 Capacitor/Cordova 混合应用（`com.xxxxx.i`，启用 `capacitor.config.json` 调试配置）；涉事关键类与组件包括 `android.webkit.WebView`、`com.getcapacitor.Bridge.initWebView`、`org.apache.cordova.engine.SystemWebViewEngine.enableRemoteDebugging`、`ReportAbuseJavascriptInterface`、`PermissionRequest`、`UIWebView` / `WKWebView` / `JavaScriptCore`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：通过恶意链接、混合框架配置缺陷或 Intent 入口进入宿主 WebView

* **行为序列与强迫交互**：
  1. 在混合应用与内置浏览器场景中，宿主应用常通过 `WebView`（Android）或 `UIWebView` / `WKWebView`（iOS）渲染外部或本地网页内容。
  2. 攻击入口主要来自两条路径：其一是通过邮件、短信或即时聊天发送恶意链接（例如 iOS 上针对自定义 URI Scheme 的链接或 Android 上由 `getIntent().getStringExtra("URL")` 接收外部输入）；其二是同设备上的恶意应用直接扫描并利用宿主在生产构建中遗留的 WebView 调试接口或宽松组件配置。
  3. 当用户点击外部链接或启动宿主特定页面时，受控 URL 或本地 HTML 资源即被送入宿主 WebView 容器中渲染。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：继承宿主既有的调试套接字、JS 桥接与媒体/定位权限

* **行为序列与强迫交互**：
  1. **媒体与传感器权限面**：自 Android 5.0（Chromium M37）引入 `PermissionRequest` 类起，WebView 可向网页授予摄像头与麦克风等受保护资源访问权限；Android 7.0 起地理位置 API 仅允许在 HTTPS 安全源中使用。若宿主未对请求来源进行严格鉴权，嵌入网页即可借宿主已获授权访问敏感硬件能力。
  2. **生产调试接口暴露面**：Ostorlab 静态分析发现部分 Capacitor/Cordova 应用在发布包中通过 `capacitor.config.json` 将 `isWebContentsDebuggingEnabled` 设为 `true`，最终由 `Bridge.initWebView` 或 `SystemWebViewEngine.enableRemoteDebugging` 调用 `WebView.setWebContentsDebuggingEnabled(true)`。这会在系统中暴露名为 `webview_devtools_remote` 或 `webview_devtools_remote_<pid>` 的抽象命名 Unix 套接字（Abstract Unix Socket）；此类套接字不依赖文件系统权限校验，设备上任意其他应用均可通过原生代码访问。
  3. **全局 JS 桥接暴露面**：通过 `addJavascriptInterface` 注册的 Java 对象在 WebView 中是全局性的，容器内加载的所有不同源页面均可调用该接口；若 iOS 使用 `UIWebView` 自定义 URL 桥接或 `JavaScriptCore`（`JSExport`）协议直接镜像内部数据模型，外部网页同样可触及原生方法与敏感属性。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（报告原图）：Ostorlab 静态分析检索出调用 WebView.setWebContentsDebuggingEnabled 与 CapConfig 构建器的位置](../../assets/report_screenshots/p1_perm/blog-ostorlab-co-0d64c9530b_cf91be56.png)

![阶段 2 实景（报告原图）：Ostorlab 展示的 setWebContentsDebuggingEnabled 完整调用树视图](../../assets/report_screenshots/p1_perm/blog-ostorlab-co-0d64c9530b_375969a2.png)

![阶段 2 实景（报告原图）：Cordova enableRemoteDebugging 与 Capacitor Bridge.initWebView 汇聚调用 setWebContentsDebuggingEnabled 的局部栈图](../../assets/report_screenshots/p1_perm/blog-ostorlab-co-0d64c9530b_f221f502.png)

#### 阶段 3：绕过文件与内容提供者同源限制读取宿主私有数据

* **行为序列与强迫交互**：
  1. 在多数移动端 SDK 与 WebView 默认配置下，文件系统加载默认可用；若同时开启 `setJavaScriptEnabled(true)` 与 `setAllowFileAccessFromFileURLs(true)`（或未关闭 `setAllowUniversalAccessFromFileURLs`、`setAllowContentAccess`），恶意页面即可突破同源隔离。
  2. 在 Ostorlab 给出的漏洞演示场景中，宿主应用先将明文口令写入私有 `SharedPreferences`（`MainActivity.xml`），随后直接调用 `webview.loadUrl(badUrl)` 加载外部传入链接。
  3. 页面内的脚本在无需额外存储权限弹窗的情况下，即可发起本地文件读取请求并获取应用私有目录下的敏感配置文件；在生产调试开启的场景下，同机恶意程序亦可经由 Chrome 调试协议连接暴露的抽象套接字，直接检查并提取 WebView 当前渲染文档的全部 DOM 内容。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：静默外传凭据、DOM 信息或触发原生异常

* **行为序列与强迫交互**：
  1. 嵌入网页或同机恶意程序将窃取的 `SharedPreferences` 明文凭据、WebView DOM 敏感字段或桥接返回数据回传至外部服务器。
  2. 在 `com.microsoft.skydrive` 实测案例中，Ostorlab 分析了其暴露给 `https://www.onedrive.com/reportabuse` 页面的 `ReportAbuseJavascriptInterface`（注册名 `external`），指出若接口实现（如 `reportClicked` 枚举解析）未对输入参数进行健壮校验，传入异常参数即可触发非预期异常路径或破坏原生逻辑。
  3. 基于上述风险面，报告强调应升级至隔离渲染进程的现代 WebView 组件（避免 iOS 已废弃的 `UIWebView`），在发布版本关闭 `setWebContentsDebuggingEnabled`，按最小权限原则关闭 `setAllowFileAccess`、`setAllowFileAccessFromFileURLs`、`setAllowUniversalAccessFromFileURLs` 及 `setAllowContentAccess`，并严格审查所有原生至 JS 的桥接暴露面。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Capacitor 混合应用 `initWebView` 启用远程调试配置（Ostorlab 逆向片段）**：
  * `com.getcapacitor.Bridge.initWebView()` 一次性开启脚本、存储、定位、自动弹窗及混合内容，并从 `capacitor.config.json` 读取 `isWebContentsDebuggingEnabled()` 传入 `WebView.setWebContentsDebuggingEnabled()`：
```java
private void initWebView() {
    android.webkit.WebSettings v0_1 = this.webView.getSettings();
    v0_1.setJavaScriptEnabled(1);
    v0_1.setDomStorageEnabled(1);
    v0_1.setGeolocationEnabled(1);
    v0_1.setDatabaseEnabled(1);
    v0_1.setAppCacheEnabled(1);
    v0_1.setMediaPlaybackRequiresUserGesture(0);
    v0_1.setJavaScriptCanOpenWindowsAutomatically(1);
    if (this.config.isMixedContentAllowed()) {
        v0_1.setMixedContentMode(0);
    }
    // ...
    android.webkit.WebView.setWebContentsDebuggingEnabled(
        this.config.isWebContentsDebuggingEnabled()
    );
}
```
* **`com.microsoft.skydrive` 暴露全局 JS 桥接接口（Ostorlab 逆向片段）**：
  * 在 `onViewCreated` 中向 WebView 注入 `ReportAbuseJavascriptInterface`，并在 `ReportAbuseInterface` 暴露 `dismissReportAbuse`、`getReportAbuseContextInformation`、`pageFinishedLoading`、`reportClicked` 与 `resize` 方法：
```java
webView.getSettings().setJavaScriptEnabled(true);
webView.addJavascriptInterface(
    new com.microsoft.skydrive.reportabuse.ReportAbuseJavascriptInterface(this),
    "external"
);
webView.loadUrl("https://www.onedrive.com/reportabuse");
```
* **本地文件越权读取脆弱配置与加固对照**：
  * 脆弱配置（同时允许 JS 执行与从 `file://` URL 读取任意本地文件并直接加载外部 Intent URL）：
```java
String badUrl = getIntent().getStringExtra("URL");
WebView webview = findViewById(R.id.webview);
WebSettings webSettings = webview.getSettings();
webSettings.setJavaScriptEnabled(true);
webSettings.setAllowFileAccessFromFileURLs(true);
webview.setWebChromeClient(new WebChromeClient());
webview.loadUrl(badUrl);
```
  * 推荐加固开关组合（禁用文件系统与 Content Provider 访问）：
```java
webview.getSettings().setAllowFileAccess(false);
webview.getSettings().setAllowFileAccessFromFileURLs(false);
webview.getSettings().setAllowUniversalAccessFromFileURLs(false);
webview.getSettings().setAllowContentAccess(false);
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Ostorlab (2021-05-18) — WebViews Security on Android and iOS](https://blog.ostorlab.co/webviews-security-android-ios.html)
