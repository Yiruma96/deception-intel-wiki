# [事件] 新加坡仿冒Singpass背景核查与贷款诱扫虚假二维码授权案

* **攻击类型**：凭据与身份授权钓鱼（QR Code Phishing / Quishing）——冒充招聘方或银行/车商代表，通过即时通讯软件发送第三方机构或银行网站的 Singpass 登录二维码截图及钓鱼链接，诱导受害者使用手机 Singpass 应用扫码批准“个人资料检索授权”或直接授权登录接管，进而冒名开设银行账户及骗取银行贷款。
* **活跃时间与地区**：2023 年 11 月 — 2024 年 8 月 · 新加坡
  * **定量指标（新加坡警察部队披露）**：
    * 虚假招聘诱骗 Singpass 凭据分支（2024 年 1 月 1 日 — 2024 年 5 月 17 日）：至少 **219 名**受害者受骗。
    * 冒充银行/车商代办贷款系列欺诈分支（2023 年 11 月 — 2024 年 8 月）：多家本地银行被冒名批出贷款总额**超过 200 万新元（more than SGD$2 million）**；2024 年 8 月 15 日警方逮捕 1 名 36 岁涉案男子，查获手机 1 部、笔记本电脑 2 台及 SIM 卡 17 张，并于 2024 年 8 月 17 日以新加坡《刑法典》第 420 条欺诈罪提控。
* **涉事软件与样本**：
  * **被仿冒/滥用服务与平台**：Singpass（新加坡国家数字身份认证及二维码授权系统）、新加坡本地商业银行在线开户与贷款审批服务
  * **接触与投递渠道**：Telegram、WhatsApp 聊天群组与私聊、SMS 短信、网络虚假招聘广告、钓鱼链接（phishing links）
  * **涉案实体设备（2024 年 8 月案件查获）**：手机 1 部、笔记本电脑 2 台、SIM 卡 17 张（官方通报未披露具体钓鱼域名、包名或样本哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与伪装引流（虚假招聘背调 / 信用卡推销 / 车贷代办）

* **行为序列与强迫交互**：
  1. **案例变体 A — 虚假招聘背景核查（2024 年 1 月 — 5 月，至少 219 名受害者）**：骗徒在网络平台、Telegram 或 WhatsApp 聊天群组发布虚假招聘信息（fraudulent online job offers）。受害者看到招聘帖后主动联系骗徒并表达求职意向，骗徒随即以“入职前背景审查（job screening）”为幌子，声称需要通过 Singpass 核验其个人背景/犯罪记录、疫苗接种状态或公民身份信息。
  2. **案例变体 B — 冒充银行代表或汽车经销商代办贷款（2023 年 11 月 — 2024 年 8 月，涉案超 200 万新元）**：涉案 36 岁男子冒充本地银行代表向受害者推销信用卡，或冒充汽车经销商（car dealer）声称可代为办理购车贷款，取得受害者信任并铺垫后续使用 Singpass 提交资料或审批流程的操作。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 招聘场景中，骗徒以入职背景审查（pretext of job screening，包括 checks on background/criminal records, vaccination status, citizenship etc.）为由，要求应聘者通过 Singpass 授权检索个人资料。
> * 贷款场景中，嫌犯冒充银行代表推销信用卡（posing as a bank representative promoting credit cards）或冒充汽车经销商代为办理贷款（a car dealer securing loans on their behalf），诱导受害者配合完成 Singpass 认证。

#### 阶段 2：聊天窗口投递 Singpass 二维码截图与连续催促扫码

