# [事件] Android混合应用WebView调试开启与网页漏洞引入原生容器（Compass）

* **攻击类型**：混合应用与内嵌浏览器容器越权 · WebView 调试暴露、Chrome Custom Tabs 跨应用会话共享（PIN 绕过 / CSRF / Clickjacking）及用户信任 CA 证书中间人攻击（含 iOS `SFSafariViewController` / `ASWebAuthenticationSession` 对照分析）
* **活跃时间与地区**：2019-10-21（Compass Security 安全博客公开技术复现与演示） · 瑞士 / 全球
* **涉事软件与样本**：Compass Security 研究员 Alessandro Zala 披露，未公开具体商业涉事包名；涉及混合框架与实验靶标：`Apache Cordova`（`Cordova Version 7.1.4`）/ `PhoneGap Demo App`（`file:///android_asset/www/device.html`，运行环境 Pixel 3 `#8A5X0LWCG`、Android 9、Device UUID `3488be0b242f13c5`）、`Chrome Custom Tabs`（`Chrome 77.0.3865.92`）、`Frida`（Hook `android.webkit.WebView.onTouchEvent`）、演示靶标服务器 `www.application.ch`（`http://www.application.ch/create-user.php`）、模拟攻击服务器 `hacker.com`、演示账号 `admin` / `hacker`，以及 iOS 对照组件 `SFSafariViewController` 与 `ASWebAuthenticationSession`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：混合应用容器架构与浏览器会话共享前提

* **行为序列与强迫交互**：
  1. 现代移动应用广泛采用 `WebView` 渲染界面，PhoneGap / Apache Cordova 等混合框架甚至将绝大部分应用功能直接构建于 WebView 之上；另一类应用则选择使用 `Chrome Custom Tabs`（在应用内直接调用系统安装的 Chrome 浏览器引擎渲染网页），以复用跨设备自动填充（AutoComplete）并共享浏览器会话。
  2. 使用 `Chrome Custom Tabs` 会引入三项与原生应用完全不同的安全边界风险：会话 Cookie 在 Chrome 浏览器与所有使用 Chrome Custom Tabs 的第三方应用之间互通；应用内实现的原生证书绑定（Certificate Pinning）对 Chrome Custom Tabs 失效，且自 Android 7.1 起与原生应用默认不信任用户导入 CA 证书不同，Chrome 通常仍信任用户自行导入的 CA 证书；同时 Chrome for Android 在浏览器或应用关闭后仍持续保留会话 Cookie（Chromium 中存在相关 issue 且标记为 `WontFix`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导打开恶意链接或导入用户级 CA 证书

* **行为序列与强迫交互**：
  1. **借合法业务登录留存持久会话**：在 Compass Security 演示场景中，受害者首先通过基于 Chrome Custom Tabs 的应用（靶标 `http://www.application.ch/`）以 `admin` 身份登录并随后关闭应用，但其会话 Cookie 依然留在 Chrome 存储空间中。
  2. **外部应用点击恶意链接触发同源会话**：随后，受害者在邮件客户端等同样调用 Chrome Custom Tabs 的第三方应用中收到并点击指向恶意服务器 `hacker.com` 的链接，从而在同一共享浏览器会话上下文中加载攻击者页面。
  3. **诱导导入恶意 CA 证书实施中间人劫持**：在中间人攻击场景下，由于 Chrome Custom Tabs 信任用户导入的证书，攻击者可诱骗受害者将恶意 CA 证书导入 Android 系统信任库，从而绕过原生应用在 Android 7.1+ 上的证书限制与原生 Pinning 保护，拦截并篡改应用与后端之间的通信。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（报告原图）：chrome://inspect/#devices 显示目标应用通过 Chrome Custom Tabs 加载 http://www.application.ch/ 并以 Chrome (77.0.3865.92) 身份暴露共享会话](../assets/report_screenshots/p1_perm/blog-compass-security-co-7f12b9b9cc_e3bf00f1.png)

#### 阶段 3：WebView 调试通道接管、本地 PIN 绕过与跨站表单静默提交

