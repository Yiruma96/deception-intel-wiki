# [事件] Gustuff 自动转账系统（ATS）百余银行Android木马

* **攻击类型**：Android 银行木马与自动转账系统（ATS）（短信 APK 链接分发与通讯录裂变传播 + `AccessibilityService` 无障碍接管与自动填单转账 + 禁用 Google Play Protect + 伪造目标应用图标状态栏推送通知 + `Web Fakes` 网页覆盖钓鱼）
* **活跃时间与地区**：前身 `AndyBot` 自 2017 年 11 月起活动，Group-IB 威胁情报系统于 **2018 年 4 月**在地下黑客论坛首次发现 `Gustuff` 贩售广告，主要活跃于国际市场（俄语区以外的美国、波兰、澳大利亚、德国、印度及全球多地，部分黑客修补样本后亦回流用于攻击俄罗斯用户） · 定量指标：针对全球 **100 余家**银行 Android 应用（包括美国 **27 家**、波兰 **16 家**、澳大利亚 **10 家**、德国 **9 家**、印度 **8 家**）以及 **32 款**加密货币服务与主流支付/电商/即时通讯应用；开发者宣称其关闭 Google Play Protect 的功能在 **70%** 场景下生效；地下论坛租赁定价为 **每月 800 美元（$800/month）**
* **涉事软件与样本**：
  * **恶意家族与地下运营者**：`Gustuff`（昵称为 `Bestoffer` 的俄语黑产开发者研发并出租，为 `AndyBot` 的升级迭代版本）
  * **内置钓鱼覆盖（Web Fakes）与 ATS 目标应用**：
    * 国际银行：Bank of America、Bank of Scotland、J.P.Morgan、Wells Fargo、Capital One、TD Bank、PNC Bank 等 100 余家银行 App
    * 加密货币服务：Bitcoin Wallet、BitPay、Cryptopay、Coinbase 等 32 款加密应用
    * 电商/支付/出行/通讯平台：PayPal、Western Union、eBay、Walmart、Skype、WhatsApp、Gett Taxi、Revolut 等
  * **核心高危权限与持久化/远控能力**：`AccessibilityService`（Android 无障碍服务，用于跨应用交互文本框并篡改数值完成 ATS 自动转账）、关闭 Google Play Protect、读取与发送短信（SMS）、发送 USSD 请求、启动 SOCKS5 代理、读取并向 C&C 服务器外泄设备文件（含证件扫描件、屏幕截图、照片）以及将设备恢复出厂设置（resetting the device to factory settings）
  * **包名/域名/哈希**：原始新闻稿未披露具体 APK 包名、C&C 域名或 SHA-256 哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：短信钓鱼投递与受感染设备通讯录裂变传播

* **行为序列与强迫交互**：
  1. 攻击者通过短信（SMS）向目标手机发送包含恶意 Android 安装包（APK）下载链接的诱骗消息，诱导受害者点击并安装木马。
  2. 一旦某台 Android 设备被 `Gustuff` 感染，木马即听从 C&C 服务器指令，自动利用受害设备的本地通讯录或服务端数据库向外群发含恶意 APK 链接的短信，实现规模化裂变传播（Mass Infection）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 通过短信向受害者及受感染设备的通讯录联系人发送带有恶意 APK 下载链接的诱骗信息，引导其点击链接安装应用（原文另提及开发者在地下论坛将该木马包装为 `"serious product for individuals with skills and experience"` 的 `"Gustuff Bot"` 按月出租）。

#### 阶段 2：无障碍服务权限接管与 Google Play Protect 防护禁用

* **行为序列与强迫交互**：
  1. 木马落地后，诱导受害者授予原为残障人士辅助交互设计的系统权限——**Android 无障碍服务（`AccessibilityService`）**。
  2. 借助无障碍服务能力，木马绕过早期银行反木马保护机制及新版 Android 系统对跨应用窗口交互的限制。
  3. 同时，木马内置自动化操作逻辑尝试关闭设备上的 **Google Play Protect** 安全防护（开发者声称该关闭机制在 70% 的情况下可成功生效）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：伪造合法应用图标推送通知诱入双轨窃密（Web Fakes / 原生 App）

* **行为序列与强迫交互**：
  1. `Gustuff` 在受感染手机上主动弹出带有上述目标银行、加密货币钱包或支付电商应用**正版图标的虚假推送通知（fake push notifications）**，诱骗受害者点击查看。
  2. 受害者点击虚假推送后，触发两条窃密分支之一：
     * **分支 A（Web Fakes 网页覆盖）**：立即从 C&C 服务器拉取并弹出对应机构的高仿 HTML 钓鱼页面（web fake），诱使受害者主动输入个人敏感信息或银行卡/加密钱包支付凭据。
     * **分支 B（直达正版应用）**：直接打开对应的正版金融或钱包应用，为后续自动转账系统（ATS）在真机应用窗口内直接接管做准备。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 推送栏弹出伪装成受害者常用银行、加密钱包或支付平台官方通知的虚假推送（携带对应正版应用图标），引导用户点击进入高仿网页表单提交个人身份信息、银行卡信息或钱包凭据，或直接跳转打开正版客户端。

#### 阶段 4：基于无障碍服务的 ATS 自动填单盗刷与全机资产收割

* **行为序列与强迫交互**：
  1. 在受害者打开或被诱导进入正版手机银行、加密货币钱包或即时通讯应用后，`Gustuff` 依据 C&C 服务器实时指令，调用 `AccessibilityService` 直接与目标应用窗口元素交互，自动修改转账页面文本输入框（text fields）中的收款方与金额数值，执行 **ATS（Automatic Transfer Systems，自动转账系统）** 实现端到端无人值守快速盗刷。
  2. 与此同时，木马读取并拦截银行发来的确认短信、按需发送 USSD 请求、开启设备上的 SOCKS5 代理通道，并将手机内的证件扫描件、屏幕截图与照片等敏感文件外泄至 C&C 服务器；在完成收割或需要销毁证据时，甚至支持远程将受害设备恢复出厂设置。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Group-IB Discovers Gustuff Android Banking Trojan Targeting 100+ Banks](https://www.group-ib.com/media-center/press-releases/gustuff)
* [Gustuff: Weapon of Mass Infection | Group-IB Blog](https://www.group-ib.com/blog/gustuff)