* **行为序列与强迫交互**：
  1. 骗徒并不直接索要受害者的 Singpass 密码，而是在后台开启目标银行、金融或政务服务页面的 Singpass 登录/授权二维码，并将**二维码截图**通过 Telegram 或 WhatsApp 发送给受害者（贷款变体中亦会夹杂发送钓鱼链接）。
  2. 在新加坡警察部队发布的 Telegram 取证对话截图中，骗徒采用“连续试错＋多轮发码”的强迫交互节奏：先询问受害者是否在用 Singpass App 内的扫描器（scanner），声称上一次扫码“没有通过（didn't go through）”，随后连续发送 `"Wait ah"`、`"Nvm we try agin"`、`"Again"` 并贴出新的 Singpass 二维码大图。
  3. 骗徒要求受害者扫完后立刻回复确认（`"let me know once done then I go check"`）；受害者回复 `"ok done"` 后，骗徒随即告知 `"Okay now can le"` 并紧接着发出 `"Last one"` 及下一张二维码，利用高频交互压缩受害者的核验时间。
* **真实诱骗原话 / 界面文案**：

> **【Telegram 聊天诱导实景原话（源自新加坡警察部队附件截图）】**
> * `"hi are you using the scanner in the singpass app? Because the second one didn't go through"`（“嗨，你是在用 Singpass 应用里的扫描器吗？因为第二个没有通过。”）
> * `"hmm"` / `"Wait ah"` / `"Nvm we try agin"` / `"Again"`（“嗯” / “等一下啊” / “没事我们再试一次” / “再来一次”）
> * `"let me know once done then I go check"`（“弄好了告诉我一声，我去查一下。”）
> * `"Okay now can le"` / `"Last one"`（“好了现在可以了” / “最后一个。”）

![阶段 2 实景（报告原图）：骗徒在Telegram中发送Singpass二维码截图并连续催促受害者使用Singpass应用扫描器扫码确认](../../../assets/report_screenshots/p2_cred/www-police-gov-sg-de97f64d1c_ccd8b067.png)

#### 阶段 3：端内扫码确认授权与账户联系方式篡改

* **行为序列与强迫交互**：
  1. 受害者打开手机端 Singpass 应用扫描聊天窗口收到的二维码图片（或点击钓鱼链接），在手机屏幕弹出的 Singpass 授权界面中点击确认，批准“个人资料信息检索请求（authorise profile information retrieval）”，部分受害者则在不知情的情况下批准了对方登录并访问其 Singpass 账户（authorise the scammers' access to the victim's Singpass account）。
  2. **接管与静音分支手法**：在部分案件中，骗徒先诱使受害者扫描用于登录 Singpass 账户的二维码以夺取账户控制权；得手后立即篡改受害者 Singpass 账户内绑定的联系电话号码与电子邮箱地址（change the registered contact number(s) and email address(es)），使受害者彻底无法接收来自 Singpass 的账户异常及授权通知。
  3. 在车贷与信用卡推销变体中，受害者通过扫码或点击钓鱼链接，实际上在本人不知情且未同意的情况下授权提交了银行贷款申请。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：冒名开户、违规批贷与资金直接截留

* **行为序列与强迫交互**：
  1. **冒名开户**：在招聘背调骗局中，骗徒利用已获授权的个人资料检索权限或接管的 Singpass 账户，直接以受害者身份开设本地银行账户（bank accounts opened using their Singpass）。
  2. **虚构材料申贷与截留放款**：在系列贷款欺诈案中，嫌犯利用受害者 Singpass 账户向本地银行提交贷款申请（部分提交材料存在文件差异）；银行批核后，贷款资金直接发放至嫌犯控制的个人银行账户（funds were disbursed directly to the man's personal bank accounts），后续还款大多逾期或仅作部分偿还。
  3. 受害者直至发现名下多出未知银行账户或收到银行关于未授权贷款的追索与核查信息时，才发觉身份及 Singpass 授权已被盗用（银行端累计批出涉案贷款超 200 万新元）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Singapore Police Force: Police Advisory On Job Scams Involving The Relinquishing Of Singpass Credentials](https://www.police.gov.sg/media-hub/news/2024/05/20240517_police_advisory_on_job_scams_involving_the_relinquishing_of_singpass_credentials)
  * [Singapore Police Force: Man Arrested For A Series Of Cheating Cases Amounting To More Than 2 Million](https://www.police.gov.sg/media-hub/news/2024/08/20240817_man_arrested_for_a_series_of_cheating_cases_amounting_to_more_than_2_million)
