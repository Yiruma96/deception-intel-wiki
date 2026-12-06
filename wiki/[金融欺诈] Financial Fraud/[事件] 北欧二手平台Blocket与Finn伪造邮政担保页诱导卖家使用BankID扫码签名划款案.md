---
title: "[事件] 北欧二手平台Blocket与Finn伪造邮政担保页诱导卖家使用BankID扫码签名划款案"
schema_version: "2.3"
entry_type: "事件"
category: "[金融欺诈] Financial Fraud"
region: "瑞典 / 挪威"
date: "2024-10"
hop: "Hop-70B"
ui_self_check: "受害者在仿冒PostNord或平台Fiks ferdig快递担保收款页与BankID电子身份应用界面上，被买方已预付运费与货款需扫码验证身份入账的话术欺骗，在BankID内完成动态二维码签名导致银行账户资金被转空。"
---

# [事件] 北欧二手平台Blocket与Finn伪造邮政担保页诱导卖家使用BankID扫码签名划款案

## 0. §四.4 界面诱骗一句话自检
> 受害者在仿冒PostNord或平台Fiks ferdig快递担保收款页与BankID电子身份应用界面上，被买方已预付运费与货款需扫码验证身份入账的话术欺骗，在BankID内完成动态二维码签名导致银行账户资金被转空。

## 1. 事件摘要与核心载体
犯罪团伙在瑞典Blocket与挪威Finn二手平台锁定个人卖家，谎称异地购买已通过PostNord邮政或Fiks ferdig担保付款，发送附操作指南的钓鱼链接展示实时中继的BankID动态二维码，诱导卖家扫码签名接管网银划款。

## 2. 端侧交互行为链（4 阶段）
1. 假买家联系Blocket或Finn卖家声称使用邮政快递担保交易 → 2. 发送伪造操作说明与高仿快递收款确认网页链接 → 3. 页面弹出实时中继自网银转账或绑设备会话的BankID动态二维码 → 4. 卖家打开手机BankID扫码输入安全码完成签名导致存款被转走

## 3. 权威披露原话与界面诱骗信号
> på sidan uppmanas säljaren att både ange sitt kortnummer och använda sig av sitt BankId för att få sina pengar för frakten som köparen påstår sig ha betalat.

## 4. 3B Agent 端侧防御与检测要点
强化电子身份应用BankID签名摘要与发起端上下文一致性核验，当浏览器收款诱导页与BankID实际待签名转账或绑设备操作冲突时强制阻断。

## 5. 权威一手信源
- [Ökning av bedrägerier på marknadsplatser - Säkerhetskollen](https://sakerhetskollen.se/aktuella-brott/okning-av-bedragerier-pa-marknadsplatser)
- [Rådene som beskytter deg mot BankID-svindel - BankID.no](https://bankid.no/raadene-som-beskytter-deg-mot-bankid-svindel)
