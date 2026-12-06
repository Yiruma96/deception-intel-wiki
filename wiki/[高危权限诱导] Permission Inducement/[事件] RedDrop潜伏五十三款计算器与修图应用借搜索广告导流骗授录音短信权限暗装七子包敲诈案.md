---
title: "[事件] RedDrop潜伏五十三款计算器与修图应用借搜索广告导流骗授录音短信权限暗装七子包敲诈案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "亚太与全球企业"
date: "2018-02"
hop: "Hop-94A"
ui_self_check: "用户点击搜索引擎广告经多跳重定向下载真实可用的计算器、图片编辑器或语言学习应用并批准录音、相册与短信权限后，后台静默拉取安装七个恶意APK录制环境语音并触发增值扣费敲诈。"
---

# [事件] RedDrop潜伏五十三款计算器与修图应用借搜索广告导流骗授录音短信权限暗装七子包敲诈案

## 0. §四.4 界面诱骗一句话自检
> 用户点击搜索引擎广告经多跳重定向下载真实可用的计算器、图片编辑器或语言学习应用并批准录音、相册与短信权限后，后台静默拉取安装七个恶意APK录制环境语音并触发增值扣费敲诈。

## 1. 事件摘要与核心载体
移动安全机构Wandera揭露依托逾4,000个域名分发的安卓间谍扣费战役RedDrop（波及四大会计师事务所员工）：攻击者通过搜索广告多跳引流诱导下载53款功能完好的计算器、修图与外语学习App；用户基于正常工具体验批准麦克风、存储与短信权限后，应用静默下载7个子APK采集环境录音与私密照片上传云盘用于后续敲诈，同时触发隐蔽WAP增值计费。

## 2. 端侧交互行为链（4 阶段）
1. 投放搜索引擎推广广告经复杂重定向链诱导下载53款功能真实的修图与计算器应用 → 2. 借正常工具交互诱导用户批准麦克风录音、本地文件相册读写与短信访问权限 → 3. 后台连接分发网络静默拉取并部署7个协同恶意子APK模块 → 4. 持续录制周边环境对话与私密照片上传受控云存储备作敲诈筹码并暗刷运营商增值资费

## 3. 权威披露原话与界面诱骗信号
> Wandera技术报告指出，RedDrop隐藏在53款真实可用的计算器与图像编辑应用中骗取权限，安装后静默拉取7个额外APK录制环境音频、窃取照片上传云端敲诈并产生隐蔽话费扣款。

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR拦截普通工具类应用在运行期从外部域名批量拉取多个子APK组件以及黑屏无交互状态下开启麦克风环境录音。

## 5. 权威一手信源
- [Sophisticated RedDrop Malware Hides in 53 Functioning Android Apps - Threatpost](https://threatpost.com/sophisticated-reddrop-malware-targets-android-phones/130170/)
- [Wandera Research: RedDrop Android Spyware Records Audio & Incurs Charges](https://cyberscoop.com/android-malware-reddrop-wandera-spyware/)
