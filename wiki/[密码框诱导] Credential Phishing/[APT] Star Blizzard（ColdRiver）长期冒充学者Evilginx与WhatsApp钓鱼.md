---
title: "[APT] Star Blizzard（ColdRiver）长期冒充学者Evilginx与WhatsApp钓鱼"
category: "密码框诱导"
hop: "Hop 27B"
active_period: "2019–2026"
region: "美英等北约国家外交官、智库学者、记者与 NGO"
target_os: "Web / WhatsApp"
actor_type: "APT"
schema_version: v2.2
status: verified
sources_count: 3
tags:
  - APT档案
  - 密码框诱导
  - "Hop 27B"
---

# [APT] Star Blizzard（ColdRiver）长期冒充学者Evilginx与WhatsApp钓鱼

> **归属类别**：`[密码框诱导] Credential Phishing` ｜ **活跃周期**：2019–2026 ｜ **主要波及地区**：美英等北约国家外交官、智库学者、记者与 NGO ｜ **目标端侧**：Web / WhatsApp ｜ **关联组织/家族**：Star Blizzard / ColdRiver（俄 FSB）

## 一、事件核心摘要

微软与 CISA AA23-341A 披露俄 FSB 第 18 中心 Star Blizzard 擅长长期冒充熟人或知名学者先发无附件邮件破冰，待建立信任后再发 Evilginx 反向代理链接或“加入 WhatsApp 群组”邀请，实时截获邮箱密码、MFA 令牌与会话 Cookie 或劫持 WhatsApp 账号。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 无附件身份潜伏破冰：冒充目标领域熟人或学者发正常问候邮件，降低戒备。
- 2. 信任升级投递外链：待受害者回复后发送文档链接或“加入 WhatsApp 群组”邀请。
- 3. Evilginx AiTM 或扫码关联：诱导在反向代理页输账密与 MFA 码，或扫描恶意二维码关联 WhatsApp。
- 4. 接管邮箱与二次钓鱼：截获会话 Cookie 窃取机密邮件，并用被盗账号向其通讯录继续鱼叉钓鱼。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 核心工具：Evilginx AiTM 反向代理 + WhatsApp 关联设备劫持。

## 四、一手权威报告逐字原话

> The Evilginx server allowed Star Blizzard to perform an adversary-in-the-middle (AiTM) attack on an authentication session to an email provider, enabling the actor to receive the necessary information to perform subsequent sign-ins to the target's email account, including the username, password, and MFA token, if MFA is used by the target.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- page-tagger: 识别高仿邮箱登录代理页；3B Agent: 预警“学术熟人突然发送外链登录查文档/扫码加 WhatsApp 群”。

## 六、一手权威信源

- [Star Blizzard increases sophistication and evasion in ongoing attacks - Microsoft](https://www.microsoft.com/en-us/security/blog/2023/12/07/star-blizzard-increases-sophistication-and-evasion-in-ongoing-attacks/)
- [New Star Blizzard spear-phishing campaign targets WhatsApp accounts - Microsoft](https://www.microsoft.com/en-us/security/blog/2025/01/16/new-star-blizzard-spear-phishing-campaign-targets-whatsapp-accounts/)
- [Russian FSB Cyber Actor Star Blizzard Continues Worldwide Spearphishing Campaigns - CISA AA23-341A](https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-341a)
