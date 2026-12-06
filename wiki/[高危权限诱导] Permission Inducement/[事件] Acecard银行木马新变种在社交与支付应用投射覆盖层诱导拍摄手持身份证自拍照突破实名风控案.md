---
title: "[事件] Acecard银行木马新变种在社交与支付应用投射覆盖层诱导拍摄手持身份证自拍照突破实名风控案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "亚太与欧美"
date: "2016-10"
hop: "Hop-94A"
ui_self_check: "受害者安装伪装视频解码插件并被迫批准设备管理员后，打开WhatsApp、Gmail或PayPal时不仅弹出绑卡窗口，还进一步弹出实名复核向导要求使用前置相机拍摄本人手持身份证件的自拍照。"
---

# [事件] Acecard银行木马新变种在社交与支付应用投射覆盖层诱导拍摄手持身份证自拍照突破实名风控案

## 0. §四.4 界面诱骗一句话自检
> 受害者安装伪装视频解码插件并被迫批准设备管理员后，打开WhatsApp、Gmail或PayPal时不仅弹出绑卡窗口，还进一步弹出实名复核向导要求使用前置相机拍摄本人手持身份证件的自拍照。

## 1. 事件摘要与核心载体
卡巴斯基、McAfee与香港电脑保安事故协调中心（HKCERT）披露高度进化的安卓银行木马Acecard高危社工切面：木马伪装成视频播放必需的解码器插件诱导侧载，隐藏图标并循环弹窗夺取Device Admin设备管理员权限后，实时监测WhatsApp、Gmail、PayPal及十余款银行应用启动；除叠加虚假Google Play表单套取信用卡号与短信验证码外，新变种专门新增分步拍照界面，诱导受害者上传身份证正反面并拍摄“手持身份证露脸自拍照”，从而助黑产彻底击穿银行与社交平台的人工实名申诉防线。

## 2. 端侧交互行为链（4 阶段）
1. 伪装在线视频专用解码器插件诱导用户侧载安装，随即隐藏桌面图标并循环索取设备管理员 → 2. 后台轮询监测WhatsApp、Gmail、PayPal与手机银行前台启动事件投射全屏覆盖层 → 3. 第一步诱导填写完整银行卡号、有效期、CVV安全码并静默拦截双因素验证短信 → 4. 第二步弹出账户安全复核界面诱导受害者调用相机拍摄上传本人手持身份证件的高清自拍照

## 3. 权威披露原话与界面诱骗信号
> HKCERT与卡巴斯基、McAfee联合分析指出，Acecard新变种除覆盖社交与支付应用窃取信用卡及双因素验证码外，还会弹出专项验证界面诱导受害者拍摄手持身份证件的自拍照以攻破银行实名核身。

## 4. 3B Agent 端侧防御与检测要点
结合page-tagger + HSDR识别非持牌金融机构包名拉起的悬浮WebView/Activity同时索要银行卡要素与调用相机拍摄“手持证件自拍”的复合身份盗窃界面并立即熔断。

## 5. 权威一手信源
- [The Banking Trojan Acecard: Overlays Demanding Credit Cards and Selfie with ID Document - HKCERT](https://www.hkcert.org/blog/the-banking-trojan-acecard)
- [Kaspersky Analysis of Acecard Android Banking Trojan Overlay Evolution](https://blog.kaspersky.co.jp/acecard-android-trojan/10475/)
