# [事件] Android Home Assistant导出MyActivity劫持WebView调用getExternalAuth窃取令牌（GHSL-2023-142）

* **攻击类型**：高危权限与组件暴露利用（导出 Activity 任意 URL 加载、WebView JavaScript 注入及原生鉴权接口令牌窃取）
* **活跃时间与地区**：2023-07-17 漏洞上报；2023-09-10 官方发布 2023.9.2 修复版本；2023-09-13 分配 CVE-2023-41898；2023-10-20 GitHub Security Lab 公开披露（GHSL-2023-142） · 全球范围（影响 Android 端 Home Assistant Companion 用户，原文未披露具体地区分布与实际在野感染量）
* **涉事软件与样本**：Home Assistant Companion for Android（受影响版本 `<= 2023.6.0`，测试版本 `2023.6.0`，修复版本 `2023.9.2`）；包名命名空间 `io.homeassistant.companion.android`（公告示例调试包名 `io.homeassistant.companion.android.debug`）；关键导出组件 `.launch.my.MyActivity`、目标组件 `WebViewActivity`、`WebViewPresenterImpl`、`UrlUtil`；JavaScript 接口 `externalApp`（方法 `getExternalAuth`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：本地恶意应用向导出组件发送受控 Intent

* **行为序列与强迫交互**：
  1. 同一 Android 设备上的恶意或已被攻陷的应用面向 Home Assistant Companion for Android 在 `AndroidManifest.xml` 中声明为 `android:exported="true"` 的 `.launch.my.MyActivity` 构造并发送 `android.intent.action.VIEW` Intent。
  2. 尽管该组件在清单中配置了针对 `https://my.home-assistant.io/redirect/` 的 `intent-filter`，但显式指定目标组件发送 Intent 可直接绕过路径匹配限制，将受攻击者控制的外部 URL 作为 `intent.data` 传入 `MyActivity`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：首跳 WebView 加载外部页面并触发自定义 Scheme 重定向

* **行为序列与强迫交互**：
  1. `MyActivity.onCreate` 校验 Intent 动作与数据非空后，向 `intent.data` 追加查询参数 `mobile=1`，并在开启 `javaScriptEnabled = true` 的 WebView 中直接加载该外部 URL。
  2. 该 WebView 重写了 `shouldOverrideUrlLoading`，当页面重定向至以 `homeassistant://navigate/` 开头的 URL 时，会剥离该前缀并将剩余路径作为 `path` 参数调用 `WebViewActivity.newInstance` 启动主 WebView 界面，随后关闭自身。
  3. 攻击者托管的外部网页执行页面脚本，主动发起向 `homeassistant://navigate/` 的二次跳转，从而将受控参数透传至内部未导出组件 `WebViewActivity`。
* **真实诱骗原话 / 界面文案**：

> **【原文披露概念验证网页展示文案】**
> * `"Nothing to see here"`（“此处无内容”，GitHub Security Lab 概念验证页面 `<body>` 中的占位提示文本；公告未披露真实在野诱骗话术）

#### 阶段 3：目标 WebView 解析路径参数与触发脚本注入

* **行为序列与强迫交互**：
  1. `WebViewActivity.onWindowFocusChanged` 读取 Intent Extra 中的 `path`（`EXTRA_PATH`）并交给 `WebViewPresenterImpl.onViewReady` 处理。
  2. 存在两条可控执行路径：其一，当 `path` 经 `UrlUtil.isAbsoluteUrl` 判定为 `http://` 或 `https://` 绝对 URL 时，`UrlUtil.handle` 直接原样返回该地址并在启用了 JavaScript 的 `WebViewActivity` 中加载任意页面；其二，当 `path` 以 `entityId:` 开头时，后续内容被提取并赋值给 `moreInfoEntity`。
  3. 当页面加载完成（`onPageFinished` 且 `progress == 100`、`isConnected` 为真）时，`WebViewActivity` 未经清洗或转义即把 `moreInfoEntity` 直接拼接进 `webView.evaluateJavascript` 的事件派发字符串中，攻击者可通过闭合原有表达式实现跨站脚本注入与任意 JavaScript 执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：调用原生鉴权桥接接口窃取访问令牌

