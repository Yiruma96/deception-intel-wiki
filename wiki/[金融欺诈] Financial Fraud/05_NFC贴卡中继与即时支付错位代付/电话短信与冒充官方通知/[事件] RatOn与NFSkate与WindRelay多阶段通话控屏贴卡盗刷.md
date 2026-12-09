# [事件] RatOn、NFSkate 与 WindRelay 多阶段通话控屏加贴卡双通道盗刷案

* **攻击类型**：高危权限诱导 / 多阶段释放器侧载、无障碍控屏 ATS 与实时 NFC 贴卡中继盗刷
* **活跃时间与地区**：2025 年 7 月至 2026 年 8 月持续活跃 · 中东欧（捷克、斯洛伐克、斯洛文尼亚）、俄语区及中亚（乌兹别克斯坦，Android 平台） · 关联量化指标：2026 年 1–4 月安卓 NFC 中继攻击同比激增 188%（拦截 35,600 起）；2025 年 11 月至 2026 年 7 月检出 23 个 WindRelay 样本；乌兹别克斯坦单一 Telegram 窃密团伙 2025 年非法获利超 200 万美元；同期中文地下 NFC 欺诈生态亦查实至少 35.5 万美元盗刷交易
* **涉事软件与样本**：
  * **RatOn + NFSkate 链路**：仿冒成人短视频域名（含 `TikTok18+`，如 `tiktok18[.]world`）分发投放器与多阶段木马；针对捷克网银 George Česko 及 MetaMask（`io.metamask`）、Trust（`com.wallet.crypto.trustapp`）、Blockchain.com（`piuk.blockchain.android`）、Phantom（`app.phantom`）钱包；代表性 C2 域名为 `marvelcore[.]top`、`evillab[.]world`、`www-core[.]top`；代表性样本 SHA-256 为 `bf82609c55304c468996244d3ecc16348d9bea0891482ca724ffefcfaded8b66`、`bba15ecc8404698530761a122d3f03310b5e775f2e1552b645135fefd27e625c`
  * **SpyNote RAT + WindRelay 组合**：定制版 SpyNote（应用标签直接使用受害者真实姓名）+ 自研 NFC 中继木马 WindRelay；核心权限涵盖无障碍服务、`NFC`、`INTERNET`、`READ_CONTACTS`、`DUMP` 及自定义组件隔离权限；代表性 C2 IP 为 `88[.]86[.]124[.]114`、`185[.]100[.]87[.]116`，代表性样本 SHA-1 为 `852322e063872a025b711d5adf08531eac36a265`（WindRelay）与 `e05575afe5a01d150daa8b4bb935213cc0e538f6`（SpyNote）
  * **Wonderland / MidnightDat / RoundRift 与 Mamont 裂变线**：关联团伙 TrickyWonders 等；双扩展名伪装文件（如 `video.mp4.apk`、`Sud Qarori.PDF (8).apk`、`SUD CHAQIRUV.apk`、`Siz bilan video (212).apk`、`Toyga Taklifnoma (2).apk`）与仿冒 Google Play 页面；代表性样本 SHA-1 为 `db1d14d5246f2c8807c55084b74247dea6465285`（Wonderland）、`916c66810f0c1ffb447ac98c8e707c75aa911b4f`（MidnightDat）与 `c8b8415ee68ec26af544d2ec9d5b8e86e6670690`（RoundRift）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：多渠道精准引流与社工预热

* **行为序列与强迫交互**：
  1. **成人诱饵下载线（RatOn）**：攻击者注册包含 `TikTok18+` 的色情主题域名面向捷克语及斯洛伐克语受众直接托管一阶段投放器 APK。
  2. **实时通话定向操控线（SpyNote + WindRelay 案例）**：诈骗分子事前掌握受害者姓名与电话，冒充银行职员发起一场持续 13 分钟的实时通话，全程作为控制信道引导受害者操作，声称其银行卡存在异常需立即处理。
  3. **熟人社交与短信裂变线（Wonderland / Mamont）**：乌兹别克斯坦团伙从暗网采购被盗 Telegram 会话，借助 Graph Messenger 或 Telegram X 将伪装为视频、婚礼邀请或法院传票的双扩展名 APK 经“Saved Messages”定时群发至熟人通讯录，并结合仿冒 Google Play 页与约会/社交广告引流；俄罗斯 Mamont 团伙在 2025 年 8 月进一步转向短信群发，附带恶意 APK 下载链接并借感染设备向全通讯录自动裂变扩散。
