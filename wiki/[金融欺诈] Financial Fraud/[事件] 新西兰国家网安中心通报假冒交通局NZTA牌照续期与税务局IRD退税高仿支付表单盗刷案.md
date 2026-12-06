---
title: "[事件] 新西兰国家网安中心通报假冒交通局NZTA牌照续期与税务局IRD退税高仿支付表单盗刷案"
schema_version: "2.3"
entry_type: "事件"
category: "[金融欺诈] Financial Fraud"
region: "新西兰"
date: "2026-03"
hop: "Hop-71A"
ui_self_check: "受害者在仿冒新西兰交通局NZTA车辆牌照在线续费页与税务局IRD退税申领表单界面中，被车辆登记证二十四小时内逾期罚款或年度退税待入账核验的话术催促，输入驾照身份信息、信用卡卡密及双因素验证码。"
---

# [事件] 新西兰国家网安中心通报假冒交通局NZTA牌照续期与税务局IRD退税高仿支付表单盗刷案

## 0. §四.4 界面诱骗一句话自检
> 受害者在仿冒新西兰交通局NZTA车辆牌照在线续费页与税务局IRD退税申领表单界面中，被车辆登记证二十四小时内逾期罚款或年度退税待入账核验的话术催促，输入驾照身份信息、信用卡卡密及双因素验证码。

## 1. 事件摘要与核心载体
新西兰国家网安中心NCSC与交通局NZTA通报高发政务钓鱼：攻击者发送车辆牌照紧急续期（rego）邮件短信或假借税务局IRD退税投放欺诈链接，诱导民众在高仿政务支付表单输入驾照信息、信用卡卡密与2FA验证码。

## 2. 端侧交互行为链（4 阶段）
1. 假冒新西兰交通局与税务局群发车辆牌照即将过期或退税到账通知 → 2. 点击邮件按钮或短信链接进入复刻政务视觉的高仿在线办理门户 → 3. 虚假表单要求依次录入姓名、驾照号码与信用卡全套支付信息 → 4. 进一步弹窗索取银行双因素验证码以绕过风控校验完成跨境盗刷

## 3. 权威披露原话与界面诱骗信号
> The most common scam is an email saying your rego is due. It includes a button or link for you to renew online, which takes you to a fake website.

## 4. 3B Agent 端侧防御与检测要点
新西兰交通局仅用四位专属短码发送无链接提醒，税务局绝不在邮件附退税领款链接，端侧应阻断非政务域名的牌照与退税填卡页。

## 5. 权威一手信源
- [Own Your Online NCSC NZ: Be alert to scammers this 2026 tax season](https://www.ownyouronline.govt.nz/news-and-alerts/be-alert-to-scammers-this-2026-tax-season/)
- [NZ Transport Agency Waka Kotahi: Vehicle licence rego email scam](https://nzta.govt.nz/do-it-online/scams/example-scams/vehicle-licence-rego-email-scam)
