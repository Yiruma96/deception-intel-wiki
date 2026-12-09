# [事件] Android深链过滤器误配与过期白名单域接管越权（Oversecured）

* **攻击类型**：跨组件边界越权与深链劫持 · Android `<intent-filter>` 误配、自定义 URI Scheme 劫持、WebView 开放重定向与 `intent://` 重定向、全量 Intent 透传及过期白名单域名接管（对应 OWASP Mobile Top 10 `M3 Insecure Authentication` 与 `M8 Security Decisions via Untrusted Inputs`）
* **活跃时间与地区**：2026-04-27（Oversecured 安全研究披露） · 全球（报告点名某亚洲头部超级应用 *major Asian super-app* 实测存在 `startsWith` 域名校验绕过与 WebView `intent://` 内部组件越权链路）
* **涉事软件与样本**：Oversecured 移动应用安全攻防研究报告（未公开具体商用应用包名，文中演示/特征标识包括 `com.victim/.InternalActivity`、`myapp://`、`myapp://oauth?code=xyz`、`https://trusted.com@attacker.com/`、`https://trusted.com.attacker.com/steal`、`legitimate.com`、`attacker.com`、`android.net.Uri$HierarchicalUri`、`assetlinks.json`、`RestrictionBypass`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触入口暴露与不可信 `<intent-filter>` 配置

* **行为序列与强迫交互**：
  1. 移动应用在 `AndroidManifest.xml` 中通过 `<intent-filter>` 声明深链，告知系统 `PackageManager` 由哪个组件处理特定的 URI scheme、host 或 path；生产环境中最常见的高危默认配置为 `android:exported="true"` 叠加 `BROWSABLE` category 且缺少严格参数校验（“make deep links work”的默认配置）。
  2. 一旦组件具备 `BROWSABLE` 能力，既可被外部浏览器中的网页链接触发，也可被同设备上的任何已安装第三方应用通过构造 `Intent` 直接拉起。
  3. 即使应用声明了意图过滤器，`<intent-filter>` 本身也并非安全访问控制边界——在多数 WebView 实现和 Firefox 中（Chrome 已拦截），攻击者仍可通过 `intent://` URL 中的 Intent Selector（`SEL`）语法直接指定目标内部组件并覆盖匹配到的 action，从而完全绕过过滤器约束。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：外部链接触发、自定义 Scheme 劫持与开放重定向诱导

* **行为序列与强迫交互**：
  1. **自定义 URI Scheme 抢注劫持（Custom scheme hijacking）**：当应用注册自定义协议（如 `myapp://`）而未采用经 `assetlinks.json` 校验的 HTTPS App Links 时，系统不会强制绑定单一应用；同机恶意应用可注册相同的 `myapp://` 并设置最高优先级（`priority=999`）抢占解析权，或在系统弹出应用选择对话框时诱使用户选中恶意应用（在 Android 12+ 上，未验证链接虽默认回落至浏览器，但 OAuth 回调等场景仍面临劫持）。
  2. **OAuth 回调与免密令牌截获**：用户在浏览器完成认证后，授权码通过 `myapp://oauth?code=xyz` 回调；若恶意应用截获该深链（或密码重置令牌、魔法登录链接等深链参数）且应用未部署 PKCE（`code_verifier`），攻击者即可直接用授权码换取访问令牌。
  3. **深链开放重定向绕过白名单校验**：当深链接收 URL 参数并传入 `WebView` 时，许多应用仅使用 `startsWith("https://trusted.com")` 或 `contains("trusted.com")` 校验域名。Oversecured 在对某亚洲头部超级应用（major Asian super-app）的实时扫描中证实，其路由库所使用的 `startsWith` 校验可被 3 种不同载荷变体轻松绕过（如 `https://trusted.com@attacker.com/` 或 `https://trusted.com.attacker.com/steal`），将受害者无缝导向攻击者页面。
  4. **反射构造 `HierarchicalUri` 欺骗主机校验（Android 12 以前）**：在接收外部应用传入 `Uri` 对象的场景中，同机恶意应用可通过 Java 反射构造 `android.net.Uri$HierarchicalUri` 子类对象，使其 `getHost()` 返回 `legitimate.com` 以通过白名单检查，而传入 `webView.loadUrl()` 时实际解析访问 `attacker.com`（Android 9 / API 28 起限制了内部接口访问，但可通过 `RestrictionBypass` 等工具绕过）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（报告原图）：恶意应用以 priority=999 声明相同自定义 Scheme 劫持 PackageManager 深链分发与回调](../../assets/report_screenshots/p1_perm/oversecured-com-87c24c2a23_2a334fcc.png)

