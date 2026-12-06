---
title: "[事件] 假冒高校跨境学费门户与Flywire折扣代缴页面骗取留学生信用卡与汇款案"
schema_version: "2.3"
entry_type: "事件"
category: "[金融欺诈] Financial Fraud"
region: "英美及跨境留学圈"
date: "2026-04"
hop: "Hop-75A"
ui_self_check: "留学生在社交群代缴中介提供的伪造跨境学费支付回单界面与虚假校方缴费门户中，被九折内部汇率代缴学费已成功入账的截图诱导，向诈骗分子汇出大额学费或交出教务门户账号密码。"
---

# [事件] 假冒高校跨境学费门户与Flywire折扣代缴页面骗取留学生信用卡与汇款案

## 0. §四.4 界面诱骗一句话自检
> 留学生在社交群代缴中介提供的伪造跨境学费支付回单界面与虚假校方缴费门户中，被九折内部汇率代缴学费已成功入账的截图诱导，向诈骗分子汇出大额学费或交出教务门户账号密码。

## 1. 事件摘要与核心载体
跨境教育支付平台与英国高校发布联合反诈警示，诈骗团伙在留学生社群打出内部优惠汇率代缴学费广告，诱导学生交出校方门户凭据并用盗刷黑卡生成短暂到账假象，待学生结清款项后原交易遭拒付追缴。

## 2. 端侧交互行为链（4 阶段）
1. 在新生社交群发布九折优惠汇率代缴海外高校学费广告 → 2. 索要学生教务账单门户凭据或发送伪造跨境缴费确认页面 → 3. 利用被盗信用卡发起支付并在界面展示学费到账截图博取信任 → 4. 骗走学生真实汇款后原盗刷支付被银行撤销导致学籍欠费冻结

## 3. 权威披露原话与界面诱骗信号
> Never share personal information or login credentials with anyone, including those who offer to pay your tuition with a discount.

## 4. 3B Agent 端侧防御与检测要点
端侧助手在识别私域聊天出现折扣代缴学费话术并伴随教务门户凭据索要或第三方代付回单时，应弹出学费退单冻户预警。

## 5. 权威一手信源
- [Six steps students can take to avoid tuition payment scams - Flywire](https://www.flywire.com/resources/six-steps)
- [Scams continuing to target international students - University College London](https://www.ucl.ac.uk/study/news/2026/nov/scams-continuing-target-international-students)
