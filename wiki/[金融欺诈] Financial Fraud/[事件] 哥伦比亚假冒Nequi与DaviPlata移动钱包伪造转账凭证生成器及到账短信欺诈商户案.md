---
title: "[事件] 哥伦比亚假冒Nequi与DaviPlata移动钱包伪造转账凭证生成器及到账短信欺诈商户案"
schema_version: "2.3"
entry_type: "事件"
category: "[金融欺诈] Financial Fraud"
region: "哥伦比亚"
date: "2024-02"
hop: "Hop-71A"
ui_self_check: "受害商户在收银核验顾客手机屏幕展示的高仿Nequi或DaviPlata付款成功界面及本人手机收到的伪造入账确认短信时，被包含逼真交易审批号与系统延迟到账的话术蒙蔽，未核实钱包真实余额变动即交付高价值商品。"
---

# [事件] 哥伦比亚假冒Nequi与DaviPlata移动钱包伪造转账凭证生成器及到账短信欺诈商户案

## 0. §四.4 界面诱骗一句话自检
> 受害商户在收银核验顾客手机屏幕展示的高仿Nequi或DaviPlata付款成功界面及本人手机收到的伪造入账确认短信时，被包含逼真交易审批号与系统延迟到账的话术蒙蔽，未核实钱包真实余额变动即交付高价值商品。

## 1. 事件摘要与核心载体
拉美安全机构披露针对哥伦比亚超千万用户移动钱包Nequi与DaviPlata的端侧视觉欺诈：犯罪分子使用专门的假凭证生成应用输入商户手机号与金额，生成带审批编号的逼真付款成功动态界面并同步向商户发送伪造到账短信骗走商品。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者在欺诈生成器应用内输入目标商户手机号与待付商品金额 → 2. 端侧屏幕实时渲染与正版Nequi或DaviPlata完全一致的付款成功回执界面 → 3. 同步向商户手机触发一条伪造的转账成功确认短信增强可信度 → 4. 借口钱包系统高峰期入账延迟几分钟诱导商户当场交货离店

## 3. 权威披露原话与界面诱骗信号
> La más común es una app creada por los ciberdelincuentes la cual genera comprobantes de pago de estas dos aplicaciones y se ven y funcionan como si fueran reales.

## 4. 3B Agent 端侧防御与检测要点
商户切勿仅凭买方屏幕回执或普通文本短信放行商品，必须在端侧打开本人Nequi或DaviPlata官方应用刷新账单明细核实真实余额入账。

## 5. 权威一手信源
- [Nequi y DaviPlata: estafas con apps de comprobantes falsos - Micronet Cybersecurity Blog](https://blog.grupomicronet.com/es/peligros-de-nequi-y-daviplata)
