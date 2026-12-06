---
title: "[事件] Wallapop假冒官方快递担保收款链接套取卖家信用卡与短信验证码案"
schema_version: "2.3"
entry_type: "事件"
category: "[金融欺诈] Financial Fraud"
region: "西班牙"
date: "2024-12"
hop: "Hop-70B"
ui_self_check: "受害者在伪造的Wallapop快递担保收款网页上，被买方已通过官方物流担保付款需绑定银行卡接收货款的话术欺骗，输入银行卡详情与银行短信验证码完成盗刷授权。"
---

# [事件] Wallapop假冒官方快递担保收款链接套取卖家信用卡与短信验证码案

## 0. §四.4 界面诱骗一句话自检
> 受害者在伪造的Wallapop快递担保收款网页上，被买方已通过官方物流担保付款需绑定银行卡接收货款的话术欺骗，输入银行卡详情与银行短信验证码完成盗刷授权。

## 1. 事件摘要与核心载体
西班牙国家网络安全研究所INCIBE通报针对Wallapop二手卖家的钓鱼骗局，假买家谎称已通过官方Wallapop Envíos快递担保付款，将卖家引至场外发送克隆收款链接，诱导录入银行卡全套凭据与3DS一次性短信验证码实施盗刷。

## 2. 端侧交互行为链（4 阶段）
1. 假买家在Wallapop私信声称使用官方快递担保购买商品 → 2. 以系统通知受阻为由索要手机号或邮箱发送外部克隆收款链接 → 3. 卖家在高仿收款界面输入银行卡号、有效期与CVV安全码 → 4. 卖家按页面提示填入银行下发的3DS短信验证码导致资金被盗刷

## 3. 权威披露原话与界面诱骗信号
> En dicho enlace, se le indica a la víctima que deberá introducir los datos de su tarjeta para poder realizarle una transferencia del dinero del supuesto comprador.

## 4. 3B Agent 端侧防御与检测要点
拦截由外部聊天软件唤起且要求收款方提交信用卡CVV及3DS短信消费授权码的仿冒二手快递担保页面。

## 5. 权威一手信源
- [Detectado nuevo método de fraude en tiendas de compraventa como Wallapop y Vinted - INCIBE](https://www.incibe.es/ciudadania/avisos/detectado-nuevo-metodo-de-fraude-en-tiendas-de-compraventa-como-wallapop-y)
- [Cómo puedo identificar un comportamiento sospechoso o estafa - Wallapop](https://ayuda.wallapop.com/hc/es-es/articles/360005310418--C%C3%B3mo-puedo-identificar-un-comportamiento-sospechoso-o-estafa)
