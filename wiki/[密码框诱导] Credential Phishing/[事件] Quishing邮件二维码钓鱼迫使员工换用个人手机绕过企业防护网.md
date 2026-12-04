---
title: "[事件] Quishing邮件二维码钓鱼迫使员工换用个人手机绕过企业防护网"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-40B"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "全球企业"
date: "2024-11"
tactics: ["Initial Access", "Defense Evasion"]
tags:
  - "Hop-40B"
  - "RealWorldCase"
---

# [事件] Quishing邮件二维码钓鱼迫使员工换用个人手机绕过企业防护网

## 1. 事件摘要与核心载体
微软与 Proofpoint 披露，二维码钓鱼（Quishing）已成为绕过文本 URL 邮件网关的高频手法（微软日均拦截约 150 万次尝试）：攻击者在邮件正文或 PDF 附件嵌入二维码，以“MFA 重置/薪资核验”诱导员工掏出未装企业 EDR 的个人手机扫码，利用手机小屏隐蔽域名特征窃取凭证。

## 2. 端侧交互行为链（4 阶段）
1. 将高仿登录页 URL 编码为二维码图片嵌入邮件正文或 PDF 附件绕过网关扫描 → 2. 以“双因素认证即将过期/查看薪资单”施压诱导掏出个人手机扫码 → 3. 手机小屏隐藏异常域名且脱离企业代理监控，打开 AiTM 高仿登录页 → 4. 窃取企业账号密码与活跃会话令牌。

## 3. 权威披露原话与诱骗信号
> The normal warning signs users might notice on larger screens can often go unnoticed on mobile devices.

## 4. 3B Agent 端侧防御与检测要点
邮件安全网关需开启图像/PDF 内嵌二维码自动解码检测，移动端浏览器启用反钓鱼域名高亮与抗钓鱼 Passkey 认证。

## 5. 权威一手信源
- [Microsoft Security Blog: Innovating to Address QR Code Phishing](https://www.microsoft.com/en-us/security/blog/2024/11/04/how-microsoft-defender-for-office-365-innovated-to-address-qr-code-phishing-attacks/)
- [Proofpoint: What Is Quishing (QR Phishing)?](https://www.proofpoint.com/us/threat-reference/quishing)
