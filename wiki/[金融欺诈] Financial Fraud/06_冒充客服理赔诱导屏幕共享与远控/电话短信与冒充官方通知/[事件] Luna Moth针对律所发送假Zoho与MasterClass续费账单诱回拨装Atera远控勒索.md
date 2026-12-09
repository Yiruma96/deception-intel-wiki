# [事件] Luna Moth针对律所发送假Zoho与MasterClass续费账单诱回拨装Atera远控勒索

* **攻击类型**：回拨钓鱼（Callback Phishing / TOAD，Telephone-Oriented Attack Delivery）与合法商业远程监控管理（RMM）工具滥用及无加密数据勒索；后续演进包含线下冒充 IT 人员上门插盘窃密
* **活跃时间与地区**：2022 年 5 月中旬 – 2022 年 10 月下旬（Unit 42 追踪期，最早可追溯至 2021 年 BazarCall 演化脉络）；2025 年 5 月 FBI 发布最新警报（`052325`）；关联本地 Atera MSI 样本分别捕获于 2024-11-05 与 2025-08-22 · 主要针对美国等地区的中小型律所、大型零售业及金融企业（已造成数十万美元损失，勒索金额通常为 2–78 BTC，声称窃取数据量从数 GB 到超 1 TB 不等）
* **涉事软件与样本**：
  * **威胁组织**：`Silent Ransom Group`（SRG，又称 `Luna Moth`、`Chatty Spider`、`UNC3753`）
  * **伪装品牌与诱饵主题**：在线课程平台（Online class platform）与健身俱乐部聚合平台（Health club aggregator / Fitness membership）虚假扣费账单；FBI 2025 年警报中为假冒企业内部 IT 支持人员
  * **发件与 C2 基础设施**：
    * 发件邮箱格式：`FirstName.LastName.[SpoofedBusiness]@gmail[.]com`（常冒用冷门运动员姓名）、`[RandomWords]@outlook[.]co.th`、以及注册于加密邮箱服务商的 `...customer.support@...`
    * 控制/外传域名：早期为随机单词 `.xyz` 域名，后期固定为 `[5 letters].xyz`（均落于 `192.236.128[.]0/17` 网段）
  * **滥用的合法商业 RMM 与文件传输工具**：`Zoho Assist`（初始远程协助接入）、`Syncro`（持久化驻留）、`Atera`、`Splashtop`（早期远控工具）、`Rclone`、`WinSCP` / `WinSCP Portable`（数据外传）
  * **关联本地已落盘 Windows Atera MSI 实样（2 份）**：
    * `Atera-RMM-Abuse_d9db8018bb65710e.msi`（MalwareBazaar 原始文件名 `setup.msi`，2025-08-22 捕获，SHA-256：`d9db8018bb65710ec2f8e7715814f32cee0dad8e0a1a33cdad9a47b0ebfa15a7`，3,035,136 字节；本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/payloads/Atera-RMM-Abuse_d9db8018bb65710e.msi`）
    * `Atera-RMM-Fraud_99943cbf5119b457.msi`（MalwareBazaar 原始文件名 `Adobeflash.msi`，2024-11-05 捕获，SHA-256：`99943cbf5119b45787f6d349e0c8f65768360253e00451b9050923bfe4618e06`，2,994,176 字节；本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/payloads/Atera-RMM-Fraud_99943cbf5119b457.msi`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：投递无恶意链接的个性化续费通知邮件穿透镜检

* **行为序列与强迫交互**：
  1. 攻击者向目标律所或企业员工邮箱发送高度个性化的钓鱼邮件，早期多使用 `FirstName.LastName.[SpoofedBusiness]@gmail[.]com`（常借用冷门运动员姓名），后期转为 `[RandomWords]@outlook[.]co.th`，并借助合法邮件服务投递以降低拦截率。
  2. 邮件正文完全不含任何恶意 URL 或恶意软件载荷，仅告知收件人其「健身/在线课程高级会员订阅」将在 24 小时内通过系统自动激活并从绑定的银行账户扣费，若有任何疑问或需取消，请查看附件中的 PDF 账单获取客服热线。
  3. 扣费金额刻意控制在 1,000 美元以下的小额区间，利用企业员工对中小额不明账单的急迫心理诱导其进一步打开附件核实。
