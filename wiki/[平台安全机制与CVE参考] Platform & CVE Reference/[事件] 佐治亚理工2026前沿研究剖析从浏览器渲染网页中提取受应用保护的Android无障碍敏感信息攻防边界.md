# [事件] 佐治亚理工2026前沿研究剖析从浏览器渲染网页中提取受应用保护的Android无障碍敏感信息攻防边界

* **攻击类型**：权限滥用与跨边界信息泄露 · Android 无障碍服务（AccessibilityService）跨移动浏览器渲染层绕过原生应用级保护
* **活跃时间与地区**：论文发表于 ACM CCS '25（2025年10月台北会议、2025年11月19日出版，2026年1月发布公开版本） · 全球 Android 移动生态（基于美国地区 Top 金融、购物、出行混合服务实测） · 在294个合法混合服务中发现29个（9.9%）部署了原生应用无障碍保护（共保护256个视图）；其移动网页版在 Chrome、Firefox、Brave、Edge 浏览器中分别暴露241、402、244、251个去重对应敏感节点（Chrome 泄露节点中34.4%含账号/银行卡信息、7.5%含密码）
* **涉事软件与样本**：Android 14 无障碍框架（`AccessibilityService`、`AccessibilityNodeInfo`、`ACCESSIBILITY_DATA_SENSITIVE_YES`、`AccessibilityDelegate`）、移动浏览器（Chrome、Firefox、Brave、Edge，涵盖 Blink 与 Gecko 渲染引擎）及 WebView / Custom Tabs；自动化检测工具 SOMBRA（`https://github.com/CyFI-Lab-Public/SOMBRA`）；实证案例涵盖 Klarna（`com.myklarnamobile`）、Varo（`com.varomoney.bank`）、Dollar General（`com.dollargeneral.android`）、MetaMask（`io.metamask`）、Puma（`com.puma.ecom.app`）、Route（`com.route.app`）、Shopmium（`com.shopmium`）、Cash App（`com.squareup.cash`）、USAA（`com.usaa.mobile.android.usaa`）等29个服务

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：前置诱导与无障碍权限获取

* **行为序列与强迫交互**：
  1. 攻击者通过渗透官方应用商店或社工诱导手段，使受害者在 Android 设备上安装并向恶意应用授予无障碍服务（`AccessibilityService`）权限。
  2. 随着银行、购物与出行类原生 Android 应用逐步升级至 Android 14 并启用原生无障碍防读取保护（如限制非 Google 认证的辅助工具读取敏感视图），恶意无障碍服务在原生 App 内直接窃取数据的空间受限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：用户转入移动浏览器访问同类敏感服务

* **行为序列与强迫交互**：
  1. 受害者通过 Chrome、Firefox、Brave 或 Edge 等移动浏览器（或应用内嵌的 Chromium 内核 WebView / Custom Tabs）访问具备配套网页版的高敏服务（如登录、查看银行账号、账户余额或支付方式页面）。
  2. 已驻留设备的恶意无障碍服务通过监听窗口状态变更事件，持续识别用户切换至移动浏览器并加载目标服务页面的交互时机。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：浏览器渲染层 AOM 转换与原生防护机制失配

* **行为序列与强迫交互**：
  1. 与原生 App 可直接由 Android 系统强制执行静态敏感标记和动态事件改写不同，移动网页仅能依赖 HTML DOM 中的静态 ARIA 属性表达无障碍语义，并由浏览器渲染引擎翻译为无障碍对象模型（AOM）再交由操作系统广播。
  2. 研究实测揭示四类失配缺口：网页侧缺乏仅拦截不可信无障碍服务的细粒度访问控制（如 Klarna 网页未声明 ARIA 保护，完整暴露银行账号）；缺乏等效的视图代理（Delegate）覆盖能力（Klarna 网页暴露完整账户 ID）；无法像原生事件处理器一样将余额改写为常量占位文本（Varo 网页直接暴露余额数字）；以及密码框因前端脚本短时回显末位字符导致逐字泄露（Varo 网页及 Dollar General 虽设 `aria-label` 仍暴露输入字符）。
  3. 跨引擎差异进一步放大暴露面：使用 Gecko 引擎的 Firefox 在解析 `aria-describedby`、`aria-labelledby` 等替代标签时会同时暴露原始节点与替代节点，导致去重暴露元素（402个）显著高于使用 Blink 引擎的 Chrome（241个）、Brave（244个）和 Edge（251个）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：跨边界静默提取敏感 PII 与凭据

* **行为序列与强迫交互**：
  1. 浏览器将未受有效隔离的网页元素写入 AOM 并向系统广播无障碍事件后，恶意无障碍服务无需突破原生 App 防线，即可直接从浏览器进程的无障碍节点树中解析出对应明文信息。
  2. 在 Chrome 实测泄露的241个唯一节点中，83个（34.4%）包含用户账户或信用卡信息，18个（7.5%）包含登录密码，29个包含令牌或钱包 ID 等密钥标识，40个包含个人住址或联系方式，进而引发金融账户盗用与个人隐私窃取风险。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **原生应用与移动网页无障碍防线架构失配**：
  * **Android 原生端四类防护**：支持静态敏感声明（Android 14 `setAccessibilityDataSensitive`，仅对经 Google Play 核验的 `isAccessibilityTool` 放行）、自定义 `AccessibilityDelegate` 置空文本、自定义 `AccessibilityEvent` 替换为常量描述，以及带字符掩码转换的密码输入框。
  * **移动网页端结构性短板**：在256个原生已保护视图中，对应网页有196个（76.6%）未配置任何 ARIA 保护；48个（18.8%）使用替代性 ARIA 播报标签，但因现行 Web 无障碍标准仍要求浏览器将原值保留在 AOM 中，防护实质失效；仅12个（4.7%）使用 `aria-hidden` 实现彻底隐藏，却同时阻断了合法辅助工具，损害无障碍可用性。此外，138个含 WebView 与47个含 Custom Tabs 的应用组件同样无法直接继承原生无障碍隔离策略。
* **SOMBRA 混合审计思路**：通过结合原生端深度优先遍历、APK 布局与初始化污点归因，以及浏览器端 AOM 跨布局元素匹配，自动定位“原生已保护但网页侧泄露”的跨边界缺口。
* **责任披露与防御缓解**：研究团队已向 Chrome、Firefox、Brave、Edge 团队（Firefox 与 Edge 已确认该暴露问题）及全部29家服务商披露。短期缓解建议将高敏业务从移动网页移除并强制引导至原生应用办理；长期根治需推动 Web 无障碍标准引入细粒度可信服务分级声明、统一浏览器引擎的 AOM 翻译规范，并在 Android 系统层承接对应访问控制。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Extracting App-Protected Accessibility Information from Browser-Rendered Websites - Georgia Tech (2026)](https://saltaformaggio.ece.gatech.edu/publications/xu2025lock.pdf)
