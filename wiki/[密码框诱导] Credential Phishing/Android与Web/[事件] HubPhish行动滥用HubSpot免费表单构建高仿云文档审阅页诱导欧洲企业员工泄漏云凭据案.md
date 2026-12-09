# [事件] HubPhish行动滥用HubSpot免费表单构建高仿云文档审阅页诱导欧洲企业员工泄漏云凭据案

* **攻击类型**：凭据钓鱼（Credential Phishing）/ 合法云表单托管滥用（HubSpot Free Form Builder）与高仿 Outlook Web App（OWA）云凭据收割
* **活跃时间与地区**：2024年6月爆发并达峰值，持续活跃至2024年9月（Unit 42 于2024年12月18日披露，Check Point 于2024年12月23日收录） · 欧洲多国（明确涉及德国、英国企业及法国公证处），重点针对汽车制造、化工及工业复合制造行业 · 遥测命中至少 20,000 名欧洲企业目标用户，识别至少 17 个活跃 HubSpot 免费表单链接、3 个定向恶意 PDF 样本及 18 个关联服务器 IP
* **涉事软件与样本**：
  * **被滥用合法服务与伪装品牌**：HubSpot Free Form Builder（`https://share-eu1.hsforms[.]com/<FORM-ID>`，共 17 个活跃表单）、DocuSign / `DocuHandler- Company .-Dashboard Notifications <no-reply@docshandles.co.uk>`、Microsoft Azure / Outlook Web App（OWA）
  * **定向恶意 PDF 附件（SHA-256）**：`Zoomtan.pdf`（`b2ca9c6859598255cd92700de1c217a595adb93093a43995c8bb7af94974f067`）、`Belzona.pdf`（`f3f0bf362f7313d87fcfefcd6a80ab0f18bc6c5517d047be186f7b81a979ff91`）、`Pcc.pdf`（`deff0a6fbf88428ddef2ee3c4d857697d341c35110e4c1208717d9cce1897a21`）
  * **一级重定向域名（多采用 `.buzz` 顶级域）**：`technicaldevelopment.industrialization[.]buzz`、`vigaspino[.]com/2doc5/index.php`、`technicaldevelopment.rljaccommodationstrust[.]buzz`、`purchaseorder.vermeernigeria[.]buzz`、`asdrfghjk3wr4e5yr6uyjhgb.mhp-hotels[.]buzz`、`purchaseorder.europeanfreightleaders[.]buzz`、`orderspecification.tekfenconstruction[.]buzz`、`d2715zbmeirdja.cloudfront[.]net`、`docusharepoint.fundament-advisory[.]buzz`、`wr43wer3ee.cyptech[.]com[.]au`、`orderconfirmation.dgpropertyconsultants[.]buzz`、`espersonal[.]org/doc0024/index.php`、`orderconfirmating.symmetric[.]buzz`
  * **二级凭据收割域名**：`docs.doc2rprevn[.]buzz?username=`、`9qe.daginvusc[.]com/miUxeH/`、`vomc.qeanonsop[.]xyz/?hh5=IY&username=ian@deloitte.es`、`sensational-valkyrie-686c5f.netlify[.]app/?e=`
  * **关联基础设施与特征**：防弹主机（Bulletproof VPS，`167.114.27[.]228`、`144.217.158[.]133`、`208.115.208[.]118`、`13.40.68[.]32`、`18.67.38[.]155`、`91.92.245[.]39`、`91.92.244[.]131`、`91.92.253[.]66`、`94.156.71[.]208`、`91.92.242[.]68`、`188.166.3[.]116`、`104.21.25[.]8`、`172.67.221[.]137`、`49.12.110[.]250`、`74.119.239[.]234`、`208.91.198[.]96`、`94.46.246[.]46`）、异常登录 User-Agent `Client=OWA;Action=ViaProxy`、涉事外站 `forklog[.]com`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装电子签名邮件投递与紧迫度诱导点击

