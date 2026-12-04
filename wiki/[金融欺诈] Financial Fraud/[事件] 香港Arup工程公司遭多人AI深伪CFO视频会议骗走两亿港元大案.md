---
title: "[事件] 香港Arup工程公司遭多人AI深伪CFO视频会议骗走两亿港元大案"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-40A"
category: "[金融欺诈] Financial Fraud"
is_apt: false
region: "中国·香港"
date: "2024-05"
tactics: ["Initial Access", "Impact"]
tags:
  - "Hop-40A"
  - "RealWorldCase"
---

# [事件] 香港Arup工程公司遭多人AI深伪CFO视频会议骗走两亿港元大案

## 1. 事件摘要与核心载体
香港警方与 CNN 2024 年披露全球标志性多人深度伪造企业财务诈骗案：跨国工程巨头 Arup 香港分公司财务人员先收到冒充英国 CFO 的机密交易邮件，随后受邀进入多人视频会议，屏幕上 CFO 及多名熟面孔同事竟全部为 AI 实时合成角色，令其彻底打消疑虑分 15 笔汇出 2 亿港元（约 2,560 万美元）。

## 2. 端侧交互行为链（4 阶段）
1. 冒充英国总部 CFO 向香港财务发送涉及机密交易的钓鱼邮件 → 2. 为打消员工疑虑，邀请进入包含“CFO 与多名熟面孔同事”的多人实时深伪视频会议 → 3. 在集体高层背书下指令分 15 笔向指定账户秘密汇出 2 亿港元 → 4. 事后向总部核实才揭穿整场视频会议除受害人外全员皆假。

## 3. 权威披露原话与诱骗信号
> (In the) multi-person video conference, it turns out that everyone [he saw] was fake,

## 4. 3B Agent 端侧防御与检测要点
企业大额跨境支付必须实施独立于视频会议之外的财务 ERP 多人加密审批与带外电话回拨机制，不能再将视频面签视为免核验信任凭证。

## 5. 权威一手信源
- [CNN: British Engineering Giant Arup Revealed as $25M Deepfake Victim](https://edition.cnn.com/2024/05/16/tech/arup-deepfake-scam-loss-hong-kong-intl-hnk)
- [CNN: Finance Worker Pays Out $25M After Deepfake CFO Video Call](https://www.cnn.com/2024/02/04/asia/deepfake-cfo-scam-hong-kong-intl-hnk)
