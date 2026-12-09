# [事件] Android官方不安全导出广播接收器与WebView file与与与文件包含风险规范（2026-10更新）封堵零权限跨组件触发与与data与私有文件窃取

* **攻击类型**：高危组件暴露与免高危权限跨边界窃密 · 不安全导出广播接收器（Insecure Broadcast Receivers）跨组件越权触发 + WebView 不安全文件包含（Unsafe File Inclusion / `file://` 本地文件读取与基于文件的 XSS）
* **活跃时间与地区**：2026-10（原始档案追踪时间） / 原文抓取于 2026-12-08 · 全球 Android 生态（OWASP 分类分别对应 `MASVS-PLATFORM: Platform Interaction` 与 `MASVS-STORAGE: Storage`；官方风险规范未披露具体发案数或感染量统计）
* **涉事软件与样本**：涉事机制涵盖未设置 `android:exported="false"` 或未绑定签名级权限/受保护系统广播的 `BroadcastReceiver`（含在 `AndroidManifest.xml` 声明 `<intent-filter>` 后默认 `android:exported="true"` 或代码动态注册的公开接收器）、以及启用已弃用 `WebSettings` 接口（`setAllowFileAccess`、`setAllowFileAccessFromFileURLs`、`setAllowUniversalAccessFromFileURLs`、`setJavascriptEnabled`）与 `WebChromeClient.onShowFileChooser` 的 Android WebView 宿主应用；涉及受影响路径与组件包括宿主应用 `/data/` 私有目录、WebView Cookie、PII 及登录凭据（官方规范文档，无具体恶意软件家族、包名、C2 或本地样本哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：组件暴露面形成与外部触发面识别

* **行为序列与强迫交互**：
  1. **分支 A（不安全导出广播接收器）**：目标 Android 应用在 `AndroidManifest.xml` 中显式设置 `android:exported="true"`，或在包含至少一个 `<intent-filter>` 时未显式关闭导出（Android 中含 `intent-filter` 的 `receiver` 默认 `android:exported` 为 `"true"`，无 `intent-filter` 时默认 `"false"`），抑或通过代码动态注册广播接收器使接收器默认对外部公开，且未配置恰当的访问控制（如系统受保护广播限制或自定义 `signature` 级权限）。
  2. **分支 B（WebView 不安全文件包含）**：目标应用的 WebView 配置启用了 `setAllowFileAccess`、`setAllowFileAccessFromFileURLs` 或 `setAllowUniversalAccessFromFileURLs`（上述接口因不安全已在 API 30 弃用；其中 `setAllowFileAccess()` 在 API 29 及以下默认为 `TRUE`、API 30 及以上默认为 `FALSE`，`setAllowFileAccessFromFileURLs()` 与 `setAllowUniversalAccessFromFileURLs()` 在 API 16 及以上默认为 `FALSE`），同时可能启用 `setJavascriptEnabled(true)` 允许执行 JavaScript，或通过 `WebChromeClient.onShowFileChooser` 允许在 WebView 中选择文件（WebView 不对所选文件来源是否可信施加限制）。
  3. 同一设备上的恶意应用无需申请额外高危权限，即可针对上述公开导出的 `BroadcastReceiver` 或配置不当的 WebView `file://` 入口发起跨应用交互。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：恶意 Intent 投递与 `file://` / 不可信页面加载

* **行为序列与强迫交互**：
  1. **分支 A（跨组件触发）**：恶意应用向目标应用未受访问控制保护的导出 `BroadcastReceiver` 发送构造好的恶意 `Intent`。
  2. **分支 B（WebView 载荷触发）**：攻击者通过恶意 `Intent` 或在 WebView 中加载包含可执行代码的本地文件、可被外部来源创建或修改的文件、不可信网页内容（或通过未禁用明文流量的 HTTP 链接），触发 WebView 在 `file://` 上下文或启用 JavaScript 的环境中解析恶意脚本。
  3. 若目标应用使用了 `WebChromeClient.onShowFileChooser`，用户也可能在交互中被引导从不可信来源选择或下载文件进入 WebView 处理流程（WebView 与该方法本身无法确保所选文件来源可信）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：越权行为执行与基于文件的 XSS / 同源限制绕过

* **行为序列与强迫交互**：
  1. **分支 A（越权执行内部功能）**：由于导出接收器原本并非设计供任意外部第三方调用，收到恶意 `Intent` 后仍执行原本仅限内部或特权调用方的敏感应用行为。
  2. **分支 B（`file://` 任意本地文件访问与 File-Based XSS）**：在 `setAllowFileAccess`、`setAllowFileAccessFromFileURLs` 或 `setAllowUniversalAccessFromFileURLs` 开启且允许 JavaScript 执行的条件下，恶意脚本绕过本地文件同源隔离，在 WebView 中执行基于文件的 XSS（File-Based XSS）并直接访问宿主应用有权限读取的任意本地文件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：宿主 `/data/` 私有目录与高敏凭据窃取

* **行为序列与强迫交互**：
  1. 恶意脚本经 `file://` 上下文读取目标应用 `/data/` 私有目录中的本地文件，获取 WebView Cookie、个人身份信息（PII）、登录凭据（login credentials）及其他应用私有敏感数据并外泄。
  2. 整个过程不依赖新的高危系统权限弹窗，直接利用组件导出边界缺失与 WebView 文件访问配置缺陷完成越权触发与数据窃密。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

以下配置与代码特征完整提取自 Android Developers 官方安全风险与缓解规范，用于对比不安全暴露面与官方推荐的安全加固实现：

1. **广播接收器显式禁用导出配置（`AndroidManifest.xml`）**：
   若接收器含 `<intent-filter>` 却未设置 `android:exported="false"`，系统默认导出值为 `"true"`；官方建议非外部调用组件显式关闭导出，或仅针对受保护广播（protected broadcasts）及自声明 `signature` 级权限动态注册：
