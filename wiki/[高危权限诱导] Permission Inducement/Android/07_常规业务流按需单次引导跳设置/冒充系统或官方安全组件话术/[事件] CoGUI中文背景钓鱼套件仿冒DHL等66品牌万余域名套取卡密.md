# [事件] CoGUI中文背景钓鱼套件仿冒DHL等66品牌万余域名套取卡密

* **攻击类型**：大规模钓鱼套件即服务（Phishing-as-a-Service / Chinese-Language Phishing Kits） · 品牌仿冒邮件引流 × 沙箱诱饵重定向与人机验证过滤 × 高仿登录与信用卡 CVV 套密；关联移动侧物流短信诱骗侧载银行木马（`Anubis` / `TeaBot` 仿冒 `DHL`）
* **活跃时间与地区**：2024 年末首次被观测，持续活跃至 2026 年 10 月（2026 年 10 月 14 日遭 Proofpoint、Microsoft、日本网络犯罪对策中心 JC3 等公私机构联合诉讼与域名查封打击）；主要针对日本，少量波及美国、澳大利亚与意大利。定量规模：
  * 三大关联套件累计：约 `17,000` 个独立域名（仅 2026 年 7 月 1 日至 9 月 17 日期间即启用 `3,788` 个独立 FQDN），仿冒 `66` 个品牌；
  * `CoGUI`：`1,081` 场活动、`13,586` 个独立域名（Proofpoint 每月拦截超 `1 亿` 封相关钓鱼邮件）；
  * `CoAceV`：`242` 场活动、`2,812` 个独立域名；
  * `CoFish_Ws`：`19` 场活动、`191` 个独立域名；
  * 更广泛生态（含 `YAM Store`、`CoGUI`、`Iron Man`）：自 2026 年 1 月以来累计向全球超 `75,000` 家机构投递超 `10 亿` 条恶意消息；受害行业前五位为金融服务、医疗保健、政府、教育与制造业。
* **涉事软件与样本**：
  * **钓鱼套件与地下生态**：`CoGUI`（网络通信曾出现挑衅研究者的 `"coguicogui"` 特征字段）、`CoAceV`、`CoFish_Ws`，上游/关联生态基础设施 `YAM Store`、`Iron Man`
  * **仿冒品牌（66 个，以日本品牌为主）**：`Amazon`、`PayPay`、`MyJCB`、`Apple`、`オリコ`（Orico）、`楽天`（Rakuten）、`SMBC`、`セゾンカード`（Saison Card）、`イオンカード`（Aeon Card）、`UCカード`（UC Card）、`松井証券`（Matsui Securities）、`DHL`、`ヤマト運輸`（Yamato Transport）、`JACCS`（Intercom Club）等
  * **报告披露钓鱼 URL / 路径模式**：
    * `CoGUI`：`hxxps://kenandy[.]shop/paidy/ubmisionsjp/`、`/MoldWnfEpQOjMnhOpLnumth/help`、`hxxps://lygyaou[.]com/9AioLNhtdi.kumamoto-city[.]jp`
    * `CoAceV`：`hxxps://paidy[.]farradae.com/paidy/ubmissionsjp`、`/SmbdWnfEp7OjMnhEVdyubtCl/help`、`hxxps://ylhgkj[.]com/BCuXkTPfKZ.kumamoto-city[.]jp`
    * `CoFish_Ws`：`hxxps://new-app-haixing[.]com/1DWSd1DeDf.kumamoto-city[.]jp`
  * **关联本地实测 Android 物流（DHL）仿冒样本**：
    * `Anubis` 样本（交付文件名 `DHL768.apk`，包名 `cake.ice.reform`，大小 `4,293,343` 字节，SHA-256：`b74b65f68641feb46d22fddb595fff57cba53f5e3d4d780f4b1bf9b2682a9230`，含 AWS S3 引用 `acs.amazonaws.com`）
      * 样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Anubis_b74b65f68641_b74b65f68641feb46d22fddb595fff57cba53f5e3d4d780f4b1bf9b2682a9230.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Anubis_b74b65f68641feb4.apk`
    * `TeaBot (Anatsa)` 样本（交付文件名 `DHL663.apk`，包名 `subject.exhaust.play`，大小 `4,247,039` 字节，SHA-256：`a34c1e334e9d76e97b8e8ac6b88bbc45cbed7ab7fc3a62e2f348c940136778af`）
      * 样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/TeaBot_(Anatsa)_a34c1e334e9d_a34c1e334e9d76e97b8e8ac6b88bbc45cbed7ab7fc3a62e2f348c940136778af.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/TeaBot_(Anatsa)_a34c1e334e9d76e9.apk`
    * 共同高危权限与组件：`BIND_ACCESSIBILITY_SERVICE`、`MediaProjection`、`QUERY_ALL_PACKAGES`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒热门品牌的群发邮件与物流异常引流

