---
title: "[事件] Allegro Lokalnie假买家投递高仿InPost代收款页骗取网银凭据与BLIK码案"
schema_version: "2.3"
entry_type: "事件"
category: "[金融欺诈] Financial Fraud"
region: "波兰"
date: "2025-01"
hop: "Hop-70B"
ui_self_check: "受害者在高仿InPost快递代收款与克隆波兰网银登录界面上，被商品已下单付款请登录所属银行领取货款的话术诱导，输入网银账号密码及BLIK即时支付码导致存款被异地提现。"
---

# [事件] Allegro Lokalnie假买家投递高仿InPost代收款页骗取网银凭据与BLIK码案

## 0. §四.4 界面诱骗一句话自检
> 受害者在高仿InPost快递代收款与克隆波兰网银登录界面上，被商品已下单付款请登录所属银行领取货款的话术诱导，输入网银账号密码及BLIK即时支付码导致存款被异地提现。

## 1. 事件摘要与核心载体
波兰金融监管局CSIRT KNF通报针对Allegro Lokalnie本地二手卖家的自动化钓鱼，骗子在商品上架后迅速发送伪造InPost快递代收货款链接，诱导卖家点选开户行并在克隆网银面板交出登录凭据与BLIK六位支付码。

## 2. 端侧交互行为链（4 阶段）
1. 假买家通过聊天或短信向Allegro Lokalnie卖家发送收款通知链接 → 2. 页面展示高仿InPost物流状态与代收款领款向导 → 3. 卖家在银行选择列表中点选开户行并输入网银登录账号密码 → 4. 卖家填入手机端生成的BLIK六位码或短信授权码触发ATM无卡提现

## 3. 权威披露原话与界面诱骗信号
> W przypadku podania danych bankowych trafiają one bezpośrednio do przestępców, którzy następnie starają się wykraść jak najwięcej pieniędzy z konta ofiary.

## 4. 3B Agent 端侧防御与检测要点
在端侧检测领取快递货款话术与网银登录框、BLIK付款码输入框串联出现的异常交互流，对非银行官方域名承载的支付网关高危告警。

## 5. 权威一手信源
- [Przegląd wybranych oszustw internetowych - Styczeń 2025 | CSIRT KNF](https://cebrf.knf.gov.pl/component/content/article/przeglad-wybranych-oszustw-internetowych-styczen-2025?catid=14:ostrzezenia-csirt&Itemid=101)
- [Uwaga na fałszywe strony popularnych portali sprzedażowych - PAP](https://www.pap.pl/aktualnosci/news%2C1431470%2Cuwaga-na-falszywe-strony-popularnych-portali-sprzedazowych-jest)
