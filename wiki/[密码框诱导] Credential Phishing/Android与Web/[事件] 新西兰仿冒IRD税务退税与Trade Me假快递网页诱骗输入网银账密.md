# [事件] 新西兰仿冒IRD税务退税与Trade Me假快递网页诱骗输入网银账密

* **攻击类型**：凭据与金融信息钓鱼（Credential & 2FA Phishing）——趁报税季仿冒新西兰税务局（Inland Revenue / IRD）、银行、快递及交通收费机构发送退税或催缴主题的邮件、短信及社交媒体帖文，诱导受害者点击非官方域名链接进入高仿 `myIR`、网银或快递收款网页，套取账户账密、双重认证（2FA）验证码、银行卡及身份证件信息。
* **活跃时间与地区**：2026 年 3 月（报税季专项预警） · 新西兰
  * **定量指标**：新西兰国家网络安全中心（NCSC NZ / Own Your Online）未披露具体受骗人数与涉案金额，通报指出攻击者每日发送数千封此类钓鱼消息，面向新西兰个人纳税人及企业同步投递。
* **涉事软件与样本**：
  * **被仿冒机构与场景**：新西兰税务局（Inland Revenue / IRD，`myIR` 在线税务门户）、本地商业银行、快递派送及道路通行费通知（旧档另记录 Trade Me 假快递收款场景）、车辆注册（car registration）
  * **投递渠道**：电子邮件（Email）、手机短信（SMS，使用普通手机号或海外号码发送而非官方 4 位短号）、社交媒体仿冒账号（Facebook、LinkedIn 等平台伪造 IRD 品牌徽标与个人主页）
  * **NCSC NZ 披露仿冒发件人与钓鱼域名示例**：
    * 伪装发件人示例：`From: Inland Revenue <no-reply@krf.biglobe.example.com>`（显示名伪造为 `Inland Revenue`，实际 `@` 后域名非 `ird.govt.nz`）
    * 伪装跳转链接示例：`Refund-ird-govt.nz.com`（及悬停后展开的冗长无关域名 URL）
  * **窃取目标数据**：`myIR` 账户账密、双重认证（2FA）一次性验证码、网银登录凭据（bank login details）、信用卡信息（credit card information）、新西兰驾照信息（driver's licence details）、护照信息（passport information）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：报税季与日常通知伪装触达

* **行为序列与强迫交互**：
  1. **税务季精准蹭热点**：临近财年结束及报税节点，攻击者紧盯新西兰税务局（IRD）同期推广的业务主题——包括年度所得税评估（income tax assessments）、雇主商业研讨会（employer business seminars）、加密资产税务（cryptoassets）及房产交易税务（property transactions），向纳税人与企业批量发送钓鱼邮件或手机短信。
  2. **社交媒体仿冒号引流**：攻击者在社交媒体平台创建仿冒 Inland Revenue 的虚假账号，盗用 IRD 官方品牌名称与徽标或伪造工作人员个人资料，发布带有诱导链接的帖文。
  3. **多主题日常催办诱饵**：除退税主题外，同步以包裹待领取、快递收款/缴付通行费（含旧档记录的仿冒 Trade Me 快递收款链接场景）、车辆注册到期、银行或上级通知等常见日常事务为由，通过显眼的“立即处理 / 紧急行动（action required）”话术施压，并利用非官方海外手机号或普通手机号码发送短信。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼邮件与短信常见诱饵原话（源自 NCSC NZ 官方披露与示例文本）】**
> * `"There’s a package waiting for you. You have a tax refund due. Your car registration has expired."`（“您有一个包裹待领取。您有一笔应退税款待领。您的车辆注册已过期。”）
> * `"From: Inland Revenue <no-reply@krf.biglobe.example.com>"`（伪装发件人名称显示为 Inland Revenue，实际邮箱域名不匹配 `ird.govt.nz`）
> * `"Dear You…"` / `"action required"` / `"Click the link"`（通用怪异称呼、紧急催办提示及诱导点击正文链接；部分邮件亦会结合数据泄露获取的受害者真实姓名进行精准称呼）
>
> **【原文转述话术】**
> * 仿冒 IRD 的邮件与短信往往在正文中直接列明具体“退税金额（refund amounts）”，要求用户点击内嵌的 `myIR` 直达链接、打开附件或回拨指定电话号码；快递与收费类诱饵则要求用户领取包裹（collect a parcel）或缴付通行费（pay a toll）。

#### 阶段 2：隐藏真实域名跳转至高仿登录与领款网页

* **行为序列与强迫交互**：
  1. 邮件或短信中嵌入与官网域名高度相似的迷惑性文字或链接（例如将链接文字显示为 `Refund-ird-govt.nz.com` 或 `"Click the link"`），而在手机端或桌面端未悬停/长按检查时，实际指向一段完全无关的长串恶意 URL（非 `ird.govt.nz` 官方域名）。
  2. 受害者点击邮件、短信或社媒假帖中的链接后，浏览器打开高度仿冒 `myIR` 门户、网银登录页或快递收款页面的网页，页面完整复用被仿冒机构的视觉设计与品牌徽标以降低警觉。
* **真实诱骗原话 / 界面文案**：

> **【仿冒链接与钓鱼域名视觉伪装示例（源自 NCSC NZ 官方示例）】**
> * `Refund-ird-govt.nz.com`（以 `.com` 结尾冒充 `.govt.nz` 官方域名的仿冒退税链接）

#### 阶段 3：诱导输入账密、2FA 验证码与证件/银行卡信息

* **行为序列与强迫交互**：
  1. 在高仿 `myIR` 或网银/收款登录界面，网页要求受害者输入账户用户名、密码以“登录查收退税或处理账单”。
  2. **同步钓鱼 2FA 验证码**：针对已启用强制两步验证（2FA）的 `myIR` 或银行账户，钓鱼页面会继续弹出验证码输入框诱骗输入；在攻击者后台实时发起密码重置（password reset）等敏感操作时，受害者手机或邮箱收到真实 2FA 短信/邮件，仍误以为是自己当前登录所需验证码而将其填入钓鱼页。
  3. 页面进一步引导填写收款/核验所需的信用卡信息、网银凭据，以及驾照、护照等敏感身份证明资料。
* **真实诱骗原话 / 界面文案**：原文未披露高仿网页表单内部的具体提示按钮或分步字段文案。

#### 阶段 4：凭据窃取、账户接管与资金/信用盗用

* **行为序列与强迫交互**：
  1. 攻击者利用捕获的 `myIR` 账密与 2FA 验证码接管税务账户，或直接利用网银账密及信用卡信息实施未授权资金盗转与消费。
  2. 若受害者同时提交了驾照或护照信息，攻击者还可结合个人税务与身份资料冒名向新西兰金融机构或信用机构开设新账户、实施身份盗窃及信用欺诈。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Be alert to scammers this 2026 tax season - Own Your Online (NCSC NZ)](https://www.ownyouronline.govt.nz/news-and-alerts/be-alert-to-scammers-this-2026-tax-season)
  * [Protect yourself against email scams - Own Your Online (NCSC NZ)](https://www.ownyouronline.govt.nz/personal/get-protected/guides/protect-yourself-against-phishing-emails)
