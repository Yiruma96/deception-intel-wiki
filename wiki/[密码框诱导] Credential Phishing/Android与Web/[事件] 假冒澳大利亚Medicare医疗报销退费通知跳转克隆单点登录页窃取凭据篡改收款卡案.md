# [事件] 假冒澳大利亚Medicare医疗报销退费通知跳转克隆单点登录页窃取凭据篡改收款卡案

* **攻击类型**：凭据钓鱼与政务账户接管（SMS/Email/电话仿冒医疗报销及税务退费通知 + 诱导跳转克隆 `myGov` / Medicare 公共服务单点登录页窃取账号密码与一次性验证码并实施欺诈）
* **活跃时间与地区**：2023年9月–2024年2月（Services Australia 陆续收录 Medicare 钓鱼短信及邮件样本）、2026年6月（Scamwatch 与 ATO 联合发布 2026 报税季 `myGov` 仿冒预警） · 澳大利亚全境（Scamwatch 指出全体澳大利亚居民均处于风险之中，包括无需提交报税表的人群） · 定量指标：原文未披露具体发案数量与损失金额
* **涉事软件与样本**：仿冒澳大利亚联邦服务署（Services Australia / Medicare）、澳大利亚税务局（ATO）及澳大利亚政府统一身份平台 `myGov` · 伪装特征为滥用官方徽标（logos）、品牌标识与公文用语，发件人邮箱域名不以 `.gov.au` 结尾 · 诱骗载体包括诈骗短信（SMS）、仿冒电子邮件、诱导回拨的电话号码、二维码（QR code）、恶意附件及高仿 `myGov` / Medicare 在线账户登录网页 · 窃取目标为 `myGov` 登录凭据、密码、一次性动态验证码（one-time codes）、银行账号、信用卡信息及个人身份资料（原文未披露具体钓鱼域名、包名或样本哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借医疗补贴、医保卡过期或报税季名义群发钓鱼通告

* **行为序列与强迫交互**：
  1. **Medicare 医疗报销与卡证异常诱骗（Services Australia 披露）**：攻击者向目标群体发送短信或电子邮件，谎称受害者名下有一笔未领取的款项或医疗退费（unclaimed payment or rebate）、Medicare 服务已被冻结/停止/暂停、Medicare 账户需要更新、Medicare 卡已过期，或 Medicare 保险信息缺失，制造紧迫感促使受害者立即响应。
  2. **ATO 与 `myGov` 报税季仿冒诱骗（Scamwatch 2026年6月26日 披露）**：临近 2026 年报税季，诈骗分子通过拨打电话、发送虚假电子邮件、短信或即时消息，使用官方徽标、品牌样式与话术制造紧急情况，诱导受害者点击外链、下载有害附件或回拨直连诈骗分子的电话号码；发件人地址通常与政府机构不符且不以 `.gov.au` 结尾。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（Services Australia 披露的 Medicare 短信/邮件核心说辞）】**
> * `"you have an unclaimed payment or rebate"`（你有一笔未领取的款项或退费）
> * `"your Medicare service has been frozen, stopped or suspended"`（你的 Medicare 服务已被冻结、停止或暂停）
> * `"your Medicare account needs to be updated"`（你的 Medicare 账户需要更新）
> * `"your Medicare card has expired"`（你的 Medicare 卡已过期）
> * `"your Medicare insurance information is missing"`（你的 Medicare 保险信息缺失）
> * 短信或邮件中还要求受害者点击链接更新个人资料（`"click on a link and update your details"`）、将 URL 复制粘贴至 Google 搜索框打开（`"copy the URL into Google"`）或扫描二维码（`"scan a QR code"`）。
>
> **【原文转述话术（Scamwatch 披露的 ATO / myGov 仿冒话术）】**
> * 冒充 ATO 或 `myGov` 发送带有紧迫感的通知，催促收件人点击链接登录 `myGov` 账户、下载邮件附件，或回拨消息中所附的电话号码。

#### 阶段 2：规避链接检测并引导进入高仿 `myGov` / Medicare 克隆页面

* **行为序列与强迫交互**：
  1. **抗检测导流操作**：为绕过短信/邮件链接拦截或降低用户对陌生短链的警惕，部分 Medicare 钓鱼文案不仅提供直接超链接，还要求受害者手动将文本 URL 复制到 Google 搜索框打开，或通过手机扫描邮件/页面中的二维码访问克隆站点。
  2. **高仿政务网站与官方视觉复刻**：受害者跳转后进入攻击者搭建的假冒网站，页面高仿 `myGov` 或 Medicare 在线门户的外观、官方徽标、品牌配色与行文风格，使受害者误以为正在访问真实政府服务平台。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 诱导用户通过复制指定 URL 至 Google、扫描二维码或点击邮件内链接的方式打开高仿 `myGov` / Medicare 登录界面。

#### 阶段 3：克隆单点登录框窃取凭据、一次性验证码与银行卡资料

* **行为序列与强迫交互**：
  1. **政务单点登录凭据与动态口令截取**：在克隆的 `myGov` 或 Medicare 登录页与“资料更新/退费申领”表单中，攻击者要求受害者输入 `myGov` 登录账号、密码以及一次性动态验证码（one-time codes）。
  2. **金融支付与身份信息同步收集**：部分变体还在所谓“更新账户”或“领取 Medicare 权益/退费”流程中，要求受害者提交银行账号、信用卡信息，甚至要求支付费用以获取 Medicare 医疗权益。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 高仿页面以更新 Medicare 资料、登录 Medicare 在线账户领取退费或完成 `myGov` 账户验证为由，要求用户输入 `myGov` 登录凭据、密码、一次性动态验证码、银行账号及信用卡信息，或要求先付款以获取所谓 Medicare 权益。

#### 阶段 4：接管账户并冒用被害人名义实施欺诈与退费盗领

* **行为序列与强迫交互**：
  1. **凭据接管与账户欺诈**：Scamwatch 指出，诈骗分子获取受害者包括 `myGov` 登录信息在内的个人敏感资料后，可直接使用这些被盗凭据与个人资料以受害者名义实施欺诈（commit fraud in your name），并在受影响的 ATO / `myGov` 关联政府账户中实施未授权操作（如篡改退费收款账户及盗领补贴/退费等）。
  2. **二次银行卡盗刷**：对于在钓鱼页面提交了银行账号与信用卡信息的受害者，攻击者同步窃取其金融账户资金。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Medicare phishing scams - Services Australia](https://www.servicesaustralia.gov.au/medicare-phishing-scams?context=60271)
  * [Australian Taxation Office and myGov impersonation scams - Scamwatch](https://www.scamwatch.gov.au/about-us/news-and-alerts/australian-taxation-office-ato-and-mygov-impersonation-scams)
