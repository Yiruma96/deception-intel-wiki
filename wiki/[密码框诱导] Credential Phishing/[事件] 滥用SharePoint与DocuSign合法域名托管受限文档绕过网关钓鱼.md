---
title: "[事件] 滥用SharePoint与DocuSign合法域名托管受限文档绕过网关钓鱼"
schema_version: "2.2"
hop: "Hop-36A"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "欧美/全球企业"
date: "2024-10"
tactics: ["Defense Evasion", "Credential Access"]
tags:
  - "Hop-36A"
  - "RealWorldCase"
---

# [事件] 滥用SharePoint与DocuSign合法域名托管受限文档绕过网关钓鱼

## 1. 事件摘要与核心载体
微软 2024 年 10 月与 Proofpoint 2025 年 7 月披露，钓鱼团伙广泛滥用 SharePoint、OneDrive、Dropbox 与 DocuSign 等合法云协作域名托管“仅查看/受限访问”诱饵文档，借高信誉域名绕过邮件网关，再经文内按钮跳转至 Tycoon 等 AiTM 高仿登录页劫持企业凭证与 MFA 会话。

## 2. 端侧交互行为链（4 阶段）
1. 利用已失陷企业邮箱发送含合法 SharePoint/OneDrive 链接或仿冒 DocuSign 签名邀请的邮件 → 2. 受害者打开托管在真实云厂商域名上的只读受限诱饵文件 → 3. 点击文档内“查看完整文件/电子签署”按钮跳转至 AiTM 高仿登录页 → 4. 实时拦截企业账密与 MFA 会话令牌，接管租户账号继续横向扩散。

## 3. 权威披露原话与诱骗信号
> Microsoft has observed campaigns misusing legitimate file hosting services increasingly use defense evasion tactics involving files with restricted access and view-only restrictions.

## 4. 3B Agent 端侧防御与检测要点
端侧浏览器安全引擎需追踪从合法云盘文档内二次跳转至非官方登录域名的重定向链，并对高仿微软/谷歌登录表单实施视觉与域名一致性强校验。

## 5. 权威一手信源
- [Microsoft Security Blog: File Hosting Services Misused for Identity Phishing](https://www.microsoft.com/en-us/security/blog/2024/10/08/file-hosting-services-misused-for-identity-phishing/)
- [Proofpoint: Microsoft OAuth App Impersonation Campaign](https://www.proofpoint.com/us/blog/threat-insight/microsoft-oauth-app-impersonation-campaign-leads-mfa-phishing)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Web_202608_MicrosoftForms_DocuSignPDF_AustrianExhibition_CloudCredPhish_b87caf1b|Web 2026-08 滥用微软官方表单 forms[.]cloud[.]microsoft 的假 DocuSign 电子签 PDF（Austrian Exhibition Experts GmbH 1.60 MB 云托管凭据钓鱼实样）]]（`2026-08-12` | `Web` | `b87caf1be3de`）
- [[[sample] WebPhish_SVG_PowerApps365_a7184bef]] — 32 KB 薪酬福利主题 SVG 附件 `Revised _payment_and_Benefitschart.pdf______-.svg`，用大量重复 `Padding padding padding` 稀释哈希，按移动/桌面端 UA 分流并导向托管于微软官方云域名下的仿冒登录站 `loginmicrosft365[.]powerappsportals[.]com`。
