---
title: "[事件] 假冒医院患者门户MyChart未读检验报告与账单钓鱼页窃取账户凭据与信用卡案"
schema_version: "2.3"
entry_type: "事件"
category: "[密码框诱导] Credential Phishing"
region: "美国"
date: "2026-09"
hop: "Hop-75A"
ui_self_check: "患者在收到未读医疗检验报告或逾期账单通知后打开的克隆患者门户网页中，被登录查看医生紧急留言或补缴挂号费的界面提示诱导，输入门户账号密码与信用卡信息。"
---

# [事件] 假冒医院患者门户MyChart未读检验报告与账单钓鱼页窃取账户凭据与信用卡案

## 0. §四.4 界面诱骗一句话自检
> 患者在收到未读医疗检验报告或逾期账单通知后打开的克隆患者门户网页中，被登录查看医生紧急留言或补缴挂号费的界面提示诱导，输入门户账号密码与信用卡信息。

## 1. 事件摘要与核心载体
美国多家大学医疗中心与患者门户官方发布警示，诈骗分子伪造医院账单及新检验报告通知短信，引导患者进入盗用官方徽标的克隆门户登录框与缴费页，窃取医疗隐私凭据与信用卡资料。

## 2. 端侧交互行为链（4 阶段）
1. 发送伪装医院未读化验消息或小额医疗账单欠费短信 → 2. 诱导点击链接跳转像素级复刻的患者门户登录页 → 3. 诱骗患者输入门户账号密码获取完整电子病历访问权 → 4. 进一步弹出虚假医疗账单收银台套取信用卡号与安全码

## 3. 权威披露原话与界面诱骗信号
> Scammers may use the MyChart name and logo to make emails, texts, calls, and websites look real.

## 4. 3B Agent 端侧防御与检测要点
端侧凭据防护模块应校验患者医疗门户登录框的托管域名归属，拦截跨陌生域名的病历凭据与诊金支付提交。

## 5. 权威一手信源
- [Staying Safe from Scams and Fraud - MyChart Help](https://www.mychart.org/l/en-us/help/staying-safe-from-scams-and-fraud/)
- [Warning for MyChart users: New scam impersonates the patient portal - UC Davis Health](https://health.ucdavis.edu/news/headlines/warning-for-mychart-users-new-scam-impersonates-the-patient-portal/2026/09)
