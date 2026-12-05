---
title: "[事件] 荷兰与比利时银行客服反诈专员骗局Bankhelpdeskfraude年损2600万欧元"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-43A"
category: "[金融欺诈] Financial Fraud"
is_apt: false
region: "荷兰/比利时"
date: "2026-03"
tactics: ["Initial Access", "Impact"]
tags:
  - "Hop-43A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] 荷兰与比利时银行客服反诈专员骗局Bankhelpdeskfraude年损2600万欧元

## 1. 事件摘要与核心载体
荷兰银行业协会（NVB）与荷兰警方披露，2025 年荷兰银行客服冒充诈骗（Bankhelpdeskfraude）造成近 2,600 万欧元损失（波及约 5,900 名受害者），2026 年 3 月警方再抓捕涉案数十万欧元的团伙。骗子冒充银行安全部门谎称境外盗刷，诱导开启屏幕共享或转入所谓“安全账户”。

## 2. 端侧交互行为链（4 阶段）
1. 经社媒假广告或改号电话冒充银行反诈客服致电受害者 → 2. 谎称账户正遭遇境外盗刷需立即“锁定并转移资金” → 3. 诱导安装屏幕共享软件登录网银，或亲自将存款转入骗子控制的“安全账户” → 4. 资金瞬间被转走或线下派人上门收卡盗刷。

## 3. 权威披露原话与诱骗信号
> Je bank vraagt je nooit via telefoon of mail om geld over te maken of je inloggevens te delen.

## 4. 3B Agent 端侧防御与检测要点
正规银行绝不会通过电话或邮件要求将资金转入“安全账户”、共享网银屏幕或交出实体卡与密码。

## 5. 权威一手信源
- [Politie.nl: Arrests in Large-Scale Bank Helpdesk Fraud (Mar 2026)](https://www.politie.nl/nieuws/2026/maart/25/08-twee-aanhoudingen-in-onderzoek-naar-grootschalige-bankhelpdeskfraude.html)
- [Veilig Internetten (citing NVB): Bankhelpdeskfraude 2025 Losses](https://veiliginternetten.nl/bankhelpdeskfraude-kost-slachtoffer-steeds-meer-geld/)