```xml
<receiver
    android:name=".MyReceiver"
    android:exported="false">
    <intent-filter>
        <action android:name="com.example.myapp.MY_ACTION" />
    </intent-filter>
</receiver>
```

2. **以内部回调替代内部用途广播接收器（Kotlin / Java）**：
   对于应用内部事件完成通知，官方建议直接通过接口回调替代广播组件暴露：
```kotlin
interface EventCompletionListener {
    fun onEventComplete(data: String)
}

class SecureTask(private val listener: EventCompletionListener?) {
    fun executeTask() {
        // Do some work...
        // Notify that the event is complete
        listener?.onEventComplete("Some secure data")
    }
}

class MainActivity : AppCompatActivity(), EventCompletionListener {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)
        val secureTask = SecureTask(this)
        secureTask.executeTask()
    }

    override fun onEventComplete(data: String) {
        // Handle event completion securely
        // ...
    }
}
```

```java
public interface EventCompletionListener {
    public void onEventComplete(String data);
}

public class SecureTask {
    final private EventCompletionListener listener;

    public SecureTask(EventCompletionListener listener) {
        this.listener = listener;
    }

    public void executeTask() {
        // Do some work...
        // Notify that the event is complete
        if (listener != null) {
            listener.onEventComplete("Some secure data");
        }
    }
}

public class MainActivity extends AppCompatActivity implements EventCompletionListener {
    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);
        SecureTask secureTask = new SecureTask(this);
        secureTask.executeTask();
    }

    @Override
    public void onEventComplete(String data) {
        // Handle event completion securely
        // ...
    }
}
```

3. **WebView 安全加固：`WebViewAssetLoader` 替代 `file://` 与显式关闭高危 `WebSettings`（Kotlin / Java）**：
   禁用 `allowFileAccessFromFileURLs`、`allowUniversalAccessFromFileURLs`、`allowFileAccess` 与 `allowContentAccess`，并通过 `WebViewAssetLoader` 将本地资源映射至 `https://appassets.androidplatform.net/assets/...`；若无需执行 JS 则关闭 `setJavascriptEnabled(false)`，或配置 `android:usesCleartextTraffic="false"` / Network Security Config 禁止加载 HTTP 明文内容：
```kotlin
val assetLoader: WebViewAssetLoader = Builder()
    .addPathHandler("/assets/", AssetsPathHandler(this))
    .build()

webView.setWebViewClient(object : WebViewClientCompat() {
    @RequiresApi(21)
    override fun shouldInterceptRequest(
        view: WebView?,
        request: WebResourceRequest
    ): WebResourceResponse {
        return assetLoader.shouldInterceptRequest(request.url)
    }

    @Suppress("deprecation") // for API < 21
    override fun shouldInterceptRequest(
        view: WebView?,
        url: String?
    ): WebResourceResponse {
        return assetLoader.shouldInterceptRequest(Uri.parse(url))
    }
})

val webViewSettings: WebSettings = webView.getSettings()
// Setting this off for security. Off by default for SDK versions >= 16.
webViewSettings.allowFileAccessFromFileURLs = false
// Off by default, deprecated for SDK versions >= 30.
webViewSettings.allowUniversalAccessFromFileURLs = false
// Keeping these off is less critical but still a good idea, especially if your app is not
// using file:// or content:// URLs.
webViewSettings.allowFileAccess = false
webViewSettings.allowContentAccess = false
// Assets are hosted under http(s)://appassets.androidplatform.net/assets/... .
// If the application's assets are in the "main/assets" folder this will read the file
// from "main/assets/www/index.html" and load it as if it were hosted on:
// https://appassets.androidplatform.net/assets/www/index.html
webView.loadUrl("https://appassets.androidplatform.net/assets/www/index.html")
```

```java
final WebViewAssetLoader assetLoader = new WebViewAssetLoader.Builder()
    .addPathHandler("/assets/", new AssetsPathHandler(this))
    .build();

webView.setWebViewClient(new WebViewClientCompat() {
    @Override
    @RequiresApi(21)
    public WebResourceResponse shouldInterceptRequest(WebView view, WebResourceRequest request) {
        return assetLoader.shouldInterceptRequest(request.getUrl());
    }

    @Override
    @SuppressWarnings("deprecation") // for API < 21
    public WebResourceResponse shouldInterceptRequest(WebView view, String url) {
        return assetLoader.shouldInterceptRequest(Uri.parse(url));
    }
});

WebSettings webViewSettings = webView.getSettings();
// Setting this off for security. Off by default for SDK versions >= 16.
webViewSettings.setAllowFileAccessFromFileURLs(false);
// Off by default, deprecated for SDK versions >= 30.
webViewSettings.setAllowUniversalAccessFromFileURLs(false);
// Keeping these off is less critical but still a good idea, especially if your app is not
// using file:// or content:// URLs.
webViewSettings.setAllowFileAccess(false);
webViewSettings.setAllowContentAccess(false);
// Assets are hosted under http(s)://appassets.androidplatform.net/assets/... .
// If the application's assets are in the "main/assets" folder this will read the file
// from "main/assets/www/index.html" and load it as if it were hosted on:
// https://appassets.androidplatform.net/assets/www/index.html
webview.loadUrl("https://appassets.androidplatform.net/assets/www/index.html");
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Insecure broadcast receivers | Security - Android Developers](https://developer.android.com/privacy-and-security/risks/insecure-broadcast-receiver)
  * [WebViews – Unsafe File Inclusion | Security - Android Developers](https://developer.android.com/privacy-and-security/risks/webview-unsafe-file-inclusion)
