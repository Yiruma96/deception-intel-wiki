# [事件] 仿冒Ledger实体邮政信件附二维码诱骗输入24词助记词诈骗

* **攻击类型**：跨渠道加密货币助记词钓鱼（实体邮政信件冒充官方通知 + 纸质二维码引流至高仿网页 + 诱导输入 24 词秘密恢复助记词）
* **活跃时间与地区**：2025 年 4 月底首次公开曝光，后续于 2025 年 9 月至 2026 年 11 月持续出现多主题变体 · 欧美及全球 Ledger 硬件钱包持有者 · 原文未披露具体受害人数与单案损失金额（报道提及 2020 年 7 月 Ledger 曾发生涉及逾 273,000 名客户邮箱、实体住址与电话的数据库泄露事件，但 Ledger 未证实本案地址来源是否源于该次泄露）
* **涉事软件与样本**：
  * **被仿冒品牌与产品**：Ledger（硬件钱包系列：`Ledger Nano S`、`Ledger Nano S Plus`、`Ledger Nano X`、`Ledger Stax`、`Ledger Flex`、`Ledger Nano Gen5`；配套客户端 `Ledger Live` 及 `Clear Signing`、`Transaction Check` 功能）
  * **涉案实体伪造载体**：印有 Ledger 官方徽标与巴黎总部地址（`1 Rue du Mail, 75002 Paris, France`）的实体邮政信件与明信片，分别冒用 `Ledger Security & Compliance`、首席技术官 `Charles Guillemet`（参考号 `LL-CMP-M78`）及 `Marek Sovak` 名义落款，并伪造官网响应链接 `https://www.ledger.com/blog-response-hardware-implant-attack`
  * **引流与凭据收割载体**：信件右下角印刷的专属诈骗二维码（Scam Barcode / Scam QR code）及跳转后的高仿 Ledger 官方钓鱼网页（具体钓鱼域名在公开证据中已做脱敏遮挡）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：精准投递高仿官方实体信件与制造紧迫恐慌

* **行为序列与强迫交互**：
  1. **案例变体 1（“强制钱包验证”信件，2025 年 4 月 29 日曝光）**：加密交易员 Jacob Canfield 在社交平台 X 披露，有用户收到印有 Ledger 官方徽标的实体邮政信件。信件以“关键安全更新”为由要求收件人完成所谓的“强制钱包验证（mandatory wallet validation）”，并威胁若未完成验证将导致钱包与资金访问受限。
  2. **案例变体 2（“Transaction Check 强制启用”通知信件，落款 2025 年 9 月 16 日）**：黑产以 `Ledger Security & Compliance` 名义寄送编号为 `LL-CMP-M78`、仿冒 CTO `Charles Guillemet` 签名的信件，声称为配合全球加密货币监管并升级交易签名防护，自 `October 15, 2025` 起将在 `Ledger Live` 强制启用 `Transaction Check®`；即使设备此前已收到或启用过该通知，仍须扫码完成“完整激活与同步”，否则将面临资产管理受限或 `Clear Signing` 不可用。
  3. **案例变体 3（“物流途中设备遭硬件植入篡改”欺诈信件，提及 2026 年 10 月 27 日）**：信件谎称受害者订单经过第三方分销渠道时被物理拦截，设备屏幕被植入可通过嵌入式蜂窝网络（`eSIM`）回传助记词的隐蔽后门，且声称该后门无法被软件检测、不修改安全元件（Secure Element）或 Ledger OS；由此施压用户在 `November 20th, 2026` 截止前扫码“迁移钱包”，否则资金可能被“协同波次洗劫”。
* **真实诱骗原话 / 界面文案**：

