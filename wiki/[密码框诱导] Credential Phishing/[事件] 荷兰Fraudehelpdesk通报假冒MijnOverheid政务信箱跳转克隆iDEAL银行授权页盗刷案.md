---
title: "[事件] 荷兰Fraudehelpdesk通报假冒MijnOverheid政务信箱跳转克隆iDEAL银行授权页盗刷案"
schema_version: "2.3"
entry_type: "事件"
category: "[密码框诱导] Credential Phishing"
region: "荷兰"
date: "2026-11"
hop: "Hop-71A"
ui_self_check: "受害者在仿冒荷兰MijnOverheid政务信箱登录页及其跳转的克隆银行iDEAL验证界面中，被税务局发来紧急公文逾期未阅将产生罚金且需支付一分钱核验身份的话术欺骗，点选开户行并提交网银登录凭证与交易授权。"
---

# [事件] 荷兰Fraudehelpdesk通报假冒MijnOverheid政务信箱跳转克隆iDEAL银行授权页盗刷案

## 0. §四.4 界面诱骗一句话自检
> 受害者在仿冒荷兰MijnOverheid政务信箱登录页及其跳转的克隆银行iDEAL验证界面中，被税务局发来紧急公文逾期未阅将产生罚金且需支付一分钱核验身份的话术欺骗，点选开户行并提交网银登录凭证与交易授权。

## 1. 事件摘要与核心载体
荷兰反诈中心Fraudehelpdesk通报政务钓鱼活动：攻击者冒充MijnOverheid发送税务信件提醒，诱导受害者进入高仿门户并跳转克隆银行iDEAL验证界面，以支付一分钱核验身份为名骗取网银登录与大额转账授权。

## 2. 端侧交互行为链（4 阶段）
1. 群发冒充MijnOverheid政务信箱的邮件或短信谎称收到税务局待办通知 → 2. 受害者点击链接进入高仿政务门户被要求完成实名银行核验 → 3. 弹出仿冒iDEAL银行选择页并以一分钱验证费为由跳转克隆网银登录窗 → 4. 攻击者实时劫持输入的网银账号与授权码完成大额资金划转

## 3. 权威披露原话与界面诱骗信号
> U heeft een nieuw bericht van de Belastingdienst ontvangen in uw Berichtenbox van MijnOverheid

## 4. 3B Agent 端侧防御与检测要点
荷兰政务信箱通知绝不包含直接登录或一分钱iDEAL核验链接，端侧应对政务通知外跳克隆网银选择门户实施实时拦截。

## 5. 权威一手信源
- [Fraudehelpdesk: Nieuw bericht in uw Berichtenbox van MijnOverheid](https://www.fraudehelpdesk.nl/valse-email/nieuw-bericht-in-uw-berichtenbox-van-mijnoverheid/)
- [Fraudehelpdesk: Voltooi je iDEAL-verificatie voor 15 november 2026](https://www.fraudehelpdesk.nl/valse-email/voltooi-je-ideal-verificatie-voor-15-november-2026-2/)
