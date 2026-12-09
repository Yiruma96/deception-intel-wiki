# [事件] 假冒美国联邦学生援助FAFSA助学贷款全额减免门户窃取FSA凭据与扣款信息案

* **攻击类型**：密码框诱导（Credential Phishing）· 冒充联邦助学机构电销/信函/门户钓鱼、FSA ID 凭据及重置 PIN 窃取、第三方授权委托与收费代办欺诈
* **活跃时间与地区**：2024年4月（FTC 紧随联邦学贷减免新闻发布专项消费者预警）及联邦学生援助办公室（FSA）持续披露的助学贷款/FAFSA 诈骗浪潮 · 美国 · 原文披露商业助学咨询或代办费用常超过 **$1,000 美元**（`well over $1,000`）；FTC 预警页面评论区实证报告了假冒机构开价 **$950 美元**宣称“清零全部贷款余额”以及借款人已向诈骗方支付约 **$300 美元**的受害实例；遭篡改账户绑定信息后通过官方 FSA ID 账户找回流程需提交身份证件并耗时 **7–10 天**
* **涉事软件与样本**：伪装机构与平台包括联邦学生援助办公室（Federal Student Aid, FSA / `StudentAid.gov`）、美国教育部（U.S. Department of Education, ED）、FAFSA 免费申请门户（`fafsa.gov`）、联邦贷款服务商（federal loan servicers），以及虚假大学/职业学校网站（fake websites for schools that don't exist）；不法债务减免公司常自称“与美国教育部合作”或“消费者权益倡导组织”（页面评论区亦点名提及 `"American Financial Services"` 等名义），并以多个不同公司名义与电话号码反复换壳重开逃避监管；窃取目标包括 **FSA ID 用户名与密码**（官方已更名为 `studentaid.gov` 账户，具有与书面签名同等的电子法律签署效力）、**账户找回/解锁邮件 PIN 码**、**第三方授权书/授权委托书**（third-party authorization form / power of attorney）、信用卡号、银行账户信息及社会安全号（SSN）；原始信源未披露具体钓鱼域名、包名或二进制样本哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（借政策新闻热点跨渠道触达）

* **行为序列与强迫交互**：
  1. 诈骗分子紧随联邦学生贷款减免新闻动态，通过电话推销、短信、电子邮件、线上研讨会以及带有防伪花纹的折叠撕页信函（fold-and-tear letters with safety patterns，内文常出现异常大写、拼写或语法错误）联系学生与借款人。
  2. 来电或信函中擅自使用官方风格的机构名称、政府印章与徽标，冒充隶属于联邦学生援助（FSA）或美国教育部（ED），或宣称自己是“与美国教育部合作的组织”或“消费者权益倡导组织”。为提升可信度，部分机构甚至在话术或信函中直接报出受害者的真实贷款余额或贷款账号，并以“新法案通过”“项目即将终止”“名额先到先得”“限 30 天内致电/月底前注册”等话术制造紧迫压力。
* **真实诱骗原话 / 界面文案**：

> **【联邦学生援助（FSA）披露的诈骗通信逐字原话】**
> * `"Act immediately to qualify for student loan forgiveness before the program is discontinued."`（在项目终止前立即行动，以获取学生贷款减免资格。）
> * `"You are now eligible to receive benefits from a recent law that has passed regarding federal student loans, including total forgiveness in some circumstances. Federal student loan programs may change. Please call within 30 days of receiving this notice."`（您现在有资格享受近期通过的一项联邦学生贷款新法福利，在某些情况下包括全额减免。联邦学生贷款项目可能会发生变化，请在收到本通知后 30 天内致电。）
> * `"Your student loans may qualify for complete discharge. Enrollments are first come, first served."`（您的学生贷款可能符合全额免除条件。登记名额先到先得。）
> * `"Student alerts: Your student loan is flagged for forgiveness pending verification. Call now!"`（学生警报：您的学生贷款已被标记为待核验减免。立即致电！）
> * 自称身份标签：`"work with the U.S. Department of Education"`（与美国教育部合作）、`"consumer advocacy groups"`（消费者权益倡导组织）
>
> **【原文转述话术与受害者反馈实例】**
> * FTC 消费者预警指出，来电者自称隶属于联邦学生援助（FSA）或美国教育部，声称正在跟进借款人是否符合新贷款减免项目的资格，并催促其立即行动，谎称该项目仅限时开放（`"saying the program is available for a limited time"`）。
> * FTC 页面评论区有用户反馈称，收到类似邮件且对方附上了其真实住址；另有用户反馈接到自称“American Financial Services”的来电，开价 **$950 美元**宣称可清零全部贷款余额（`"$950 to clear your entire loan balance"`），以及收到“Fresh Start”信函催促必须在月底前完成注册（`"Saying I have until end of month to enroll"`）。

