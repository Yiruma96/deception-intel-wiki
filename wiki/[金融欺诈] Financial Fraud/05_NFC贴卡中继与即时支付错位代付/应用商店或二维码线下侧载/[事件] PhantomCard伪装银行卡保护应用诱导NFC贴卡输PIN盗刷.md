# [事件] PhantomCard伪装银行卡保护应用诱导NFC贴卡输PIN盗刷

* **攻击类型**：金融欺诈 · Android NFC 实时中继木马（NFC Relay Malware-as-a-Service / 高仿 Google Play 应用商店诱装 + 贴卡读取 EMV 芯片数据与套取 PIN 码用于异地 POS/ATM 盗刷）
* **活跃时间与地区**：2025 年 7 月起在地下黑产渠道发布，2025 年 8 月 14 日由 ThreatFabric 公开披露 · 巴西（并面向全球提供区域定制适配） · 原文披露定量指标：原文未统计实际受害人数与总涉案金额，但披露恶意团伙在仿冒 Google Play 页面虚构了 **100,000+（100 mil+）次下载量**、**4.5 星评分**与 **12,500 条虚假评价**以骗取信任，且样本后端已预设针对巴西市场的 `/baxi/b`（中文“巴西”拼音）专用 C2 接口。
* **涉事软件与样本**：
  * **恶意家族与底层 MaaS**：`PhantomCard`（地下推广名称 `"GHOST NFC CARD"`），基于源自中文开发者的地下 NFC 中继 Malware-as-a-Service **`NFU Pay`** 定制（同类地下服务包括 `SuperCardX`、`KingNFC`、`X/Z/TX-NFC`）
  * **伪装应用名称与假开发者**：`Proteção Cartões`（葡萄牙语“银行卡保护”）；仿冒 Google Play 页面展示开发者名 `SecureCard LTDA`、版本 `2.1.0`、更新时间 `31 de jul. de 2025`、体积 `15 MB`、系统要求 `Android 5.0 ou superior`
  * **涉案包名与 SHA-256 哈希**：
    * `com.nfupay.s145`（应用名 `Proteção Cartões`，SHA-256: `a78ab0c38fc97406727e48f0eb5a803b1edb9da4a39e613f013b3c5b4736262f`）
    * `com.rc888.baxi.English`（应用名 `Proteção Cartões`，SHA-256: `cb10953f39723427d697d06550fae2a330d7fff8fc42e034821e4a4c55f5a667`）
  * **分销团伙与关联家族**：`Go1ano developer`（长期面向巴西银行用户的木马“职业转售商/本地分销商”，同时代理 `BTMOB`、`GhostSpy` 间谍木马，后宣布将转售权移交 `Pegasus Team`）
  * **C2 与技术依赖**：C2 端点 `/baxi/b`；依赖 `scuba_smartcards` 库与设备内置 NFC 读卡器解析 `ISO-DEP`（`ISO 14443-4`）非接触式 EMV 银行卡；**应用安装后无需用户额外显式授予敏感权限即可直接运行 NFC 窃密功能**。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：MaaS 地下分销与“银行卡保护”欺诈包装（2025 年 7 月）

* **行为序列与强迫交互**：
  1. 中文地下 NFC 中继 MaaS 平台 `NFU Pay` 向巴西本地转售商 `Go1ano developer` 提供区域定制化版本（源码含大量中文调试信息及 `/baxi/b` 接口）。
  2. 2025 年 7 月，`Go1ano developer` 在 Telegram 频道高调发布名为 `"GHOST NFC CARD"` 的推广广告，宣称无需实体卡、不限额度、支持全球扫码/拍卡消费，面向本地欺诈团伙售卖这一现成工具，并同步在频道中展示受害者贴卡与同伙在 POS 机刷卡的实战演示视频。
* **真实诱骗原话 / 界面文案**：

> **【Go1ano developer 在 Telegram 频道推广 GHOST NFC CARD 的原话】**
> * "What is Ghost NFC? A next-gen Android app that turns any NFC-enabled phone into a remote card skimmer. No physical card needed. No limits. Just scan and spend from anywhere in the world."（“什么是 Ghost NFC？一款可将任意支持 NFC 的手机变成远程读卡盗刷器的新一代 Android 应用。无需实体卡，没有限额，世界任何角落一扫即花。”）
> * "How it works: 1 Victim taps the card on your phone / 2 Data is captured & sent via WiFi/4G/5G / 3 You use another phone to tap any POS and complete the payment instantly"（“工作原理：1 受害者将卡片贴近手机 / 2 数据通过 WiFi/4G/5G 捕获并发送 / 3 你用另一部手机贴靠任意 POS 机即可瞬间完成支付”）
> * "Supports both Debit & Credit / No delay, no trace, just money"（“同时支持借记卡与信用卡 / 零延迟、无痕迹、直接变现”）

