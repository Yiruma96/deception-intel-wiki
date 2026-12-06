---
title: "[事件] 攻击者滥用Microsoft Sway云端简报内嵌发票二维码诱导手机扫码登录高仿企业SSO窃密案"
schema_version: "2.3"
entry_type: "事件"
category: "[密码框诱导] Credential Phishing"
region: "北美与亚洲"
date: "2024-08"
hop: "Hop-72A"
ui_self_check: "受害者在电脑端打开Microsoft Sway云端简报界面时，被请使用手机扫描二维码审阅受保护商业单据的话术诱导，在手机浏览器高仿微软单点登录框中输入账号密码与双因素验证码。"
---

# [事件] 攻击者滥用Microsoft Sway云端简报内嵌发票二维码诱导手机扫码登录高仿企业SSO窃密案

## 0. §四.4 界面诱骗一句话自检
> 受害者在电脑端打开Microsoft Sway云端简报界面时，被请使用手机扫描二维码审阅受保护商业单据的话术诱导，在手机浏览器高仿微软单点登录框中输入账号密码与双因素验证码。

## 1. 事件摘要与核心载体
Netskope披露2024年7月滥用Microsoft Sway官方云端简报的钓鱼流量激增2000倍，攻击者在Sway页面内嵌伪造商业单据二维码实施Quishing，将交互转移至缺乏安全管控的员工个人手机，通过透明代理登录框窃取M365凭据与MFA令牌。

## 2. 端侧交互行为链（4 阶段）
1. 投递指向微软官方Sway云端简报域名的商业单据共享通知 → 2. Sway画布展示受保护文件提示与内嵌二维码诱导员工掏出手机扫码 → 3. 经Cloudflare Turnstile屏障将手机浏览器引流至透明代理登录页 → 4. 在高仿Microsoft 365单点登录框实时截取密码与双因素认证码

## 3. 权威披露原话与界面诱骗信号
> in July 2024, we observed a 2,000-fold increase in traffic to unique Microsoft Sway phishing pages. The pages we investigated were targeting Microsoft 365 accounts.

## 4. 3B Agent 端侧防御与检测要点
移动端浏览器应部署扫码跳转URL同源核验与视觉品牌比对，企业侧强制启用绑定域名的FIDO2认证阻断手机扫码AiTM会话劫持。

## 5. 权威一手信源
- [Phishing in Style: Microsoft Sway Abused to Deliver Quishing Attacks - Netskope Threat Labs](https://threatlabs.netskope.com/blog/2024/08/phishing-in-style-microsoft-sway-abused-to-deliver-quishing-attacks)
- [Quishing Campaign Abuses Microsoft Sway to Host Phishing Pages - SecurityWeek](https://www.securityweek.com/quishing-campaign-abuses-microsoft-sway-to-host-phishing-pages/)
