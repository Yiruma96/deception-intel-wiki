# [事件] Android WebResourceResponse路径遍历读取应用私有文件（Oversecured）

* **攻击类型**：高危权限诱导 · WebView `WebResourceResponse` 自定义请求拦截路径遍历与任意私有文件窃取
* **活跃时间与地区**：2019-12-21（向 Amazon VRP 报告漏洞） → 2020-04-06（Amazon 确认修复） → 2021-05-03（Oversecured 公开技术报告） · 全球（含印度地区购物应用） · 原文披露影响 Amazon Shopping 及 Amazon India Online Shopping 等应用，未披露具体在野感染量或涉案金额
* **涉事软件与样本**：Amazon Shopping、Amazon India Online Shopping（`in.amazon.mShop.android.shopping`）；涉事关键组件包括 `com.amazon.mShop.pushnotification.WebNotificationsSettingsActivity`（Intent 参数 `MASHWEBVIEW_URL`）、`com/amazon/mobile/mash/MASHWebViewClient.java`、`com/amazon/mobile/mash/handlers/LocalAssetHandler.java`、`UrlMASHWebviewPackage`、`UrlWebviewPackage`、`WebResourceHandler`、`HandlerChain`；通用示例目标为 `com.victim` 私有文件 `shared_prefs/auth.xml` 及亚马逊私有文件 `/data/data/in.amazon.mShop.android.shopping/shared_prefs/DataStore.xml`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借助同机恶意应用或跨站脚本进入宿主 WebView 上下文

* **行为序列与强迫交互**：
  1. 通用场景中，攻击者首先需要在存在 `WebResourceResponse` 拦截缺陷的宿主应用 WebView 内取得任意网页打开能力或 JavaScript 执行能力（例如利用 XSS 漏洞或未校验外部链接的 WebView 跳转入口）。
  2. 在 Oversecured 披露的 Amazon Shopping 与 Amazon India Online Shopping 实案中，应用存在两处可串联的漏洞：第一处是导出组件 `com.amazon.mShop.pushnotification.WebNotificationsSettingsActivity` 允许通过 Intent 附加参数 `MASHWEBVIEW_URL` 在内置 WebView 中加载外部受控 URL。
  3. 尽管亚马逊应用内置了主机名校验，但研究者指出可通过构造特定 `file://` URL（结合本地 HTML 载体）或直接利用 `javascript:` 伪协议绕过主机名校验，且使用 `javascript:` 协议时无需申请外部存储（SD 卡）读取权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 1 实景（报告原图）：Oversecured 报告中展示 WebView 模拟服务端拦截并返回本地文件响应的机制示意图](../../assets/report_screenshots/p1_perm/oversecured-com-110dc78844_a32c8566.png)

#### 阶段 2：在内置 WebView 中触发本地资源拦截逻辑

* **行为序列与强迫交互**：
  1. 正常业务中，Android 开发者常重写 `WebViewClient.shouldInterceptRequest()` 方法，通过 `WebResourceResponse` 直接从应用本地目录或资源文件中读取内容并模拟 HTTP 200 响应，无需向远端服务器发起真实请求。
  2. 攻击者受控脚本在目标 WebView 中运行后，向应用约定的本地拦截路径前缀发起异步请求（如通用示例中的 `/local_cache/` 前缀，或亚马逊应用 `LocalAssetHandler.shouldHandlePackage()` 匹配的白名单前缀 `https://app.local/`）。
  3. 全程运行于受信任应用的内置 WebView 渲染流程中，不触发任何 Android 运行时存储权限确认弹窗，用户界面无异常提示。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：利用解码路径未规范化实现跨目录遍历与 CORS 绕过

* **行为序列与强迫交互**：
  1. 在通用缺陷模式中，拦截代码使用 `new File(getCacheDir(), uri.getLastPathSegment())` 构造本地文件路径；由于 `Uri.getLastPathSegment()` 返回 URL 解码后的字符串，攻击者在末段路径中编码上级目录跳转序列即可越出缓存目录，指向同级私有目录（如 `shared_prefs/auth.xml`）。
  2. 在亚马逊实案中，`MASHWebViewClient.shouldInterceptRequest()` 调用责任链 `HandlerChain.handle()` 交由 `LocalAssetHandler.handlePackage()` 处理；当路径去掉首字符 `/` 后以 `files/` 开头时，代码直接截取前缀后的剩余路径传入 `new FileInputStream(...)`，缺乏规范化目录边界检查，从而可直接定位应用私有目录下的 `DataStore.xml`。
  3. 上述两类实现均在返回的 `WebResourceResponse` 响应头中显式注入了通配跨域头 `Access-Control-Allow-Origin: *`（或将请求域与当前源对齐），使跨源或受控页面能够直接读取本地私有文件响应体，突破浏览器同源策略限制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 3 实景（报告原图）：Oversecured 静态扫描器检出亚马逊应用 MASHWebViewClient 与 LocalAssetHandler 任意文件读取缺陷的源码追踪图](../../assets/report_screenshots/p1_perm/oversecured-com-110dc78844_717f9c01.png)

