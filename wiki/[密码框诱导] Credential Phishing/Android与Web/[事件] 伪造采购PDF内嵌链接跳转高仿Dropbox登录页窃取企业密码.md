# [事件] 伪造采购PDF内嵌链接跳转高仿Dropbox登录页窃取企业密码

* **攻击类型**：密码框诱导 · 采购 PDF 内嵌 AcroForm 链接与高仿云盘登录页钓鱼（PDF-Based Credential Phishing / Brand Impersonation）
* **活跃时间与地区**：2026-02（Forcepoint X-Labs 于 2026-02-02 发布活动预警；CloudSEK 同步披露同类 Dropbox 钓鱼双路径与 BlueKit 模板化基础设施） · 全球企业用户 · 原文披露 CloudSEK 在 BlueKit 调查中已编目 87 套仿冒云存储、邮箱及金融品牌的现成钓鱼套件（另引 Interisle Consulting 2026 年 5 月至 7 月宏观统计：1,129,248 个钓鱼域名中 914,576 个即 81% 系恶意注册）
* **涉事软件与样本**：仿冒品牌 `Dropbox`（官方唯一登录域为 `www.dropbox.com`，官方核验发信域含 `dropbox.com`、`dropboxmail.com`、`em.dropbox.com`、`em-s.dropbox.com`、`txn.dropbox.com`、`dropboxpartners.com`、`dropbox.zendesk.com`、`docsend.com`、`dropboxteam.com`）；恶意载体为内嵌 `AcroForm` 链接的采购 PDF 附件或恶意共享发票/PDF；中转设施为合法可信云存储平台（`Trusted Cloud Storage`）；数据回传通道为攻击者控制的 `Telegram` 频道，并关联模板化钓鱼平台 `BlueKit`（具备会话劫持与 Telegram 实时告警能力）；无独立客户端二进制哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：投递简短采购邮件或滥用 Dropbox 文件共享通知（接触与引流）

* **行为序列与强迫交互**：
  1. **路径一（伪造紧急商业采购邮件 + PDF 附件，Forcepoint X-Labs 2026-02-02 披露）**：攻击者向企业员工发送措辞简短但显得专业可信的钓鱼邮件，伪装成采购请求或商业购买往来（procurement requests or business purchases），并根据目标日常可能接触的机构或联系人量身定制内容。Forcepoint 指出，邮件极度简练有助于其绕过 `SPF`、`DKIM` 和 `DMARC` 等邮件安全检查机制，同时借助“紧急业务”制造心理紧迫感，促使收件人打开附带的 PDF 文件查看详情。
  2. **路径二（仿冒通知邮件直链 vs. 真实 Dropbox 共享投递，CloudSEK 补充归纳）**：攻击者要么直接发送仿冒 Dropbox 通知邮件（以虚假发件人显示名、不匹配的 `Reply-To` 域名、未曾协商的几分钟文件过期倒计时及重复提醒，诱导点击 `"View File"` 按钮）；要么利用真实的 Dropbox 文件共享功能触发来自平台官方域名的合法共享通知邮件，使邮件传输层看似完全可信，而将恶意引导隐藏在共享的发票或 PDF 文件内部。
* **真实诱骗原话 / 界面文案**：

> **【仿冒 Dropbox 邮件交互按钮原话】**
> * `"View File"`（查看文件）
>
> **【原文转述话术】**
> * 邮件声称涉及一项紧急商业采购或采购订单请求，要求收件人打开所附 PDF 文档以获取更多信息；在同类 Dropbox 诱饵中，常以此前从未出现过的“文件即将在几分钟内过期”为由，迫使收件人立即审阅合同或审批发票。

![阶段 1–4 实景（报告原图）：CloudSEK 绘制的 Dropbox 钓鱼攻击双路径流转示意图（伪造邮件直链仿冒登录页 vs. 真实共享通知内嵌 PDF/安装包）](../../assets/report_screenshots/p2_cred/www-cloudsek-com-7b469ae109_c1d8e1ac.png)

#### 阶段 2：打开 PDF 点击 AcroForm 隐匿链接并经可信云存储中转（诱导进入）

* **行为序列与强迫交互**：
  1. 受害者打开所附采购 PDF 或共享 PDF 发票后，文档内容指示其点击嵌入其中的超链接，以协助推进采购请求或完成所谓的“必需审批步骤”（部分共享文件变体还会指示用户关闭浏览器安全警告或运行伪装成文档查看器的未识别安装程序）。
  2. 该 PDF 内嵌链接采用 `AcroForm` 方式编写，从而最大限度降低安全软件对文档内嵌恶意链接的静态扫描检出率。
  3. 用户点击链接后，并不直接跳转到显眼的低信誉钓鱼域名，而是先被导向某合法的“可信云存储”（`Trusted Cloud Storage`）基础设施；攻击者借用合法云平台的域名信誉规避依赖已知恶意指标与信誉库的安全检测，随后由该中转服务向目标下发下一阶段界面。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * PDF 内文字要求收件人点击文档中嵌入的链接以协助处理当前采购请求，或将其伪装为查看正式文件内容前必须经过的审批跳转环节。

#### 阶段 3：呈现高仿 Dropbox 登录框诱导提交企业凭据（端内强迫交互与凭据输入）

* **行为序列与强迫交互**：
  1. 可信云存储中转节点向受害者浏览器加载高度仿真的伪造 Dropbox 登录页（域名并非 Dropbox 官方唯一的凭据登录域 `www.dropbox.com`）。
  2. 受害者误认为查看采购文档需要先登录企业 Dropbox 账户，在仿冒登录表单中输入企业邮箱账号与密码；在诸如 `BlueKit` 等模板化钓鱼套件支持的变体中，页面还会进一步诱导受害者提交一次性 MFA 验证码或批准非本人发起的登录认证请求。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 外部站点冒充合法 Dropbox 登录门户，提示受害者完成账号登录（及在部分变体中输入一次性验证码或确认登录）以查阅共享合同或采购文件。

#### 阶段 4：凭据回传 Telegram 频道与会话劫持收割（窃密与收割）

* **行为序列与强迫交互**：
  1. 受害者在伪造登录框中提交的企业邮箱用户名与密码，立即被外传至攻击者运营的命令与控制基础设施——一个由攻击者控制的 `Telegram` 频道（在 `BlueKit` 等模板化钓鱼平台中，操作员亦通过 Telegram 接收实时告警并直接窃取活跃会话实现会话劫持，导致即便受害者事后仅修改密码也未必能立即驱逐攻击者）。
  2. 攻击者凭窃取的合法企业凭据直接登录受害者 Dropbox 账户窃取商业敏感数据，并以其作为企业内部初始入侵据点，开展进一步内部横向访问、勒索软件投放或后续欺诈活动。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [New Password-Stealing Phishing Campaign Targets Corporate Dropbox Credentials - Infosecurity Magazine](https://www.infosecurity-magazine.com/news/password-stealing-phishing-pdf)
  * [Dropbox Phishing: How to Identify Scam Emails - CloudSEK](https://www.cloudsek.com/knowledge-base/dropbox-phishing)