* **行为序列与强迫交互**：
  1. 中文背景钓鱼团伙借助 `CoGUI`、`CoAceV` 与 `CoFish_Ws` 套件，面向日本为主的个人与机构用户大规模投递钓鱼邮件（`CoGUI` 单月拦截量即超过 1 亿封）。
  2. 邮件诱饵围绕金融银行通知、信用卡与支付账户异常、电商消费订单、积分到期提醒（例如在 `CoFish_Ws` 活动中仿冒 `JACCS`，警告受害者 `9,331` 积分将于 2026 年 4 月 12 日过期）以及国际/本地物流配送（如仿冒 `DHL`、`ヤマト運輸`），在正文中嵌入高频率轮换的钓鱼域名链接。
  3. 同一物流品牌仿冒主题在移动端亦有延续：与 `DHL` 仿冒链路关联的 Android 实测样本（`Anubis` / `TeaBot`）通过“包裹清关/配送异常”主题诱导用户点击下载伪装 `DHL.apk`。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（Proofpoint 报告日文原文及品牌示例）】**
> * 「なりすまされたブランドの例には、Amazon、PayPay、MyJCB、Apple、オリコ、楽天、SMBC、セゾンカード、イオンカード、UCカード、松井証券、DHL、ヤマト運輸があります。」（被仿冒的品牌示例包括 Amazon、PayPay、MyJCB、Apple、Orico、Rakuten、SMBC、Saison Card、Aeon Card、UC Card、Matsui Securities、DHL、Yamato Transport。）
> * 在 `CoFish_Ws` 活动中，攻击者伪造来自 `JACCS` 的日文邮件，宣称收件人有 `9,331` 奖励积分即将于 2026 年 4 月 12 日到期，敦促点击邮件内 URL 处理。

#### 阶段 2：沙箱诱饵重定向与人机验证过滤（CAPTCHA）

* **行为序列与强迫交互**：
  1. 受害者点击钓鱼邮件中的链接后，并非直接进入最终凭据窃取页，而是先经过钓鱼套件的访问条件筛选与沙箱对抗流程。
  2. 自 2026 年 2 月起，`CoGUI` 引入新型诱饵重定向（Decoy）机制（数日后即被 `CoAceV` 同步复用；2026 年 4 月 13 日至 17 日期间两套套件针对 `Apple` 的钓鱼活动亦使用完全相同的诱饵页）：若访问请求不满足预设浏览条件（如疑似安全分析沙箱或非目标地区环境），系统自动将浏览器重定向至 `www.a.com`、`www.b.com` 或 `www.c.com` 等无关站点以规避自动化检测。
  3. 通过环境校验的真实目标用户随后进入一层人机身份确认（CAPTCHA）页面，画面显示盾牌图标与蓝色确认按钮，要求用户点击验证“是否为真人”，以此过滤安全爬虫并增强后续页面的真实感。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 经人机安全验证页面展示盾牌图标与蓝色确认按钮，要求访问者验证其为人类用户（"Japanese security verification page displaying a shield icon and blue confirmation button to verify the user is human"），通过后才放行至真实钓鱼着陆页。

#### 阶段 3：高仿品牌登录页与信用卡/支付信息套密

