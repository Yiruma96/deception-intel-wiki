---
title: "[事件] Facebook二手平台假买家伪造Zelle商业账号升级邮件诈骗卖家"
schema_version: "2.2"
hop: "Hop-36B"
category: "[金融欺诈] Financial Fraud"
is_apt: false
region: "美国/北美"
date: "2024-10"
tactics: ["Initial Access", "Impact"]
tags:
  - "Hop-36B"
  - "RealWorldCase"
---

# [事件] Facebook二手平台假买家伪造Zelle商业账号升级邮件诈骗卖家

## 1. 事件摘要与核心载体
BBB 持续预警针对 Facebook Marketplace 卖家的“升级 Zelle 商业账号”骗局：假买家坚持用 Zelle 付款并索要卖家邮箱，随后发送伪造官方邮件谎称需“升级商业账号”且买家已代垫 250–300 美元升级费，施压卖家先将该笔费用“退还”买家以解锁全额货款，令卖家倒贴受损。

## 2. 端侧交互行为链（4 阶段）
1. 假买家迅速联系二手商品卖家，坚持用 Zelle 支付并索要卖家电子邮箱 → 2. 向卖家发送伪造的“Zelle 官方通知邮件”，谎称交易超额需升级商业账号且买家已代垫 $300 → 3. 持续施压催促卖家立即先将所谓“垫付升级费”转回给买家以解锁货款 → 4. 卖家转出真金白银后发现原货款从未存在，骗子迅速拉黑失联。

## 3. 权威披露原话与诱骗信号
> I received an email from [email protected] explaining that the funds were waiting, but the buyer had to send an additional $300 in order to upgrade my account because the transaction was over $600, and I would need a business account.

## 4. 3B Agent 端侧防御与检测要点
Zelle 等支付工具不存在付费升级“商业账号”以接收普通货款的机制；端侧邮件安全模型拦截发件域名非官方却宣称“需先退还升级费解锁到账”的伪造收款通知。

## 5. 权威一手信源
- [BBB Scam Alert: Crafty Scam Targeting Facebook Marketplace Sellers](https://www.bbb.org/article/scams/27212-scam-alert-how-to-spot-shady-buyers-on-facebook-marketplace)
- [BBB Scam Tracker: Case #673229](https://www.bbb.org/scamtracker/lookupscam/673229)
