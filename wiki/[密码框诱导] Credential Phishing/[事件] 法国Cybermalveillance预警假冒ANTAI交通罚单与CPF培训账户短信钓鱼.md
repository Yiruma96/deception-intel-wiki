---
title: "[事件] 法国Cybermalveillance预警假冒ANTAI交通罚单与CPF培训账户短信钓鱼"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-43A"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "法国"
date: "2026-03"
tactics: ["Initial Access", "Credential Access"]
tags:
  - "Hop-43A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] 法国Cybermalveillance预警假冒ANTAI交通罚单与CPF培训账户短信钓鱼

## 1. 事件摘要与核心载体
法国官方反诈平台 Cybermalveillance 2025 年报披露，钓鱼攻击占全年民众求助总量的三分之一：高发假冒 ANTAI 交通罚单短信以逾期加罚恐吓跳转高仿页面窃取银行卡信息（实扣 135 欧元并触发二次假银行客服追杀），同步伴随 CPF 职业培训账户凭证钓鱼。

## 2. 端侧交互行为链（4 阶段）
1. 群发仿冒法国交通违章机构 ANTAI 的逾期罚单短信威胁高额滞纳金 → 2. 诱导点击仿冒域名页面填写姓名、地址与银行卡完整信息 → 3. 后台实时扣划 135 欧元并保留卡片凭据 → 4. 利用窃取的个人资料进一步冒充银行反诈专员致电套取动态验证完成大额盗刷。

## 3. 权威披露原话与诱骗信号
> La victime est informée du prétendu non-paiement d'une amende à régulariser sans tarder sous peine de majoration.

## 4. 3B Agent 端侧防御与检测要点
法国官方交通罚单仅通过纸质挂号信或官方 `.gouv.fr` 门户通知，绝不经陌生短信外链催缴；端侧拦截非 `.gouv.fr` 域名仿冒交管罚单的卡密表单。

## 5. 权威一手信源
- [Cybermalveillance.gouv.fr: Phishing Annual Report 2025/2026](https://www.cybermalveillance.gouv.fr/tous-nos-contenus/actualites/hameconnage-phishing-ra26)
