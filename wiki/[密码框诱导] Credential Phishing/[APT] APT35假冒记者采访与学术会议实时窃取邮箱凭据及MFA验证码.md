---
title: "[APT] APT35假冒记者采访与学术会议实时窃取邮箱凭据及MFA验证码"
category: "[密码框诱导] Credential Phishing"
prefix: "[APT]"
hop: "Hop-62A"
region: "欧美及中东高校、智库与媒体"
date: "2024-01"
created: "2026-12-06"
tags:
  - "密码框诱导"
  - "Hop-62A"
  - "端侧界面诱骗"
  - "APT"
---

# [APT] APT35假冒记者采访与学术会议实时窃取邮箱凭据及MFA验证码

## 0. §四.4 界面诱骗一句话自检

> 研究人员在多轮假冒记者采访与学术会议沟通建立信任后，被共享采访提纲链接导流至高仿邮箱登录与短信二次验证钓鱼页面，被诱导实时输入账号密码与MFA码。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-62A` ｜ **活跃地区**：欧美及中东高校、智库与媒体 ｜ **时间**：`2024-01`
- **核心摘要**：APT35（Charming Kitten / Mint Sandstorm）长期冒充知名记者或学者与政策研究人员开展多轮邮件沟通，待建立信任后推送高仿邮箱登录与两步验证页面，实时套取账号密码、短信验证码或诱导下载恶意文件。

## 2. 端侧用户诱导行为链（四步法）

1. 冒充知名记者或智库专家发起多轮个性化邮件沟通 → 2. 借共享采访提纲或会议文档名义发送钓鱼链接 → 3. 受害者在高仿邮箱登录及短信验证界面输入凭据 → 4. 攻击者实时接管目标邮箱与云端资料

## 3. 一手通报与诱骗话术原话

> The novel phishing campaign to steal email accounts of public figures around the world.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

为高价值科研与媒体账号强制启用抗钓鱼硬件安全密钥（FIDO2），并由端侧检测针对主流邮箱登录页与两步验证界面的高仿克隆页面。

## 5. 一手核验信源

1. [Certfa Lab: Fake Interview: The New Activity of Charming Kitten](https://blog.certfa.com/posts/fake-interview-the-new-activity-of-charming-kitten/)
2. [Microsoft Security Blog: New TTPs observed in Mint Sandstorm campaign](https://www.microsoft.com/en-us/security/blog/2024/01/17/new-ttps-observed-in-mint-sandstorm-campaign-targeting-high-profile-individuals-at-universities-and-research-orgs/)
