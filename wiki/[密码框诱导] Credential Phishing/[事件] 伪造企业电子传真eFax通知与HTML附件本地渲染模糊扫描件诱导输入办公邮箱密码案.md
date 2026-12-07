---
title: "[事件] 伪造企业电子传真eFax通知与HTML附件本地渲染模糊扫描件诱导输入办公邮箱密码案"
schema_version: "2.3"
entry_type: "事件"
category: "[密码框诱导] Credential Phishing"
region: "北美 / 全球"
date: "2024-11"
hop: "Hop-73B"
ui_self_check: "受害者在本地浏览器打开的仿冒企业eFax电子传真HTML附件预览界面中，被模糊处理的传真扫描缩略图与请登录企业邮箱解锁完整机密传真件弹窗误导，在预填本人邮箱的伪造密码框中输入办公口令。"
---

# [事件] 伪造企业电子传真eFax通知与HTML附件本地渲染模糊扫描件诱导输入办公邮箱密码案

## 0. §四.4 界面诱骗一句话自检
> 受害者在本地浏览器打开的仿冒企业eFax电子传真HTML附件预览界面中，被模糊处理的传真扫描缩略图与请登录企业邮箱解锁完整机密传真件弹窗误导，在预填本人邮箱的伪造密码框中输入办公口令。

## 1. 事件摘要与核心载体
Proofpoint与Cofense披露高频针对高校与企业财务法务的电子传真钓鱼：攻击者发送高仿eFax新传真到达邮件及HTML附件，本地双击打开后渲染带页数元数据的模糊文档背景并弹出预填收件人邮箱的Microsoft登录遮罩窃取密码。

## 2. 端侧交互行为链（4 阶段）
1. 伪造加急商业合同或高校财务eFax电子传真通知诱导点开本地HTML附件 → 2. 浏览器本地渲染模糊传真扫描缩略图背景并叠加高仿微软办公登录框 → 3. 脚本自动预填受害者企业邮箱账号营造已识别组织身份的可信假象 → 4. 员工输入真实办公密码提交后凭据直传黑客服务器并重定向至正常文档

## 3. 权威披露原话与界面诱骗信号
> the attacker created a highly stylized message that looked like an eFax notification, which was delivered from a third-party sender

## 4. 3B Agent 端侧防御与检测要点
端侧智能体应重点拦截带有外部来源标记的本地协议HTML文件渲染云办公登录密码框的行为。

