---
title: "[事件] 假冒美国Medicare免费基因检测与新版医保卡升级登记页套取医保号与账户案"
schema_version: "2.3"
entry_type: "事件"
category: "[金融欺诈] Financial Fraud"
region: "美国"
date: "2026-05"
hop: "Hop-75A"
ui_self_check: "老年参保人在假冒联邦医疗保险免费基因筛查与新版芯片卡申领登记界面中，被免费寄送检测试剂盒或旧卡停用的话术诱导，提交联邦医保编号及个人身份账户信息。"
---

# [事件] 假冒美国Medicare免费基因检测与新版医保卡升级登记页套取医保号与账户案

## 0. §四.4 界面诱骗一句话自检
> 老年参保人在假冒联邦医疗保险免费基因筛查与新版芯片卡申领登记界面中，被免费寄送检测试剂盒或旧卡停用的话术诱导，提交联邦医保编号及个人身份账户信息。

## 1. 事件摘要与核心载体
美国卫生与公众服务部监察长办公室与联邦贸易委员会警示针对老年群体的免费基因检测及医保卡升级骗局，欺诈者利用线上登记页与推广弹窗套取联邦医保卡号用于虚假医疗账单套现与身份盗用。

## 2. 端侧交互行为链（4 阶段）
1. 向老年参保人推送免费癌症基因筛查或新版医保芯片卡申领广告 → 2. 引导打开高仿医疗筛查预约与资格核验网页 → 3. 以核实参保补贴资格为由索要联邦医保号与身份资料 → 4. 盗用参保编号提交高额虚假医疗赔付或盗刷关联账户

## 3. 权威披露原话与界面诱骗信号
> Scammers are offering Medicare beneficiaries "free" screenings or cheek swabs for genetic testing to obtain their Medicare information for identity theft or fraudulent billing purposes.

## 4. 3B Agent 端侧防御与检测要点
端侧页面分类器对非联邦政务域名下采集医疗保险编号与银行账户的表单应标记为高风险身份套取页面。

## 5. 权威一手信源
- [Fraud Alert: Genetic Testing Scam - HHS Office of Inspector General](https://oig.hhs.gov/fraud/consumer-alerts/fraud-alert-genetic-testing-scam/)
- [Medicare does not give out DNA kits - FTC Consumer Advice](https://consumer.ftc.gov/consumer-alerts/2019/07/medicare-does-not-give-out-dna-kits)
