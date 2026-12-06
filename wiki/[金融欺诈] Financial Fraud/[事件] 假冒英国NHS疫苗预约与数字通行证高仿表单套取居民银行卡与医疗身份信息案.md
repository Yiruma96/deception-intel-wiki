---
title: "[事件] 假冒英国NHS疫苗预约与数字通行证高仿表单套取居民银行卡与医疗身份信息案"
schema_version: "2.3"
entry_type: "事件"
category: "[金融欺诈] Financial Fraud"
region: "英国"
date: "2021-09"
hop: "Hop-75A"
ui_self_check: "受害者在短信链接打开的高仿英国国民保健署疫苗预约与数字通行证申请网页表单中，被需核验身份并支付工本费方可激活通行证的话术诱导，填写个人医疗身份信息与银行卡详情。"
---

# [事件] 假冒英国NHS疫苗预约与数字通行证高仿表单套取居民银行卡与医疗身份信息案

## 0. §四.4 界面诱骗一句话自检
> 受害者在短信链接打开的高仿英国国民保健署疫苗预约与数字通行证申请网页表单中，被需核验身份并支付工本费方可激活通行证的话术诱导，填写个人医疗身份信息与银行卡详情。

## 1. 事件摘要与核心载体
英国国家医疗服务体系反欺诈局通报假冒疫苗预约及数字健康通行证钓鱼行动，攻击者群发含高仿官方登记页的短信与邮件，在表单末尾以核验身份或收取微额制证费为由套取居民银行卡信息。

## 2. 端侧交互行为链（4 阶段）
1. 群发假冒英国国民保健署疫苗接种或数字通行证申领通知 → 2. 诱导点击进入预填部分姓名信息的高仿官方网页表单 → 3. 提示完成医疗档案核对以领取电子通行证 → 4. 在表单末页诱骗输入银行卡号与安全码实施盗刷

## 3. 权威披露原话与界面诱骗信号
> Fake URL links to convincing-looking NHS vaccine booking forms, these look like official NHS forms and may contain some personal information already, at the end of the form it asks for the victim's bank details.

## 4. 3B Agent 端侧防御与检测要点
端侧智能体在识别公共医疗品牌标识与非官方政务域名不匹配且表单索要银行卡字段时，应立即触发金融欺诈阻断。

## 5. 权威一手信源
- [COVID-19 vaccine fraud guidance - NHS Counter Fraud Authority](https://cfa.nhs.uk/fraud-prevention/COVID-19-guidance/COVID-19-vaccine-fraud)
- [NHS Covid Pass fraud and other scam warnings - Warwickshire County Council](https://www.warwickshire.gov.uk/news/article/2452/28-09-2021-nhs-covid-pass-fraud-and-other-scam-warnings)
