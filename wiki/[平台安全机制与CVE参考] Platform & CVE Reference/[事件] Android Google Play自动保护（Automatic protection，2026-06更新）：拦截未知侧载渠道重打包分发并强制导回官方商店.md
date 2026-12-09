# [事件] Android Google Play自动保护（Automatic protection，2026-06更新）：拦截未知侧载渠道重打包分发并强制导回官方商店

* **攻击类型**：分发渠道完整性对抗与重打包侧载防护机制（Google Play Integrity API & Automatic protection 对抗未授权侧载与二进制篡改）
* **活跃时间与地区**：2026-06 归档追踪（页面持续更新于 Android Developers） · 全球 Google Play 生态 · 原文为 Android 官方开发者文档索引页，未披露具体涉案数量、感染规模或金额指标
* **涉事软件与样本**：防护体系涉及 Google Play 生态内的应用与游戏、Google Play Integrity API、Google Play 自动保护（Automatic protection）、Play App Signing 及 Android App Bundles；原文未列举具体恶意包名、钓鱼域名或样本 SHA-256 哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：官方完整性与签名防护体系定位

* **行为序列与强迫交互**：
  1. 针对 Android 应用在外部渠道遭遇未经授权的重打包、二进制篡改与非预期分发环境运行风险，Android Developers 官方文档整合提供 **Google Play integrity and signing services**（完整性与签名服务），以保障用户按开发者预期的方式运行应用与游戏。
  2. 开发者可在 Google Play Console 中配置并启用核心保护能力，包括运行时校验的 **Play Integrity API**、分发渠道保护的 **Automatic protection（自动保护）**，以及底层分发的 **Play App Signing** 与 **Android App Bundles**。
* **真实诱骗原话 / 界面文案**：原文为官方开发文档概览页，未披露本阶段具体攻击者诱骗话术。

#### 阶段 2：重打包与未知侧载分发对抗机制

* **行为序列与强迫交互**：
  1. 开发者在应用与游戏关键业务节点接入 **Play Integrity API**，在终端设备侧校验运行环境与安装包完整性（官方同时提供设备调试与响应测试工具）。
  2. 开发者在 Play Console 中开启 **Automatic protection（自动保护）**，在不依赖额外复杂代码接入的情况下对分发渠道施加保护，防止受保护应用经由未经授权的第三方或未知侧载渠道被重打包分发，并在检测到异常来源时拦截并引导用户返回 Google Play 官方商店获取正版。
* **真实诱骗原话 / 界面文案**：原文未披露具体攻击者诱骗话术或拦截弹窗逐字文本。

#### 阶段 3：应用签名与密钥升级加固

* **行为序列与强迫交互**：
  1. 配合 **Play App Signing** 与 **Android App Bundles** 发布体系，开发者将应用签名密钥交由 Google Play 基础设施托管，并可通过 Play Console 升级至密码学强度更高的签名密钥（cryptographically stronger signing key），压缩重打包签名伪造空间。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Play Integrity API & Automatic protection - Android Developers](https://developer.android.com/google/play/integrity)
