# [事件] Rocinante伪装Security Protector诱开无障碍接管设备与新版TrickMo冒充Google Services索取默认短信角色案

* **攻击类型**：Android 移动银行木马 · 系统级服务伪装与高危权限诱导（无障碍服务接管 + 默认短信应用角色劫持）
* **活跃时间与地区**：2024 年第三季度（报告发布于 2024 年 11 月） · Rocinante 定向巴西金融市场，新版 TrickMo 活跃于欧洲及全球金融市场 · Q3/2024 移动银行木马金融窃密同比激增 60%（银行木马风险比率环比上升 57%，受保护用户数上升 62%）
* **涉事软件与样本**：
  * **Rocinante**（内部代号 `Pegasus`，与 NSO Group 无关）：复用 2023 年泄露的 `Ermac` 银行木马部分源码；伪装为系统安全更新或银行应用更新，端内服务显示名为 `Security Protector`；申请 Android 无障碍服务权限，通过 Telegram Bot 及受控群组外传数据。
  * **新版 TrickMo**：图标与应用名伪装为 `Google Services`；申请默认短信应用角色（Default SMS app）与 Android 无障碍服务权限，将数据回传至多台未做鉴权防护的公开 C2 服务器。
  * 原始报告未披露具体 APK 包名与样本哈希。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：钓鱼引流与系统组件伪装投递

* **行为序列与强迫交互**：
  1. **Rocinante 链路**：针对巴西本地银行及金融机构用户，通过仿冒系统安全更新或银行应用更新的钓鱼网页诱导侧载安装恶意 APK，安装后以安全组件 `Security Protector` 形象呈现。
  2. **新版 TrickMo 链路**：结合移动端钓鱼链接或短信等入口投递安装包，将应用身份直接伪装成系统底层组件 `Google Services` 以降低受害者警惕。
* **真实诱骗原话 / 界面文案**：

> **【原文转述伪装载体】**
> * 报告指出，Rocinante 通过伪装成安全更新或银行应用更新的钓鱼页面传播，并在端内以 `Security Protector` 名义运作；新版 TrickMo 则整体伪装成 `Google Services` 应用。

#### 阶段 2：冒用官方安全/系统名义索取无障碍与默认短信角色

* **行为序列与强迫交互**：
  1. **Rocinante 诱开无障碍**：引导受害者为名为 `Security Protector` 的组件开启 Android 无障碍服务（Accessibility Service），获取全局界面感知与自动化控制权。
  2. **TrickMo 劫持默认短信角色**：启动后以 `Google Services` 身份直接向用户发起 Android 默认短信应用（Default SMS app）切换请求，同时结合无障碍服务掌握设备交互控制权。
* **真实诱骗原话 / 界面文案**：

> **【恶意伪装服务与应用名称原话】**
> * `"Security Protector"`（安全保护器——Rocinante 诱导开启无障碍服务时冒用的服务名称）
> * `"Google Services"`（谷歌服务——新版 TrickMo 索取默认短信应用角色时冒用的应用名称）
>
> **【原文转述界面交互】**
> * 报告披露，Rocinante 欺骗受害者为其 “Security Protector” 启用无障碍服务；新版 TrickMo 则伪装成 “Google Services” 直接请求成为系统默认短信应用。

#### 阶段 3：设备端欺诈、假网银覆盖与验证码拦截

* **行为序列与强迫交互**：
  1. **Rocinante 接管窃密**：利用无障碍服务持续记录键盘输入、远程触发设备操作，并在目标银行应用前景叠加伪造网银登录页，诱导受害者输入账户凭据。
  2. **TrickMo 端侧欺诈与录屏**：依托无障碍服务与默认短信独占权实施设备端欺诈（On-Device Fraud），远程发起欺诈交易、篡改银行账户设置、拦截交易相关短信与一次性验证码（OTP）通知，并同步执行屏幕录制与输入记录。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：金融凭据外传与未加固 C2 二次暴露

* **行为序列与强迫交互**：
  1. Rocinante 将窃取的巴西银行登录凭据经由 Telegram Bot 汇总至攻击者控制的多个 Telegram 聊天群组。
  2. 新版 TrickMo 将窃得的银行登录凭据、银行卡详情、个人图片乃至身份证件照片回传至多台配置疏漏的 C2 服务器；由于这些端点未设置访问控制而对外公开，受害者金融与身份敏感数据面临进一步泄露风险。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **源码复用与轻量化回传架构**：Rocinante 直接复用 2023 年泄露的 `Ermac` 银行木马核心逻辑，借助 Telegram Bot 替代自建复杂后端，降低了巴西本土化快速改包与分发成本。
* **反分析与全链条端侧欺诈演进**：新版 TrickMo 集成反分析机制、远程控屏、录屏及基于无障碍服务的自动化端侧交易操控能力，核心聚焦于凭据窃取与双因素认证绕过两大高阶目标。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Gen Q3/2024 Threat Report: Rocinante 'Security Protector' Accessibility Lure & TrickMo 'Google Services' Default SMS Hijack - Gen Digital](https://www.gendigital.com/blog/insights/reports/threat-report-q3-2024)
