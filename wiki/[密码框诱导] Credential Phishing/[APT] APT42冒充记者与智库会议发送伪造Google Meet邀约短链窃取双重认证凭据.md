---
title: "[APT] APT42冒充记者与智库会议发送伪造Google Meet邀约短链窃取双重认证凭据"
schema_version: "2.3"
entry_type: "APT"
hop: "Hop-56A"
category: "[密码框诱导] Credential Phishing"
is_apt: true
region: "美以及欧美智库与媒体界"
date: "2024-08"
ui_self_check: "受害者在Google Sites或短链跳转的高仿Google Meet入会与Gmail登录界面，被冒充知名记者或智库学者的视频访谈邀约话术诱导，输入邮箱账号密码及实时双重认证码。"
tags:
  - "Hop-56A"
  - "APT"
  - "UI诱骗合标"
---

# [APT] APT42冒充记者与智库会议发送伪造Google Meet邀约短链窃取双重认证凭据

## 0. §四.4 界面诱骗一句话自检
> 受害者在Google Sites或短链跳转的高仿Google Meet入会与Gmail登录界面，被冒充知名记者或智库学者的视频访谈邀约话术诱导，输入邮箱账号密码及实时双重认证码。

## 1. 事件摘要与核心载体
Google 威胁情报团队（GTIG / Mandiant）披露伊朗关联 APT42 行动：长期冒充媒体记者、人权研究员与智库组织者先期邮件沟通建信，随后发送嵌有 Google Sites 跳板或短链接的在线视频会议与文档审阅邀请，展示高仿 Google Meet 页面诱导目标输入 Gmail / Workspace 账密与 MFA 动态码。

## 2. 端侧交互行为链（4 阶段）
1. 冒充知名记者或智库学者发送无害访谈与闭门研讨邀约邮件建立信任 → 2. 投递嵌有 Google Sites 托管页或短链接的伪造在线视频会议地址 → 3. 渲染高仿 Google Meet 入会等候页并弹出伪造 Google/M365 重新登录框 → 4. 实时截取目标输入的邮箱密码与多因素验证码接管账户。

## 3. 权威披露原话与界面诱骗信号
> Upon entry, the user was presented with a fake Google Meet page and asked to enter their credentials, which were subsequently sent to the attackers.

## 4. 3B Agent 端侧防御与检测要点
高敏政学人员全面启用绑定域名的 FIDO2 硬件安全密钥/通行密钥，端侧浏览器校验视频会议落地页与认证模态框真实域名归属。

## 5. 权威一手信源
- [Google Cloud Mandiant: Untangling Iran's APT42 Operations](https://cloud.google.com/blog/topics/threat-intelligence/untangling-iran-apt42-operations)
- [Google TAG: Iranian-Backed Group Steps Up Phishing Campaigns](https://blog.google/threat-analysis-group/iranian-backed-group-steps-up-phishing-campaigns-against-israel-us/)