![阶段 1 实景（报告原图）：Go1ano developer 在地下频道发布 GHOST NFC CARD 攻击工具的招商推广广告截图](../../../assets/report_screenshots/p3_ff/www-threatfabric-com-f2ecb5a71a_7381713c.png)

#### 阶段 2：高仿 Google Play 落地页与虚假五星好评诱装 APK

* **行为序列与强迫交互**：
  1. 攻击者搭建高仿巴西区 Google Play 商店网页，上架伪装为银行卡防盗刷工具的 `Proteção Cartões`（开发商署名 `SecureCard LTDA`），页面伪造 `4.5` 星高分、`12,5 mil avaliações`（1.25 万条评价）、`100 mil+ downloads`（10 万+下载量）及“编辑精选（Escolha dos editores）”“免费应用榜第 1 名（#1 principais apps gratuitos）”徽章。
  2. 页面详情区宣称该应用免费、全天候 24 小时保护信用卡和借记卡防诈骗，并展示多条附带数千人点“有用”的虚假好评（用户化名 `Murilo Brandão`、`Sammy`、`Ana Silva`），虚构“半夜拦截盗刷、保住资金”的体验故事，诱导受害者点击蓝色 `Instalar`（安装）按钮侧载恶意 APK。
* **真实诱骗原话 / 界面文案**：

> **【高仿 Google Play 商店页面应用介绍（葡萄牙语原文）】**
> * "O Proteção Cartões é um app gratuito feito pra proteger seus cartões de crédito e débito contra fraudes. Rápido, leve e seguro, ele cuida dos seus dados 24 horas por dia."（“Proteção Cartões 是一款免费的应用程序，旨在保护您的信用卡和借记卡免受欺诈。快速、轻量且安全，24 小时守护您的数据。”）
> * "Monitoramento em tempo real: Fique por dentro de qualquer movimentação suspeita nos seus cartões com alertas instantâneos."（“实时监控：通过即时警报随时掌握您卡片上的任何可疑交易。”）
> * "Cartões protegidos contra clonagem: Gere cartões virtuais temporários pra compras online e mantenha seus dados reais protegidos."（“防克隆保护：为网购生成临时虚拟卡，确保您的真实卡片信息安全。”）
>
> **【高仿 Google Play 页面虚假五星好评原文】**
> * "Excelente! Recebi um aviso de movimentação suspeita que era uma tentativa de golpe. Consegui agir na hora e evitar prejuízo. Recomendo pra todo mundo que usa cartão no dia a dia."（官方英文译文："Excellent! I received a suspicious activity warning that turned out to be a scam attempt. I was able to act immediately and avoid any losses. I recommend it to everyone who uses a card on a daily basis."；中文直译：“太棒了！我收到一条可疑交易提醒，结果真是一起诈骗企图。我得以立刻采取行动避免了损失。推荐给所有日常用卡的人。”）
> * "Excelente app! Me notificou de uma tentativa de compra no meu cartão enquanto eu dormia. Consegui bloquear na hora. Salvou meu mês! Interface limpa e fácil de usar."（“极佳的应用！在我睡觉时就通知我有针对我银行卡的消费企图，我立刻锁了卡。救了我整个月！界面简洁易用。”）
> * "Aplicativo leve, intuitivo e com foco total na segurança. Já recomendei pra minha família inteira. Todo mundo deveria usar algo assim!"（“应用轻量、直观且完全专注于安全。我已经推荐给了全家人，每个人都应该用上这样的工具！”）

![阶段 2 实景（报告原图）：仿冒 Google Play 商店的 Proteção Cartões 钓鱼分发页面，含虚假下载量、编辑精选徽章及三条伪造五星好评](../../../assets/report_screenshots/p3_ff/www-threatfabric-com-f2ecb5a71a_cfc0116d.png)

#### 阶段 3：免敏感权限运行、诱导 NFC 贴卡验证与套取银行卡 PIN 码