#### 阶段 2：引导进入非 `.gov` 收费代办门户或虚假资助页面

* **行为序列与强迫交互**：
  1. 针对准备申请助学金或填报 FAFSA 表格的学生与家长，多类非美国教育部关联或认可的商业网站在搜索引擎或线下研讨会中投放广告，声称提供“保证获批资助”或收费代填 FAFSA 服务，诱导用户脱离 `fafsa.gov` / `StudentAid.gov` 进入第三方非 `.gov` 网页表单（亦有不法分子直接伪造不存在的高校或职业学校网站）。
  2. 针对已有联邦学贷的借款人，学贷债务减免公司宣称可与联邦贷款服务商谈判“特殊优惠方案（special deal）”、承诺“立即且全额的贷款减免或取消”，或以高额收费承诺代为降低月供。
* **真实诱骗原话 / 界面文案**：

> **【FSA 披露的助学/收费门户逐字原话】**
> * `"Buy now or miss this opportunity."`（立即购买，否则将错失良机。）
> * `"We guarantee you’ll get aid."`（我们保证您能获得资助。）
> * `"I’ve got aid for you; give me your credit card or bank account number."`（我已为您争取到资助；请提供您的信用卡号或银行账号。）
>
> **【原文转述话术】**
> * FTC 预警指出，诈骗分子向借款人兜售“特殊通道”承诺（`"promises of special access"`），谎称能为其争取本不符合资格的减免项目或直接清零贷款。

#### 阶段 3：套取 FSA ID 凭据、找回邮件 PIN 码与签署授权委托书

* **行为序列与强迫交互**：
  1. **直接索要 FSA ID 登录凭据**：在仿冒或代办页面及电话沟通中，诈骗方以“核验资格”“代填 FAFSA”或“代为办理减免登记”为由，直接索要受害者的 **FSA ID 用户名与密码**（官方 `studentaid.gov` 账户凭据），或提出“代为创建 FSA ID”。
  2. **利用密码找回流程劫持解锁 PIN**：针对已经注册 `studentaid.gov` 的用户，FTC 预警评论区披露了另一种常见套密手法——攻击者先在官网利用邮箱探测确认目标已注册，随后在后台发起“忘记密码（password lost）”操作，促使 `studentaid.gov` 向受害者邮箱发送用于解锁和访问账户的 **PIN 码**；攻击者随即联系受害者索要该 PIN 码，谎称只是为了“核验您的身份”，隐瞒其将用该 PIN 登录接管账户的真实意图。
  3. **诱签第三方授权委托书**：部分债务减免公司还会诱使借款人签署并提交**第三方授权书（third-party authorization form）或授权委托书（power of attorney）**，从而获得法律层面的书面授权，可直接代表借款人与联邦贷款服务商沟通并变更贷款方案与账户资料。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 诈骗分子向受害者谎称“需要您的 FSA ID 才能为您提供帮助”；在密码找回 PIN 劫持手法中，攻击者向受害者声称索要邮件收到的 PIN 码是为了“核验您是本人”（`"tell you it's for verification that you are you"`），而不告知其正试图以受害者身份登录 `studentaid.gov` 账户。

#### 阶段 4：绑卡扣款、篡改账户联系信息与深度收割

* **行为序列与强迫交互**：
  1. **索要信用卡/银行信息并收取高额费用**：在在线填写代办 FAFSA 表单或办理“减免建档”的后续页面中，站点或话务员要求受害者提交**信用卡号、银行账户信息及姓名、社会安全号（SSN）**，违规收取高达数百至上千美元（如商业咨询逾 $1,000 美元、实发案例 $950 美元报价或已支付约 $300 美元）的预付费用或月度“维护费”；部分公司甚至要求借款人将每月学贷还款直接打给自己，承诺“到期代缴给贷款服务商”，实则将资金据为己有。
  2. **接管 FSA 账户并切断官方联络**：获取 FSA ID 或授权委托书后，攻击者登录受害者的 `studentaid.gov` 账户或联系贷款服务商，**篡改账户绑定的电子邮箱、手机号码**，甚至擅自修改受害者的还款计划。由于联系信息被改，受害者无法察觉诈骗公司根本未代其偿还每月账单，直至停付导致信用受损、贷款余额膨胀，且需向官方提交身份证件并等待 7–10 天方可完成账户恢复。同时，窃取到的姓名、SSN 及银行卡数据还被用于开立信用卡、开通手机账户等身份盗窃犯罪。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Scammers follow the news about student loan forgiveness - FTC Consumer Advice](https://consumer.ftc.gov/consumer-alerts/2024/04/scammers-follow-news-about-student-loan-forgiveness)
  * [Avoiding Student Aid Scams - Federal Student Aid](https://studentaid.gov/resources/scams)
