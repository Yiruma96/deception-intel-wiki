# [APT] Callisto假冒国际关系学者投递云盘加密评阅文档跳转高仿登录框窃取密码与MFA案

* **攻击类型**：国家背景对抗中继（AiTM）凭据与 MFA 劫持（社媒侦察建信 + 云盘“预览失败”PDF 诱饵 + 开放重定向隐藏 + EvilGinx 高仿机构登录框）
* **活跃时间与地区**：2017 年起持续活跃（2022 年初以来瞄准超 30 个机构与大量个人账户；2022 年 7 月起被监测到新增 38 个专用钓鱼域名；另涉 2021 年 5 月与 2022 年 5 月两起信息战泄密事件） · 核心聚焦北约成员国（尤以美国、英国为主），波及波罗的海、北欧与东欧，并在 2022 年俄乌冲突前夕及期间针对乌克兰政府及支援机构 · 微软向受影响客户发出的国家背景攻击通知中 30% 投递至个人消费级邮箱账户；受害行业集中于国防与情报咨询、NGO/IGO、智库、高等教育、俄罗斯事务专家、前情报官员及海外俄罗斯公民
* **涉事软件与样本**：归属俄罗斯关联威胁组织 `Callisto Group`（亦称 `SEABORGIUM` / `Star Blizzard`、`TA446`、`COLDRIVER`、`TAG-53`）；核心钓鱼中继框架为 `EvilGinx`；侦察与投递滥用平台包括 LinkedIn（虚假账号 `Westley Dyck`）、Microsoft OneDrive、Google Drive、Google 开放重定向（Open Redirect）、Protonmail 与 URL 短链；基础设施由 NameCheap、Porkbun、REG.RU、regway 注册，集中托管于 `AS52000`（MIRhosting）与 `AS54290`（HOSTWINDS）等 10 个 ASN，全量配发 Let's Encrypt X.509 TLS 证书，约 87%（33/38）采用双词连字符命名模式；代表性钓鱼与仿冒域名含 `drive-globalordnance[.]com`（仿冒美国军工供应商 Global Ordnance 登录页）、`umopl-drive[.]com`、`sangrail-share[.]com`、`dtgruelle-drive[.]com`、`cija-docs[.]com`、`blueskynetwork-shared[.]com`、`dns-mvd[.]ru`、`mvd-redir[.]ru`、`cache-dns[.]com`、`cache-pdf[.]com`、`docs-shared[.]com`、`documents-preview[.]com`、`drive-share[.]live`、`officeonline365[.]live`、`proton-viewer[.]com`、`protection-office[.]live`、`safelinks-protect[.]live`、`relogin-dashboard[.]online` 等

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：OSINT 侦察、虚假身份构建与多轮互动建信

* **行为序列与强迫交互**：
  1. 攻击前通过社交媒体、公开名录及开源情报（OSINT）梳理目标的远端社交网络与行业圈层。微软与 LinkedIn 协作发现该组织创建虚假领英档案（如化名为某机构研究助理 `Westley Dyck` 的账号）实施行业定向侦察，相关账号随后被平台封禁。
  2. 在主流消费级邮箱服务商处注册与目标领域相关或匹配拟冒充学者姓名的邮箱别名，有时会重新启用沉寂长达一年的历史邮箱账号以提升可信度。
  3. **个人目标多轮建信**：针对个人或消费级邮箱目标，首封邮件先发出无害寒暄，提及目标关注的学术/地缘议题并故意提到一个“未附上的附件”；待受害者回复提醒或参与讨论建立信任后，再发出携带恶意链接或附件的后续邮件。
  4. **机构权威直接投递**：针对特定组织内部目标时，攻击者改用权威口吻直接冒充该机构负责人，向筛选出的员工群发网络安全主题的钓鱼邮件。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 个人目标首轮邮件仅寒暄并谈及收件人关注的议题，同时提及一份“实际上并不存在的附件”（"starting the conversation with a benign email message, typically exchanging pleasantries before referencing a non-existent attachment while highlighting a topic of interest to the target"），诱使收件人回复开启多轮对话。
> * 组织目标则直接冒充机构负责人发送网络安全主题邮件，以内部权威口吻要求查看邮件内附链接或文档。

