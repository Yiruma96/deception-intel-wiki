---
title: "[事件] 假冒Uber与Lyft官方安全客服致电司机骗取验证码并秒换提现借记卡盗款案"
schema_version: "2.3"
entry_type: "事件"
category: "[密码框诱导] Credential Phishing"
region: "美国 / 北美"
date: "2025-10"
hop: "Hop-73A"
ui_self_check: "受害司机在接单后弹出的应用内通话、短信或钓鱼奖励登录页中，被假冒平台客服核验异常账户或领取取消补贴的话术诱导，交出了账号密码与双因素验证码，导致提现卡被秒换并抽空余额。"
---

# [事件] 假冒Uber与Lyft官方安全客服致电司机骗取验证码并秒换提现借记卡盗款案

## 0. §四.4 界面诱骗一句话自检
> 受害司机在接单后弹出的应用内通话、短信或钓鱼奖励登录页中，被假冒平台客服核验异常账户或领取取消补贴的话术诱导，交出了账号密码与双因素验证码，导致提现卡被秒换并抽空余额。

## 1. 事件摘要与核心载体
诈骗分子通过虚拟乘客账号叫车后经平台内置隐私通话假冒Uber或Lyft安全审核员，谎称乘客投诉身份不符需停车核验，诱导司机在短信或伪造验证页输入密码与一次性验证码，随即篡改即时提现绑定借记卡秒盗全部车费。

## 2. 端侧交互行为链（4 阶段）
1. 使用虚假乘客账号叫车并通过平台内置隐私号拨通接单司机电话 → 2. 冒充平台安全专员报出当前行程信息博取信任并要求靠边停车核验 → 3. 发送伪造客服验证链接诱骗司机输入密码与一次性双因素验证码 → 4. 接管账户后将即时提现绑定卡秒换为骗子借记卡瞬间转空当周收入

## 3. 权威披露原话与界面诱骗信号
> Never share your OTP with anyone claiming to be an Uber employee. Providing this code could give a scammer access to your account.

## 4. 3B Agent 端侧防御与检测要点
网约车司机端侧安全助手应在通话状态下监控短信一次性验证码外填行为，并对异地新设备登录后修改即时提现卡强制执行冷却锁定期。

## 5. 权威一手信源
- [How to spot phishing scams | Uber Help](https://help.uber.com/merchants-and-restaurants/article/how-to-spot-phishing-scams?nodeId=5c00922e-c152-4768-88e4-18308645b369)
- [Uber Driver Scam That Steals Your Pay In Seconds - The Rideshare Guy](https://therideshareguy.com/the-phishing-scam-that-steals-driver-pay-in-seconds/)