* **真实诱骗原话 / 界面文案**：

> **【报告原图实采 · 钓鱼邮件正文原话（Unit 42 Figure 1）】**
> * 主题：`"... thank you for subscribing for ... fitness."`（“……，感谢您订阅……健身会员。”）
> * `"Good day ..., ... subscription is going to be activated and paid in 24 hours. Login to your subscription with the credentials you have used during the registration on our website."`（“您好……，……订阅将在 24 小时内激活并扣款。请使用您在我们网站注册时的凭据登录您的订阅。”）
> * `"There is nothing you have to do in order to continue with us! This fitness premium subscription will be processed through our system with the bank account details you have provided."`（“您无需任何操作即可继续使用！该健身高级订阅将通过我们的系统使用您提供的银行账户信息扣款。”）
> * `"If you have any problems regarding your subscription please take a look at the invoice below. There we got all the information about your subscription and our customer support phone number."`（“如果您对订阅有任何问题，请查看下方账单。其中包含您订阅的全部信息以及我们的客户支持电话号码。”）
> * `"Do not forget! For every friend who uses your personal link and becomes a paying ... Fitness member after their trial, you will either receive a 50% discount off your current month's plan or a 20 credit reward."`（“别忘了！每当有好友通过您的个人链接并在试用后成为……健身付费会员，您都将获得当月套餐 50% 折扣或 20 积分奖励。”）

![阶段 1 实景（报告原图）：Unit 42 披露的 Luna Moth 钓鱼邮件截图，正文声称订阅将在 24 小时内扣款并附带 PDF 账单引导致电客服](../../../assets/report_screenshots/p1_perm/unit42-paloaltonetworks--9889d0097e_6dc99923.png)

#### 阶段 2：伪造带确认码与限时退订话术的 PDF 账单诱使主动回拨

* **行为序列与强迫交互**：
  1. 受害者打开邮件附带的 PDF 账单文件（文件名与顶部均带有 9–10 位唯一确认编号 `Confirmation #`）。账单早期版本顶部带有冒充品牌的 Logo，后期简化为纯蓝背景上的欢迎横幅。
  2. 账单列出「信用卡支付、订阅费 \$79.99、税费 \$5.80、每月合计 \$85.79」等仿真明细，并以「36 小时退订窗口」「逾期不可退款」的紧迫条款施压，引导受害者主动拨打账单中的 VoIP 客服电话号码（后期为每个目标分配专属号码或提供大量号码池，并在数字间夹杂特殊字符或排版以规避企业 DLP 识别）。
  3. 受害者主动致电后进入攻击者自建呼叫中心队列，接通人工坐席并报出账单上的确认编号，坐席即可精准核对受害者身份。
* **真实诱骗原话 / 界面文案**：

> **【报告原图实采 · 伪造 PDF 账单界面原话（Unit 42 Figure 2）】**
> * `"Welcome to ...! Your membership is now active"`（“欢迎来到……！您的会员资格现已激活”）
> * 账单金额明细：`"Payment method: Credit Card | Subscription price: $79.99 | Tax: $5.80 | Total monthly payment*: $85.79"`（“付款方式：信用卡｜订阅价格：\$79.99｜税费：\$5.80｜每月应付总额：\$85.79”）
> * `"*After your trial, you'll automatically enroll onto our 40 credits per month plan. You can adjust your plan at any time. Current total is $85.79 including tax."`（“*试用期结束后，您将自动加入我们的每月 40 积分方案。您可随时调整方案。当前含税总额为 \$85.79。”）
> * `"Have any problems using your ... subscription or want to cancel it? Just call our customer care support at +1 (...)"`（“在使用……订阅时遇到任何问题或想要取消？只需拨打我们的客户关怀支持热线 +1 (...)”）
> * `"You will be able to get each reservation's cancellation window when purchasing (it's usually 36 hours). If you cancel a subscription in time, we will not charge you, and the credits you used to book will automatically be returned to your account. If you cancel late, you won't be able to get a refund."`（“购买时您可查看每次预约的取消窗口期（通常为 36 小时）。若您及时取消订阅，我们将不会扣款，所用积分也会自动退回；若超时取消，您将无法获得退款。”）

