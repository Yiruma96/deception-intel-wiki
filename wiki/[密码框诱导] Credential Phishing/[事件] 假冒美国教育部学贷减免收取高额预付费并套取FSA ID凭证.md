---
title: "[事件] 假冒美国教育部学贷减免收取高额预付费并套取FSA ID凭证"
schema_version: "2.2"
hop: "Hop-36B"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "美国"
date: "2025-09"
tactics: ["Initial Access", "Credential Access"]
tags:
  - "Hop-36B"
  - "RealWorldCase"
---

# [事件] 假冒美国教育部学贷减免收取高额预付费并套取FSA ID凭证

## 1. 事件摘要与核心载体
FTC 2025 年多起执法通告（含 Superior Servicing 案逾 4,590 万美元金钱裁决及西班牙语借款人案逾 730 万美元）披露，诈骗团伙冒充美国教育部或贷款服务商，借学贷减免政策违规收取高额预付月费并诱骗借款人交出联邦学生资助账号凭证（FSA ID），不仅侵吞费用更直接接管其联邦助学账户。

## 2. 端侧交互行为链（4 阶段）
1. 经违规电销、短信及社媒广告冒充美国教育部或其合作服务商触达借款人 → 2. 虚构“独家减免资格/限时截止”制造焦虑承诺立即免除学贷 → 3. 违规收取高额预付服务费，并诱骗受害者交出 FSA ID 用户名密码与银行信息 → 4. 侵吞费用并接管联邦账户篡改联系信息，切断受害者与真实贷款机构联络。

## 3. 权威披露原话与诱骗信号
> FTC 2025 年消费者预警与执法通告未披露完整逐字推销话术原文。

## 4. 3B Agent 端侧防御与检测要点
申请联邦学贷减免完全免费，绝无需向第三方付费或交出 FSA ID 密码；端侧 Agent 对非 `.gov` 页面索取 FSA ID 凭证与预付减免费的行为直接阻断。

## 5. 权威一手信源
- [FTC Consumer Advice: Spotting Student Loan Scams](https://consumer.ftc.gov/consumer-alerts/2025/05/spotting-student-loan-scams)
- [FTC Press Release: Student Loan Forgiveness Scam Operators Banned (Sept 2025)](https://www.ftc.gov/news-events/news/press-releases/2025/09/operators-student-loan-forgiveness-scam-will-be-permanently-banned-debt-relief-industry-ordered-turn)
