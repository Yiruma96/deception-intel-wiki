# [事件] 假冒LastPass系统维护备份与紧急遗产继承请求诱导用户在克隆保险库输入主密码案

* **攻击类型**：凭证钓鱼（Credential Phishing） · 伪造密码管理器系统维护备份邮件 / 假冒死亡证明遗产继承请求邮件叠加语音社工（Vishing）诱骗输入主密码（Master Password）
* **活跃时间与地区**：
  * **遗产继承诱饵波次**：始于 10 月中旬（报道关联威胁团伙 CryptoChameleon / UNC5356 此前亦曾于 2024 年 4 月将 LastPass 品牌纳入钓鱼套件）· 面向全球 LastPass 用户及加密货币持有者；原文未披露具体受骗人数与涉案总金额，明确指出该活动与加密货币盗窃（crypto theft）相关。
  * **系统维护备份波次**：始于 2026 年 1 月 19 日前后（恰逢美国节假日周末，攻击者借值守人力减少窗口延迟检测与处置响应），LastPass TIME 团队于 2026 年 1 月 20 日发布告警 · 面向全球用户；原文未披露具体发案数与涉案金额。
* **涉事软件与样本**：
  * **被仿冒平台与目标**：LastPass（密码保险库及主密码 Master Password）、Passkey 通行密钥体系，以及同批恶意基础设施关联仿冒的 Coinbase、Binance、Gmail、Gemini、Google、Ledger、Trezor、Uphold、KuCoin、Kraken 等平台。
  * **归因威胁团伙与托管基础设施**：Google Threat Intelligence 将遗产继承波次关联 URL 归因于网络犯罪团伙 **CryptoChameleon**（亦称 **UNC5356**），其使用防弹主机商 **NICENIC** 托管钓鱼站点。
  * **伪造发件人与关联头部 IP**：
    * 遗产继承波次伪造发件人：`LastPass <alerts@lastpass.com>`
    * 系统维护波次发件人：`support@sr22vegas[.]com`、`support@lastpass[.]server8`、`support@lastpass[.]server7`、`support@lastpass[.]server3`（邮件头关联 IP：`192.168.16[.]19`、`172.23.182.202`）
  * **涉诈钓鱼域名与服务 IP**：
    * 维护备份波次：`group-content-gen2.s3.eu-west-3.amazonaws[.]com/5yaVgx51ZzGf`（IP：`52.95.155[.]90`）→ 重定向至 `mail-lastpass[.]com`（关联 IP：`104.21.86[.]78`、`172.67.216[.]232`、`188.114.97[.]3`）
    * 遗产继承波次：`https://lastpassrecovery[.]com`（服务 IP：`82.27.2[.]198`、`31.59.58[.]163`）
    * 同批恶意 IP 关联的其它钓鱼域名（部分代表）：`mypasskey[.]info` 及其多个子域（如 `bcmone.mypasskey[.]info`、`docs.mypasskey[.]info`、`stage.mypasskey[.]info`）、`passkeysetup[.]com`、`coinbase.passkeysetup[.]com`、`coinbase-com[.]info` 及其大量子域、`mycoinba[.]se`、`help-coinba[.]se`、`auth-cb[.]com`、`127253-ledger[.]com`、`197253-trezor[.]io`、`167253-binance[.]com`、`156253-gemini[.]com`、`157253-kucoin[.]com`、`158253-kraken[.]com`、`187253-uphold[.]com`、`853221-gmail[.]com`、`helpdesk-google[.]com`、`googledesk-ssl[.]com`、`cancel-google[.]com` 等。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流

* **行为序列与强迫交互**：
  1. **系统维护备份波次（2026 年 1 月 19 日前后）**：攻击者特意选择美国节假日周末时间窗口，使用 `support@sr22vegas[.]com` 及 `support@lastpass[.]server3/7/8` 等多个非官方发件地址，向 LastPass 用户群发多套不同主题的钓鱼邮件，谎称 LastPass 即将开展基础设施维护，制造 24 小时倒计时紧迫感，敦促收件人在未来 24 小时内通过邮件链接备份密码库。
  2. **紧急遗产继承波次（10 月中旬起，CryptoChameleon / UNC5356）**：攻击者将发件人伪造为 `LastPass <alerts@lastpass.com>`，以「已开启遗产继承请求（若您未去世请紧急处理）」为主题发送恐慌性邮件，谎称收件人家庭成员上传了死亡证明以申请作为遗产继承人接管其 LastPass 保险库。
  3. 邮件内刻意附带虚假的工单追踪信息（包含编造的客服专员 ID 编号、立案日期与案件优先级），同时要求收件人确认邮件确由 `alerts@lastpass.com` 发出，并在结尾加入反常识的「安全提示语」伪装成官方邮件以降低戒心。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼邮件主题（系统维护备份波次）】**