![阶段 2 实景（报告原图）：Unit 42 披露的 Luna Moth 假账单 PDF 截图，展示 $85.79 月费明细、36 小时限时取消警告及诱导回拨的客服电话](../../../assets/report_screenshots/p1_perm/unit42-paloaltonetworks--9889d0097e_5e1a96b8.png)

#### 阶段 3：语音坐席引导打开远程协助邮件并授权合法 RMM 控屏

* **行为序列与强迫交互**：
  1. 在电话沟通中，伪装成退订客服的攻击者以「协助办理退款与取消订阅」为借口，通过 `Zoho Assist` 平台向受害者发送一封真实的合法供应商远程协助邀请邮件（发件人往往伪装成与假账单同名的客户支持加密邮箱）。
  2. 电话坐席一步步指导受害者点击邮件中的 `JOIN SESSION` 链接，下载并运行 `Zoho Assist` 远程支持客户端，在系统弹出的权限确认/UAC 对话框中同意建立远程会话。
  3. 此外，FBI 于 2025 年 5 月发布的网络警报进一步指出，Silent Ransom Group 在针对律所的最新变体中，甚至在实施 IT 主题社工电话诱骗后，直接派遣伪装成内部 IT 支持人员的人员**线下实地进入律所**，将便携式存储设备插入办公电脑窃取敏感卷宗数据。
* **真实诱骗原话 / 界面文案**：

> **【报告原图实采 · Zoho Assist 远程协助邀请邮件原话（Unit 42 Figure 3）】**
> * 邮件主题：`"... - Remote Support session"`（“…… - 远程支持会话”）
> * `"Hello , I've initiated a remote support session to assist you better. Please join my session by clicking the below link and follow the instructions."`（“您好，我已发起一个远程支持会话以便更好地为您提供协助。请点击下方链接加入我的会话并按照说明操作。”）
> * 按钮：`JOIN SESSION`（“加入会话”）

![阶段 3 实景（报告原图）：Unit 42 披露的 Zoho Assist 远程协助邀请邮件截图，诱导受害者点击 JOIN SESSION 移交桌面控制权](../../../assets/report_screenshots/p1_perm/unit42-paloaltonetworks--9889d0097e_4e125fa3.png)

#### 阶段 4：黑屏掩护下安装持久化 RMM 工具并窃密实施无加密勒索

* **行为序列与强迫交互**：
  1. 一旦受害者连入 `Zoho Assist` 会话，攻击者立即接管键鼠控制权、启用剪贴板访问，并开启**黑屏隐私模式（blank out the screen）**掩盖端侧操作。
  2. 在黑屏掩护下，若受害者拥有本地管理员权限，攻击者便继续下载安装第二款合法商业远程管理工具以建立持久化驻留（后期常用 `Syncro`，早期案例亦使用 `Atera` 与 `Splashtop`）；若受害者无管理员权限，则跳过持久化安装，直接运行无需管理员权限的 `WinSCP Portable`。
  3. 攻击者通过 `Rclone` 或 `WinSCP` 静默搜索本机及共享网络驱动器中的高敏数据，在数小时至数周内将其外传至以 `[5 letters].xyz`（归属 `192.236.128[.]0/17`）为代表的攻击者控制服务器（窃密量自数 GB 至逾 1 TB）。
  4. 数据窃毕后，攻击者不加密文件，直接向企业发送勒索邮件索要 2–78 BTC 赎金（结合受害企业营收规模定价，并常以 25% 折扣诱导尽快付款；若遭拒或无回应，则威胁直接联系受害企业客户公开失窃数据，且即便收款也未必提供删除证明）。
* **真实诱骗原话 / 界面文案**：原文仅转述勒索邮件主题包含 `"stole information and confidential data."`（“窃取了信息与机密数据”），未完整公开勒索邮件正文全段。

---

### 真实样本静态逆向与代码对抗特征

