---
title: "[APT] Dark Caracal组织Pallas行动分发木马化Signal与WhatsApp保留正常聊天界面骗授全套隐私权限全球监控案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "全球二十余国"
date: "2018-01"
hop: "Hop-93A"
ui_self_check: "记者、军政或企业人员点击社交专页链接下载安装界面与聊天功能完全正常的Signal或WhatsApp加密通讯应用并照常批准相机、麦克风、短信与定位权限后，私密环境录音与聊天文档被持续回传。"
---

# [APT] Dark Caracal组织Pallas行动分发木马化Signal与WhatsApp保留正常聊天界面骗授全套隐私权限全球监控案

## 0. §四.4 界面诱骗一句话自检
> 记者、军政或企业人员点击社交专页链接下载安装界面与聊天功能完全正常的Signal或WhatsApp加密通讯应用并照常批准相机、麦克风、短信与定位权限后，私密环境录音与聊天文档被持续回传。

## 1. 事件摘要与核心载体
Lookout与电子前哨基金会（EFF）联合揭露跨国APT组织Dark Caracal主导的Pallas移动端间谍战役：攻击者不耗费高昂零日漏洞，而是将自研监控模块植入正版Signal、WhatsApp等加密通讯应用重打包分发；由于正版通讯软件本身就需要麦克风、相机、通讯录与短信权限，受害者在享受100%正常加密聊天体验的同时亲手批准全部高危权限，使攻击者得以静默抓拍照片、环境录音、定位追踪并窃取聊天记录。

## 2. 端侧交互行为链（4 阶段）
1. 通过社交媒体钓鱼专页与鱼叉消息诱导目标从第三方链接下载木马化Signal或WhatsApp客户端 → 2. 完整保留原版端到端聊天UI体验，借正常语音视频通话需求诱导用户批准相机、录音、短信与定位权限 → 3. 无需任何系统提权漏洞，直接复用用户亲手授予的运行时高敏权限在后台驻留监听 → 4. 按指令静默开启麦克风录制线下密谈、静默拍照并外传本地文档、通话记录与短信

## 3. 权威披露原话与界面诱骗信号
> Lookout与EFF调查报告指出，Pallas间谍软件完全不依赖复杂漏洞，而是寄生在功能完好的重打包Signal与WhatsApp客户端内，利用受害者安装即时通讯软件时主动点击同意的相机、麦克风、定位与短信权限完成全量监控。

## 4. 3B Agent 端侧防御与检测要点
在端侧通过SG强制比对Signal、WhatsApp、Telegram等高敏通讯软件的官方开发者证书哈希，凡包名相同或界面高度相似但签名不一致的重打包客户端在安装阶段即刻阻断。

## 5. 权威一手信源
- [Dark Caracal: Global Cyber-Espionage Campaign and Pallas Android Implant Report - Lookout & EFF](https://info.lookout.com/rs/051-ESQ-475/images/Lookout_Dark-Caracal_srr_20180118_us_v.1.0.pdf)
- [Dark Caracal Targets Android Smartphones via Trojanized Signal and WhatsApp Permissions](https://www.csoonline.com/article/564323/dark-caracal-hacking-group-targets-android-smartphones.html)