* **行为序列与强迫交互**：
  1. 攻击者向欧洲汽车制造、化工及工业复合制造行业的约 20,000 名企业用户批量投递钓鱼邮件，邮件普遍带有制造紧迫感的主题，且 SPF、DKIM 校验均为 `Fail`、DMARC 为 `Temporary error`。
  2. 邮件采用针对目标企业的定制化话术与邮箱格式，通过两种载体承载诱饵链接：一种是随信附带以目标企业名称命名的伪装 DocuSign 恶意 PDF 文件（`CompanyName.pdf`，例如 `Zoomtan.pdf`、`Belzona.pdf`、`Pcc.pdf`）；另一种是在邮件正文中直接嵌入仿冒电子签名通知的 HTML 模板（如伪装发件人 `DocuHandler- Company .-Dashboard Notifications <no-reply@docshandles.co.uk>`）。
  3. 页面中央设置高对比度的 `"VIEW DOCUMENT"` 或 `"VIEW DOCUMENTS"` 按钮，催促收件人立即点击审阅并完成电子签名。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼邮件主题与紧迫性字段】**
> * `"Completion Required XXXXXXXXX "`（需要完成 XXXXXXXXX）
> * `"Completion Required -View and complete June 21, 2024 at 03:02:42 AM"`（需要完成 - 请于2024年6月21日凌晨03:02:42查看并完成）
> * `"immediate action required"`（需要立即采取行动）
>
> **【仿冒 DocuSign PDF 诱饵弹窗文案】**
> * `"Secure Document Received"`（已收到安全文档）
> * `"You have a new document to review and sign"`（您有一份新文档待审阅并签署）
> * `"VIEW DOCUMENT"`（查看文档）
>
> **【嵌入式 HTML 钓鱼邮件页面文案】**
> * `"Company Docu Portal"`（公司文档门户）
> * `"A Document Was Shared with your Company to Preview."`（已向贵公司共享一份文档供预览。）
> * `"VIEW DOCUMENTS"`（查看文档）
> * `"Hello, Please complete with your electronic signature by following the link above. Mank Thanks and Regards!"`（您好，请点击上方链接完成您的电子签名。谨致谢意！）

![阶段 1 实景（报告原图）：伪装 DocuHandler / DocuSign 电子签名通知的嵌入式 HTML 钓鱼邮件截图](../../assets/report_screenshots/p2_cred/unit42-paloaltonetworks--cfd3c5cfd0_b7cead9b.png)

![阶段 1-4 实景（报告原图）：滥用 HubSpot 免费表单中转至高仿 OWA 登录页窃取凭据的完整攻击流程](../../assets/report_screenshots/p2_cred/unit42-paloaltonetworks--cfd3c5cfd0_03eee3c8.png)

#### 阶段 2：合法 HubSpot 免费表单托管页中转与二选一授权诱导

* **行为序列与强迫交互**：
  1. 受害者点击邮件正文或 PDF 附件中的 `"VIEW DOCUMENT"` 后，浏览器被引导至托管在合法营销平台 HubSpot Free Form Builder 下的真实域名链接（格式为 `https://share-eu1.hsforms[.]com/FORM-ID`），借高信誉云平台域名绕过企业邮件网关与常规 URL 检测。
  2. 该合法托管表单（已核验至少 17 个活跃变体）并未直接索要密码，而是设置一道单选确认题，询问受害者是否获授权查看并下载发送至其工作邮箱的敏感公司文档，下方放置醒目的橙色提交跳转按钮，诱导受害者主动确认并前往“微软安全云”查看文档。
* **真实诱骗原话 / 界面文案**：

> **【HubSpot 免费表单询问与跳转按钮文案】**
> * `"Are your Authorized to view and download sensitive Company Document sent to Your Work Email? *"`（您是否已获授权查看并下载发送至您工作邮箱的敏感公司文档？*）
> * `"Yes"` / `"No"`（单选按钮选项）
> * `"View Document On Microsoft Secured Cloud"`（在微软安全云上查看文档）

#### 阶段 3：两级域名重定向与定制化高仿 OWA / 公证处登录页窃密

