---
title: "[事件] GoldPickaxe跨iOS与Android窃取人脸视频合成深伪绕过银行核验"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-37A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "泰国/越南/亚太"
date: "2024-02"
tactics: ["Collection", "Defense Evasion"]
tags:
  - "Hop-37A"
  - "RealWorldCase"
---

# [事件] GoldPickaxe跨iOS与Android窃取人脸视频合成深伪绕过银行核验

## 1. 事件摘要与核心载体
Group-IB 2024 年 2 月披露中文背景团伙 GoldFactory 开发的 GoldPickaxe（含首个窃取人脸识别数据的 iOS 木马），针对银行大额转账人脸核验新规，借 TestFlight/MDM 描述文件及安卓侧载诱骗受害者拍摄身份证并录制眨眼转头活体视频，随后利用 AI 换脸绕过银行风控盗刷。

## 2. 端侧交互行为链（4 阶段）
1. 借电费退税或养老金短信引流至聊天软件，诱导安装仿冒政务应用（iOS 装 MDM 描述文件 / 安卓侧载） → 2. 套取账号并索要相机、相册、短信拦截及代理权限 → 3. 引导拍摄身份证并按指示完成眨眼、转头、张嘴等人脸活体视频录制上传 → 4. 攻击者在自有手机借 AI 换脸与流量代理绕过银行人脸认证转走资金。

## 3. 权威披露原话与诱骗信号
> GoldPickaxe.iOS, Group-IB researchers found, is capable of collecting facial recognition data, identity documents, and intercepting SMS.

## 4. 3B Agent 端侧防御与检测要点
绝不安装陌生人发来的 iOS MDM 描述文件或非官方政务 APK；端侧 Agent 识别非官方包名应用同时请求身份证拍照与连续活体人脸动作采集的高危模式。

## 5. 权威一手信源
- [Group-IB: GoldPickaxe First iOS Trojan Stealing Facial Recognition Data](https://www.group-ib.com/blog/goldfactory-ios-trojan/)
