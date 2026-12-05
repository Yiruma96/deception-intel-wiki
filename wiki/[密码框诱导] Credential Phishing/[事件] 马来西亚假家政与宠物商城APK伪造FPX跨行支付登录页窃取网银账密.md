---
title: "[事件] 马来西亚假家政与宠物商城APK伪造FPX跨行支付登录页窃取网银账密"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-52B"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "马来西亚/东南亚"
date: "2022-04"
ui_self_check: "受害者在仿冒本地家政保洁或宠物店的商城APK订单结算界面中，被禁用信用卡、仅限“FPX银行直连支付”的界面设计诱导，选择开户行并在高仿FPX登录页输入网银账号密码与2FA短信遭盗刷。"
tags:
  - "Hop-52B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] 马来西亚假家政与宠物商城APK伪造FPX跨行支付登录页窃取网银账密

## 0. §四.4 界面诱骗一句话自检
> 受害者在仿冒本地家政保洁或宠物店的商城APK订单结算界面中，被禁用信用卡、仅限“FPX银行直连支付”的界面设计诱导，选择开户行并在高仿FPX登录页输入网银账号密码与2FA短信遭盗刷。

## 1. 事件摘要与核心载体
ESET 与 Cyble 披露针对马来西亚网银用户的 Fake E-Shop 战役：Facebook 促销广告导流克隆家政保洁与宠物店网页，以伪造 Google Play 按钮诱装 APK；结账时锁死信用卡通道，强制跳转伪造的马来西亚国家级支付网关 FPX 登录框（覆盖 8 至 18 家银行），弹假密码错误提示同时窃走账密与 TAC 验证码。

## 2. 端侧交互行为链（4 阶段）
1. Facebook 低价家政与宠物广告导流 WhatsApp 发送带假 Play 按钮的下载页 → 2. 诱导开启未知来源安装商城 APK 并批准读取短信（演进版含无障碍与录屏）权限 → 3. 商品结算页灰化银行卡选项，强制进入高仿马来西亚 FPX 跨行登录页 → 4. 提交网银账密后弹“密码无效”假报错，后台同步回传账密与拦截的 2FA 短信。

## 3. 权威披露原话与界面诱骗信号
> After picking the direct transfer option, victims are presented a fake FPX payment page and asked to choose their bank out of the eight Malaysian banks provided, and then enter their credentials.

## 4. 3B Agent 端侧防御与检测要点
拦截网页点击“Google Play”图标却直接下载第三方 APK 的伪装侧载链，并在未认证电商 App 内嵌 WebView 中检测仿冒国家级支付网关（FPX）登录表单。

## 5. 权威一手信源
- [ESET Research: Fake E-Shops Prowl for Malaysian Banking Credentials](https://www.welivesecurity.com/2022/04/06/fake-eshops-prowl-banking-credentials-android-malware/)
- [Cyble: Enhanced Arsenal of the Fake E-Shop Campaign](https://cyble.com/blog/elevating-the-stakes-the-enhanced-arsenal-of-the-fake-e-shop-campaign/)
