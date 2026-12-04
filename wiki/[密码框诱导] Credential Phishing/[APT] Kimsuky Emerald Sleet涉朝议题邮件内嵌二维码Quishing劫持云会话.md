---
title: "[APT] Kimsuky Emerald Sleet涉朝议题邮件内嵌二维码Quishing劫持云会话"
schema_version: "2.3"
entry_type: "APT"
hop: "Hop-38B"
category: "[密码框诱导] Credential Phishing"
is_apt: true
region: "美韩/智库与政府"
date: "2026-01"
tactics: ["Initial Access", "Credential Access"]
tags:
  - "Hop-38B"
  - "APT"
---

# [APT] Kimsuky Emerald Sleet涉朝议题邮件内嵌二维码Quishing劫持云会话

## 1. 事件摘要与核心载体
FBI IC3 2026 年 1 月专项快报（CSA 260108）披露朝鲜 APT Kimsuky（Emerald Sleet）针对美韩政府、高校与智库专家广泛采用邮件内嵌恶意二维码（Quishing），绕过企业邮件网关并迫使目标换用未装 EDR 的个人手机扫码登录仿冒云门户窃取会话令牌。

## 2. 端侧交互行为链（4 阶段）
1. 发送高度定制的涉朝外交政策或学术讨论鱼叉邮件，正文嵌入恶意二维码图片 → 2. 诱导专家使用缺乏企业安全防护的个人手机扫码 → 3. 移动端浏览器打开定制高仿 Microsoft 365/Okta 页面套取凭据与会话令牌 → 4. 重放令牌绕过 MFA 接管云邮箱并向联系人二次扩散钓鱼。

## 3. 权威披露原话与诱骗信号
> embedded malicious Quick Response (QR) codes

## 4. 3B Agent 端侧防御与检测要点
企业网关启用图像二维码自动解码检测，高危目标避免用个人手机扫描工作邮件内要求重新登录云邮箱的二维码，并强制部署 FIDO2 硬件密钥。

## 5. 权威一手信源
- [FBI IC3 FLASH CSA 260108: Kimsuky Quishing Campaigns (PDF)](https://www.ic3.gov/CSA/2026/260108.pdf)
