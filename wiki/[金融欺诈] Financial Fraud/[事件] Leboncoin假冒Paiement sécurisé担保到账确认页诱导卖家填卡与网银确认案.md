---
title: "[事件] Leboncoin假冒Paiement sécurisé担保到账确认页诱导卖家填卡与网银确认案"
schema_version: "2.3"
entry_type: "事件"
category: "[金融欺诈] Financial Fraud"
region: "法国"
date: "2026-06"
hop: "Hop-70B"
ui_self_check: "受害者在复刻个人商品图的高仿Leboncoin安全支付确认页及手机银行强认证弹窗中，被资金已托管冻结需验证银行卡解锁入账及假客服电话话术诱导，提交卡密并点击手机银行验证按钮导致被盗刷。"
---

# [事件] Leboncoin假冒Paiement sécurisé担保到账确认页诱导卖家填卡与网银确认案

## 0. §四.4 界面诱骗一句话自检
> 受害者在复刻个人商品图的高仿Leboncoin安全支付确认页及手机银行强认证弹窗中，被资金已托管冻结需验证银行卡解锁入账及假客服电话话术诱导，提交卡密并点击手机银行验证按钮导致被盗刷。

## 1. 事件摘要与核心载体
法国Cybermalveillance通报分类信息网Leboncoin假买家骗局，攻击者以官方Paiement sécurisé担保交易为诱饵发送自动嵌入卖家商品实拍图的高仿收款页，配合假顾问来电诱导卖家输入卡密并在手机银行放行扣款请求。

## 2. 端侧交互行为链（4 阶段）
1. 假买家谎称已通过Leboncoin担保付款并索要卖家联系方式 → 2. 发送自动嵌入卖家商品实拍图的高仿担保收款解锁页面 → 3. 卖家按页面提示填写银行卡号、有效期与安全码 → 4. 假客服来电施压诱导卖家在手机银行应用点击确认授权完成盗刷

## 3. 权威披露原话与界面诱骗信号
> de faux vendeurs ou acheteurs cherchent à pirater les comptes de leurs interlocuteurs en les orientant vers des sites d'hameçonnage pour le paiement ou la confirmation du paiement

## 4. 3B Agent 端侧防御与检测要点
针对收款类网页索取银行卡CVV而非IBAN收款账号的行为建立端侧规则拦截，并在通话中叠加手机银行支出强认证弹窗时触发阻断。

## 5. 权威一手信源
- [Le piratage de comptes en ligne en 2025 - Cybermalveillance.gouv.fr](https://www.cybermalveillance.gouv.fr/tous-nos-contenus/actualites/donnees-perso-piratage-compte-ra25)
