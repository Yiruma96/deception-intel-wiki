# [事件] Android官方WebView原生桥（addJavascriptInterface）风险规范披露不可信网页借宿主桥接越权调用敏感权限接口

* **攻击类型**：高危权限诱导 / WebView 原生桥接（`addJavascriptInterface`、`WebViewCompat.postWebMessage`、`WebMessagePort.postMessage`）未校验来源与未卸载桥接接口导致的跨站脚本（XSS）及权限提升攻击（OWASP 分类：`MASVS-PLATFORM: Platform Interaction`）
* **活跃时间与地区**：2026 年 10 月（规范更新） · 全球（Android 生态通用平台交互风险；特别影响面向 API 级别 16 及更早版本或未在 API 级别 21 及以上运行并实施来源校验的应用；官方规范未披露具体发案数、感染量或涉案金额）
* **涉事软件与样本**：Android `WebView` 原生桥接机制相关组件与 API（`addJavascriptInterface`、`removeJavascriptInterface`、`WebViewCompat.postWebMessage`、`WebMessagePort.postMessage`、`Window.postMessage`、`WebSettings.setJavaScriptEnabled`、`WebViewClient.shouldInterceptRequest`、`loadUrl`、`clearCache`、`android:usesCleartextTraffic`）；原文为官方平台安全风险规范，未指向单一特定恶意家族、包名、签名证书、域名或哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：宿主暴露原生桥接与启用脚本执行

* **行为序列与强迫交互**：
  1. 目标 Android 宿主应用在其界面布局中嵌入 `WebView` 控件，用于渲染网页内容并支持页面导航与 JavaScript 执行。
  2. 开发者在 `WebSettings` 中调用 `setJavaScriptEnabled` 开启 JavaScript 执行能力，并通过 `addJavascriptInterface` 向 `WebView` 注入 Java 对象（Native Bridge / JavaScript Bridge），或使用 `WebViewCompat.postWebMessage`、`WebMessagePort.postMessage` 与网页端的 `Window.postMessage` 建立 HTML 消息通道。
  3. 注入后的 Java 对象会暴露给 `WebView` 中的所有 Frame（包括第三方嵌入的 `iframe`），且 `WebView` 自身无法校验调用方 Frame 的来源（origin）是否可信；对于消息通道桥接，若未校验接收端点来源或将目标源设为通配符 `*`，同样会接受任意发送方的消息。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导加载不可信内容或明文流量劫持

* **行为序列与强迫交互**：
  1. 宿主应用未限制仅加载开发者自有的严格受限 URL，或允许 `WebView` 加载外部链接且未校验 URL 协议（scheme）与域名白名单（host allowlist），亦未在 `AndroidManifest.xml` 中禁用明文流量（`android:usesCleartextTraffic="false"`）或在 `loadUrl`、`shouldInterceptRequest` 中拦截非 `https` 跳转。
  2. 攻击者借此诱导受害用户在宿主 `WebView` 中打开不可信外部页面、向合法站点注入恶意第三方 `iframe`、利用未净化的用户输入反射触发跨站脚本（XSS），或在未强制 HTTPS 的初始加载与后续重定向中实施中间人劫持，将用户重定向至恶意站点或加载恶意网页内容。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：跨 Frame 注入调用或消息通道投递恶意脚本

* **行为序列与强迫交互**：
  1. 由于宿主应用在加载不可信网页前未通过 `shouldInterceptRequest` 等时机调用 `removeJavascriptInterface` 卸载已注册的桥接对象，恶意网页或第三方 `iframe` 中的 JavaScript 可直接访问暴露的对象名并调用其方法。
  2. 若应用通过 `postWebMessage()` 或 `postMessage()` 实现消息通道且缺乏来源控制，恶意发送方可通过 `Window.postMessage` 向原生消息处理程序投递受控指令或恶意负载，导致 Java 接口意外暴露给任意 JavaScript。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：继承宿主权限执行敏感 Java 代码与数据窃取