#### 阶段 3：WebView `intent://` 跳转与跨组件边界穿透

* **行为序列与强迫交互**：
  1. **WebView 内受限 Intent 重定向（Intent redirection via WebView）**：用户无论通过深链参数、恶意重定向还是正常应用内浏览进入被控网页后，只要在 `WebView` 中点击 `intent://` 链接，而宿主应用调用 `Intent.parseUri()` 并将解析结果直接传入 `startActivity()`，即可越权启动标注为私有（`exported=false`）的内部组件。
  2. **亚洲超级应用实测越权链路**：Oversecured 披露在某亚洲头部超级应用案例中，用户点击 WebView 内的 `intent://` 链接后触发 `Intent.parseUri()`，直接拉起内部非导出 Activity，进而在宿主已登录态下以受害者身份执行共享敏感数据等特权操作，且整条链路甚至无需外部深链作为起点。
  3. **完整 Intent 透传（Full intent redirection）**：更危险的变体是导出组件通过 `getParcelableExtra()` 从 extras 中提取嵌套的 `Intent` 对象并直接传递给 `startActivity()`；攻击者可借此构造携带任意 flags 与 data 的嵌套 Intent，直达受保护的内部组件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 3 实景（报告原图）：经由深链或网页恶意链接进入 WebView 后触发 Intent.parseUri() 启动内部非导出 Activity](../../assets/report_screenshots/p1_perm/oversecured-com-87c24c2a23_9805dd5c.png)

#### 阶段 4：过期白名单域名接管、认证头外泄与账号/文件收割

* **行为序列与强迫交互**：
  1. **过期白名单域名接管（Domain takeover via expired whitelist entry）**：应用客户端的 URL 白名单校验代码本身没有任何逻辑绕过，但白名单中遗留了一个已过期失效的域名；攻击者抢注并接管该域名后，应用合规放行并加载攻击者控制的 URL，同时向其自动发送认证请求头（Authorization headers）。
  2. **会话接管与私有文件外传**：攻击者借过期白名单域直接捕获有效认证令牌实现完整账号接管（Account Takeover），静态代码分析（SAST）因只见合法白名单域名而无法感知其现实注册状态变更；同时，在完整 Intent 透传链路中，攻击者可附加 `FLAG_GRANT_READ_URI_PERMISSION` 标志访问非导出 `ContentProvider`，串联完成本地私有文件外传（File Exfiltration）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **1. Intent Selector（`SEL`）绕过 `<intent-filter>` 载荷（报告正文）**：
```text
intent://open#Intent;scheme=myapp;component=com.victim/.InternalActivity;action=android.intent.action.SEND;SEL;action=android.intent.action.VIEW;end
```
  * 该载荷利用 `VIEW` action 匹配目标 `<intent-filter>`，并在解析执行 `startActivity()` 时通过 `SEL` 将组件强行切换为 `com.victim/.InternalActivity` 及非预期的 `SEND` action（Chrome 已拦截 Intent Selector，但多数 WebView 实现与 Firefox 未拦截）。

* **2. 典型白名单校验绕过与 OAuth 回调载荷（报告正文）**：
  * **OAuth 劫持目标 URI**：`myapp://oauth?code=xyz`（缺失 PKCE `code_verifier` 时可直接兑换访问令牌）。
  * **绕过 `startsWith("https://trusted.com")` / `contains("trusted.com")` 的载荷**：`https://trusted.com@attacker.com/`、`https://trusted.com.attacker.com/steal`。

* **3. 六项关键静态与动态审计特征（报告正文）**：
  * 清单中同时包含 `android:exported="true"` 与 `BROWSABLE` category 的 Activity；
  * 接收外部 URI 参数并直接流入 `WebView.loadUrl()` 且仅做 `startsWith` / `contains` 主机校验；
  * 导出组件调用 `getParcelableExtra()` 取出嵌套 `Intent` 并直接传入 `startActivity()`（可结合 `FLAG_GRANT_READ_URI_PERMISSION` 窃取非导出 `ContentProvider` 文件）；
  * WebView 加载路径下游调用 `Intent.parseUri()` 并交由 `startActivity()` 启动内部组件；
  * 反射构造 `android.net.Uri$HierarchicalUri` 导致 `getHost()` 与实际加载目标不一致；
  * OAuth 使用未受 `assetlinks.json` 验证的自定义 Scheme 或缺少 PKCE 保护，以及 URL 白名单包含已过期域名。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Oversecured (2026-04-27) — Android Deep Link Vulnerabilities: How Intent Filters Lead to Account Takeover](https://oversecured.com/blog/android-deep-link-vulnerabilities)
