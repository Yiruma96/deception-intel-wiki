---
title: "[事件] 奥地利通报假冒FinanzOnline与ÖGK退费网银签名盗转案"
category: "[金融欺诈] Financial Fraud"
prefix: "[事件]"
hop: "Hop-68A"
region: "奥地利"
date: "2026-10"
created: "2026-12-06"
tags:
  - "金融欺诈"
  - "Hop-68A"
  - "端侧界面诱骗"
---

# [事件] 奥地利通报假冒FinanzOnline与ÖGK退费网银签名盗转案

## 0. §四.4 界面诱骗一句话自检

> 受害者在高仿奥地利FinanzOnline或ÖGK医保退费引流的假冒网银登录界面及手机签名弹窗中，被核验入账账户领取补贴的话术诱导输入网银凭据并批准转账签名。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-68A` ｜ **活跃地区**：奥地利 ｜ **时间**：`2026-10`
- **核心摘要**：攻击者假冒奥地利FinanzOnline气候奖金或ÖGK医保退费发送限期申领通知，导流至高仿网银登录页套取凭据，并诱导受害者在手机端批准网银签名转空账户。

## 2. 端侧用户诱导行为链（四步法）

1. 冒充奥地利财政部FinanzOnline或医保机构ÖGK发送气候奖金与高额退费通知 → 2. 以申领截止日期逼近且不支持信用卡入账为由诱导点击核验链接 → 3. 导流至高仿奥地利本地银行登录页面窃取受害者网银账号与PIN码 → 4. 攻击者后台发起实时转账并诱导受害者在手机银行App中批准数字签名

## 3. 一手通报与诱骗话术原话

> Ziel sind Kreditkartendaten, Logins für Onlinebanking oder die Durchführung von Überweisungen.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧应针对邮件或短信外链跳转的银行登录页面执行证书与域名真实性比对，并在手机网银签名界面突出显示转出金额与收款方异常。

## 5. 一手核验信源

1. [BMF | Hinweis: Bearbeitungsfrist Klimabonus 2026 endet bald - Watchlist Internet](https://www.watchlist-internet.at/phishing/bmf-hinweis-bearbeitungsfrist-klimabonus-2026-endet-bald/)
2. [ÖGK | Rückerstattung - Phishing - Watchlist Internet](https://www.watchlist-internet.at/phishing/oegk-rueckerstattung/)
