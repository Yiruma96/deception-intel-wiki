---
title: "[事件] 假冒德国法定医保电子健康卡eGK停用换新钓鱼网页套取身份与银行卡密案"
schema_version: "2.3"
entry_type: "事件"
category: "[金融欺诈] Financial Fraud"
region: "德国"
date: "2026-05"
hop: "Hop-75A"
ui_self_check: "参保人在邮件链接打开的高仿德国法定医疗保险电子健康卡换发网页中，被旧版健康卡即将失效需在线验证并支付寄送费以维持医保待遇的话术诱导，填入住址身份资料与银行卡信息。"
---

# [事件] 假冒德国法定医保电子健康卡eGK停用换新钓鱼网页套取身份与银行卡密案

## 0. §四.4 界面诱骗一句话自检
> 参保人在邮件链接打开的高仿德国法定医疗保险电子健康卡换发网页中，被旧版健康卡即将失效需在线验证并支付寄送费以维持医保待遇的话术诱导，填入住址身份资料与银行卡信息。

## 1. 事件摘要与核心载体
德国消费者中心钓鱼雷达披露针对法定医疗保险参保人的新版电子健康卡换领骗局，钓鱼网页伪装成主流医保机构门户，以旧卡停用中断报销相威胁诱导用户填写身份信息及支付微额制卡邮费。

## 2. 端侧交互行为链（4 阶段）
1. 冒充德国法定医疗保险机构发送新版电子健康卡上线通知邮件 → 2. 诱导点击升级按钮跳转高仿医保参保人资料核验网页 → 3. 要求录入姓名、出生日期、住址及电话完成实名登记 → 4. 跳转小额制卡邮费收银台套取银行卡号或网银授权盗刷

## 3. 权威披露原话与界面诱骗信号
> Wir informieren Sie, dass eine neue Version Ihrer Gesundheitskarte jetzt verfügbar ist.

## 4. 3B Agent 端侧防御与检测要点
端侧页面打标器在识别德语区医保换卡主题网页同时索要信用卡或网银扣款信息时，应立即给出政务换卡钓鱼告警。

## 5. 权威一手信源
- [Phishing-Radar: Aktuelle Warnungen (Gesundheitskarte) - Verbraucherzentrale](https://www.verbraucherzentrale.de/phishingradar-archiv-71872)
- [Vorsicht bei neuer Gesundheitskarte von der Krankenkasse: Betrugsversuche mit Phishing-Mails - inFranken](https://www.infranken.de/ratgeber/technik/internet-handy/vorsicht-bei-neuer-gesundheitskarte-von-der-krankenkasse-betrugsversuche-mit-phishing-mails-art-5903128)
