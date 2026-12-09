# [事件] 伪造主机服务器磁盘配额已满告警邮件诱导管理员在克隆cPanel登录框输入根凭据案

* **攻击类型**：密码框诱导 · 主机控制面板品牌仿冒与配额告警钓鱼（Credential Phishing / cPanel Spoofing）
* **活跃时间与地区**：2026-05 归档（cPanel 官方支持持续追踪） · 全球（面向托管网站与企业邮箱的 cPanel/WHM 管理员） · 原文未披露具体发案数、感染量或涉案金额
* **涉事软件与样本**：仿冒服务与品牌 `cPanel` / `WHM`（官方域名 `cpanel.net`）；伪造受害者自有托管域名发件身份（官方通报示例域名 `yourdomain.com`、邮箱 `yourmail@yourdomain.com`）；信源邮件头披露示例发信主机名 `attacker.example.com`、认证发信账号 `info@anotherdomain.com`（示例排查解析 IP `93.184.216.34`）；无独立恶意客户端样本或本地 SHA-256 哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪造自有服务器发件头并投递磁盘配额告警邮件（接触与引流）

* **行为序列与强迫交互**：
  1. 攻击者利用外部第三方受控发信服务器（cPanel 官方排查样本邮件头示例为 `X-AntiAbuse: Primary Hostname - attacker.example.com`，并通过 `X-Get-Message-Sender-Via: attacker.example.com: authenticated_id: info@anotherdomain.com` 经由无关域账号认证发信）向目标站点管理员或邮箱用户投递伪造的系统告警邮件。
  2. 邮件在 `X-AntiAbuse: Original Domain - yourdomain.com` 与 `X-AntiAbuse: Sender Address Domain - yourdomain.com` 等头部展示中刻意伪装成来自受害者自己的域名或服务器上的 cPanel 服务，同时缺乏合法发信链路的 `SPF`、`DKIM` 与 `DMARC` 验证记录（官方对照正规 cPanel 邮件应由授权服务器发出且满足 `dkim=pass`、`spf=pass`、`dmarc=pass`）。
  3. 无论目标账户或邮箱实际已用容量是否接近配额上限，邮件均以“域名磁盘配额已满”或“邮箱存储即将耗尽”制造紧迫运维危机，迫使管理员立即处置。
* **真实诱骗原话 / 界面文案**：

> **【伪造服务器告警邮件主题/正文原话】**
> * `"WARNING The domain \"yourdomain.com\" has reached their disk quota."`（警告：域名 "yourdomain.com" 已达到磁盘配额。）
> * `"the email account \"yourmail@yourdomain.com\" storage is almost full."`（邮箱账户 "yourmail@yourdomain.com" 存储空间即将已满。）
>
> **【原文转述话术】**
> * 邮件刻意伪装成从受害者自有服务器发出的官方系统告警，声称其域名已触及磁盘配额上限或邮箱存储空间即将耗尽，即便受害者账户实际远未接近配额限制。

#### 阶段 2：诱导点击配额核查链接跳转外部钓鱼站点（诱导进入）

* **行为序列与强迫交互**：
  1. 管理员误信告警源自自有主机或 cPanel 官方通知，为避免网站宕机或邮件拒收，点击邮件中嵌入的外部操作链接（cPanel 官方针对此类可疑仿冒邮件亦警示其常包含恶意链接或恶意附件）。
  2. 浏览器脱离本地/官方管理后台环境，被重定向至攻击者搭建的外部虚假网站。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 伪造告警邮件引导收件人点击链接跳转至虚假网站，以核查或处理所谓的磁盘/邮箱存储配额异常。

#### 阶段 3：呈现高仿 cPanel 登录表单诱导输入管理凭据（端内强迫交互与凭据输入）

* **行为序列与强迫交互**：
  1. 虚假网站在浏览器中渲染仿照 cPanel 控制面板登录页的界面表单，借由前一阶段“自有服务器告警”建立的心理预设，诱导管理员输入其 cPanel 登录用户名与密码。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 虚假网站呈现 cPanel 登录交互界面，诱导并期待管理员在表单中输入其 cPanel 登录凭据（`"hoping that you will enter your cPanel login credentials"`）。

#### 阶段 4：窃取控制面板凭据与账号接管风险（窃密与收割）

* **行为序列与强迫交互**：
  1. 一旦受害者在仿冒页面提交账号与密码，攻击者即实时窃取其 cPanel 登录凭据，从而具备接管对应主机账户、篡改站点内容或滥用邮箱系统的能力。
  2. 攻击者还可能持续利用同一发信服务器向该域名其他管理员或邮箱账号投递同类凭据窃取邮件（需通过解析邮件头中的发信主机名获取 IP 并在 WHM SMTP 黑名单中拦截，且受害者须立即重置 cPanel 密码）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [cPanel Support - Receiving disk quota warning phishing emails](https://support.cpanel.net/hc/en-us/articles/1500008320082-Receiving-WARNING-The-domain-yourdomain-com-has-reached-their-disk-quota-or-the-email-account-yourmail-yourdomain-com-storage-is-almost-full-emails)
  * [cPanel Support - Distinguishing legitimate cPanel emails from spoofed emails](https://support.cpanel.net/hc/en-us/articles/4405224429591-I-received-a-suspicious-email-claiming-to-be-from-cPanel-is-it-legitimate)
