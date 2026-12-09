# [事件] Android WebView脚本桥接暴露与深链界面操纵风险（Ostorlab）

* **攻击类型**：高危权限诱导 / WebView `addJavascriptInterface` 脚本桥接暴露与未校验深链（Deep Link）界面操纵
* **活跃时间与地区**：2026-01-07 公开（Ostorlab 基准测试案例研究）· 未披露具体国家/地区与真实感染量
* **涉事软件与样本**：演示目标应用包名 `com.target.app`（受影响组件 `Activity2`、`BankWebViewKt` / `BankWebViewKt.java`）；暴露原生桥接对象 `Android`（`@JavascriptInterface` 方法 `showToast(String message)`）；演示钓鱼页域名 `attacker.com`；未披露真实商业应用名、签名证书或样本哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：暴露面识别与深链入口探测

* **行为序列与强迫交互**：
  1. 混合式 Android 应用在 `BankWebViewKt` 中调用 `WebView.addJavascriptInterface` 向 WebView 全局上下文注入名为 `Android` 的原生桥接对象（含 `showToast` 方法），且未对加载页面的来源（Origin）做白名单校验。
  2. 应用的深链处理组件 `Activity2` 在解析外部 `Intent` 时未过滤危险 URI Scheme（如 `javascript:` 与 `data:`），使外部应用或链接可直接触发内置 WebView 执行脚本上下文。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：外部链接重定向与宿主容器劫持

* **行为序列与强迫交互**：
  1. 攻击者通过恶意深链或外部 `Intent` 诱导目标应用 `Activity2` 在内置 WebView 中加载外部钓鱼页面（报告示例地址 `https://attacker.com/phishing.html`）。
  2. 钓鱼页面完全渲染在宿主应用的本地容器界面之内，借助官方应用的品牌外观与上下文信任背书降低受害者警觉。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：伪造原生通知与社工凭据收割

* **行为序列与强迫交互**：
  1. 尽管桥接方法层沙箱阻断了 Java 反射（`getClass()` / `Runtime.exec()`）、命令注入与原型污染等底层提权尝试，但接口缺少来源限制与调用频次控制。
  2. 攻击者在重定向钓鱼页面后紧接着经深链触发桥接方法 `showToast`，在设备屏幕弹出仿冒的原生系统/应用通知提示，制造“账户急需验证”的假象，诱导用户在钓鱼页面提交凭据或下载恶意载荷。
* **真实诱骗原话 / 界面文案**：

> **【伪造原生 Toast 弹窗文案】**
> * `"🔒 New message: Account verification required"`（“🔒 新消息：需要验证账户”）

---

### 真实样本静态逆向与代码对抗特征

* **桥接注入与脆弱组件定位**：静态分析确认脆弱桥接位于 `com.target.app/BankWebViewKt.java`，应用通过 `webView.addJavascriptInterface(new MyWebAppInterface(), "Android")` 向 WebView 暴露 `@JavascriptInterface` 方法 `showToast(String message)`。
* **边界缺失与方法层沙箱限制**：`Activity2` 缺失对传入 `Intent` 的 URI Scheme 校验及可信域名白名单控制（未部署 `SecureWebViewClient` 校验来源）；但原生 `showToast` 仅将输入作为字面量 `CharSequence` 渲染且桥接对象不可变，将影响边界限制在高频弹窗干扰与社工诱导层面。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Ostorlab (2026-01-07) — Android WebView addJavascriptInterface Bridge Exposure](https://blog.ostorlab.co/ai-pentest-android-webview-bridge-exposure.html)
