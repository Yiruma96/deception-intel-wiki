---
title: "[事件] 法国Cybermalveillance警示仿冒Ameli医保卡换卡补费网页窃取账号与银行卡"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-55A"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "法国"
date: "2024-06"
ui_self_check: "受害者在仿冒法国医疗保险Ameli或FranceConnect的网页表单界面，被“新版Carte Vitale医保卡待寄送需填表付微额邮费或待领报销款”话术诱导，输入Ameli凭证与银行卡密。"
tags:
  - "Hop-55A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] 法国Cybermalveillance警示仿冒Ameli医保卡换卡补费网页窃取账号与银行卡

## 0. §四.4 界面诱骗一句话自检
> 受害者在仿冒法国医疗保险Ameli或FranceConnect的网页表单界面，被“新版Carte Vitale医保卡待寄送需填表付微额邮费或待领报销款”话术诱导，输入Ameli凭证与银行卡密。

## 1. 事件摘要与核心载体
法国国家网络恶意行为援助平台（Cybermalveillance.gouv.fr）持续警示高频仿冒国家医保（Assurance Maladie / Ameli）钓鱼行动：群发“新版 Carte Vitale 医保卡已备妥”或“医疗报销待入账”短信导流高仿 Ameli 与 FranceConnect 页面，诱骗输入政务身份凭据并填写银行卡号与 CVV 支付小额制卡邮寄费实施盗刷。

## 2. 端侧交互行为链（4 阶段）
1. 群发冒充法国 Assurance Maladie 的医保报销待领或 Carte Vitale 更新短信 → 2. 点击进入高仿 Ameli 配色及 FranceConnect 统一身份认证钓鱼网页 → 3. 表单诱导输入医保登录凭证，并以寄送实体新卡需付邮费为由索要银行卡全套信息 → 4. 窃取 FranceConnect 政务身份及银行卡密发起线上盗刷或假银行顾问二次诈骗。

## 3. 权威披露原话与界面诱骗信号
> Assurance Maladie : Votre nouvelle carte vitale est disponible. Remplissez ce formulaire afin de rester couvert.

## 4. 3B Agent 端侧防御与检测要点
端侧校验证务统一登录框域名是否严格归属 `ameli.fr` 与 `franceconnect.gouv.fr`，拦截借“医保卡制卡邮费”名义采集信用卡 CVV 的欺诈表单。

## 5. 权威一手信源
- [Cybermalveillance.gouv.fr: L'hameçonnage aux couleurs d'Ameli / Carte Vitale](https://www.cybermalveillance.gouv.fr/tous-nos-contenus/actualites/hameconnage-assurance-maladie-ameli)