* **行为序列与强迫交互**：
  1. 通过人机验证过滤后，浏览器跳转至高度仿冒目标品牌的登录着陆页（如 `CoFish_Ws` 仿冒 `JACCS Intercom Club` 会员登录页），诱导受害者输入用户 ID（User ID）与登录密码并点击登录，同时在页面保留“新会员注册”等拟真链接。
  2. 提交账号密码后，流程紧接着跳转至二阶段“支付信息更新 / 身份核验”页面，要求受害者逐项填写信用卡卡号、卡片有效期以及背面安全码（CVV/Security Code）。
  3. 若在移动端遇到仿冒 `DHL` 的 Android 银行木马实样（`Anubis` / `TeaBot`），应用启动后则直接弹出名为 `DHL` 的引导与系统悬浮提示（`"Tooltip: You need enable Accessibility"`），在系统“已下载的应用（DOWNLOADED APPS）”列表中将恶意服务伪装为 `DHL` 诱导受害者开启无障碍权限。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（CoFish_Ws 仿冒 JACCS 界面）】**
> * 登录页要求输入用户 ID 与密码以登录 `JACCS Intercom Club` 会员账户；随后的支付更新与身份核验页进一步索要信用卡卡号、有效期与安全码（"requesting card number, expiration date, and security code"）。
>
> **【本机实测 DHL 仿冒 Android 样本弹窗原话（`Anubis b74b65f6` / `TeaBot a34c1e33`）】**
> * `"Tooltip: You need enable Accessibility"`（提示：您需要启用无障碍功能）

![阶段 3 实景（本机实拍）：关联 DHL 仿冒样本 Anubis (b74b65f6) 实机运行截图，顶部标题伪装为 DHL，在系统 Accessibility 设置页底部弹出悬浮提示 "Tooltip: You need enable Accessibility"](../../../../assets/samples/android/b74b65f68641_emu_step1.png)

![阶段 3 实景（本机实拍）：关联 DHL 仿冒样本 Anubis (b74b65f6) 在系统无障碍设置 DOWNLOADED APPS 列表中显示为黄底红字 DHL 图标并诱导用户手动开启开关](../../../../assets/samples/android/b74b65f68641_emu_step2.png)

![阶段 3 实景（本机实拍）：关联 DHL 仿冒样本 TeaBot (a34c1e33) 实机运行截图，同样伪装为 DHL 并在 Accessibility 设置页弹出 "Tooltip: You need enable Accessibility" 诱导授权](../../../../assets/samples/android/a34c1e334e9d_emu_step1.png)

#### 阶段 4：凭据回传、资金盗刷与跨套件变现

* **行为序列与强迫交互**：
  1. 受害者提交的账户登录凭据、信用卡卡号、有效期与安全码被实时回传至 `CoGUI` / `CoAceV` / `CoFish_Ws` 后台。
  2. 结合日本金融厅（FSA）2025 年披露的关联趋势，攻击者盗取金融账户访问权后，直接操控受害者资金并频繁用于在二级市场买入中国股票等资产完成套现变现。
  3. 2026 年 10 月 14 日，Proofpoint 协助 Microsoft 与 Health-ISAC 向美国佛罗里达州南区联邦地区法院提起民事诉讼，联合 JC3、Resecurity、Cloudflare、Oracle 与 TRM Labs 查封并重定向了 `YAM Store`、`CoGUI` 与 `Iron Man` 相关恶意域名，在被接管域名上展示查封警示页。

---

### 真实样本静态逆向与代码对抗特征

1. **CoGUI / CoAceV / CoFish_Ws 跨套件基础设施与对抗指纹（Proofpoint 披露）**：
   * **恶意挑衅通信指纹**：在 Proofpoint 早期披露 `CoGUI` 报告数日后，套件开发者在网络通信流量中硬编码注入 `"coguicogui"` 字符串作为回应特征。
   * **动态沙箱诱饵分流**：通过浏览环境检查将不符合目标画像的请求分流至 `www.a.com`、`www.b.com` 或 `www.c.com`，且同一套诱饵页与 URL 路径结构在三个套件间高度复用（如共享 `/paidy/ubmisionsjp/`、`/MoldWnfEpQOjMnhOpLnumth/help` 与 `*.kumamoto-city[.]jp` 后缀路径）。

