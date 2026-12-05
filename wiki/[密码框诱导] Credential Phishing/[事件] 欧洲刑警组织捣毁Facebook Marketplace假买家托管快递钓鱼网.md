---
title: "[事件] 欧洲刑警组织捣毁Facebook Marketplace假买家托管快递钓鱼网"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-50A"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "欧洲/乌克兰"
date: "2024-12"
ui_self_check: "受害者在 Marketplace 转跳的高仿托管网页，被“买家已付款需填卡收款”话术诱导交出银行卡信息。"
tags:
  - "Hop-50A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] 欧洲刑警组织捣毁Facebook Marketplace假买家托管快递钓鱼网

## 0. §四.4 界面诱骗一句话自检
> 受害者在 Marketplace 转跳的高仿托管网页，被“买家已付款需填卡收款”话术诱导交出银行卡信息。

## 1. 事件摘要与核心载体
欧洲刑警组织 2024 年 12 月联合乌克兰警方抓获 9 名运营社媒二手钓鱼网页的嫌犯：假买家在 Facebook Marketplace 聊单后发送高仿托管/快递收款链接，诱骗卖家输入银行卡号、余额与验证码盗刷。

## 2. 端侧交互行为链（4 阶段）
1. 二手平台遇假买家迅速拍单 → 2. 聊天窗口发送高仿平台托管/快递收款链接 → 3. 卖家误信收款需验卡，在假网页填入卡密与余额 → 4. 银行账户资金瞬间被盗转。

## 3. 权威披露原话与界面诱骗信号
> Exploiting Facebook Marketplace, the criminals used phishing techniques to trick victims into sharing their banking details

## 4. 3B Agent 端侧防御与检测要点
二手交易平台收款绝不需要点击买家发来的外部网页链接输入本人银行卡密码与余额。

## 5. 权威一手信源
- [Europol: Nine Arrested for Social Media Marketplace Phishing](https://www.europol.europa.eu/media-press/newsroom/news/nine-arrested-in-ukraine-for-running-social-media-phishing-scams)
