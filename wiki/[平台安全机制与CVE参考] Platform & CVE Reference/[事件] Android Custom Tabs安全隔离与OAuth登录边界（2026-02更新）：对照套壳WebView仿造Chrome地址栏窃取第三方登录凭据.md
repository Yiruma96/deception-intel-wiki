# [事件] Android Custom Tabs安全隔离与OAuth登录边界（2026-02更新）：对照套壳WebView仿造Chrome地址栏窃取第三方登录凭据

* **攻击类型**：应用内嵌网页与 OAuth 登录安全隔离边界对比 / 防范套壳 `WebView` 脱离浏览器进程隔离并仿造地址栏窃取凭据
* **活跃时间与地区**：2026-02（Android Developers 官方文档更新；Custom Tabs 协议自 Chrome 45 引入并获主流 Android 浏览器支持） · 全球（Android 应用内嵌网页与第三方授权登录生态） · 定量指标：官方文档未披露具体发案或感染统计数字。
* **涉事软件与样本**：核心系统与浏览器组件为 `Android Custom Tabs`（通过 `Intent` / `CustomTabIntent` 拉起）、`Trusted Web Activities`（`TWA`，用于全屏承载开发者自有的 Progressive Web App）、用户默认浏览器渲染进程（如 Chrome 45+ 及主流 Android 浏览器）、`Google Safe Browsing` 防护引擎，以及对照组件应用内 `WebView`；原文未披露具体恶意样本包名或 SHA-256 哈希。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：应用内跳转第三方网页与 OAuth 登录的架构分岔

* **行为序列与强迫交互**：
  1. 当移动应用需要在不完全跳转离开应用上下文的情况下加载外部域名内容或执行第三方登录认证时，开发者通常面临三种路径：直接拉起完整独立浏览器（上下文切换过重且不可定制）、使用应用内 `WebView`，或调用 `Android Custom Tabs`。
  2. 根据 Android Developers 官方《Overview of Android Custom Tabs》规范，`WebView` 仅适用于应用完全托管自身自有内容、或确实需要由宿主应用直接向页面注入 JavaScript（`inject javascript directly from your app`）的场景；一旦涉及引导用户访问外部域名（URLs outside domains），应优先使用 `Custom Tabs`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：Custom Tabs 与套壳 WebView 的进程及状态隔离对照

* **行为序列与强迫交互**：
  1. **渲染进程与状态隔离**：当应用通过 `Intent`（`CustomTabIntent`）启动 Custom Tabs 时，网页内容直接运行在用户首选默认浏览器的渲染引擎进程中，宿主应用无需也无法自行接管网络请求、权限授予或 Cookie 存储管理。Custom Tabs 自动共享浏览器的 Cookie 池（Shared cookie jar）、权限模型、已保存密码、支付方式、地址与自动填充（Autofill）功能，用户在已登录站点无需重复输入账号密码。
  2. **内置安全防线与不可篡改界面边界**：Custom Tabs 默认启用 `Google Safe Browsing` 以拦截危险钓鱼/恶意站点；同时，由系统将 Custom Tab 的生命周期重要性提升至前台级别（`foreground`），并支持仅对工具栏配色（Toolbar color）、浅色/深色主题一致性、进出动画、菜单项、局部启动高度（Launch height）以及最小化/恢复多任务进行受控定制，其底层浏览器身份与安全栏归属浏览器进程而非宿主应用。
  3. **WebView 场景的对照风险面**：与之相对，`WebView` 不支持全部 Web 平台特性，不与用户默认浏览器共享会话状态与 Cookie，且由于渲染生命周期与 DOM 交互均处于宿主应用进程控制之下，宿主应用具备向页面直接注入 JavaScript 并截取页面内输入与会话状态的技术能力。若第三方套壳应用在引导用户访问外部 OAuth 登录页或银行页面时放弃 `Custom Tabs` 而强行使用应用内 `WebView`，即打破了浏览器进程提供的 Safe Browsing 保护与 Cookie/凭据隔离边界。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：Trusted Web Activity 适用边界与端侧可疑登录界面辨识

* **行为序列与强迫交互**：
  1. 官方文档进一步区分了 `Custom Tabs` 与 `Trusted Web Activities`（`TWA`）：TWA 虽扩展自 Custom Tabs 协议并共享其底层隔离优势，但会隐藏所有浏览器 UI 以全屏方式打开网页，因此官方明确限定其仅推荐用于开发者在自己的 Android 应用中全屏打开**自有** Progressive Web App（PWA），而不应被用于无地址栏地承载外部第三方敏感认证页面。
  2. 在端侧安全评估中，一旦应用内出现需要用户输入第三方外部账号密码的登录页面，核查其是否通过浏览器进程托管的 `CustomTabIntent` 承载（而非宿主应用自绘 `WebView` 隐藏或伪造工具栏），成为识别“套壳 WebView 窃密”的核心技术依据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Overview of Android Custom Tabs | Views - Android Developers](https://developer.android.com/develop/ui/views/layout/webapps/overview-of-android-custom-tabs)