* **行为序列与强迫交互**：
  1. 受害者点击 `"View Document On Microsoft Secured Cloud"` 后，表单将其重定向至攻击者部署在防弹主机上的基础设施；部分攻击链使用两级重定向（Level 1 → Level 2）抵达最终的凭据收割页。
  2. 一级重定向 URL 常将目标组织名称嵌入 `.buzz` 顶级域名中（如 `hxxps://<victim>.buzz/doc0024/index.php`、`hxxps://<victim>.buzz/2doc5/index.php`）并附带 `submissionGuid` 参数，子域名使用 `purchaseorder.`、`orderspecification.`、`docusharepoint.`、`orderconfirmation.` 等商务词汇增强可信度。
  3. 二级重定向页（如 `docs.doc2rprevn[.]buzz?username=`、`sensational-valkyrie-686c5f.netlify[.]app/?e=`）通过 URL 参数预填受害者邮箱地址，并渲染高仿 Microsoft Outlook Web App（OWA）登录框诱导输入 Microsoft Azure 云账户密码；此外，针对法国公证处（notaries in France）的独立变体页面复用了同一套注册一级域名基础设施，以法语界面提示通知并要求输入邮箱完成连接。
* **真实诱骗原话 / 界面文案**：

> **【高仿 Microsoft Outlook Web App 登录框界面文案】**
> * `"Outlook Web App"`
> * `"Email address"`（电子邮件地址）
> * `"Password"`（密码）
> * `"Private computer(What is this?)"`（私人计算机（这是什么？））
> * `"Sign in"`（登录）
> * `"©2024 Microsoft"`
>
> **【原文转述话术】**
> * 针对法国公证处的钓鱼变体页面展示法语通知消息，提示用户填写电子邮件地址并点击连接；其余企业定向页面则附带贴合目标公司品牌与邮箱命名格式的主题对话。

#### 阶段 4：Microsoft Azure 云租户接管、绑定受控认证设备与权限拉锯

* **行为序列与强迫交互**：
  1. 攻击者使用托管钓鱼重定向页面的同一套防弹主机服务器，配合与受害企业所在国家一致的 VPN 代理及自定义 User-Agent 字符串 `Client=OWA;Action=ViaProxy` 直接连接受害者的 Microsoft Azure 云租户环境（部分未完全对齐的请求触发了不可能旅行者 SSO、首次非常用国家登录及首次陌生 ASN 登录告警）。
  2. 成功登录 Azure 后，攻击者在受害者账户中添加新的身份验证方法并绑定攻击者受控设备，使后续登录呈现出“来自受信任设备”的状态，以维持持久化云访问。
  3. 当受害企业 IT 团队发现异常并试图重置或收回账户控制权时，攻击者立即发起密码重置操作与 IT 人员展开控制权拉锯战（tug-of-war）；同时，攻击者还从同一套钓鱼主机基础设施持续扫描受害企业公开暴露的云应用自动化托管控制面板，并在某一被攻陷环境中访问俄乌双语加密货币新闻站点 `forklog[.]com`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段针对终端用户的追加诱骗话术。

---

### 真实样本静态逆向与代码对抗特征

* **邮件认证头异常特征**：钓鱼邮件原始属性中的 `AuthDetails` 明确暴露发信域伪造痕迹：
```json
"Subject": "Completion Required XXXXXXXXX ",
"AuthDetails": [
  {
    "Name": "SPF",
    "Value": "Fail"
  },
  {
    "Name": "DKIM",
    "Value": "Fail"
  },
  {
    "Name": "DMARC",
    "Value": "Temporary error"
  }
]
```
* **钓鱼页面源码与重定向机制**：Unit 42 从两台仍在线的钓鱼主机服务器中提取了高仿 OWA 登录页源码（`index.php`），两份样本结构完全一致，均在代码中使用 **Base64 编码的 URL** 负责凭据收集及向恶意 OWA 页面跳转，URL 路径模板如下：
```text
hxxps://<victim>.buzz/doc0024/index.php
hxxps://<victim>.buzz/2doc5/index.php
```
* **云端接管异常 HTTP User-Agent**：攻击者连接受害者云端环境时在 SSO 请求中携带非标准客户端标识：
```text
Client=OWA;Action=ViaProxy
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Palo Alto Networks Unit 42 - Effective Phishing Campaign Targeting European Companies](https://unit42.paloaltonetworks.com/european-phishing-campaign)
  * [Check Point Research - Threat Intelligence Report on HubSpot Free Form Builder Abuse](https://research.checkpoint.com/2024/23rd-december-threat-intelligence-report)