* **行为序列与强迫交互**：
  1. 受害者安装并打开 `Proteção Cartões` 后，PhantomCard **无需用户额外显式授予任何附加危险权限**即可直接启动 NFC 盗刷流程。
  2. **第 1 步（诱导贴卡）**：应用前台屏幕首先提示受害者将实体银行卡贴近手机背面的 NFC 感应区以启动“验证流程”。
  3. **第 2 步（锁住贴卡状态）**：一旦检测到卡片并成功读取 `ISO-DEP` 协议下的 EMV 支付应用目录，界面立即切换提示“已检测到卡片”，要求受害者在身份认证完成前**保持卡片一直贴在手机附近不要移开**；此时卡片 NFC 数据已准备好通过攻击者控制的 NFC 中继服务器实时转发。
  4. **第 3 步（套取 4 位或 6 位 PIN 码）**：紧接着界面以“出于安全原因确认验证”为由要求用户输入 4 位银行卡密码（并提供切换开关供 6 位密码用户勾选输入 6 位数），随后展示“正在验证您的卡片，请等待流程完成 / 正在与银行同步 / 正在进行安全校验”等待界面，拖延受害者移开卡片的时间。
* **真实诱骗原话 / 界面文案**：

> **【PhantomCard 应用内四步交互引导界面的官方英文直译与中文对照（原界面为巴西葡萄牙语）】**
> * Step 1（引导贴卡）："Tap your card. Place your card on the back of your phone to begin the verification process."（“轻触您的银行卡。请将卡片放在手机背面以开始验证流程。”）
> * Step 2（保持贴卡）："Card Detected! Keep the card nearby until authentication is complete."（“已检测到卡片！在认证完成前请保持卡片贴近手机。”）
> * Step 3（诱导输入 PIN）："Enter your password. For security reasons, enter your 4-digit password to confirm verification. Is your password 6 digits long? Activate the option below to enter 6 digits."（“请输入您的密码。出于安全原因，请输入您的 4 位密码以确认验证。您的密码是 6 位数吗？请开启下方选项以输入 6 位数字。”）
> * Step 4（拖延等待提示）：".. Your card is being verified, please wait for the process to complete. Synchronizing with the bank... Verifying security..."（“……正在验证您的卡片，请等待流程完成。正在与银行同步……正在进行安全验证……”）

#### 阶段 4：APDU 实时中继至欺诈端与异地 POS / ATM 现场盗刷

* **行为序列与强迫交互**：
  1. 受害者手机端 PhantomCard 将读取到的 EMV 卡片信息与受害者输入的 PIN 码实时上传至中继服务器，通知远程攻击者“受害者卡片已就绪”。
  2. 守候在实体 POS 终端或 ATM 机旁的欺诈同伙（或钱骡）使用配套的接收端恶意 App 接收中继数据，向受害者手机上的卡片下发交易指令；PhantomCard 解析指令后通过 NFC 透传给受害者手中的实体银行卡并返回签名响应，在受害者实体卡与线下 POS/ATM 之间建立实时通信隧道。
  3. 由于交易在银行风控侧表现为受害者实体芯片卡亲自贴卡支付且附带正确 PIN 码校验，传统交易反欺诈系统极难拦截，攻击者随即完成异地大额消费或取现。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段新增界面话术（此时受害者端停留在“正在与银行同步/安全验证中”等待提示）。

---

### 真实样本静态逆向与代码对抗特征

* **EMV 专用 ISO-DEP 与 APDU 指令交互逻辑**：
  * 不同于支持多种泛用 NFC 标签的开源项目 NFCGate（曾为 NFSkate/NGate 所复用），PhantomCard 专攻非接触式银行卡使用的 `ISO-DEP`（`ISO 14443-4`）标准，并引入 `scuba_smartcards` 开源智能卡解析库收发卡片数据。
  * 检测到 NFC 标签后，样本尝试将其解析为 `ISO-DEP`，成功后向卡片发送以下 APDU 指令以选中 EMV 支付系统环境（PSE）目录并枚举可用支付应用元数据：
```text
00A404000E325041592E5359532E444446303100 - SELECT 2PAY.SYS.DDF01 – selecting Payment System Environment (PSE) directory
```
  * 若卡片合法响应且未抛异常，样本即通知 C2 卡片就绪，随后持续监听并解析服务端发来的远程交易 APDU 指令转发至实体卡片。
* **中文源码残留与地域化 C2 路径**：
  * 逆向分析发现样本源码中包含大量中文调试日志信息，包名直接暴露上游 MaaS 品牌（`com.nfupay.s145`），且 C2 路径使用 `/baxi/b`（对应中文“巴西”拼音 `Bāxī`），表明上游中文 MaaS 开发者为不同国家/地区本地代理商预置了区域定制架构。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ThreatFabric: PhantomCard: New NFC-driven Android malware emerging in Brazil](https://www.threatfabric.com/blogs/phantomcard-new-nfc-driven-android-malware-emerging-in-brazil)