* **行为序列与强迫交互**：
  1. 恶意 JavaScript 代码通过原生桥接直接操纵宿主应用，在宿主应用所拥有的权限上下文中执行 Java 代码，且在面向 API 级别 16 及更早版本时可直接借 JavaScript 控制宿主应用；若未运行在 API 级别 21 及以上，JavaScript 还可通过反射访问注入对象的公共字段。
  2. 攻击者借助宿主已获取的敏感权限与本地状态（含 `WebView` 本地缓存及敏感功能接口），免触发新的系统权限弹窗即可实现敏感数据提取与权限提升（Privilege Escalation）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **风险成因与核心 API 暴露面**：
  * `addJavascriptInterface` 会将传入的 Java 对象注入 `WebView` 的每一个 Frame（含 `iframe`），且无法核验调用方 Frame 的来源。
  * 若使用 `WebViewCompat.postWebMessage` 或 `WebMessagePort.postMessage` 时未指定可信发送域名（例如使用 `*` 作为目标源），任意来源均可通过 `Window.postMessage` 向原生处理器发送消息。
  * 面向 API 级别 16 及更早版本，或未在 API 级别 21 及以上调用 `addJavascriptInterface` 时，JavaScript 可通过反射访问注入对象的公共字段并控制宿主应用。
* **官方规范披露的修复配置与代码校验模式**：
  * 在加载不可信内容前移除桥接对象（例如在 `shouldInterceptRequest` 中调用 `removeJavascriptInterface`）：
```kotlin
webView.removeJavascriptInterface("myObject")
```
```java
webView.removeJavascriptInterface("myObject");
```
  * 在 `AndroidManifest.xml` 中禁用明文 HTTP 通信，防止初始页面加载走非加密通道：
```xml
<application
    android:usesCleartextTraffic="false">
    <!-- Other application elements -->
</application>
```
  * 在 `loadUrl` 或 `shouldInterceptRequest` 中校验 URL 协议，强制仅加载 `https` 链接：
```kotlin
fun loadSecureUrl(webView: WebView?, url: String?) {
    webView?.let { wv ->
        // Ensure valid WebView and URL
        url?.let {
            try {
                val uri = URI(url)
                if (uri.scheme.equals("https", ignoreCase = true)) {
                    // Enforce HTTPS scheme for security
                    wv.loadUrl(url)
                } else {
                    // Log an error or handle the case where the URL is not secure
                    System.err.println("Attempted to load a non-HTTPS URL: $url")
                }
            } catch (e: Exception) {
                // Handle exception for improper URL format
                System.err.println("Invalid URL syntax: $url")
            }
        }
    }
}
```
```java
public void loadSecureUrl(WebView webView, String url) {
    if (webView != null && url != null) {
        // Ensure valid WebView and URL
        try {
            URI uri = new URI(url);
            String scheme = uri.getScheme();
            if ("https".equalsIgnoreCase(scheme)) {
                // Enforce HTTPS scheme for security
                webView.loadUrl(url);
            } else {
                // Log an error or handle the case where the URL is not secure
                System.err.println("Attempted to load a non-HTTPS URL: " + url);
            }
        } catch (URISyntaxException e) {
            // Handle exception for improper URL format
            System.err.println("Invalid URL syntax: " + url);
        }
    }
}
```
  * 其他缓解要素：不需要脚本的静态页面不调用 `WebSettings.setJavaScriptEnabled`（默认关闭）；外部链接须同时校验 scheme 与域名白名单（非白名单交由默认浏览器打开）；访问敏感数据前调用 `clearCache` 并配合服务端 `no-store` 响应头禁止本地缓存；避免通过 JavaScript 接口暴露敏感操作或用户数据，敏感权限调用须由应用自身代码发起并向用户提供显著披露。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [WebView – Native bridges | Security - Android Developers](https://developer.android.com/privacy-and-security/risks/insecure-webview-native-bridges)
