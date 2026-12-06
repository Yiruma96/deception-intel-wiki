---
title: "[事件] 哈萨克斯坦国家收入局与金融监管局通报假冒Kaspi税务欠款弹窗与伪基站积分兑换钓鱼案"
schema_version: "2.3"
entry_type: "事件"
category: "[金融欺诈] Financial Fraud"
region: "哈萨克斯坦"
date: "2026-04"
hop: "Hop-71A"
ui_self_check: "受害者在社交渠道收到的伪造Kaspi银行税务欠费催缴通知点击支付标签或车载伪基站下发的银行积分兑换高仿网页中，被清缴欠税及限时兑换积分的话术诱导，点击确认支付或输入银行卡号、CVV与短信验证码导致存款被划扣。"
---

# [事件] 哈萨克斯坦国家收入局与金融监管局通报假冒Kaspi税务欠款弹窗与伪基站积分兑换钓鱼案

## 0. §四.4 界面诱骗一句话自检
> 受害者在社交渠道收到的伪造Kaspi银行税务欠费催缴通知点击支付标签或车载伪基站下发的银行积分兑换高仿网页中，被清缴欠税及限时兑换积分的话术诱导，点击确认支付或输入银行卡号、CVV与短信验证码导致存款被划扣。

## 1. 事件摘要与核心载体
哈萨克斯坦国家收入局与金融监管局通报两类端侧欺诈：骗子一是在移动端伪造Kaspi银行已开具欠税账单通知诱导点击支付扣款；二是利用车载伪基站每小时群发十万条仿冒Halyk银行与运营商积分兑换短信，导向钓鱼页套取卡密与短信码。

## 2. 端侧交互行为链（4 阶段）
1. 投递伪造Kaspi欠税账单通知或利用车载伪基站群发银行积分兑换短信 → 2. 受害者点击通知内支付按钮或短链跳转至高仿银行积分兑换页面 → 3. 界面诱导确认账单支付或依次输入个人识别号、银行卡号与CVV → 4. 截取一次性短信验证码完成无授权资金划扣与盗刷

## 3. 权威披露原话与界面诱骗信号
> Users who clicked the links were redirected to phishing sites and prompted to enter personal and banking details, including card numbers, CVV codes, and SMS verification codes.

## 4. 3B Agent 端侧防御与检测要点
核查税款应仅通过Kaspi或Halyk官方应用内置税费菜单查询，端侧基带与安全智能体应联合检测2G降级伪基站短信中的钓鱼链接并阻断填卡。

## 5. 权威一手信源
- [Inside Kazakhstan's First Regional Takedown of SMS Blaster Hackers - The Astana Times](https://astanatimes.com/2026/04/inside-kazakhstans-first-regional-takedown-of-sms-blaster-hackers/)
- [Attention! Scammers! Fake Kaspi Tax Arrears Notifications - GOV.KZ](https://www.gov.kz/org/kgd-zko/press/news/details/645528?lang=en)
