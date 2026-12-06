---
title: "[事件] Fiverr假买家伪造订单风控页要求新卖家验证银行卡与最低账户余额盗刷案"
schema_version: "2.3"
entry_type: "事件"
category: "[金融欺诈] Financial Fraud"
region: "全球"
date: "2024-11"
hop: "Hop-70B"
ui_self_check: "受害者在克隆的Fiverr订单收款核验与在线客服聊天网页上，被首单已付款新店须填写收款卡密并保持卡内最低余额完成风控激活的话术欺骗，提交卡信息、账户余额与验证码导致资金被按上限划空。"
---

# [事件] Fiverr假买家伪造订单风控页要求新卖家验证银行卡与最低账户余额盗刷案

## 0. §四.4 界面诱骗一句话自检
> 受害者在克隆的Fiverr订单收款核验与在线客服聊天网页上，被首单已付款新店须填写收款卡密并保持卡内最低余额完成风控激活的话术欺骗，提交卡信息、账户余额与验证码导致资金被按上限划空。

## 1. 事件摘要与核心载体
诈骗者专门筛选Fiverr新注册卖家发送伪造结账报错截图或二维码，引导进入动态加载卖家头像的克隆Fiverr收款台，假客服声称首单资金待激活需验证银行卡密、申报当前卡内余额并填入验证码，实施精准全额盗刷。

## 2. 端侧交互行为链（4 阶段）
1. 假买家向Fiverr新卖家发信谎称结账需卖家邮箱或引导扫描二维码 → 2. 卖家点击假冒订单通知进入渲染其真实头像的克隆Fiverr收款页 → 3. 页面以新店风控核验为由要求输入卡密并申报当前银行卡余额 → 4. 假在线客服诱导卖家输入银行3DS验证码按账户余额上限完成盗刷

## 3. 权威披露原话与界面诱骗信号
> Scammers may tell you that your account needs verification through your credit or debit card. Be cautious—Fiverr never requires sellers to verify their accounts this way.

## 4. 3B Agent 端侧防御与检测要点
识别自由职业平台聊天内的伪造结账截图与二维码外链，端侧严厉拦截任何要求收款方申报银行卡当前余额的异常金融核验表单。

## 5. 权威一手信源
- [What is Fiverr? How to Secure Your Account if You are a Freelancer - Bitdefender](https://www.bitdefender.com/en-gb/blog/hotforsecurity/what-is-fiverr-how-to-secure-your-account-if-you-are-a-freelancer)
- [Is Fiverr legit? A safety guide for buyers and sellers - Norton](https://lifelock.norton.com/learn/fraud/is-fiverr-legit)
