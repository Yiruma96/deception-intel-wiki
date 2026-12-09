# [事件] 丹麦通报假冒税务局Skattestyrelsen诱导批准MitID案

* **攻击类型**：高危权限诱导 / 国家数字身份（MitID）授权钓鱼与仿冒政务退税诈骗
* **活跃时间与地区**：2024 年 3 月至 2026 年 10 月持续多波次通报 · 丹麦 · 针对丹麦个人公民及企业广泛群发仿冒邮件、短信、伪造来电及 MobilePay 收款请求（原文未披露具体发案数及损失金额）。
* **涉事软件与样本**：冒用丹麦税务管理局（Skatteforvaltningen）及下属 Skattestyrelsen（税务局）、Gældsstyrelsen（债务局）、「skat.dk」「SKAT」名义，另冒充「SKTST/Skattekontoen」「SKAT Skattekonto」发送 MobilePay 收费请求，以及冒充银行或 MitID Support 实施电话诈骗；攻击目标为丹麦国家数字身份应用 MitID（用户 ID、动态码、二维码及 App 滑动批准权限）与受害者银行卡/网银账户；攻击者采用伪造发件人与非官方仿冒站点（原文未披露具体钓鱼域名或样本哈希）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒税务退税、欠费催缴与身份风控多渠道触达

* **行为序列与强迫交互**：
  1. **仿冒退税邮件与短信**：攻击者伪造「Skatteforvaltningen」「Skattestyrelsen」「Gældsstyrelsen」或「skat.dk」等发件人名义，向民众和企业群发退税待领通知，刻意编造具体退税金额、案件编号及 3 天失效倒计时，催促点击链接核验资料。
  2. **仿冒企业注销威胁邮件**：向丹麦企业发送钓鱼邮件，谎称不缴纳费用将被取消注册登记（afregistrering）。
  3. **伪造来电显示语音诈骗**：篡改主叫号码使其酷似丹麦税务局官方电话，以英语人工或语音机器人致电指控受害者涉嫌逃税/税务欺诈，或以丹麦语谎称有退税款待发放，诱使其透露信息；另有冒充银行或 MitID Support 致电制造账户即将被封或被盗用的紧迫感。
  4. **假冒税务账户 MobilePay 催款**：以「SKTST/Skattekontoen」或「SKAT Skattekonto」名义直接向受害者推送 MobilePay 付款请求。
* **真实诱骗原话 / 界面文案**：

> **【仿冒丹麦税务局退税钓鱼邮件原话（2026 年 10 月样本）】**
> * 主题：`"Din skattetilbagebetaling er klar"`（您的退税已准备就绪）
> * 抬头与金额：`"Skatteforvaltningen / ЅΚАТ · Udbеtаlіng | 2.018,75 DΚΚ"`（税务管理局 / SKAT · 发放 | 2,018.75 丹麦克朗）
> * 正文：`"Dit skattebeløb er nu klar til udbetaling. Sagsbehandlingen er afsluttet – verificér dine data, så beløbet kan sendes videre til dig."`（您的税款现已准备好发放。案件处理已完成——请核验您的资料，以便将款项发送给您。）
> * 案件状态与紧迫倒计时：`"Sagsnummer: TAX-77S44R19 / Status: Afventer supplerende oplysninger"`（案件编号：TAX-77S44R19 / 状态：等待补充资料）；`"Din tilbagebetaling er nu endeligt fastsat. For at beløbet kan blive udbetalt, skal du kontrollere og supplere dine oplysninger. Tidsfrist: Din udbetaling bortfalder om 3 dage. Indsend din anmodning hurtigst muligt, så den ikke annulleres."`（您的退税金额现已最终确定。为使款项能够发放，您必须核对并补充您的信息。截止期限：您的款项将在 3 天后失效。请尽快提交申请以免被取消。）
> * 引导按钮：`"Modtag din udbetaling"`（领取您的退税款）
>
> **【原文转述话术】**
> * 冒充 MitID Support 或银行来电/短信时，催促受害者必须立刻配合操作，以防其 MitID 账户被冻结封锁或遭他人滥用。
> * 2024 年 6 月起的假冒税务局英文语音/机器人来电中，指控受害者涉嫌税务欺诈或逃税，要求其立即按提示输入个人信息；早期假冒税务局退款来电则谎称受害者有超额税款可退，只需提供银行账号与 MitID 信息即可转账。
> * 针对丹麦企业的钓鱼邮件威胁称，若不立即支付指定费用，企业将被强制注销登记。

#### 阶段 2：引流至高仿税务网页并套取身份与支付信息

* **行为序列与强迫交互**：
  1. 受害者点击邮件或短信中的链接后，被跳转至外观高度仿冒 `skat.dk` 但实际域名并非丹麦税务系统官方域名的钓鱼网页（部分存在细微拼写错误，部分则使用无语法错误的丹麦语）。
  2. 钓鱼页面以「补充核对收款信息」为借口，引导受害者输入个人身份资料、银行账号、支付卡信息以及 MitID 用户 ID。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面原话。

#### 阶段 3：诱导泄露 MitID 认证要素或盲目批准高危授权

* **行为序列与强迫交互**：
  1. 在电话或钓鱼交互中，攻击者诱导受害者直接交出 MitID 用户 ID、动态验证码、硬件读码器信息，或通过截屏、屏幕共享方式发送 MitID 登录二维码。
  2. 攻击者利用截获的 MitID 用户 ID 同步在后台发起受害者网银登录或支付授权请求，借「核验退税/解除风控」语境诱导受害者在手机 MitID App 中未仔细核对交易说明即滑动批准非本人发起的高危操作。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：数字身份接管与账户资金盗刷

* **行为序列与强迫交互**：
  1. 一旦获得 MitID 访问权限或受害者误批授权请求，攻击者即可全面冒充受害者数字身份登录网银、审批交易并转走资金。
  2. 对于在钓鱼页提交银行卡信息或误批 MobilePay 收费请求的受害者，攻击者直接对其银行账户实施未授权扣款收割。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Phishing and fraud with MitID - MitID](https://www.mitid.dk/en-gb/security/phishing)
  * [Forsøg på svindel: Sådan spotter du falske mails og sms'er - Skattestyrelsen](https://skat.dk/sikkerhed/pas-paa-falske-mails-og-identitetstyveri/saadan-spotter-du-falske-mails-og-smser)