* **真实诱骗原话 / 界面文案**：

> **【俄语短信/社交裂变诱饵原话（Mamont · 俄内务部通报）】**
> * `"Это ты на видео?"`（视频里是你吗？）
> * `"Смотри, там ты на фото!"`（快看，照片里有你！）
>
> **【乌兹别克语双扩展名文件诱饵名（Wonderland / MidnightDat / RoundRift）】**
> * `"Sud Qarori.PDF (8).apk"`（法院裁决书.PDF）/ `"SUD CHAQIRUV.apk"`（法院传票）/ `"Siz bilan video (212).apk"`（有你的视频）/ `"Toyga Taklifnoma (2).apk"`（婚礼请柬）
>
> **【原文转述话术 · 银行风控实时通话借口（WindRelay）】**
> * 诈骗分子在电话中冒充银行员工，谎称受害者银行卡出现问题，借此持续保持通话并一步步指导其安装应用与配合验证。

#### 阶段 2：无敏外层释放器与个性化侧载拆盾

* **行为序列与强迫交互**：
  1. **WebView 拆盾安装（RatOn）**：一阶段投放器以第三方安装器形态向用户索取“允许安装未知应用”权限以绕过 Android 对侧载应用启用无障碍服务的限制；获权后通过内置 WebView 呈现安装页面，点击按钮即调用导出的 `installApk` 接口，从自身资产包释放并启动二阶段 RatOn 主体。
  2. **受害者实名定制木马（SpyNote + WindRelay）**：通话中诈骗分子指导受害者通过系统包安装器侧载一个应用标签被专门定制为**受害者本人姓名**的 SpyNote RAT，借“对方掌握个人信息”制造信任错觉，消除用户面对陌生应用名时的警惕。
  3. **“更新”伪装与本地解密释放（MidnightDat / RoundRift）**：一阶段释放器安装时不申请敏感权限，首次启动仅展示普通的“Update”更新按钮以掩人耳目，用户点击后在本地离线解密内置加密载荷并通过 `PackageInstaller` 静默分阶段安装真正的 SMS 窃密主体；部分样本在获权后还会弹出伪造的“卸载”提示，令受害者误以为程序已移除。
* **真实诱骗原话 / 界面文案**：

> **【释放器伪装交互按钮与提示文案（Group-IB 乌兹别克斯坦报告）】**
> * 启动界面伪装更新按钮：`"Update"`（更新）
> * 获权后欺骗性提示：`"uninstall"`（卸载提示，诱导受害者误以为恶意应用已清除）

#### 阶段 3：端内强迫授权、生物识别降级与静默接力安装 NFC 木马

* **行为序列与强迫交互**：
  1. **无障碍与设备管理器夺权（RatOn）**：二阶段 RatOn 启动后借 WebView 跳转 `/access` 页面诱导开启无障碍服务，并索取设备管理器权限，随后利用无障碍自动批准通讯录与系统设置权限；获取设备管理器后可下发 `expire_password` 与 `disable_keyguard` 指令令指纹/面容解锁失效或强制密码过期，逼迫受害者手动输入明文锁屏 PIN 供键盘记录器截获，亦可弹出捷克语/英语勒索风格 WebView 覆盖页施压受害者打开钱包应用。
  2. **零屏幕共享告警静默接力（SpyNote + WindRelay）**：在 13 分钟通话尚未结束时，诈骗分子依托 SpyNote 已获得的无障碍远控能力，在后台直接推送并自动确认安装第二款自研 NFC 中继木马 WindRelay——整个过程完全不触发系统屏幕共享（Screen Sharing）接口，绕过仅依赖录屏检测的银行风控告警；RatOn 同样支持经由指令静默释放并拉起三阶段 NFSkate 模块。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术 · 勒索样式叠加页诱导（RatOn）】**
> * 控制端可按模板推送支持捷克语与英语的勒索信样式 WebView 覆盖页，借此迫使受害者打开加密钱包输入解锁 PIN 或立即付款。

#### 阶段 4：单会话多通道同步盗刷与资产收割

