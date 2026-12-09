# [事件] 新西兰国家网安中心通报假冒交通局NZTA牌照续期与税务局IRD退税高仿支付表单盗刷案

* **攻击类型**：金融欺诈 · 仿冒政务门户（NZTA 车辆牌照续期与 IRD 报税退税）钓鱼表单与双因素认证（2FA）凭据窃取
* **活跃时间与地区**：2020 年披露样例并持续演变至 2026 年 3 月报税季高发（2026 年 3 月 27 日新西兰国家网络安全中心 NCSC Own Your Online 联合新西兰税务局 IRD 发布专项预警） · 新西兰 · 面向全国车主及报税季个人与企业纳税人广谱投放（原文未披露具体发案数及单案损失统计）
* **涉事软件与样本**：假冒政府机构品牌 `NZ Transport Agency Waka Kotahi`（新西兰交通局，NZTA）与 `Inland Revenue`（新西兰税务局，IRD / `myIR`）；已知观测钓鱼发件人 `NZ Transport Agency <no.reply@nzta.co.nz>`（仿冒官方 `@nzta.govt.nz` 域名）、钓鱼跳转域名 `http://transact-nzta.dnsdojo.com?https://transact.nzta.govt.nz/transactions/renewvehiclelicence/entry=`（利用 `dnsdojo.com` 子域名并在查询参数拼接官方网址掩护）；钓鱼载体涵盖欺诈电子邮件、短信（非四位官方短码的普通手机号或境外号码）、仿冒官方商标与头像的虚假社交媒体账号（Facebook/LinkedIn 等）及高仿在线缴费/退税申领网页表单

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借车牌续期（Rego）与报税季退税热点广谱投递仿冒政务诱饵

* **行为序列与强迫交互**：
  1. **NZTA 车辆牌照续期（Rego）支线**：攻击者向车主群发高度仿冒新西兰交通局（NZTA）官方视觉风格的电子邮件，伪造显示名称 `NZ Transport Agency` 及近似发件邮箱 `<no.reply@nzta.co.nz>`（非官方 `@nzta.govt.nz`），主题直指车辆牌照（rego）即将到期需立即续费。邮件正文中故意缺失具体车辆品牌、车牌号或实际到期日等个性化核验字段，仅以笼统的 `"Your VEHICLE's licence"` 与明确费用数字（如 `"$103.79 for 12 months"`）制造例行续费错觉。
  2. **IRD 2026 报税季退税支线**：临近新西兰财政年度末（2026 年 3 月底），攻击者借民众等待所得税评估（income tax assessments）与年终退税的时机，通过钓鱼邮件、短信（使用非官方四位短码的普通手机或境外号码）以及在社交媒体上冒用 IRD 品牌 Logo 或虚假个人主页发布关于所得税评估、雇主商业研讨会、加密资产（cryptoassets）及房产交易税务等主题帖文，诱导纳税人点击链接、打开附件或回拨指定电话，企图套取个人资料、`myIR` 账户控制权及银行资金。
* **真实诱骗原话 / 界面文案**：

> **【NZTA 牌照续期钓鱼邮件样例原文（源自 NZTA 官方公示截图）】**
> * 发件人与主题：`NZ Transport Agency <no.reply@nzta.co.nz>` — `"It's time to renew your vehicle's licence (rego)"`（新西兰交通局：您的车辆牌照（rego）续期时间已到）
> * 正文关键诱骗字段：`"Hi there, Your VEHICLE's licence (re... The vehicle must have a curre... fitness before you can renew. Check your WoF/CoF expiry date. It costs $103.79 for 12 months if you renew online."`（您好，您的车辆牌照……续期前车辆须具备有效的车辆安全检验（WoF/CoF）……在线续期 12 个月费用为 103.79 美元/新元。）
> * 交互按钮与辅助链接：`"Renew now"`（立即续期）、`"put it on hold instead."`（改为申请牌照暂挂）、`"Check the full reminder attached to see: how the fees are made up / other licence periods and costs / more details about your vehicle."`（查看随附完整提醒以了解费用构成、其他续期时长及车辆详情）
>
> **【原文转述话术（NZTA 与 NCSC 报税季预警）】**
> * 钓鱼邮件通知车主其车辆牌照（rego）已经到期需要在线续费，并附上按钮或链接引导前往虚假网站（`"an email saying your rego is due. It includes a button or link for you to renew online, which takes you to a fake website"`）。
> * 冒充 IRD 的邮件、短信及高仿社媒账号伪造官方沟通口吻，诱骗受害者点击附带的 `myIR` 登录链接或承诺退税金额以索取个人信息（`"pretending to be a trusted institution or person, asking you to click on a link, open an attachment, or call a phone number"`）。