2. **关联本地 Android `DHL` 仿冒实样（`Anubis` `b74b65f6` 与 `TeaBot` `a34c1e33`）静态字节逆向**：
   * **跨家族共用商业加密壳（Crypter-as-a-Service）**：相隔两日捕获的 `TeaBot`（`a34c1e33`，包名 `subject.exhaust.play`）与 `Anubis`（`b74b65f6`，包名 `cake.ice.reform`）共享几乎一致的三词英文词典随机包名生成器指纹、泄露 AOSP 公钥签名以及 AWS S3 引用（`acs.amazonaws.com`）。
   * **无文件内存加载与隐藏虚拟屏控制**：两份未加壳外层 DEX（分别约 `4.76 MB` 与 `4.65 MB`）均明文命中 `inmemory_dex_loader`（`InMemoryDexClassLoader`）、`dynamic_dex_loader`、`virtual_display` 与 `webview_js_interface` 原语，在不落地二阶段 DEX 的情况下直接在内存解密加载银行业务覆盖引擎，并声明 `BIND_ACCESSIBILITY_SERVICE`、`MediaProjection`、`QUERY_ALL_PACKAGES`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW` 等高危权限及内嵌 15 份 HTML/JS 资产，用于后续网银 WebView 覆盖与 2FA/SMS 窃取。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Proofpoint: Disruption Targets Major Chinese Phishing Kits (CoGUI)](https://www.proofpoint.com/jp/blog/threat-protection/disruption-targets-major-chinese-phishing-kits-japanese-focus)
* **真实下载样本（关联 DHL 诱饵 Android 银行木马对照实样）**：
  * `Anubis`（交付名 `DHL768.apk`，包名 `cake.ice.reform`，SHA-256：`b74b65f68641feb46d22fddb595fff57cba53f5e3d4d780f4b1bf9b2682a9230`）：
    * 样本总库归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Anubis_b74b65f68641_b74b65f68641feb46d22fddb595fff57cba53f5e3d4d780f4b1bf9b2682a9230.zip`
    * 样本总库解包 APK：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Anubis_b74b65f68641feb4.apk`
    * 本地样本剖析：[samples/[sample] Android_Anubis_DHL_InMemoryDex_VirtualDisplay_WebView_b74b65f6.md](../../../../%5B%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E5%AF%BC%5D%20Credential%20Phishing/Android%E4%B8%8EWeb/%5Bsample%5D%20Android_Anubis_DHL_InMemoryDex_VirtualDisplay_WebView_b74b65f6.md)
  * `TeaBot (Anatsa)`（交付名 `DHL663.apk`，包名 `subject.exhaust.play`，SHA-256：`a34c1e334e9d76e97b8e8ac6b88bbc45cbed7ab7fc3a62e2f348c940136778af`）：
    * 样本总库归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/TeaBot_(Anatsa)_a34c1e334e9d_a34c1e334e9d76e97b8e8ac6b88bbc45cbed7ab7fc3a62e2f348c940136778af.zip`
    * 样本总库解包 APK：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/TeaBot_(Anatsa)_a34c1e334e9d76e9.apk`
    * 本地样本剖析：[samples/[sample] Android_TeaBot_DHL_InMemoryDex_VirtualDisplay_WebView_a34c1e33.md](../../03_%E8%AE%BE%E7%BD%AE%E9%A1%B5%E5%90%8C%E5%B1%8F%E8%B7%A8%E7%AA%97%E6%82%AC%E6%B5%AE%E6%9D%A1%E6%88%96%E9%80%9A%E7%9F%A5%E5%BC%95%E5%AF%BC/%E5%B8%B8%E8%A7%84%E4%B8%9A%E5%8A%A1%E5%8A%9F%E8%83%BD%E8%AF%B4%E6%98%8E%E8%AF%9D%E6%9C%AF/%5Bsample%5D%20Android_TeaBot_DHL_InMemoryDex_VirtualDisplay_WebView_a34c1e33.md)
