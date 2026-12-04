---
title: "[事件] 香港跨国公司Arup遭AI深度伪造多人视频会议骗走2亿港元案"
category: "金融欺诈"
hop: "Hop 30A"
active_period: "2024-01 – 2024-05"
region: "中国香港（英国工程公司 Arup 分部）"
target_os: "钓鱼邮件 / 多人视频会议软件 / 企业网银"
schema_version: v2.2
status: verified
sources_count: 2
tags:
  - 事件档案
  - 金融欺诈
  - "Hop 30A"
---

# [事件] 香港跨国公司Arup遭AI深度伪造多人视频会议骗走2亿港元案

> **归属类别**：`[金融欺诈] Financial Fraud` ｜ **活跃周期**：2024-01 – 2024-05 ｜ **主要波及地区**：中国香港（英国工程公司 Arup 分部） ｜ **目标端侧**：钓鱼邮件 / 多人视频会议软件 / 企业网银 ｜ **关联组织/家族**：AI 深度伪造企业 BEC 诈骗团伙

## 一、事件核心摘要

香港警方披露并经英国工程顾问公司 Arup 证实的全球标志性 AI 深度伪造企业大案：骗子先冒充英国总部 CFO 发机密转账邮件，见财务员工起疑后将其拉入一场**全员由公开音视频 AI 合成的多人视频会议**（假 CFO 及多名同事），彻底消除戒心诱使其分 15 笔转出 2 亿港元（约 2,560 万美元）。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 假 CFO 邮件提出机密转账：发送仿冒总部首席财务官的机密交易指令邮件。
- 2. 全员 AI 深度伪造视频会议：面对员工怀疑，拉起多人视频会议并用公开影像实时合成假 CFO 与同事面孔声音。
- 3. 高管背书执行 15 笔转账：财务员在“多人熟脸”联合背书下分 15 笔向 5 个账户汇出 2 亿港元。
- 4. 事后核实总部方知受骗：一周后向总部确认查无此交易遂报案。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 单案损失：2 亿港元（约 $2,560 万美元），分 15 笔转入 5 个银行账户。

## 四、一手权威报告逐字原话

> Like many other businesses around the globe, our operations are subject to regular attacks, including invoice fraud, phishing scams, WhatsApp voice spoofing and deepfakes.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- 3B Agent: 针对视频会议中涉及异常大额保密转账的指令，强制提示离线二次渠道（已知号码回拨/内部审批流）核验。

## 六、一手权威信源

- [UK engineering firm Arup falls victim to £20m deepfake scam - The Guardian](https://www.theguardian.com/technology/article/2024/may/17/uk-engineering-arup-deepfake-scam-hong-kong-ai-video)
- [Finance worker pays out $25 million after video call with deepfake CFO - CNN](https://www.cnn.com/2024/02/04/asia/deepfake-cfo-scam-hong-kong-intl-hnk)