![阶段 1 实景（报告原图）：新西兰交通局（NZTA）公示的高仿车辆牌照续期钓鱼邮件样例（含伪造发件人 no.reply@nzta.co.nz、缺失车牌信息及隐藏跳转域名 transact-nzta.dnsdojo.com 标注）](../../../assets/report_screenshots/p3_ff/nzta-govt-nz-133ee525e5_6c700d03.png)

#### 阶段 2：利用路径混淆链接跳转至高仿政务在线门户

* **行为序列与强迫交互**：
  1. 受害者点击钓鱼邮件中的 `"Renew now"` 按钮、`"Check your WoF/CoF expiry date"` 文本链接，或点击假冒 IRD 短信/社媒帖文中的 `"myIR"` 跳转链接。
  2. 在 NZTA 公示样本中，邮件超链接底层指向的并非 `nzta.govt.nz`，而是恶意域名 `http://transact-nzta.dnsdojo.com?https://transact.nzta.govt.nz/transactions/renewvehiclelicence/entry=`——攻击者通过将真实官方交易 URL 放入查询参数（`?https://...`）的方式进行视觉欺骗，令用户误以为仍在访问官方交易系统。
  3. 浏览器打开攻击者搭建的高仿政务界面，页面复刻 NZTA 或 IRD `myIR` 品牌标识与排版风格，进一步消弭受害者戒心。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼链接伪装载荷（源自 NZTA 官方公示截图）】**
> * `http://transact-nzta.dnsdojo.com?https://transact.nzta.govt.nz/transactions/renewvehiclelicence/entry=`

#### 阶段 3：高仿表单诱导录入驾照身份、myIR 凭据与信用卡全套支付信息

* **行为序列与强迫交互**：
  1. 进入高仿在线办理页面后，假冒 NZTA 续期表单会引导车主依次填写个人身份信息、新西兰驾照详情（driver licence details）以及用于在线支付续期费用的银行卡/信用卡全套支付信息（payment details）。
  2. 在假冒 IRD `myIR` 门户中，钓鱼页面则要求纳税人输入 `myIR` 账号密码与个人身份/税务资料，部分变体借“核验退税入账信息”诱导填写银行账户或支付卡信息。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 虚假牌照续期网站向受害者表单索要支付详情与驾照详细信息（`"That website may ask you for your payment details and your driver licence details"`）。
> * 报税季钓鱼页诱使受害者输入敏感个人资料及 `myIR` 账号登录凭据（`"get their hands on your information, your myIR account, or your money"`）。

#### 阶段 4：同步钓鱼双因素验证码（2FA）并完成账号接管与资金盗刷

* **行为序列与强迫交互**：
  1. NCSC 在 2026 年报税季预警中特别指出，部分钓鱼网站会在受害者提交账密或支付信息后继续索取双因素认证（2FA）动态验证码。
  2. 攻击者利用受害者以为“正在进行正常登录或支付确认”的心理，在后台同步发起真实 `myIR` 密码重置或银行卡盗刷交易；此时受害者收到的 2FA 校验短信或邮件实际上对应“密码重置”或非本人授权消费，一旦受害者未核对操作类型而将验证码填入钓鱼界面，攻击者即可实时绕过两步验证接管 `myIR` 账户或完成未授权银行卡扣款与跨境盗刷。
  3. 此外，被窃取的驾照信息与个人身份资料还可能被进一步用于跨平台身份冒用与账户欺诈。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 部分钓鱼页面会同步诱导受害者提交双因素认证（2FA）验证码以完成账户接管或高危操作（`"Some phishing scams may attempt to phish your 2FA code, too"`，例如在受害者试图登录时诱骗其提交实际对应密码重置的 2FA 验证码）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Own Your Online NCSC NZ: Be alert to scammers this 2026 tax season](https://www.ownyouronline.govt.nz/news-and-alerts/be-alert-to-scammers-this-2026-tax-season)
  * [NZ Transport Agency Waka Kotahi: Vehicle licence rego email scam](https://nzta.govt.nz/do-it-online/scams/example-scams/vehicle-licence-rego-email-scam)
