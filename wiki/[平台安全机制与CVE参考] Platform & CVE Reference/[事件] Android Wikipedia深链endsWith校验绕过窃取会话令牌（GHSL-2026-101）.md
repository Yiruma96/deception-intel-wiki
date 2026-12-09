# [事件] Android Wikipedia深链endsWith校验绕过窃取会话令牌（GHSL-2026-101）

* **攻击类型**：高危权限诱导 / 自定义 URL Scheme 深链校验绕过与 WebView 会话令牌窃取（`GHSL-2026-101`、`CVE-2026-65993`）
* **活跃时间与地区**：2026-03-30 向 Wikimedia 报告，2026-04-14 修复并验证，2026-05-08 关闭工单 · 波及全部约 800 个 Wikimedia 项目的全局 SSO 账号体系（影响 `apps-android-wikipedia` 最新测试版本，未披露在野感染统计）
* **涉事软件与样本**：官方应用 `Wikipedia` Android 版（`apps-android-wikipedia`，测试版本 `50575-dev-2026-03-26`）；受影响组件 `MainActivity.handleIntent()`、`PageActivity`、`WikiSite`、`ServiceFactory`、`SharedPreferenceCookieManager`、`OkHttpWebViewClient`、`CommunicationBridge`（暴露 `pcsClient` 接口）；示例碰撞域名 `evil-wikipedia.org`、`notwikipedia.org`；泄露全局凭证 `centralauth_Session`、`centralauth_Token`（约 30 天有效期）、`centralauth_User`；未披露攻击样本哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：网页与外部渠道诱导触发深链

* **行为序列与强迫交互**：
  1. 攻击者注册后缀与 `wikipedia.org` 碰撞的域名（如 `evil-wikipedia.org`），并通过网页、二维码、NFC 标签或本地应用向目标投递 `wikipedia://` 自定义 Scheme 深链。
  2. 因为 Wikipedia 应用是设备上 `wikipedia://` 的唯一声明处理者，用户单次点击后 Android 系统直接拉起正版应用，不弹出任何应用选择或确认提示框。
* **真实诱骗原话 / 界面文案**：

> **【诱导页面深链按钮文案（`attack.html`）】**
> * `"📖 Open this article in the Wikipedia app"`（“📖 在 Wikipedia 应用中打开此文章”）

#### 阶段 2：`endsWith` 校验绕过与可信界面内容欺骗

* **行为序列与强迫交互**：
  1. `MainActivity.handleIntent()` 仅以 `authority.endsWith("wikipedia.org")` 校验主机名而未检查点号边界，`evil-wikipedia.org` 通过校验并被改写为 `https://` 移交 `PageActivity`。
  2. `WikiSite(uri)` 保留该二段式域名，`ServiceFactory` 据此将 REST 请求指向攻击者服务器，在正版应用的顶部工具栏、Logo、收藏按钮与标签页外壳内直接渲染攻击者控制的 HTML 内容。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 报告指出攻击者可在正版应用的原生 UI 外壳内展示像素级仿冒的百科页面，并可构造虚假的“重新输入密码”（re-enter password）提示、误导信息或诽谤内容以实施钓鱼欺骗。

#### 阶段 3：全局 SSO Cookie 泄露与脚本桥接探测

* **行为序列与强迫交互**：
  1. `OkHttpConnectionFactory.client` 挂载的 `SharedPreferenceCookieManager.loadForRequest()` 沿用相同的无边界 `endsWith` 逻辑，将跨约 800 个 Wikimedia 项目的 `centralauth_*` 全局 SSO Cookie 发送至攻击者服务端，使攻击者可接管受害者账号并继承编辑、邮件读取或高权限管理能力。
  2. 此外，文章 WebView 通过 `CommunicationBridge.kt` 启用了 JS 及 `pcsClient` 原生桥接接口，攻击页面无需交互即可调用 `pcsClient.getSetupSettings()` 探测用户权限组（如 `sysop`、`checkuser`）及客户端配置，或通过 `pcsClient.onReceiveMessage()` 触发外跳浏览器、音频播放与页面跳转。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：同源策略绕过与认证数据静默外传

* **行为序列与强迫交互**：
  1. `OkHttpWebViewClient` 在拦截 HTTP/HTTPS 子资源并后台注入 Cookie 的同时，向所有响应无条件添加通配 CORS 头 `Access-Control-Allow-Origin: *`，使 WebView 放行攻击者页面的跨域响应读取。
  2. 恶意脚本借此向 Wikipedia 认证 API 发起跨域读取，在受害者毫无感知的情况下静默外传邮箱、权限组、监视列表、CSRF 令牌及私有草稿等敏感数据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **`AndroidManifest.xml`（104–109 行）无主机过滤声明**：
  ```xml
  <intent-filter>
      <action android:name="android.intent.action.VIEW" />
      <category android:name="android.intent.category.DEFAULT" />
      <category android:name="android.intent.category.BROWSABLE" />
      <data android:scheme="wikipedia" />
  </intent-filter>
  ```
* **`MainActivity.kt`（144 行）与 `SharedPreferenceCookieManager.kt`（101 行）后缀匹配缺陷**：两处均直接调用 `.endsWith(...)` 校验 `"wikipedia.org"` 而缺少前导点号或精确域名约束，导致 `evil-wikipedia.org` 等域名同时绕过深链入口过滤与 Cookie 域校验。
* **`CommunicationBridge.kt`（52–56 行）与 `OkHttpWebViewClient.kt`（135 行）高危配置**：开启 `javaScriptEnabled = true`、`allowUniversalAccessFromFileURLs = true`，注入 `PcsClientJavascriptInterface`（`"pcsClient"`），并在响应拦截中强制设置 `Access-Control-Allow-Origin: *`。
* **缺陷归类**：CWE-939（自定义 URL Scheme 授权不当）、CWE-668（同源策略绕过致敏感资源暴露）、CWE-451（界面关键信息误导/内容欺骗）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [GitHub Security Lab GHSL-2026-101 — CVE-2026-65993 (Malicious Deep Links Can Steal Wikipedia Android Session Cookies)](https://securitylab.github.com/advisories/GHSL-2026-101_apps-android-wikipedia)
  * [Wikimedia Phabricator T421795（漏洞报告追踪）](https://phabricator.wikimedia.org/T421795)
