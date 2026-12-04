---
title: "[APT] Kimsuky（Emerald Sleet）假记者智库约稿与恶意HWP-LNK文档诱骗"
category: "APT攻击"
hop: "Hop 27A"
active_period: "2012–2026"
region: "韩、日、美智库学者、媒体记者与外交专家"
target_os: "Windows / Webmail"
actor_type: "APT"
incubation_mechanism: "长周期养号与定向武器化载体"
schema_version: v2.2
status: verified
sources_count: 2
tags:
  - APT档案
  - APT攻击
  - "Hop 27A"
---

# [APT] Kimsuky（Emerald Sleet）假记者智库约稿与恶意HWP-LNK文档诱骗

> **归属类别**：`[APT攻击] APT Campaigns`（候选孵化手法：长周期养号与定向武器化载体） ｜ **活跃周期**：2012–2026 ｜ **主要波及地区**：韩、日、美智库学者、媒体记者与外交专家 ｜ **目标端侧**：Windows / Webmail ｜ **关联组织/家族**：Kimsuky / Emerald Sleet（朝鲜 RGB）

## 一、事件核心摘要

CISA 与美韩联合公告深度披露朝鲜 Kimsuky 标志性“无毒破冰”鱼叉社工：先冒充知名记者或韩国智库研究员发送无附件正常邮件邀约采访或征求半岛政策意见，待专家回复后再发带恶意宏、HWP/LNK 或 Google Drive 链接的问卷，窃取凭据并配置邮箱自动转发。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 无毒破冰建立信任：盗用真实学者/记者签名发送不含附件的采访邀约（如 `Skype Interview requests of ...`）。
- 2. 定向跟进投递提纲：待目标回复同意后，发送附带采访提纲、问卷或云盘链接的后续邮件。
- 3. 附操作指引诱导触发：指导打开恶意 HWP/LNK/宏文档或在仿冒门户登录查看文档。
- 4. 潜伏转发与取消采访：植入 BabyShark 等后门、设置邮箱自动转发，临近采访日发信取消以掩盖异常。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 典型主题：`Skype Interview requests of [Redacted TV Show] in Seoul`；载荷：HWP/LNK/宏文档、BabyShark。

## 四、一手权威报告逐字原话

> Skype Interview requests of [Redacted TV Show] in Seoul

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- 3B Agent: 针对科研/智库/媒体用户识别“多轮无毒约稿后突转云盘/HWP/LNK 问卷并附打开教程”高阶社工。

## 六、一手权威信源

- [North Korean Advanced Persistent Threat Focus: Kimsuky - CISA AA20-301A](https://www.cisa.gov/news-events/cybersecurity-advisories/aa20-301a)
- [North Korea Using Social Engineering to Enable Hacking of Think Tanks, Academia, and Media - US/ROK Joint CSA](https://media.defense.gov/2023/Jun/01/2003234055/-1/-1/0/JOINT_CSA_DPRK_SOCIAL_ENGINEERING.PDF)