* **行为序列与强迫交互**：
  1. **开启 WebView 调试接管本地资源与前端逻辑**：若应用在配置中开启了 `android:debuggable` 或 `WebContentsDebuggingEnabled=true`（或在测试设备中通过静态重打包、Frida 动态 Hook `android.webkit.WebView.onTouchEvent` 并等待用户点击屏幕触发 `this.setWebContentsDebuggingEnabled(true)`），即可在桌面端 Chrome 访问 `chrome://inspect/#devices`，点击 `inspect` 像调试普通网页一样实时审查并修改 WebView 的 DOM、控制台、本地代码与资源（如 PhoneGap Demo App 中的 `file:///android_asset/www/device.html`）。
  2. **绕过原生本地 PIN 锁屏界面**：若应用仅使用原生代码实现了一个本地 PIN 解锁界面，而在解锁后通过 Chrome Custom Tabs 承载全部核心业务，攻击者或本地访问者只需直接打开手机 Chrome 浏览器并访问该业务端点 URL，即可凭借共享的浏览器会话完全绕过原生 PIN 屏验证。
  3. **跨应用 CSRF 静默建号**：当受害者在邮件应用（Chrome Custom Tabs）中打开 `hacker.com` 时，恶意网页内的隐藏 `<iframe>` 与自动提交 `<form>`（`window.onload` 自动调用 `document.forms["myForm"].submit()`）会自动携带 Chrome 中残留的 `www.application.ch` 管理员会话 Cookie，向 `http://www.application.ch/create-user.php` 发起 POST 请求静默创建新账号 `hacker`（密码同为 `hacker`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（演示中攻击者预先在靶标系统以不存在的账号 `hacker` 尝试登录，页面仅返回业务提示 `"User does not exist."`）。

![阶段 3 实景（报告原图）：Chrome DevTools 挂载调试 PhoneGap 演示应用 WebView，左侧为实时交互界面，右侧暴露本地 HTML/JS 资源与控制台](../assets/report_screenshots/p1_perm/blog-compass-security-co-7f12b9b9cc_778d2f06.png)

#### 阶段 4：网页漏洞反噬原生权限与跨端平台边界对照

* **行为序列与强迫交互**：
  1. **凭据与权限收割**：在 CSRF 演示末尾，攻击者使用刚刚通过跨应用 CSRF 静默创建的 `hacker` 账号直接成功登录 `www.application.ch`；而在混合 WebView 场景中，原本局限于网页端的跨站脚本（XSS）、跨站请求伪造（CSRF）与点击劫持（Clickjacking）等漏洞被直接引入原生应用容器，使攻击者能够依托宿主界面或会话执行未授权业务操作。
  2. **iOS 平台同类机制边界对照**：Compass Security 同时对比了 iOS 平台的 `SFSafariViewController`——在 iOS 9 和 iOS 10 中它同样与 Safari 共享 Cookie 及网站数据，因而面临同源 CSRF 风险；自 iOS 11 起默认不再自动与 Safari 共享会话数据，若开发者确需共享则改用 `ASWebAuthenticationSession`（该类明确声明除会话 Cookie 外的 Cookie 可与浏览器共享，实测在 iOS 11 中会话 Cookie 不会在应用与 Safari 间共享）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **1. Frida 运行时动态 Hook `WebView.onTouchEvent` 开启调试脚本（报告正文）**：
```javascript
Java.perform(function() {
   var Webview = Java.use("android.webkit.WebView")
   Webview.onTouchEvent.overload("android.view.MotionEvent").implementation =
   function(touchEvent) {
     console.log("\n[+]Hooking onTouchEvent");
     console.log("[+]Setting setWebContentsDebuggingEnabled() to TRUE");
     this.setWebContentsDebuggingEnabled(true);
     this.onTouchEvent.overload("android.view.MotionEvent").call(this, touchEvent);
   }
});
```
  * 一旦应用界面触发一次触摸事件，上述 Hook 即调用 `setWebContentsDebuggingEnabled(true)`，并在触发后卸载脚本以免每次点击重复执行。

* **2. 跨应用 Chrome Custom Tabs CSRF 自动提交恶意 HTML/JS 载荷（报告正文）**：
```html
<iframe name="formDestination" width="1px" length="1px"></iframe>
<form name="myForm" action="http://www.application.ch/create-user.php" method="POST">
   <input type="hidden" name="user_name" value="hacker" />
   <input type="hidden" name="password" value="hacker" />
   <input type="hidden" name="display_name" value="hacker" />
   <input type="hidden" name="email" value="[email protected]" />
</form>
<script type="text/javascript">
 window.onload=function(){
    document.forms["myForm"].submit();
 }
</script>
```
  * 利用 Chrome for Android 在关闭后仍保留会话 Cookie 的特性（Chromium 标记为 `WontFix`），借由邮件客户端等同样基于 Chrome Custom Tabs 的应用自动提交表单完成越权操作。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Compass Security (2019-10-21) — Introducing Web Vulnerabilities into Native Apps](https://blog.compass-security.com/2019/10/introducing-web-vulnerabilities-into-native-apps)