> * `"LastPass Infrastructure Update: Secure Your Vault Now"`（“LastPass 基础设施更新：立即保护您的保险库”）
> * `"Your Data, Your Protection: Create a Backup Before Maintenance"`（“您的数据，您的保护：维护前创建备份”）
> * `"Don't Miss Out: Backup Your Vault Before Maintenance"`（“切勿错过：在维护前备份您的保险库”）
> * `"Important: LastPass Maintenance & Your Vault Security"`（“重要通知：LastPass 维护与您的保险库安全”）
> * `"Protect Your Passwords: Backup Your Vault (24-Hour Window)"`（“保护您的密码：备份您的保险库（24 小时窗口期）”）
>
> **【钓鱼邮件主题与正文截图原话（遗产继承波次）】**
> * 邮件主题：`"Legacy Request Opened (URGENT IF YOU ARE NOT DECEASED)"`（“遗产继承请求已开启（若您未去世请紧急处理）”）
> * 正文原话：`"A death certificate was uploaded by a family member to regain access to the Lastpass account ... If you have not passed away and you believe that this is a mistake, please reply to this email with \"STOP\"."`（“一名家庭成员上传了死亡证明以重新获取 Lastpass 账户……的访问权限。如果您并未去世且认为这是一个错误，请回复本邮件并附上“STOP”。”）
> * 邮件结尾伪装安全声明：`"Your security is our top priority. Never share your master password with anyone - including us!"`（“您的安全是我们的首要任务。切勿向任何人——包括我们——透露您的主密码！”）
>
> **【原文转述话术】**
> * 维护备份波次邮件正文声称 LastPass 即将进行系统维护，催促收件人在接下来 24 小时内点击邮件内链接为其保险库创建备份。
> * 遗产继承波次邮件声称已就该死亡证明申请开启实时工单（live case），列明虚假的分配专员 ID、开单日期与工单优先级，要求收件人核对发件地址为 `alerts@lastpass[.]com`，并声称随附的取消链接为收件人个人专属，应仅通过该链接访问账户。

![阶段 1 实景（报告原图）：假冒 LastPass 发送的“Legacy Request Opened (URGENT IF YOU ARE NOT DECEASED)”钓鱼邮件部分截图](../../assets/report_screenshots/p2_cred/blog-lastpass-com-fffa8ff09d_1c3e5d4d.png)

#### 阶段 2：诱导进入与语音社工施压

* **行为序列与强迫交互**：
  1. **云存储重定向跳转（维护备份波次）**：受害者点击邮件中声称用于「创建保险库备份」的链接后，浏览器首先访问托管于 AWS S3 存储桶的恶意地址 `group-content-gen2.s3.eu-west-3.amazonaws[.]com/5yaVgx51ZzGf`，随后自动重定向至钓鱼站点 `mail-lastpass[.]com`。
  2. **假客服致电叠加邮件链接引导（遗产继承波次）**：攻击者不仅发送钓鱼邮件，还主动致电部分邮件收件人实施直接语音社工（Vishing），自称 LastPass 官方代表，口头施压催促受害者立即点击邮件中标注为「个人专属」的取消链接前往 `https://lastpassrecovery[.]com` 处理该继承工单。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 威胁分子在致电邮件收件人时自称是 LastPass 代表，催促受害者访问钓鱼站点并在页面中输入主密码以取消所谓遗产继承请求。

#### 阶段 3：端内强迫交互与主密码 / Passkey 输入

* **行为序列与强迫交互**：
  1. 受害者经邮件链接或重定向进入托管于 `mail-lastpass[.]com` 或 `https://lastpassrecovery[.]com`（托管于防弹主机 NICENIC）的高仿 LastPass 页面。
  2. 页面以「备份保险库」或「取消他人提交的遗产继承申请」为由，要求受害者在表单中提交其 LastPass 主密码（Master Password）。
  3. 同一恶意 IP 基础设施还部署了大量针对 Passkey 及加密货币生态的高仿登录站点（如 `mypasskey[.]info`、`coinbase.passkeysetup[.]com`、`127253-ledger[.]com`、`167253-binance[.]com` 等），针对性诱骗用户输入 Passkey 相关凭据及交易所/Gmail 账号口令。
* **真实诱骗原话 / 界面文案**：原文未披露高仿登录表单页面的具体逐字提示文案。

#### 阶段 4：窃密、盗刷与收割

* **行为序列与强迫交互**：
  1. 受害者在钓鱼页面输入并提交 LastPass 主密码后，攻击者随即捕获核心主密码凭据。
  2. 结合 CryptoChameleon（UNC5356）同批恶意 IP 下批量仿冒 Coinbase、Binance、Gemini、Ledger、Trezor、Uphold、KuCoin、Kraken 与 Gmail 等站点的高仿集群，攻击者进一步利用窃得的密码库凭据、交易所及邮箱访问权实施加密货币盗窃（crypto theft）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [New Phishing Campaign Targeting LastPass Customers (Jan 2026) - LastPass Blog](https://blog.lastpass.com/posts/new-phishing-campaign-targeting-lastpass-customers)
  * [Possible CryptoChameleon Social Engineering Campaign Targeting LastPass Customers - LastPass Blog](https://blog.lastpass.com/posts/possible-cryptochameleon-social-engineering-campaign-targeting-lastpass-customers-and-more)