* **纯合法工具链无木马对抗特征（Unit 42 技术剖析）**：
  * 与早期的 `BazarLoader`（依赖带恶意宏文档投毒）不同，Luna Moth 全程几乎不使用传统恶意软件：邮件无恶意附件与链接、远程接入借助 `Zoho Assist` 官方邮件通知、持久化借道 `Syncro` / `Atera` / `Splashtop` 等正规商业 RMM 工具、外传依赖开源合法工具 `Rclone` 与 `WinSCP Portable`，令基于传统病毒特征码的杀毒引擎极难在早期阶段产生告警。
  * 账单中的回拨电话号码常通过插入额外字符或非常规格式拆分，专门绕过企业数据防泄露（DLP）平台的正则匹配。
* **关联本地 `AteraAgent` MSI 实样静态字节核验**：
  * **样本 A（SHA-256：`d9db8018bb65710ec2f8e7715814f32cee0dad8e0a1a33cdad9a47b0ebfa15a7`，3,035,136 字节）**：
    * MalwareBazaar 情报记录原始交付名为 `setup.msi`（2025-08-22 捕获），在外部传播链中借意大利电子身份证（`cartaidentita`）办理名义自被入侵站点投递。
    * 本地二进制魔数为 `d0cf11e0a1b11ae1`（OLE/MSI 复合文档格式），内嵌原版 `AteraAgent.exe`、`AteraAgent.exe.config` 及数据库描述 `"This installer database contains the logic and data required to install AteraAgent."`，并通过 `SfxCA.dll` 与 `zzzzInvokeManagedCustomActionOutOfProcW` 以托管自定义动作（Managed Custom Action）进程外方式完成安装部署。
  * **样本 B（SHA-256：`99943cbf5119b45787f6d349e0c8f65768360253e00451b9050923bfe4618e06`，2,994,176 字节）**：
    * MalwareBazaar 情报记录原始交付名为 `Adobeflash.msi`（2024-11-05 捕获，标签 `Atera, BR, fraud, msi, rmm`），在外部金融欺诈场景中伪装为 Adobe Flash 安装器诱骗下载。
    * 本地二进制魔数同样为 `d0cf11e0a1b11ae1`（OLE/MSI），内部包含 `AteraAgent.exe`、`AteraAgent.exe.config`、`SfxCA.dll`、`zzzzInvokeManagedCustomActionOutOfProcW`、`msi.dll` 与 `Cabinet.dll`——即**纯正版商业 RMM 安装器本体与外部欺诈交付名（`Adobeflash.msi`）形成名实背离**，二进制内部本身不含传统恶意代码特征，其危害完全源于诱骗授权安装后向攻击者租户台开放桌面与终端控制权。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Unit 42: Luna Moth Callback Phishing Campaign](https://unit42.paloaltonetworks.com/luna-moth-callback-phishing)
  * [FBI Cyber Alert: Silent Ransom Group Targeting Law Firms (PDF)](https://www.fbi.gov/file-repository/cyber-alerts/silent-ransom-group-targeting-law-firms-052325.pdf/view)
* **真实下载样本**：
  * `Atera-RMM-Abuse` 样本 `setup.msi`：SHA-256 `d9db8018bb65710ec2f8e7715814f32cee0dad8e0a1a33cdad9a47b0ebfa15a7`（来源：MalwareBazaar；本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/raw_archives/Atera-RMM-Abuse_d9db8018bb65_d9db8018bb65710ec2f8e7715814f32cee0dad8e0a1a33cdad9a47b0ebfa15a7.zip` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/payloads/Atera-RMM-Abuse_d9db8018bb65710e.msi`）
  * `Atera-RMM-Fraud` 样本 `Adobeflash.msi`：SHA-256 `99943cbf5119b45787f6d349e0c8f65768360253e00451b9050923bfe4618e06`（来源：MalwareBazaar；本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/raw_archives/Atera-RMM-Fraud_99943cbf5119_99943cbf5119b45787f6d349e0c8f65768360253e00451b9050923bfe4618e06.zip` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/payloads/Atera-RMM-Fraud_99943cbf5119b457.msi`）
