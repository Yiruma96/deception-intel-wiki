# [事件] 比利时Safeonweb通报假冒itsme数字身份更新与MyMinfin退税钓鱼诱导签名盗刷案

* **攻击类型**：凭据钓鱼与二维码钓鱼（Quishing） / 仿冒国家数字身份认证（`itsme®`）及联邦财政部政务退税门户（`SPF Finances` / `MyMinfin`）诱导填报银行凭据与批准非本人发起的数字签名
* **活跃时间与地区**：2026年7月通报（`SPF Finances` 退税二维码钓鱼通报日期为 2026年7月10日；`itsme®` 钓鱼同步列入 Safeonweb 预警） · 比利时（面向全境公众发布国家级反钓鱼预警；退税钓鱼邮件以超过 300 欧元的虚假退税款作为核心诱饵）
* **涉事软件与样本**：
  * **被仿冒应用与政务门户**：`itsme®`（比利时国家数字身份应用）、`SPF Finances` / `FPS Finance`（比利时联邦财政部）、`MyMinfin`（在线税务门户）、`My eBox`（官方电子信箱）
  * **钓鱼载体与欺诈界面**：内含 `itsme` 名称与官方 Logo 及诱导按钮/链接的钓鱼邮件；内嵌 `QR` 二维码的仿冒 `SPF Finances` 退税通知邮件；使用非官方域名（URL）的高仿 `itsme®` 与 `FPS Finance` 门户网页
  * **目标凭据与授权介质**：个人身份资料、银行账户/银行卡信息、银行卡 `PIN` 码、`Digipass` 响应码（response code）、`itsme®` 应用内数字签名与操作批准授权
  * **哈希与域名前缀**：官方预警页面未公布具体涉案钓鱼域名、发件邮箱样本及二进制样本哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（伪装官方邮件与 QR 二维码投递）

* **行为序列与强迫交互**：
  1. **变体 A（仿冒 `itsme®` 邮件引流）**：攻击者使用含有 `itsme` 名称与品牌 Logo 的发件人外观及伪造或看似熟悉的发件信息，向比利时用户批量投递钓鱼邮件，以账户存在异常或待处理利益为由制造紧迫感，在邮件正文中嵌入诱导点击的按钮或超链接。
  2. **变体 B（仿冒 `SPF Finances` 退税二维码钓鱼 / Quishing）**：2026年7月期间，攻击者冒充比利时联邦财政部（`SPF Finances`），使用带有细微拼写差异、额外字母或异常字符的仿冒发件人邮箱群发“退税通知”邮件，宣称收件人有一笔超过 300 欧元的待领取退税，并在邮件中放置一枚 `QR` 二维码，要求收件人扫码确认银行信息。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 仿冒 `itsme®` 钓鱼邮件话术（Safeonweb 英文原文转述）：`Some messages claim that your account will be blocked unless you confirm your details quickly. Others promise a refund or claim that your information is incomplete.`（部分邮件声称，除非您迅速确认信息，否则您的账户将被封锁；另有邮件承诺提供退款，或声称您的个人资料不完整。）
> * 仿冒 `itsme®` 邮件施压话术（Safeonweb 英文原文转述）：`Threats that your account will be restricted within 48 hours or that you will lose certain benefits`（威胁称您的账户将在 48 小时内受到限制，或您将丧失特定权益。）
> * 仿冒 `SPF Finances` 退税邮件话术（Safeonweb 英文原文转述）：`sending an email announcing a supposed refund of over €300. The message asks you to scan a QR code to confirm your bank details.`（发送邮件宣布所谓超过 300 欧元的退税款项，并要求收件人扫描二维码以确认银行账户信息。）

#### 阶段 2：诱导跳转与进入高仿政务/身份门户网页

* **行为序列与强迫交互**：
  1. 在 `itsme®` 钓鱼变体中，受害者在“48 小时内限制账户”或“丧失权益”的心理压力下，点击邮件中的按钮或链接，被引导至仿冒 `itsme®` 的欺诈网站。
  2. 在 `SPF Finances` 退税钓鱼变体中，受害者使用手机扫描邮件内的 `QR` 二维码（Quishing 绕过部分邮件网关对文本超链接的检测），跳转至外观高度模仿比利时联邦财政部门户（`FPS Finance` / `MyMinfin`）但实际 URL 并非官方域名的钓鱼网页。
* **真实诱骗原话 / 界面文案**：原文未披露高仿门户跳转过渡页的具体逐字界面文案。

#### 阶段 3：高仿页面凭据采集与端内数字签名诱导

* **行为序列与强迫交互**：
  1. 进入高仿 `FPS Finance` 退税门户或仿冒 `itsme®` 核验网页后，页面以“验证身份”“补全资料”或“确认接收超过 300 欧元退税款”为名，诱导受害者依次填写个人敏感信息、银行账户/银行卡详细信息、银行卡 `PIN` 码，乃至硬件令牌 `Digipass` 生成的响应码（response code）。
  2. 在 `itsme®` 钓鱼交互路径中，攻击者进一步诱导受害者打开手机端正版 `itsme®` 应用，对非受害者本人主动发起的 `itsme®` 认证或交易操作点击“批准（approve）”签名。
* **真实诱骗原话 / 界面文案**：原文未披露钓鱼表单字段名称及 `itsme®` 授权确认弹窗场景下施害方同步话术的逐字原文。

#### 阶段 4：凭据窃取、非授权签名确认与账户盗刷

* **行为序列与强迫交互**：
  1. 钓鱼页面后台完整截获受害者提交的个人身份资料、银行卡信息、`PIN` 码及 `Digipass` 响应码。
  2. 一旦受害者提交上述银行凭据或在手机端 `itsme®` 中误批准非本人发起的签名操作，攻击者即可利用窃取的认证凭据或已获授权的会话实施网银登录及未经授权的资金划转，造成受害者资金被盗。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Safeonweb: Beware of fake emails impersonating itsme](https://safeonweb.be/en/news/beware-fake-emails-impersonating-itsmer)
  * [Safeonweb: Warning fake refund from the SPF Finances do not scan the QR code](https://safeonweb.be/en/news/warning-fake-refund-spf-finances-do-not-scan-qr-code)
