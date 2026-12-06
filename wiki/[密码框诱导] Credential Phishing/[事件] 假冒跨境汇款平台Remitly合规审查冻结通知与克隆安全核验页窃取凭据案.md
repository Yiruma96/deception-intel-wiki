---
title: "[事件] 假冒跨境汇款平台Remitly合规审查冻结通知与克隆安全核验页窃取凭据案"
schema_version: "2.3"
entry_type: "事件"
category: "[密码框诱导] Credential Phishing"
region: "全球"
date: "2026-11"
hop: "Hop-77A"
ui_self_check: "海外侨民在高仿跨境汇款平台安全核验与登录表单界面中，被汇款触发风控冻结需立即在线验证解封的话术诱导，输入账户密码及一次性登录验证码导致资金被盗转。"
---

# [事件] 假冒跨境汇款平台Remitly合规审查冻结通知与克隆安全核验页窃取凭据案

## 0. §四.4 界面诱骗一句话自检
> 海外侨民在高仿跨境汇款平台安全核验与登录表单界面中，被汇款触发风控冻结需立即在线验证解封的话术诱导，输入账户密码及一次性登录验证码导致资金被盗转。

## 1. 事件摘要与核心载体
钓鱼团伙伪造跨境汇款平台风控告警短信，谎称汇款触发合规冻结，诱导海外侨民点击链接在克隆安全核验登录页输入账号密码与一次性验证码，进而劫持钱包盗转资金。

## 2. 端侧交互行为链（4 阶段）
1. 发送伪造跨境汇款账户异常或合规冻结通知 → 2. 诱导点击短信内嵌的紧急核验链接 → 3. 在像素级克隆的登录框套取用户账号与密码 → 4. 同步弹窗索要一次性短信验证码接管钱包发起盗转

## 3. 权威披露原话与界面诱骗信号
> Remitly will never ask for a password or a one-time login code through email, text, or a phone call.

## 4. 3B Agent 端侧防御与检测要点
端侧智能体比对汇款平台视觉指纹与网页域名证书，拦截仿冒风控核验页索取登录密码及一次性口令的表单。

## 5. 权威一手信源
- [Phishing scam: the fake message hoping you won't look closely - Remitly](https://www.remitly.com/financial-glossary/phishing-scam)
- [Fraud and Scam Victim Resources - Remitly](https://www.remitly.com/us/en/landing/fraud-and-scam-victim-resources)