## 5. 权威一手信源
- [Preventing Vendor Email Compromise and Advanced Phishing (eFax Lures) - Proofpoint](https://www.proofpoint.com/us/blog/email-and-cloud-threats/preventing-vendor-email-compromise-advanced-phishing)
- [Phishing Attack Targets Microsoft Users Via HTML Attachment - Cofense](https://cofense.com/blog/phishing-attack-targets-microsoft-users-via-html-attachment)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Web_202607_GermanTravel_MuellerTouristik_Word15VML_MIMEBase64_HTMLPhish_3ee30b09|Web 2026-07 冒充德国旅游社 Müller-Touristik 客户账单 MIME-Base64 钓鱼附件 Anhang_add619f1_0.html（Microsoft Word 15 VML 滤镜包裹实样）]]（`2026-07-02` | `Web` | `3ee30b097c1f`）
- [[samples/[sample] Web_202607_GermanHealthcare_ARZdent_MIMEBase64_HTMLPhish_Luxcocinas_7616f0be|Web 2026-07 冒充德国汉堡牙科结算商 ARZ.dent GmbH（teemer）MIME-Base64 钓鱼附件 AR10-10584065_2.html（实名商事登记号 + 失陷站 luxcocinas[.]com 实样）]]（`2026-07-02` | `Web` | `7616f0be60de`）
- [[samples/[sample] Web_202607_GermanUtilityInvoice_MIMEBase64_HTMLPhish_SeekerTecBr_ce1c3fa6|Web 2026-07 德语公用事业账单 MIME-Base64 钓鱼附件 GER26GEC0003746.html（44.52 欧元催缴 + 失陷巴西站 seeker[.]tec[.]br/?u= 分流实样）]]（`2026-07-02` | `Web` | `ce1c3fa67f4b`）
- [[samples/[sample] Web_HTML_SoftHyphen_Shy_Entity_M365_WordPress_Exfil_202412_5102722b|Web 2024-12 软连字符 &shy; 与十进制实体拆分绕过凭据钓鱼 HTML（tmpCA68.HtM / P&shy;as&shy;sw&shy;ord 实样）]]（`5102722bb679`，`Web`，永久落盘验证）
- [[samples/[sample] WebHTML_HTMLSmuggling_MalformedTag_MixedHexBinary_287691ad|[sample] WebHTML_HTMLSmuggling_MalformedTag_MixedHexBinary_287691ad（127KB畸形标签HTML走私实样：</script/script><script ~~~>抗解析器语法+十六进制与二进制混合数组编码规避静态检测）]]（`sha256:287691ade84c` · 本地实样已落盘）
- [[samples/[sample] WebHTM_HTMLSmuggling_2026Jun_ItalianBonificoZip_2dee3209|[sample] WebHTM_HTMLSmuggling_2026Jun_ItalianBonificoZip_2dee3209（2026-06-22 意大利银行转账回单Bonifico_Bancario.htm：308KB HTML走私前端Blob动态拼装并自动触发下载ZIP）]]（`sha256:2dee3209d21d` · 本地实样已落盘）
- [[samples/[sample] WebPhish_DruckDiscountOrder_143f262b|[sample] WebPhish_DruckDiscountOrder_143f262b（仿德国印刷电商DruckDiscount24订单11086381发票附件HTML钓鱼样本）]]（`sha256:143f262b1a6b` · 本地实样已落盘）
- [[samples/[sample] WebPhish_CrystalReportRuRedirect_57ada9fe|[sample] WebPhish_CrystalReportRuRedirect_57ada9fe（德语Crystal Report Viewer财务账单钓鱼HTML导向俄域dsprostov.ru追踪链接）]]（`sha256:57ada9fecec0` · 本地实样已落盘）
- [[samples/[sample] WebPhish_OneMomentStealthLoader_c169def5|[sample] WebPhish_OneMomentStealthLoader_c169def5（11.8KB One moment please隐身反爬虫过渡加载页与XHR动态凭据跳转器）]]（`sha256:c169def52ddb` · 本地实样已落盘）
- [[samples/[sample] WebPhish_BlobSmuggleTokenGen_15137ac0|[sample] WebPhish_BlobSmuggleTokenGen_15137ac0（5.2KB HTML Blob走私与外联cdn-api-tokengenerator.us.com动态投递钓鱼凭据页）]]（`sha256:15137ac0af55` · 本地实样已落盘）
- [[samples/[sample] WebPhish_MIMEB64_CrystalReportERP_86d9c83d|[sample] WebPhish_MIMEB64_CrystalReportERP_86d9c83d（2026-07 MIME Base64封装Crystal Report Viewer企业ERP服务账单钓鱼HTML）]]（`sha256:86d9c83dc03e` · 本地实样已落盘）
- [[samples/[sample] WebPhish_MIMEB64_DBSchenker_a7ed7621|[sample] WebPhish_MIMEB64_DBSchenker_a7ed7621（2026-07 MIME Base64封装DB Schenker国际物流发票会话劫持HTML导向西班牙被黑域）]]（`sha256:a7ed76210808` · 本地实样已落盘）
- [[samples/[sample] WebPhish_MIMEB64_CircleKDEHOGA_01bba66a|[sample] WebPhish_MIMEB64_CircleKDEHOGA_01bba66a（2026-07 MIME Base64封装德语CircleK车队卡与DEHOGA协会会费账单钓鱼HTML）]]（`sha256:01bba66a32b0` · 本地实样已落盘）
- [[samples/[sample] WebPhish_AlibabaAntiBurpSandbox_77f91d20|[sample] WebPhish_AlibabaAntiBurpSandbox_77f91d20（605KB阿里巴巴B2B凭据钓鱼HTML：拆分globalThis eval/atob+反WebDriver/Phantom/Burp沙箱检测重定向about:blank）]]（`sha256:77f91d200d7a` · 本地实样已落盘）
- [[[sample] WebPhish_InvoiceAES_Telegram_db7d62a6]] — 72 KB 离线发票钓鱼文件 `INVOICE.HTML`，利用 `CryptoJS.AES.decrypt` 在浏览器端运行期动态解密 `SIGN IN TO VIEW DOCUMENT` 密码表单（预填目标 `mars@mv.ru`），先查 `api[.]ipify[.]org` 与 `ip-api[.]com` 富化受害者 IP 地理信息，再将凭据直传硬编码 Telegram Bot 接口。
- [[[sample] WebPhish_BayesianLuxuryNews_7dbfcd67]] — 2026-09-29 捕获的双扩展名钓鱼附件 `Payment Slip.pdf.html`，在正文塞入大段关于东南亚奢侈品消费的真实新闻文本实施**贝叶斯/NLP 文本投毒**，底层 JS 用 `Uint8Array([107,117,107])` + `TextDecoder` 定位锚点并解码 Base64 跳转至 `audviser[.]eu/images/POO.html` 窃密页。
- [[[sample] WebPhish_ReplyChainOETSV_8c4ce7b0]] — 2026-11-30 捕获的真实往来邮件劫持（Thread Hijacking）HTML 样本 `Rechnung AR 26-6955.html`，套用 Microsoft Office OMML 格式完整内嵌奥地利协会真实转账对话上下文，借 `?u=vc5ifi44...` 唯一追踪码引流至外域 `besbolkita[.]com` 窃取财务凭据。
- [[[sample] WebPhish_ReplyChainSpedition_42381393]] — 2026-11-09 同期德国物流公司财务会话劫持 HTML `Rechnung 32179.html`（含真实公司地址与电话签名及付款截止催促 `"Bitte bis 15.06 26 bez."`），滥用被入侵的合法 WordPress 站点 `beccamayfield[.]com/wordpress/?u=...` 跳板引流至凭据窃取页。
- [[[sample] WebSmuggle_OLE2Base64JS_5c2a5a4f]] — 4.58 MB 巨型 JavaScript 走私样本，将完整 Microsoft OLE2 复合办公文档（Base64 标志头 `0M8R4KGxGuE...` 对应魔数 `D0 CF 11 E0 A1 B1 1A E1`）整体内联于 `var b=...` 字符串中，在客户端离线还原投放规避网关附件查杀。
