---
title: "[事件] 假冒FBI与区块链追损律所针对加密受害者二次收割诈骗近千万"
schema_version: "2.2"
hop: "Hop-35B"
category: "[金融欺诈] Financial Fraud"
is_apt: false
region: "美国/全球"
date: "2025-08"
tactics: ["Initial Access", "Impact"]
tags:
  - "Hop-35B"
  - "RealWorldCase"
---

# [事件] 假冒FBI与区块链追损律所针对加密受害者二次收割诈骗近千万

## 1. 事件摘要与核心载体
FBI IC3 于 2024 年 6 月与 2025 年 8 月连续预警，犯罪团伙精准锁定曾遭遇加密盗币的受害者，冒充律所或宣称获 FBI/监管机构授权追回资产，以预付律师费、税费或身份核验为由索要加密货币与礼品卡，仅 2023–2024 年间即造成逾 990 万美元二次损失。

## 2. 端侧交互行为链（4 阶段）
1. 获取或监控加密诈骗受害者信息，冒充专业追损律所或 FBI 授权机构主动联系 → 2. 出示伪造公文、官方徽标或虚构监管组织背书建立权威信任 → 3. 谎称已锁定被盗资产，但需先用加密货币或礼品卡预缴手续费、税费 → 4. 收款后失联或不断编造新名目实施连环二次收割。

## 3. 权威披露原话与诱骗信号
> Between February 2023 and February 2024, cryptocurrency scam victims who were further exploited by fictitious law firms reported losses totaling over $9.9 million, according to the FBI Internet Crime Complaint Center (IC3).

## 4. 3B Agent 端侧防御与检测要点
执法机关与正规机构绝不会收费追损或要求用加密货币/礼品卡缴税；3B Agent 识别“承诺追回被盗加密资产 + 要求先付手续费/加密转账”二次诈骗话术并强制拦截。

## 5. 权威一手信源
- [FBI IC3 PSA240624: Fictitious Law Firms Targeting Crypto Victims](https://www.ic3.gov/PSA/2024/PSA240624)
- [FBI IC3 PSA250813: Fictitious Law Firms Combine Multiple Exploitation Tactics](https://www.ic3.gov/PSA/2025/PSA250813)
