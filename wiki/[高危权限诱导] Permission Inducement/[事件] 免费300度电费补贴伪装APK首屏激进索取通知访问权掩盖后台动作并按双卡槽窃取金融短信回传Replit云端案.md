---
title: "[事件] 免费300度电费补贴伪装APK首屏激进索取通知访问权掩盖后台动作并按双卡槽窃取金融短信回传Replit云端案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "印度与南亚民生补贴诈骗高发区"
date: "2025-08"
hop: "Hop-105A"
ui_self_check: "受害者收到“每月免费申领300度国家电费补贴”消息侧载APK，按首屏弹窗一次性批准通讯录、通话管理、收发短信与“通知访问权”后，选择电力公司填表期间所有银行验证码连同双卡SIM卡槽编号已被静默转发至托管在replit.app的后台。"
---

# [事件] 免费300度电费补贴伪装APK首屏激进索取通知访问权掩盖后台动作并按双卡槽窃取金融短信回传Replit云端案

## 0. §四.4 界面诱骗一句话自检
> 受害者收到“每月免费申领300度国家电费补贴”消息侧载APK，按首屏弹窗一次性批准通讯录、通话管理、收发短信与“通知访问权”后，选择电力公司填表期间所有银行验证码连同双卡SIM卡槽编号已被静默转发至托管在replit.app的后台。

## 1. 事件摘要与核心载体
McAfee移动实验室剖析借民生能源补贴政策诱导高危权限与金融窃密的典型行动：攻击者以『每月免费领取300度用电额度（To Get 300 Unit Free Every Month Please Select Your Electricity Provider）』为诱饵传播恶意APK；应用一启动即弹出激进的权限组合索取流——要求授予`READ_CONTACTS`、`CALL_PHONE`、`READ_SMS`/`SEND_SMS`以及系统设置级的**通知访问权（Notification Access）**（专门用于发送垃圾推广或消除遮蔽银行敏感提醒通知以掩盖盗刷动作）；一旦用户放行权限，前端展示逼真的各地电力局选择与登记界面拖延时间，后台广播接收器则实时截获每一条新短信，精确标记接收短信的物理SIM卡槽位（Slot 1/2）与设备随机ID，通过HTTPS POST源源不断上传至寄生在合法云开发平台`replit[.]app`上的接收端点。

## 2. 端侧交互行为链（4 阶段）
1. 以政府发放每月300度免费电费补贴为诱饵通过社交链接诱导居民下载侧载伪装申领APK → 2. 首屏集中诱导批准短信读写、电话拨打、通讯录及系统`Notification Access`通知访问权（用于消除告警遮蔽恶意行为） → 3. 前端渲染正规电力供应商下拉选择与户号登记表单稳住受害者并骗取支付卡信息 → 4. 后台实时拦截全部入站短信并提取SIM卡槽位元数据，借合法开发者托管域名`*.replit.app`隐蔽回传OTP盗刷网银

## 3. 权威披露原话与界面诱骗信号
> McAfee Labs分析披露，打着“每月免费领取300度电费补贴”旗号的Android木马在启动时激进索取短信、通话与Notification access（通知访问权，用于掩盖恶意动作），并在展示电力公司选择界面的同时将含SIM卡槽信息的短信实时外传至replit.app服务器。

## 4. 3B Agent 端侧防御与检测要点
结合page-tagger识别民生水电燃气补贴类APK侧载欺诈话术，并在SG + HSDR层阻断非通讯工具同时索取`BIND_NOTIFICATION_LISTENER_SERVICE`与`RECEIVE_SMS`且向`replit.app`、`vercel.app`等免费无服务器开发平台高频POST短信JSON的行为。

## 5. 权威一手信源
- [Android Malware Promises 300-Unit Free Energy Subsidy & Requests Notification Access to Mask Financial Theft - McAfee Labs](https://www.mcafee.com/blogs/other-blogs/mcafee-labs/android-malware-promises-energy-subsidy-to-steal-financial-data/)
