# [事件] 假冒医院患者门户MyChart未读检验报告与账单钓鱼页窃取账户凭据与信用卡案

* **攻击类型**：凭据与支付表单诱导（Credential Phishing）结合恶意命令/程序诱导（ClickFix / 假下载）· 假冒医院患者门户 MyChart 发送未读化验报告与免费医疗包邮件/短信窃取登录凭据、信用卡信息并植入恶意软件
* **活跃时间与地区**：2026年夏季 – 2026年9月（官方警示中引用 FTC 统计称 2025年消费者因冒充类诈骗共损失35亿美元，近乎2020年报告损失的三倍） · 美国（波及加州大学戴维斯分校健康中心 UC Davis Health 及全美多家使用 Epic MyChart 患者门户的医疗机构）
* **涉事软件与样本**：仿冒 Epic Systems Corp. 旗下患者门户 `MyChart`；伪造邮件发件人显示名称 `"MyChartTeams"` / `"MyChart Team"`、发件地址混入 `MyChart` 拼写变体；仿冒签名机构 `"MyChart Health Network"`（虚构位于威斯康星州维罗纳 Verona, Wisconsin 的不实公司与地址）；链接文本伪装为 `mychart.org` 但实际指向外部恶意域名（官方合法域名仅含 `MyChart.com`、`MyChart.org`、`Epic.com`、`EpicHosted.com` 及通知域名 `mchrt.org`、`mchrt.io`）（原文未披露具体钓鱼域名或恶意程序哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（伪造检验报告通知与免费医保急救包邮件/短信）

* **行为序列与强迫交互**：
  1. 攻击者盗用 `MyChart` 品牌名称与官方徽标，通过电子邮件、短信（SMS）和电话向医疗机构患者群发高度仿真的诈骗通知，发件人栏常显示为 `"MyChartTeams"` 或在发件地址中包含 `MyChart` 拼写变体，邮件正文常整段嵌入高仿官方徽标的图片。
  2. 攻击呈现两条主要诱饵分支：
     - **变体 A（假检验报告/账户异常）**：发送 `"results are ready"`（检验结果已就绪）邮件，或威胁账户将被暂停（account suspension），附带看似指向 `mychart.org` 的登录按钮（实际链接指向诈骗网站）。
     - **变体 B（假免费医疗包/奖品）**：发送 `"you've been selected"` 邮件或短信，声称用户获得领取全新 `"2026 Medicare Health Kit"` / 医用级急救包的独家机会，并附带调查问卷链接，底部小字虚构署名 `"MyChart Health Network"`（地址伪造在 Verona, Wisconsin）。
* **真实诱骗原话 / 界面文案**：

> **【变体 A：假检验报告通知邮件文案】**
> * `"results are ready"`（“检验结果已就绪”）
>
> **【变体 B：免费医疗急救包诱饵文案】**
> * `"you've been selected"`（“您已被选中”）
> * `"unique opportunity to receive a completely new Medicare Kit!"`（“获得全新医保急救包的独家机会！”）
> * `"first-aid and medical-grade preparation kit"`（“急救与医用级准备包”）
> * `"2026 Medicare Health Kit"`（“2026 医保健康包”）
> * 小字虚假落款：`"MyChart Health Network"`（虚构威斯康星州维罗纳地址）
>
> **【原文转述话术（邮件与短信诱导）】**
> * 诈骗邮件与短信利用 MyChart 名称和徽标制造紧急感或威胁暂停账户，要求患者点击链接验证、更新账户或领取退款/奖品，表面显示 `mychart.org` 的链接在悬停时实际指向其他恶意网址。

#### 阶段 2：诱导进入与访问像素级克隆门户/倒计时问卷页

* **行为序列与强迫交互**：
  1. **变体 A（克隆登录页）**：患者点击邮件或短信按钮后，跳转至与真实 MyChart 几乎完全一致的高仿登录网页（网址存在细微拼写错误或多余单词），诱导患者输入 MyChart 门户账号与密码。
  2. **变体 B（紧迫感倒计时问卷页）**：用户点击后进入带有倒计时器（countdown clock）的虚假调查页面，页面显示 `"5 remaining"`（仅剩 5 份）与 `"reserved for you"`（已为您保留）等每次加载都会自动刷新的虚假稀缺提示，持续催促用户快速完成填写。
* **真实诱骗原话 / 界面文案**：

> **【变体 B：倒计时调查页面稀缺性催促文案】**
> * `"5 remaining"`（“仅剩 5 份”）
> * `"reserved for you"`（“已为您保留”）
> * `"You 'win'"`（“您‘中奖’了”）

#### 阶段 3：端内强迫交互（假危急弹窗、ClickFix 按键执行、运费支付表单）

* **行为序列与强迫交互**：
  1. **变体 A 分支 1（假危急检验弹窗 + ClickFix 恶意命令诱导）**：患者在高仿登录页交互后，页面接连弹出骇人的虚假检验结果弹窗，声称其血液检查需要立即处理；随后弹出 `"prove you're human"`（证明您是人类）验证框，指示受害者在电脑键盘上依次按下 `Windows+R`，再按 `Ctrl+V`，然后按 `Enter` 执行剪贴板命令，从而向计算机植入恶意软件。
  2. **变体 A 分支 2（假下载“解锁”报告）**：另一变体则在弹窗中鼓励患者点击按钮下载一个程序以“解锁”查看检验报告，并诱导其点击绕过系统安全警告，最终在本地电脑安装恶意软件。
  3. **变体 B（运费切换陷阱与个人信息/信用卡表单）**：问卷结束后页面告知用户已“中奖”免费急救包，但随即要求“仅需支付运费”（`"just cover shipping"`），引导进入挂有挂锁或 `"secure"` 安全徽章的表单，依次套取姓名地址等个人详情以及信用卡/银行卡支付信息。
* **真实诱骗原话 / 界面文案**：

> **【变体 A：假危急结果与人机验证/下载诱导文案】**
> * 弹窗警告转述：弹窗声称患者的血液检查结果需要立即引起注意（`"your blood work needs attention right now"`）。
> * 假人机验证挑战：`"prove you're human"`（“证明您是人类”），指示用户依次按下 `Windows+R`、`Ctrl+V`、`Enter`。
> * 假解锁按钮：下载程序以 `"unlock"`（“解锁”）检验报告，并提示点击绕过安全警告。
>
> **【变体 B：支付与安全伪装文案】**
> * `"pay shipping"` / `"just cover shipping"`（“支付运费” / “仅需承担运费”）
> * 表单伪装标识：`"secure"`（“安全”徽章及浏览器挂锁图标）

#### 阶段 4：窃密、恶意软件植入与盗刷收割

* **行为序列与强迫交互**：
  1. 变体 A 窃取患者提交的 MyChart 账号密码与验证码，获取或试图接管电子病历账户；同时通过 `Windows+R` 执行剪贴板指令或诱导下载安装程序，将恶意软件直接植入受害者电脑。
  2. 变体 B 无论受害者最终是否点击支付，诈骗后台均会截留其在表单中输入的所有个人详细信息，一旦输入信用卡或银行卡数据即用于盗刷，所谓的“免费医疗包”永不发货。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Staying Safe from Scams and Fraud - MyChart Help](https://www.mychart.org/l/en-us/help/staying-safe-from-scams-and-fraud)
  * [Warning for MyChart users: New scam impersonates the patient portal - UC Davis Health](https://health.ucdavis.edu/news/headlines/warning-for-mychart-users-new-scam-impersonates-the-patient-portal/2026/09)
