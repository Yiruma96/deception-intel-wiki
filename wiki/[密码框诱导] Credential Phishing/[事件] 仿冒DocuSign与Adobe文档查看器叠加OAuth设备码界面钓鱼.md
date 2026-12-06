---
title: "[事件] 仿冒DocuSign与Adobe文档查看器叠加OAuth设备码界面钓鱼"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-48B"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "全球企业"
date: "2026-05"
ui_self_check: "受害者在仿 DocuSign/Adobe 文档页面，被“签署代码/登录查看”诱导在官方页输入代码授权恶意应用。"
tags:
  - "Hop-48B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] 仿冒DocuSign与Adobe文档查看器叠加OAuth设备码界面钓鱼

## 0. §四.4 界面诱骗一句话自检
> 受害者在仿 DocuSign/Adobe 文档页面，被“签署代码/登录查看”诱导在官方页输入代码授权恶意应用。

## 1. 事件摘要与核心载体
Proofpoint 2026 年 5 月披露 EvilTokens 与 ODx 等套件大规模提供高仿 Adobe/DocuSign 文档查看落地页模板，诱导受害者在微软官方 `devicelogin` 界面输入代码完成授权，10 天内即现 7 种变体。

## 2. 端侧交互行为链（4 阶段）
1. 邮件 PDF 或二维码诱导访问 → 2. 过 Cloudflare 过滤页进入仿 DocuSign/Adobe 文档界面 → 3. 弹窗提示“输入代码查看/签署文件” → 4. 跳转官方页输码交出账号访问令牌。

## 3. 权威披露原话与界面诱骗信号
> The platform offers various landing pages and themes for customers including Microsoft, Adobe, DocuSign, etc.

## 4. 3B Agent 端侧防御与检测要点
任何电子签或 PDF 查看器绝不需要用户跳转至 `microsoft.com/devicelogin` 输入 8 位设备代码。

## 5. 权威一手信源
- [Proofpoint: Device Code Phishing Evolution (DocuSign/Adobe Lures)](https://www.proofpoint.com/us/blog/threat-insight/device-code-phishing-evolution-identity-takeover)

### 实测在野样本逆向剖析（直接挂载）
- [[[sample] WebPhish_AdobeSecuredPDF_8f04100e]] — 2026-07-19 捕获的 135 KB 采购发票主题离线 HTML 附件 `Purchase_Order_Invoice_1025.html`，高仿 `Adobe Security` 加密扫描件门户，将受害者企业邮箱 `gri@irbre.com` 锁定为只读 `<input readonly>` 并强迫输入密码解锁 `Scanned Document02901.pdf`。