* **行为序列与强迫交互**：
  1. 注入并执行的 JavaScript 调用 `WebViewActivity` 暴露给 WebView 的原生 `@JavascriptInterface`（接口名 `externalApp`）下的 `getExternalAuth(payload: String)` 方法，并在 JSON 载荷中指定攻击者控制的 `callback` 字段。
  2. `WebViewPresenterImpl.onGetExternalAuth` 通过 `serverManager.authenticationRepository(serverId).retrieveExternalAuthentication(force)` 读取当前服务端的外部认证凭据（包含 `access_token` 与 `expires_in`）。
  3. 程序将该鉴权结果直接嵌入 `"$callback(true, ...)"` 字符串并传入 `WebViewActivity.setExternalAuth`，后者通过 `webView.evaluateJavascript` 执行该回调脚本，从而将用户的 `access_token` 传回攻击者可控的回调函数中完成窃取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **导出组件声明（`app/src/main/AndroidManifest.xml`）**：`MyActivity` 设置 `android:exported="true"` 并响应 `VIEW` 动作：
```xml
<activity
    android:name=".launch.my.MyActivity"
    android:exported="true">
    <intent-filter android:autoVerify="true">
        <action android:name="android.intent.action.VIEW" />
        <category android:name="android.intent.category.DEFAULT" />
        <category android:name="android.intent.category.BROWSABLE" />
        <data
            android:scheme="https"
            android:host="my.home-assistant.io"
            android:pathPrefix="/redirect/" />
    </intent-filter>
</activity>
```

* **首跳 WebView 与 Scheme 路由转发（`MyActivity.kt`）**：开启 JS 并拦截 `homeassistant://navigate/` 透传至 `WebViewActivity`：
```kotlin
binding.webview.apply {
    settings.javaScriptEnabled = true
    webViewClient = object : WebViewClient() {
        override fun shouldOverrideUrlLoading(
            view: WebView?,
            request: WebResourceRequest?
        ): Boolean {
            val url = request?.url.toString()
            if (url.startsWith("homeassistant://navigate/")) {
                startActivity(
                    WebViewActivity.newInstance(
                        context,
                        url.removePrefix("homeassistant://navigate/")
                    )
                )
                finish()
                return true
            }
            return false
        }
    }
}
binding.webview.loadUrl(newUri.toString())
```

* **路径参数加载与脚本拼接缺陷（`UrlUtil.kt` 与 `WebViewActivity.kt`）**：`UrlUtil.handle` 直接放行 `^https?://` 绝对地址，且 `moreInfoEntity` 未经转义拼接进 `evaluateJavascript`：
```kotlin
fun isAbsoluteUrl(it: String?): Boolean {
    return Regex("^https?://").containsMatchIn(it.toString())
}

// WebViewActivity.kt onPageFinished:
webView.evaluateJavascript(
    "document.querySelector(\"home-assistant\").dispatchEvent(new CustomEvent(\"hass-more-info\", { detail: { entityId: \"$moreInfoEntity\" }}))"
) { /* ... */ }
```

* **原生鉴权桥接接口回调拼接（`WebViewActivity.kt` 与 `WebViewPresenterImpl.kt`）**：`getExternalAuth` 接收 JS 传入的 `callback` 名称并在 `setExternalAuth` 中直接求值回传凭据：
```kotlin
@JavascriptInterface
fun getExternalAuth(payload: String) {
    JSONObject(payload).let {
        presenter.onGetExternalAuth(
            this@WebViewActivity,
            it.getString("callback"),
            it.has("force") && it.getBoolean("force")
        )
    }
}

// WebViewPresenterImpl.kt:
view.setExternalAuth(
    "$callback(true, ${serverManager.authenticationRepository(serverId).retrieveExternalAuthentication(force)})"
)

// WebViewActivity.kt:
override fun setExternalAuth(script: String) {
    webView.post {
        webView.evaluateJavascript(script, null)
    }
}
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [GitHub Security Lab GHSL-2023-142 — CVE-2023-41898 (Arbitrary URL Loading in WebView in Home Assistant Android Companion)](https://securitylab.github.com/advisories/GHSL-2023-142_Home_Assistant_Companion_for_Android)
