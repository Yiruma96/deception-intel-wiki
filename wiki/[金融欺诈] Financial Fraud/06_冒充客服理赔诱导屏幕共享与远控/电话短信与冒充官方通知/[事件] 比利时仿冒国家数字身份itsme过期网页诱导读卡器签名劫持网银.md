# [事件] 比利时仿冒国家数字身份itsme过期网页诱导读卡器签名劫持网银

* **攻击类型**：凭据钓鱼与语音社工复合诱导（Smishing / Email Phishing + Vishing） / 仿冒银行与国家数字身份（`itsme®`）网页套取银行卡信息，并假借银行客服致电诱导使用读卡器或 `itsme®` 数字签名劫持网银账户
* **活跃时间与地区**：2026年12月前后活跃通报（Safeonweb 荷兰语 `itsme®` 钓鱼通报记录时间为 `2026-12-07`） · 比利时（Safeonweb 国家级预警，针对比利时 `ING` 银行客户与 `itsme®` 用户）
* **涉事软件与样本**：
  * **被仿冒银行与身份平台**：`ING`（比利时主要商业银行之一）、`itsme®`（比利时国家数字身份应用）
  * **诱饵与欺诈载体**：冒充 `ING` 银行发送的“设备同步”欺诈短信（SMS）；使用 `itsme` 名称与官方 Logo 的钓鱼邮件；制作精良的高仿 `itsme` 认证网页（`fake website mimicking the itsme page`）
  * **窃取凭据与签名介质**：个人身份资料、手机号码（`phone number`）、信用卡详细信息（`credit card details`）、银行实体读卡器（`card reader`）签名码、`itsme®` 数字签名授权
  * **哈希与域名前缀**：官方预警页面未公布具体涉案域名、发件地址及二进制样本哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（仿冒 ING 银行短信与 itsme® 钓鱼邮件双路投递）

* **行为序列与强迫交互**：
  1. **变体 A（仿冒 `ING` 银行短信引流）**：攻击者向比利时居民群发伪装来自 `ING` 银行的手机短信，声称需要用户点击短信中的链接以完成“设备同步（sync your device）”。
  2. **变体 B（仿冒 `itsme®` 邮件引流）**：攻击者同步投放带有 `itsme` 名称与品牌 Logo 的钓鱼邮件，谎称收件人账户若不快速确认信息将被封锁、48 小时内受限、资料不完整或可领取一笔退款，通过邮件内按钮或链接诱导跳转。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 仿冒 `ING` 银行短信话术（Safeonweb 英文原文转述）：`text messages circulating that appear to be from ING asking you to sync your device by clicking on a link.`（冒充 ING 银行发出的短信，要求收件人点击链接以同步设备。）
> * 仿冒 `itsme®` 钓鱼邮件话术（Safeonweb 荷兰语原文转述）：`In sommige berichten staat dat je account geblokkeerd wordt als je je gegevens niet snel bevestigt. Andere beloven een terugbetaling of zeggen dat je gegevens onvolledig zijn.`（部分邮件声称若您不尽快确认个人资料，您的账户将被封锁；另有邮件承诺提供退款或声称您的资料不完整。）
> * 仿冒 `itsme®` 邮件限期施压话术（Safeonweb 荷兰语原文转述）：`Een dreiging dat je account binnen 48 uur beperkt wordt of dat je voordelen verliest`（威胁称您的账户将在 48 小时内受到限制，或您将丧失相应权益。）

#### 阶段 2：诱导进入高仿 itsme® 钓鱼网页并套取银行卡及手机信息

* **行为序列与强迫交互**：
  1. 受害者点击短信或邮件中的超链接后，浏览器打开一个制作高度逼真、外观模仿 `itsme` 官方页面的钓鱼网站（`a very well-crafted fake website mimicking the itsme page`）。
  2. 该高仿页面以身份校验或设备同步为借口，要求受害者填写个人资料，明确采集受害者的手机号码（`phone number`）以及信用卡详细信息（`credit card details`）。
* **真实诱骗原话 / 界面文案**：原文未披露高仿 `itsme` 钓鱼网页的具体逐字界面提示文案，仅明确页面索取个人资料、手机号码与信用卡信息。

#### 阶段 3：假冒银行客服精准回拨与读卡器 / itsme® 签名诱导

* **行为序列与强迫交互**：
  1. 受害者在钓鱼网页提交手机号码与信用卡信息后，攻击者立即根据采集到的电话回拨受害者，冒充银行工作人员（`a scammer posing as a bank employee`）进行语音社工欺诈（Vishing）。
  2. 假冒银行客服向受害者谎称“检测到您的银行卡存在欺诈交易（fraud has been detected on your card）”，声称主动致电是为了协助受害者处理并“帮您取消这些交易”。
  3. 为完成所谓的“取消欺诈交易”操作，假冒客服诱导受害者使用银行实体读卡器（`card reader`）或手机端 `itsme®` 应用对发来的请求进行数字签名确认。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 假冒银行客服语音话术（Safeonweb 英文原文转述）：`He or she allegedly contacts you because fraud has been detected on your card and to help you. The bank employee/scammer will cancel the transaction for you and ask you to sign them digitally (using your card reader or itsme).`（对方声称因检测到您的银行卡存在欺诈交易而致电提供协助，宣称将为您取消相关交易，并要求您使用读卡器或 `itsme` 进行数字签名确认。）

#### 阶段 4：获取授权签名、接管网银账户与资金盗转

* **行为序列与强迫交互**：
  1. 受害者误信“取消欺诈交易”的说辞，按照假客服指令使用实体读卡器或 `itsme®` 应用完成数字签名。
  2. 实际上，受害者签署的并非“取消交易”指令，而是攻击者在后台发起的网银认证或转账授权请求；完成签名后，攻击者直接获得受害者银行账户的访问控制权（`giving the scammer access to your account`），随即实施账户劫持与资金盗转。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Opgelet voor valse e-mails in naam van itsme® - Safeonweb](https://safeonweb.be/nl/actueel/opgelet-voor-valse-e-mails-naam-van-itsmer)
  * [Fake text message appearing to be from bank - Safeonweb](https://safeonweb.be/en/news/fake-text-message-appearing-be-bank)
