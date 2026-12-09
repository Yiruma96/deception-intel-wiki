# [事件] BulletProofLink（Anthrax）30万无限子域与双重窃取PhaaS平台

* **攻击类型**：一站式托管型钓鱼即服务（PhaaS）× 零字号 HTML 邮件混淆 × 通配符 DNS“无限子域”跳板重定向 × 企业账号高仿密码框窃密与“双重窃取（Double Theft）”变现
* **活跃时间与地区**：2018–2024（微软于 2021 年 9 月公开披露，其套件代码长期被持续复用） · 波及全球企业邮箱与云办公用户 · 平台提供 **100+ 套**高仿品牌登录模板，单次大规模钓鱼行动即可滥用 **300,000+** 个“无限子域（Infinite Subdomains）”
* **涉事软件与样本**：
  * 恶意平台与运营方：BulletProofLink（又称 Anthrax）托管式 PhaaS 平台
  * 伪装服务与目标平台：Microsoft 365（Outlook、OneDrive）、DocuSign 等逾 100 套高仿 Web 认证模板
  * 基础设施与端点特征：滥用被入侵域名的通配符 DNS 解析构造海量随机子域；URL 参数携带经 Base64 编码的受害者邮箱；后端凭据收集处理脚本路径 `email-list/finish-unv2.php`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：零字号不可见字符混淆邮件投递与个人邮箱编码链接

* **行为序列与强迫交互**：
  1. 使用 BulletProofLink（Anthrax）服务的攻击者向全球企业邮箱用户投递 HTML 格式钓鱼邮件。
  2. 邮件正文中嵌入零字号（font-size 为 0）的不可见干扰字符以打断常规邮件安全网关的文本与特征匹配，同时内嵌包含经 Base64 编码的受害者电子邮箱地址的唯一子域诱导链接。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：通配符 DNS“无限子域”海量跳板重定向

* **行为序列与强迫交互**：
  1. 受害者点击邮件中的唯一链接后，流量先命中攻击者控制或被入侵域名下的通配符 DNS 解析记录。
  2. 该机制支持在单次钓鱼行动中动态生成并滥用 **300,000+** 个随机子域（即“无限子域 / Infinite Subdomains”），通过多层跳转规避基于固定域名信誉的黑名单封堵，最终将受害者引导至平台托管的高仿目标服务登录页。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：高仿 M365 / DocuSign 登录框输入凭据与 PHP 端点回传

* **行为序列与强迫交互**：
  1. 跳转落地页加载 BulletProofLink 提供的 100+ 套高仿登录模板之一（典型场景为 Microsoft 365 Outlook、OneDrive 或 DocuSign 等企业协作登录框），并结合链接参数预设受害者邮箱账号，诱导其输入账号密码。
  2. 受害者提交登录表单后，所填凭据被即时发送至后端 `email-list/finish-unv2.php` 等 PHP 处理脚本完成收集。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：“双重窃取（Double Theft）”凭据截留与多方二次变现

* **行为序列与强迫交互**：
  1. 凭据进入 PhaaS 平台后端后，除了按订阅协议交付给发起本次钓鱼活动的付费客户外，BulletProofLink 运营商还会秘密截留一份相同的受害者账号密码副本。
  2. 运营商随后将截留的企业邮箱凭据副本集中打包，在地下黑产渠道进行二次售卖，形成“双重窃取（Double Theft）”的多重变现模式。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Catching the big fish: Analyzing a large-scale phishing-as-a-service operation - Microsoft Security Blog](https://www.microsoft.com/en-us/security/blog/2021/09/21/catching-the-big-fish-analyzing-a-large-scale-phishing-as-a-service-operation)
