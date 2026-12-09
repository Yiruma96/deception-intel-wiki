# [事件] PhantomCard 巴西EMV ISO-DEP NFC中继假保护卡木马

* **攻击类型**：金融木马与社交工程诱骗 · Android 非接银行卡 NFC 中继盗刷与 PIN 码窃取
* **活跃时间与地区**：2025 年 7 月起在地下渠道推广，2025 年 8 月 14 日由 ThreatFabric 披露 · 巴西（面向移动银行用户，底层架构支持全球多区域定制） · 原文未披露具体感染设备数与涉案金额
* **涉事软件与样本**：伪装应用 `Proteção Cartões`（“卡片保护”，假冒开发者 `SecureCard LTDA`），经仿冒 Google Play 网页分发；恶意家族 PhantomCard（地下推广名 `GHOST NFC CARD`，经销行为体 `Go1ano developer`，后转交 `Pegasus Team`，源自中文源头 NFC 中继 MaaS `NFU Pay`）；代表性包名与 SHA-256：`com.nfupay.s145`（`a78ab0c38fc97406727e48f0eb5a803b1edb9da4a39e613f013b3c5b4736262f`）、`com.rc888.baxi.English`（`cb10953f39723427d697d06550fae2a330d7fff8fc42e034821e4a4c55f5a667`）；C2 含区域路径 `/baxi/b`；安装后无需额外高危运行时权限即可调用设备内置 NFC 读卡能力

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒应用商店引流与信任构建

* **行为序列与强迫交互**：
  1. 攻击者搭建高仿 Google Play 网页，将木马包装为银行卡防盗刷工具 `Proteção Cartões`，标注 4.5 星高分、10 万+下载量及虚假防诈好评以消除戒备。
  2. 受害者被“实时防范盗刷”卖点诱导点击安装按钮下载恶意 APK。
* **真实诱骗原话 / 界面文案**：

> **【仿冒商店应用介绍】**
> * `"O Proteção Cartões é um app gratuito feito para proteger seus cartões de crédito e débito contra fraudes."`（“Proteção Cartões 是一款免费应用，用于保护您的信用卡和借记卡免受欺诈。”）
>
> **【仿冒商店虚假五星好评】**
> * `"Excelente! Recebi um aviso de movimentação suspeita que era uma tentativa de golpe. Consegui agir na hora e evitar prejuízo. Recomendo pra todo mundo que usa cartão no dia a dia."`（“太棒了！我收到一条可疑交易提醒，结果真是一次诈骗企图。我立刻采取了行动并避免了损失。推荐给每天用卡的每个人。”）

![阶段 1 实景（报告原图）：仿冒 Google Play 的 Proteção Cartões 分发页与虚假防诈好评](../../../assets/report_screenshots/p1_perm/www-threatfabric-com-f2ecb5a71a_cfc0116d.png)

#### 阶段 2：侧载安装与零额外授权启动

* **行为序列与强迫交互**：
  1. 受害者通过仿冒页面完成 APK 侧载安装。
  2. 应用启动后无需向用户显式申请额外敏感运行时权限，直接进入“卡片安全验证”主界面，降低系统弹窗引发的警觉。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：端内强迫交互（贴卡采集 NFC 与骗取 PIN 码）

* **行为序列与强迫交互**：
  1. 界面引导受害者将实体 EMV 银行卡贴附于手机背面，并要求在“验证”完成前持续保持贴近状态。
  2. 检测到卡片后，应用弹出密码输入框，诱导受害者输入 4 位或 6 位银行卡 PIN 码，随后显示“与银行同步验证”进度以拖延时间。
* **真实诱骗原话 / 界面文案**：

> **【端内贴卡与密码套取界面文案（报告英译自巴西葡萄牙语）】**
> * `"Tap your card. Place your card on the back of your phone to begin the verification process."`（“轻触您的卡片。将银行卡贴在手机背面以开始验证流程。”）
> * `"Card Detected! Keep the card nearby until authentication is complete."`（“已检测到卡片！请保持卡片贴近直至验证完成。”）
> * `"Enter your password. For security reasons, enter your 4-digit password to confirm verification. Is your password 6 digits long? Activate the option below to enter 6 digits."`（“请输入您的密码。出于安全原因，请输入 4 位密码以确认验证。您的密码是 6 位吗？启用下方选项以输入 6 位密码。”）
> * `"Your card is being verified, please wait for the process to complete. Synchronizing with the bank... Verifying security..."`（“正在验证您的卡片，请等待流程完成。正在与银行同步……正在验证安全性……”）

#### 阶段 4：跨端实时中继与异地盗刷取现

* **行为序列与强迫交互**：
  1. 木马通过受控 NFC 中继服务器，将受害者实体卡的非接交互数据及窃取的 PIN 码实时转发至远端欺诈者设备。
  2. 欺诈者手持配套接收端手机靠近异地实体 POS 机或 ATM 机完成非接支付与取现，交易在银行风控侧呈现为实体卡加正确 PIN 码的合法认证特征。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的具体话术。

![阶段 4 实景（报告原图）：威胁行为体发布的 GHOST NFC CARD 异地贴卡盗刷宣传说明](../../../assets/report_screenshots/p1_perm/www-threatfabric-com-f2ecb5a71a_7381713c.png)

---

### 真实样本静态逆向与代码对抗特征

* **定向 EMV 非接协议解析**：区别于通用 NFC 标签中继框架，PhantomCard 聚焦于非接支付卡所用的 ISO-DEP（ISO 14443-4）标准，并借助 `scuba_smartcards` 协议库定位支付系统环境（PSE）目录以读取卡片支付应用元数据。
* **双端协同中继架构**：受害者端仅承担 NFC 会话桥接与凭据采集，收到中继服务器下发的交易指令后转发至贴靠的实体卡；远端欺诈者使用配套模拟器设备与实体 POS/ATM 完成端到端交互。
* **MaaS 区域化定制与溯源特征**：反编译代码包含中文调试信息与 `NFU Pay` 相关包名，C2 路径 `/baxi/b` 对应中文拼音“巴西”，体现上游 MaaS 经本地代理转售定制的供应链模式。
* **防御与检测重点**：由于中继交易可绕过常规实体卡与 PIN 校验，金融机构与端侧防护需重点监测非官方银行应用在采集 4–6 位数字密码前后激活 EMV ISO-DEP NFC 会话的异常组合，并结合交易地理位置与商户元数据识别异地中继风险。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [PhantomCard: New NFC-driven Android malware emerging in Brazil - ThreatFabric](https://www.threatfabric.com/blogs/phantomcard-new-nfc-driven-android-malware-emerging-in-brazil)
* 本地真实样本总库归档（SHA-256 `cb10953f39723427d697d06550fae2a330d7fff8fc42e034821e4a4c55f5a667`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/PhantomCard_cb10953f39723427d697d06550fae2a330d7fff8fc42e034821e4a4c55f5a667.zip`；静态特征：NFC, FOREGROUND_SERVICE
