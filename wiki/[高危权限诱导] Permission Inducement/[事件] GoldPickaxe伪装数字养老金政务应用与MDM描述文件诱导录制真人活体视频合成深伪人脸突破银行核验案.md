---
title: "[事件] GoldPickaxe伪装数字养老金政务应用与MDM描述文件诱导录制真人活体视频合成深伪人脸突破银行核验案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "泰国、越南与印尼"
date: "2024-02"
hop: "Hop-91A"
ui_self_check: "受害者在假冒社保官员引导下从高仿商店页或MDM描述文件安装“数字养老金”政务应用，按界面实名认证提示拍摄身份证并录制摇头眨眼活体确认视频后，银行账户人脸识别防线被AI换脸直接攻破。"
---

# [事件] GoldPickaxe伪装数字养老金政务应用与MDM描述文件诱导录制真人活体视频合成深伪人脸突破银行核验案

## 0. §四.4 界面诱骗一句话自检
> 受害者在假冒社保官员引导下从高仿商店页或MDM描述文件安装“数字养老金”政务应用，按界面实名认证提示拍摄身份证并录制摇头眨眼活体确认视频后，银行账户人脸识别防线被AI换脸直接攻破。

## 1. 事件摘要与核心载体
Group-IB揭露GoldFactory团伙针对亚太银行强化人脸识别KYC防线专门研制的跨平台木马GoldPickaxe（覆盖Android与iOS）：诈骗分子冒充政府官员通过LINE诱导受害者侧载假冒“数字养老金（Digital Pension）”政务APK或安装恶意MDM移动设备管理描述文件；激活后应用不仅拦截短信并将受害手机配置为流量代理以伪装本机登录IP，更在界面弹出“身份确认”向导诱导受害者拍摄证件并录制多角度真人活体视频，供黑产实时生成AI深伪视频绕过银行刷脸转账核验。

## 2. 端侧交互行为链（4 阶段）
1. 假冒政务人员通过即时通讯软件诱导受害者从高仿Play页面侧载政务APK或安装恶意MDM描述文件 → 2. 伪造数字养老金实名核验界面诱导授予相机、短信读取权限并配置本机代理服务器（newconfig.ini） → 3. 弹出“视频确认（Confirmation Method）”交互框诱导机主正对前置摄像头完成真人活体动作录制 → 4. 攻击者将窃得的人脸视频输入AI换脸服务，结合受害手机代理IP与拦截的OTP直接刷脸登录银行盗款

## 3. 权威披露原话与界面诱骗信号
> Disguised as a Thai Digital Pension government app or delivered via MDM profile abuse, GoldPickaxe intercepts SMS, proxies traffic through the infected phone, and prompts the victim to record a video as a 'confirmation method' to create AI deepfakes that bypass banking facial recognition checks.

## 4. 3B Agent 端侧防御与检测要点
在端侧结合SG + HSDR + page-tagger对非官方签名的侧载应用或未知MDM受管应用拉起前置摄像头采集人脸活体序列同时开启本地网络代理与短信监听的组合行为执行最高级熔断。

## 5. 权威一手信源
- [Face Off: Group-IB Identifies GoldPickaxe Trojan Stealing Facial Recognition Data](https://www.group-ib.com/blog/goldfactory-ios-trojan/)
- [GoldFactory Threat Actor Profile and APAC Biometric Theft Campaigns - Group-IB](https://www.group-ib.com/masked-actors/goldfactory/)