* **行为序列与强迫交互**：
  1. **自动化网银转账与调额（RatOn ATS）**：收到转账指令后，RatOn 自动启动捷克网银应用 George Česko，按捷克语界面文本（如新建付款、输入国内账号、确认支付）或预设坐标模拟点击，先行查询并调高转账限额，再填入前期窃得的 PIN 码将资金转入本地钱骡账户。
  2. **加密钱包助记词自动洗劫（RatOn）**：支持英、俄、捷克、斯洛伐克四国语言界面导航，自动打开 MetaMask、Trust、Blockchain.com 或 Phantom 钱包并用窃得 PIN 解锁，逐级点击进入安全设置页导出助记词回传控制端。
  3. **通话贴卡中继与远程网贷双通道变现（SpyNote + WindRelay / NFSkate）**：通话期间，诈骗分子一方面通过 RAT 在受害者网银内顺手申请一笔数字贷款扩大涉案金额，另一方面指示受害者将实体银行卡贴靠手机背面并亲自输入卡片 PIN；WindRelay/NFSkate 将手机变为伪 POS 读卡器，把银行卡芯片与终端的实时交互数据（含单次交易动态认证数据）经网络毫秒级中继至线下同伙持有的另一部终端，在真实商铺 POS 或 ATM 直接完成无卡消费与取现。
  4. **双向通信控机与账号接管（Wonderland / Mamont）**：Wonderland 经双向 WebSocket 接收指令执行任意 USSD 代码（如动态开启呼叫转移）、隐藏通知栏拦截银行 OTP 与风控提醒、代发短信扩散，并冒用被盗 Telegram 会话查询 `@HUMOcardbot`、`@CardXabarBot` 等合法支付机器人获取卡号与余额转交洗钱团伙。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术 · 实时通话贴卡输 PIN 指令（WindRelay）】**
> * 诈骗分子在保持通话状态下，当场指令受害者将实体银行卡贴近手机背面并输入银行卡 PIN 码，实则触发 WindRelay 实时中继卡片芯片数据完成线下盗刷。

---

### 真实样本静态逆向与代码对抗特征

* **WebView 桥接拆盾与设备管理降级（RatOn）**：投放器与主体通过向 WebView 暴露原生安装及权限请求接口完成分阶段诱导，借助设备管理器策略强制关闭生物识别并触发锁屏凭证重置，同时内置面向特定银行应用与四大加密钱包的精细化无障碍自动化操作链。
* **按人定制构建器与无录屏双木马协同（SpyNote + WindRelay）**：攻击方使用 SpyNote 构建器在呼出前批量注入受害者姓名作为应用标签；WindRelay 则申请针对性权限组合（`NFC`、`INTERNET`、`READ_CONTACTS`、非常规 `DUMP` 及自定义组件隔离权限），在零屏幕共享暴露下完成实时芯片数据中继。
* **多层离线解密释放与动态反分析（MidnightDat / RoundRift / Wonderland）**：释放器采用差异化本地资产解密方案（MidnightDat 在原生库中结合 Base64、XOR 与 zlib 解压 `.dat` 资源，RoundRift 在 Java 层以静态 AES 解密 `.key` 资源）并写入缓存目录走 `PackageInstaller` 静默安装；辅以超长重复字符混淆类名、虚拟机/Root/Frida 环境检测自终止（`finish()`）及基于 Telegram 机器人的分布式域名解析机制。
* **核心战术归类**：综合覆盖**初始访问与权限提升（Initial Access / Privilege Escalation）**、**防御规避（Defense Evasion）**以及**凭据窃取与跨通道金融欺诈（Credential Access / Impact）**。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ThreatFabric: The Rise of RatOn — From NFC Heists to Remote Control and ATS (2025-09-09)](https://www.threatfabric.com/blogs/the-rise-of-raton-from-nfc-heists-to-remote-control-and-ats)
  * [Group-IB: Gone with the WindRelay — SpyNote RAT + WindRelay NFC Combo Fraud (2026-08-12)](https://www.group-ib.com/blog/windrelay-nfc-spynote-rat-combo-fraud)
  * [Group-IB: Evolution of Android SMS Stealers in Uzbekistan — Wonderland / MidnightDat / RoundRift (2025-12-19)](https://www.group-ib.com/blog/mobile-malware-uzbekistan)
  * [Anti-Malware.ru（援引俄内务部 УБК МВД）：Mamont 短信与社交裂变原话通报 (2025-08-01)](https://www.anti-malware.ru/news/2025-08-01-121598/46863)