#### 阶段 4：静默外泄会话令牌导致账户接管

* **行为序列与强迫交互**：
  1. WebView 将目标私有文件流封装为 HTTP 200 `WebResourceResponse` 返回给页面上下文中的 JavaScript 回调。
  2. 恶意脚本随后通过页面跳转或网络请求将读取到的明文内容编码外传至攻击者远端服务器。
  3. 在亚马逊实案中，恶意应用启动目标 Activity 后，存储用户会话令牌（session token）的 `DataStore.xml` 即被静默读取并回传，进而导致完整的用户账户接管（Account Takeover）；官方建议改用 AndroidX 提供的 `WebViewAssetLoader` 接口，将资源访问严格限定在预定义的 `assets`、`res` 或受控目录内。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **通用缺陷代码模式（`WebViewClient.shouldInterceptRequest` 路径未规范化）**：
  * 拦截 `/local_cache/` 前缀并直接以解码后的 `uri.getLastPathSegment()` 拼接 `getCacheDir()`，同时放开 `Access-Control-Allow-Origin: *`：
```java
WebView webView = findViewById(R.id.webView);
webView.setWebViewClient(new WebViewClient() {
    public WebResourceResponse shouldInterceptRequest(WebView view, WebResourceRequest request) {
        Uri uri = request.getUrl();
        if (uri.getPath().startsWith("/local_cache/")) {
            File cacheFile = new File(getCacheDir(), uri.getLastPathSegment());
            if (cacheFile.exists()) {
                InputStream inputStream;
                try {
                    inputStream = new FileInputStream(cacheFile);
                } catch (IOException e) {
                    return null;
                }
                Map<String, String> headers = new HashMap<>();
                headers.put("Access-Control-Allow-Origin", "*");
                return new WebResourceResponse("text/html", "utf-8", 200, "OK", headers, inputStream);
            }
        }
        return super.shouldInterceptRequest(view, request);
    }
});
```
* **Amazon Shopping 实案逆向代码路径（`com/amazon/mobile/mash/handlers/LocalAssetHandler.java`）**：
  * `shouldHandlePackage` 仅校验 URL 前缀是否为 `https://app.local/`：
```java
public boolean shouldHandlePackage(UrlWebviewPackage pkg) {
    return pkg.getUrl().startsWith("https://app.local/");
}
```
  * `handlePackage` 对 `files/` 前缀路径直接构造 `FileInputStream` 并附加通配 CORS 响应头：
```java
public WebResourceResponse handlePackage(UrlWebviewPackage pkg) {
    InputStream stm;
    Uri uri = Uri.parse(pkg.getUrl());
    String path = uri.getPath().substring(1);
    try {
        if (path.startsWith("assets/")) {
            stm = pkg.getWebView().getContext().getResources().getAssets()
                .open(path.substring("assets/".length()));
        } else if (path.startsWith("files/")) {
            stm = new FileInputStream(path.substring("files/".length()));
        } else {
            MASHLog.m2345v(TAG, "Unexpected path " + path);
            stm = null;
        }
        Map<String, String> headers = new HashMap<>();
        headers.put("Cache-Control", "max-age=31556926");
        headers.put("Access-Control-Allow-Origin", "*");
        return new WebResourceResponse(mimeType, null, 200, "OK", headers, stm);
    } catch (IOException e) {
        MASHLog.m2346v(TAG, "Failed to load resource " + uri, e);
        return null;
    }
}
```
* **修复基线**：使用官方 `WebViewAssetLoader` 替代手工路径截取与 `FileInputStream` 拼接，限制本地映射仅可读取预定义静态资源目录。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Oversecured (2021-05-03) — Android: Exploring Vulnerabilities in WebResourceResponse](https://oversecured.com/blog/android-exploring-vulnerabilities-in-webresourceresponse)
