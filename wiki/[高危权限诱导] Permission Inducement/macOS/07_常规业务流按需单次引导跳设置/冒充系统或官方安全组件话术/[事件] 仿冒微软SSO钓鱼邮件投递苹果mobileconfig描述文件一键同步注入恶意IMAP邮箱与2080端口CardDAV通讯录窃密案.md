# [事件] 仿冒微软 SSO 钓鱼邮件投递苹果 mobileconfig 描述文件一键同步注入恶意 IMAP 邮箱与 2080 端口 CardDAV 通讯录窃密案

* **攻击类型**：高危配置诱导（描述文件滥用） / 凭据钓鱼与低交互持续窃密
* **活跃时间与地区**：2025 年 5 月观测 · 全球 Apple（iOS / macOS）设备用户 · 属于大规模泛投钓鱼战役（安全研究者基于实收钓鱼邮件及附件完成样本拆解）。
* **涉事软件与样本**：仿冒 Microsoft 安全文档访问与单点登录（SSO）服务；伪造发件人 `info.mail.mr@mi-robotic.com`；恶意附件包含 3 份苹果配置描述文件（`email-gdgraphic.mobileconfig`、`carddav-gdgraphic.mobileconfig`、`caldav-gdgraphic.mobileconfig`），分别携带原生载荷 `com.apple.mail.managed`、`com.apple.carddav.account` 与 `com.apple.caldav.account`；攻击者后端服务器 `mail.blutr[.]gr`（账户 `blutrgr@eu40.1host[.]gr`，端口 993/465 及非标 2080 端口）；仿冒微软登录页托管域 `live.microsoft.outh.sso.50-6-202-90.cprapid[.]com`（主机 IP `50.6.202.90`）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒微软安全文档邮件投递

* **行为序列与强迫交互**：
  1. 攻击者冒用发件地址 `info.mail.mr@mi-robotic.com` 群发仿冒 Microsoft 安全文档访问通知的钓鱼邮件，将恶意苹果描述文件包装为「Secure Setup（安全配置）」组件随附件投递。
  2. 邮件/关联页面同时放置伪装为账单详情按钮的诱导入口，面向 iOS 与 macOS 用户同步布设配置植入与口令钓鱼两条通道。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼邮件主题与界面伪装标签原文】**
> * 邮件主题：`"Microsoft Secure Document Access"`（微软安全文档访问）
> * 载荷伪装名称：`"Secure Setup"`（安全配置）
> * 页面诱导按钮：`"Billing Details"`（账单详情）

#### 阶段 2：假加载成功界面与诱导跳转仿冒 SSO 登录页

* **行为序列与强迫交互**：
  1. 受害者点击伪装的账单详情按钮后，内嵌前端脚本先触发短暂延迟，依次在界面展示伪造的加载图标与操作成功提示，以强化验证通过的错觉。
  2. 约 1 秒后页面自动重定向至带有欺骗性子域前缀（`live.microsoft.outh.sso.`）的 cPanel 托管仿冒登录站，URL 末尾附带跟踪令牌用于自动预填钓鱼页表单并诱导提交微软账号口令。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（假加载成功页与伪装登录跳转）】**
> * 交互页面在点击后先呈现伪造的加载状态与成功提示，随后借包含 `live.microsoft.outh.sso.` 字样的伪装链接将用户导入高仿 Microsoft 登录页套取凭据。

#### 阶段 3：端内诱导安装苹果原生 `.mobileconfig` 配置描述文件

* **行为序列与强迫交互**：
  1. 受害者在 iPhone（`Settings > General > VPN & Device Management`）或 Mac（`System Settings > Profiles`）打开并批准安装随邮件下发的 `.mobileconfig` 文件。
  2. 凭借苹果原生设备配置机制，系统在低交互条件下一次性将攻击者预置的邮箱、通讯录与日历三类账户配置写入终端。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：邮箱、通讯录与日历静默持久化同步窃密

* **行为序列与强迫交互**：
  1. **恶意邮箱账户注入**：`com.apple.mail.managed` 载荷向 Apple Mail 绑定受控于 `mail.blutr[.]gr` 的 IMAP/SMTP 账户（端口 993/465），使攻击者能够监控或借该设备收发邮件。
  2. **非标 2080 端口通讯录与日历外泄**：`com.apple.carddav.account` 与 `com.apple.caldav.account` 载荷驱使系统后台经非标准 2080 端口连接攻击者基础设施，持续自动同步外传受害者全量联系人姓名、手机号与邮箱地址，并接管日历同步（同时具备向受害者日历注入恶意或误导性日程事件的能力）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **原生配置机制低交互滥用**：样本不依赖常规可执行木马，而是直接利用 iOS/macOS 合法的 XML 属性列表配置描述文件（`.mobileconfig`），组合 `com.apple.mail.managed`、`com.apple.carddav.account` 与 `com.apple.caldav.account` 三类系统原生载荷，在绕过传统终端查杀与钓鱼检测的同时建立持久化数据同步通道。
* **非标端口与域名伪装对抗**：攻击者刻意将 CardDAV 与 CalDAV 通信指向非标准加密端口 `2080` 以规避常规流量审计，并在前端跳转链中利用 cPanel 自动生成域名（`*.cprapid.com`）拼接仿冒微软 SSO 前缀与跟踪令牌提升欺骗性。
* **防御与治理要点**：企业邮件网关应直接拦截外部来源 `.mobileconfig` 附件，通过 MDM 策略禁止非受管描述文件安装，并在网络侧重点监控苹果终端发往陌生托管域及非标 2080 端口的 CardDAV/CalDAV 外连流量。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Analysis of a Microsoft-Impersonating Phishing Campaign Using Apple .mobileconfig Profiles for Mail, CardDAV & CalDAV Exfiltration - GitHub](https://github.com/osaljehani/phishing-apple-mobileconfig-breakdown)
