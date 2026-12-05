---
title: "[事件] iOS Mobileconfig MDM描述文件Safari网页弹窗诱装接管银行案"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-47B"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "越南/泰国"
date: "2024-06"
ui_self_check: "受害者在 Safari 假政务/银行网页，被“更新税务/银行应用”诱导安装恶意 MDM 描述文件并录人脸视频窃密。"
tags:
  - "Hop-47B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] iOS Mobileconfig MDM描述文件Safari网页弹窗诱装接管银行案

## 0. §四.4 界面诱骗一句话自检
> 受害者在 Safari 假政务/银行网页，被“更新税务/银行应用”诱导安装恶意 MDM 描述文件并录人脸视频窃密。

## 1. 事件摘要与核心载体
Group-IB 披露 GoldPickaxe 在 iOS 端通过 Safari 网页诱导下载安装恶意 `.mobileconfig` MDM 描述文件绕过商店审核，随后引导拍摄身份证与活体人脸视频用于深伪盗刷。

## 2. 端侧交互行为链（4 阶段）
1. 聊天软件发送假政务/退税链接 → 2. Safari 网页引导安装恶意 MDM 描述文件 → 3. 诱导录制人脸活体视频并拦截短信 → 4. 合成深伪绕过银行转账核验。

## 3. 权威披露原话与界面诱骗信号
> avoid installing unknown MDM profiles and certificates

## 4. 3B Agent 端侧防御与检测要点
iOS 端严禁通过 Safari 网页安装非企业内部受管 MDM 描述文件，端侧对描述文件安装触发高危提示。

## 5. 权威一手信源
- [Group-IB: GoldPickaxe iOS MDM Trojan Exposed](https://www.group-ib.com/blog/goldpickaxe-ios-trojan/)