![阶段 1 实景（报告原图）：Microsoft 与 LinkedIn 联合披露的 Callisto（SEABORGIUM）用于行业定向侦察的虚假领英档案 Westley Dyck](../../assets/report_screenshots/p2_cred/www-microsoft-com-0137a8eda7_8b325259.png)

#### 阶段 2：三大路径投递云盘诱饵与“PDF 预览失败”门槛页

* **行为序列与强迫交互**：
  1. **邮件正文直链/短链**：在冒充个人通信或高仿 OneDrive 分享通知的邮件正文中嵌入超链接，并借助 URL 短链或开放重定向隐藏真实域名。
  2. **本地 PDF 附件诱饵（如 2022 年俄乌冲突主题）**：在邮件中直接附加 PDF 文件，打开后展示标准 PDF 图标与仿冒文档托管平台（如 OneDrive）的“预览失败”界面，诱导目标点击按钮或链接跳转查看全文。
  3. **OneDrive 托管 PDF + Google 重定向跳板**：在邮件正文中附上指向攻击者控制 OneDrive 账号的合法共享链接；受害者打开云盘内的 PDF 后，同样看到伪装“预览失败”的提示界面，其中内嵌 Google URL 开放重定向链接，用以绕过邮件安全网关的静态 URL 检查并把流量引向窃密服务器。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 诱饵 PDF 仿冒 OneDrive 等文件托管平台视觉样式，向受害者展示“文档预览失败”提示画面，诱导其点击页面按钮或链接跳转验证以打开文件（"the victim is presented with what appears to be a failed preview message, enticing the target to click the link to be directed to the credential-stealing infrastructure"）。

#### 阶段 3：反沙箱指纹校验与 EvilGinx 高仿登录框/MFA 实时窃取

* **行为序列与强迫交互**：
  1. 受害者点击诱饵链接后，落地服务器会先对浏览行为进行指纹探测（browser fingerprinting），过滤并规避安全厂商的自动化浏览与沙箱引爆。
  2. 通过校验后，攻击者部署的 `EvilGinx` 反向代理钓鱼框架向目标呈现与目标机构或邮箱服务商完全一致的高仿登录门户——例如 Recorded Future 在 `drive-globalordnance[.]com` 上捕获的高仿美国军工武器供应商 Global Ordnance 品牌 Microsoft 登录界面。
  3. 受害者在伪造登录框输入邮箱账号、密码及实时多因素认证（MFA）验证码后，EvilGinx 实时截获凭据与已认证会话 Cookie；窃密完成后页面随即跳转至真实网站或合法文档以掩盖异常。
* **真实诱骗原话 / 界面文案**：原文未披露高仿登录页逐字弹窗文案（页面完整镜像目标机构 SSO 或消费级邮箱官方登录界面）。

#### 阶段 4：持久信箱接管、死信箱转发监控与情报泄密

* **行为序列与强迫交互**：
  1. 攻击者利用截获的凭据或会话 Cookie 直接登录受害者工作邮箱或消费级邮箱（可触发 `"Stolen session cookie was used"` 异常会话告警），批量导出收件箱邮件与附件。
  2. 在部分案例中，攻击者在失陷邮箱内设置自动转发规则，将往来邮件持续投递至攻击者控制的“死信箱（dead drop）”账户，并对前情报官员等高频使用的敏感邮件列表（mailing-list）实施长期收集与二次定向渗透。
  3. 攻击者亦利用前期建立的伪装账号直接参与多方涉密邮件讨论，在各方不知情的情况下获取高价值情报对话。
  4. 除传统间谍窃密外，部分失陷数据被用于“黑客与泄密（Hack-and-Leak）”信息战：包括 2021 年 5 月泄露疑似英国政治组织 PDF 文档，以及 2022 年 5 月公开 2018–2022 年间疑似窃自多名英国脱欧派高层支持者 Protonmail 账户的邮件并在社交媒体放大传播。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Disrupting SEABORGIUM's ongoing phishing operations | Microsoft Security Blog](https://www.microsoft.com/en-us/security/blog/2022/08/15/disrupting-seaborgiums-ongoing-phishing-operations)
  * [Exposing TAG-53's Credential Harvesting Infrastructure | Recorded Future](https://www.recordedfuture.com/research/exposing-tag-53-credential-harvesting-infrastructure-for-russia-aligned-espionage-operations)
