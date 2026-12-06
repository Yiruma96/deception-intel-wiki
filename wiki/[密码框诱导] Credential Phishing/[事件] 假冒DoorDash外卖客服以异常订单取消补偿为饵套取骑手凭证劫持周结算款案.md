---
title: "[事件] 假冒DoorDash外卖客服以异常订单取消补偿为饵套取骑手凭证劫持周结算款案"
schema_version: "2.3"
entry_type: "事件"
category: "[密码框诱导] Credential Phishing"
region: "美国 / 澳大利亚"
date: "2026-05"
hop: "Hop-73A"
ui_self_check: "受害骑手在配送途中接听假客服来电并打开伪造补偿登录链接或短信界面时，被盗刷订单取消需登记发放误工补贴的话术诱骗，输入了登录密码与一次性验证码导致结算账户被篡改。"
---

# [事件] 假冒DoorDash外卖客服以异常订单取消补偿为饵套取骑手凭证劫持周结算款案

## 0. §四.4 界面诱骗一句话自检
> 受害骑手在配送途中接听假客服来电并打开伪造补偿登录链接或短信界面时，被盗刷订单取消需登记发放误工补贴的话术诱骗，输入了登录密码与一次性验证码导致结算账户被篡改。

## 1. 事件摘要与核心载体
DoorDash官方安全团队通报针对配送骑手（Dasher）的账户接管骗局：攻击者先下达单包酱料等异常小单锁定骑手，再冒充平台客服来电谎称该单涉盗刷取消并发放补偿，诱导骑手在克隆登录页交出密码与OTP后篡改周薪收款卡。

## 2. 端侧交互行为链（4 阶段）
1. 下达单包调味品等异常小额订单精准锁定正在忙碌接单的配送骑手 → 2. 通过订单联系通道冒充DoorDash客服致电谎称订单涉盗刷并发放补贴 → 3. 推送仿冒骑手门户的补贴申领登录页诱骗输入密码与双因素验证码 → 4. 夺取骑手账户后静默替换收款银行账号将整周配送结算款洗劫一空

## 3. 权威披露原话与界面诱骗信号
> If that information is shared, a scammer may be able to access your account, change your banking information, redirect your earnings, or lock you out.

## 4. 3B Agent 端侧防御与检测要点
端侧智能体需对配送工作流中收到的外部补贴登录链接执行域名同源核验，并在通话期间拦截动态验证码向第三方网页表单的填入。

## 5. 权威一手信源
- [How to spot scams and protect your Dasher account - DoorDash Official Blog](https://dasher.doordash.com/en-au/blog/dx-account-takeovers-fraud-protection)
