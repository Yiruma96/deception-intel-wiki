# [事件] Android Wikipedia导出PageActivity劫持WebView窃取会话Cookie（GHSL-2026-103）

* **攻击类型**：高危权限诱导 / 导出 Activity Intent 重定向与特权 WebView 会话窃取（`GHSL-2026-103`、`CVE-2026-65994`）
* **活跃时间与地区**：2026-03-30 向 Wikimedia 报告，2026-04-07 合并关闭 · 影响 `apps-android-wikipedia` 最新测试版本（未披露具体地区与在野感染统计）
* **涉事软件与样本**：官方应用 `Wikipedia` Android 版（`apps-android-wikipedia`，包名 `org.wikipedia` / `org.wikipedia.dev`，测试 UA `WikipediaApp/50575-dev-2026-03-26`）；涉及组件 `org.wikipedia.page.PageActivity`、`SingleWebViewActivity`、`OkHttpWebViewClient`、`SharedPreferenceCookieManager`；示例恶意域名 `thankyou.attacker.com`、`thankyou.evil-wikipedia.org`；泄露凭证 `centralauth_User`、`centralauth_Token`、`centralauth_Session`、`WMF-Uniq`、`GeoIP`、`WMF-Last-Access-Global`；未披露攻击样本哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：本地恶意应用投递显式 Intent

* **行为序列与强迫交互**：
  1. 受害者设备上已安装的第三方恶意应用构造 `ACTION_VIEW` 显式 Intent，定向拉起 Wikipedia 应用导出的 `org.wikipedia.page.PageActivity`。
  2. 所附 URI 使用以 `thankyou.` 为首段子域的攻击者控制域名，并携带捐赠回执路径所需的 `order_id` 与 `wmf_campaign=Android` 查询参数以匹配校验分支。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：域名前缀校验绕过与特权 WebView 拉起

* **行为序列与强迫交互**：
  1. `PageActivity.handleIntent()` 调用 `WikiSite(uri)` 解析目标域名，`authorityToLanguageCode` 按点号切分后直接提取首段 `"thankyou"`，命中 `NON_LANGUAGE_SUBDOMAINS` 并通过参数检查。
  2. `PageActivity` 未验证完整域名归属，直接将未经校验的外部 URI 传入 `SingleWebViewActivity.newIntent()` 启动内置 WebView，同时启用 JavaScript（`javaScriptEnabled = true`）并调用 `setCookies(targetUrl)`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：无地址栏可信容器内仿冒钓鱼

* **行为序列与强迫交互**：
  1. `SingleWebViewActivity` 仅显示原生工具栏与返回键而无 URL 地址栏，攻击者网页直接在正版 Wikipedia 应用界面内呈现。
  2. 受害者无法感知页面已跳转至外部非官方域名，容易在官方应用上下文背书下轻信页面提示并交互。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 报告指出攻击者可在 `SingleWebViewActivity` 内渲染仿冒的捐赠收据（fake donation receipt）或仿冒登录表单（fake login form），利用无地址栏的官方应用界面欺骗用户。

#### 阶段 4：全局 Cookie 泄露与同源策略绕过窃密

* **行为序列与强迫交互**：
  1. `SharedPreferenceCookieManager.loadForRequest()` 将存储的 `centralauth_*` 全局 SSO 会话凭证直接附加至发往攻击者服务器的请求中，造成会话劫持。
  2. 拦截子资源请求的 `OkHttpWebViewClient` 在后台代理附加 Cookie 的同时，向响应头无条件注入通配 CORS 头 `Access-Control-Allow-Origin: *`，使 WebView 将跨域 API 请求误判为无凭证放行；攻击页面脚本借此读取用户邮箱、权限组（`sysop`、`bureaucrat`、`checkuser` 等）、监视列表、CSRF 令牌与私有草稿并静默外传。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **`PageActivity.kt` 校验绕过逻辑**：捐赠完成分支（540–560 行）仅比对解析后的首段 `language == "thankyou"` 及查询参数 `order_id`、`wmf_campaign == "Android"`，随后直接以 `uri.toString()` 唤起 `SingleWebViewActivity.newIntent(...)`。
* **`OkHttpWebViewClient.kt`（135 行）CORS 放宽实现**：
  ```kotlin
  private fun addResponseHeaders(headers: Headers): Headers {
      return headers.newBuilder().set("Access-Control-Allow-Origin", "*").build()
  }
  ```
* **缺陷归类**：CWE-940（通信通道来源验证不当）、CWE-601（URL 重定向至不可信站点）、CWE-668（资源暴露给错误范围）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [GitHub Security Lab GHSL-2026-103 — CVE-2026-65994 (Local Apps Can Hijack Wikipedia Android WebViews and Steal Session Cookies)](https://securitylab.github.com/advisories/GHSL-2026-103_apps-android-wikipedia)
  * [Wikimedia Phabricator T421794（漏洞报告追踪）](https://phabricator.wikimedia.org/T421794)
  * [https://thankyou.attacker.com/phish?order_id=1&wmf_campaign=Android](https://thankyou.attacker.com/phish?order_id=1&wmf_campaign=Android)（报告中的示例攻击 URI）