> **【强制钱包验证实体信件原话（变体 1，2025 年 4 月）】**
> * `"mandatory wallet validation"`（强制钱包验证）
> * `"Failure to complete this mandatory validation process may result in restricted access to your wallet and funds."`（未能完成此强制验证流程可能会导致您对钱包和资金的访问受限。）
>
> **【Transaction Check 诈骗信件原话（变体 2，2025 年 9 月）】**
> * `"Reminder: Transaction Check® will soon become a mandatory part of Ledger Live"`（提醒：Transaction Check® 即将成为 Ledger Live 的强制组成部分）
> * `"To avoid any disruption to your Ledger Live access, please scan the QR code with your mobile device and follow the instructions on our website to enable Transaction Check® by October 15, 2025."`（为避免您的 Ledger Live 访问中断，请在 2025 年 10 月 15 日前使用移动设备扫描二维码，并按照我们网站上的说明启用 Transaction Check®。）
> * `"What if the setup isn't completed by October 15, 2025? • Access to Ledger Live may be limited, delaying your ability to manage assets • Clear Signing may be unavailable or only partially supported • Incomplete setup may result in limited functionality with upcoming updates"`（如果未在 2025 年 10 月 15 日前完成设置会怎样？• 对 Ledger Live 的访问可能会受限，延误您管理资产 • Clear Signing 可能不可用或仅部分受支持 • 设置未完成可能导致后续更新中功能受限）
>
> **【设备篡改迁移诈骗信件原话（变体 3，2026 年）】**
> * `"ACTION REQUIRED: Your device may have been tampered with before delivery. Migrate your wallet by November 20th."`（需要采取行动：您的设备在交付前可能已被篡改。请在 11 月 20 日前迁移您的钱包。）
> * `"Affected devices were found to contain a covert implant connected to the device's display. The implant records the recovery phrase as it is shown on screen during initial setup and transmits it over an embedded cellular (eSIM) connection."`（经查受影响设备内部连接显示屏处存在隐蔽植入物。该植入物会在初始设置屏幕显示恢复助记词时记录内容，并通过嵌入式蜂窝网络（eSIM）连接回传。）
> * `"To avoid any unauthorized transactions with your Ledger Wallet, scan the QR code below with your mobile device. This QR code has been uniquely generated for you and is linked to your registered device."`（为避免您的 Ledger 钱包发生任何未经授权的交易，请使用移动设备扫描下方二维码。该二维码为您专属生成，并与您已注册的设备关联。）
> * `"What happens if migration is not completed by November 20th, 2026. • Your recovery phrase may already have been transmitted during setup. Your funds are at risk. • Affected wallets are being drained in coordinated waves, often weeks after setup, with no warning. • Funds can be moved at any time, without your device ever being touched."`（如果在 2026 年 11 月 20 日前未完成迁移会发生什么。• 您的恢复助记词可能在设置期间已被传输，资金处于危险之中。• 受影响钱包通常在设置数周后在无预警情况下被成批协同盗空。• 资金随时可能被转移，而无需触碰您的设备。）

![阶段 1 实景（报告原图）：仿冒 Ledger Security & Compliance 寄出的 Transaction Check 诈骗实体信件，附伪造 CTO 签名与诈骗二维码](../../../assets/report_screenshots/p2_cred/support-ledger-com-16c5ccdbd9_12d9a63a.png)

![阶段 1 实景（报告原图）：谎称设备交付前被植入 eSIM 后门的迁移钱包诈骗实体信件，附“Scan to migrate wallets”诈骗二维码](../../../assets/report_screenshots/p2_cred/support-ledger-com-16c5ccdbd9_f509101d.png)

#### 阶段 2：诱导手机扫描纸质二维码跨越邮件/PC 端安全拦截

* **行为序列与强迫交互**：
  1. 攻击者刻意绕开传统电子邮件安全网关（SEG）与反钓鱼检测，通过实体邮政信件触达受害者家庭或办公地址，降低数字安全警觉。
  2. 信件以专属绑定设备或“在完成迁移前先安全托管资产（store your assets securely）”为借口，引导受害者拿出智能手机摄像头扫描纸质二维码。
  3. 扫描后手机浏览器直接打开高度仿冒 Ledger 官方品牌视觉的钓鱼站点，避开了 PC 端浏览器常见反钓鱼插件或企业邮件防护的拦截。
* **真实诱骗原话 / 界面文案**：

> **【二维码区域诱导标注原话】**
> * `"Scan to activate Transaction Check®"`（扫码以激活 Transaction Check®）
> * `"Scan to migrate wallets"`（扫码以迁移钱包）

#### 阶段 3：高仿网页诱导输入 24 词秘密恢复助记词

* **行为序列与强迫交互**：
  1. 受害者进入二维码指向的高仿 Ledger 钓鱼网页后，页面沿用“安全验证”、“启用 Transaction Check”或“钱包紧急迁移”的紧迫语境继续施压。
  2. 钓鱼表单直接提示并要求受害者逐词输入其离线保管的 24 词秘密恢复助记词（Secret Recovery Phrase），借口以此完成“账户验证”、“设备同步”或“资产保护迁移”。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 官方支持文档指出，高仿钓鱼站点会以“验证账户（verify your account）”或“迁移钱包（migrate your wallet）”为由向用户持续施压，要求其在网页表单中填写秘密恢复助记词（Secret Recovery Phrase）。

#### 阶段 4：助记词回传与远程盗空加密资产

* **行为序列与强迫交互**：
  1. 一旦受害者在钓鱼网页中提交 24 词恢复助记词，攻击者后台即刻截获完整助记词明文。
  2. 攻击者无需接触受害者的实体 Ledger 硬件设备或获取 PIN 码，即可在任意外部钱包客户端中直接导入该助记词，完成私钥控制权接管并迅速转空钱包内的全部数字资产。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Ledger Support: Physical Mail Phishing Scam](https://support.ledger.com/article/physical-mail-phishing-scam)
  * [The Block: Ledger Confirms Physical Scam Letters Requesting Seed Phrase](https://www.theblock.co/news/ecosystems/2025-04-30-ledger-confirms-physical-scam-letters-requesting-seed-phrase-352479)
