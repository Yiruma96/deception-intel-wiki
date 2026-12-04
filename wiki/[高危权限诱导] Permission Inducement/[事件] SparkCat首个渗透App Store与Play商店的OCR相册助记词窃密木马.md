---
title: "[事件] SparkCat首个渗透App Store与Play商店的OCR相册助记词窃密木马"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-37A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "欧洲/亚洲/全球"
date: "2025-02"
tactics: ["Collection", "Exfiltration"]
tags:
  - "Hop-37A"
  - "RealWorldCase"
---

# [事件] SparkCat首个渗透App Store与Play商店的OCR相册助记词窃密木马

## 1. 事件摘要与核心载体
卡巴斯基 2025 年 2 月披露的 SparkCat 成为史上首个渗透苹果官方 App Store 并同时在 Google Play 录得逾 24.2 万次下载的窃密木马：恶意 SDK 伪装进外卖、AI 聊天与加密应用，借“联系客服发图”索取相册权限后调用 Google ML Kit OCR 本地扫描相册截图窃取加密助记词。

## 2. 端侧交互行为链（4 阶段）
1. 受害者从官方商店下载植入恶意 SDK 的外卖、AI 聊天或加密应用 → 2. 应用静默加载 ML Kit OCR 模块并从远端拉取多语种助记词关键词表 → 3. 点击客服聊天时以发送图片为由诱导授予相册完整读取权限 → 4. 后台自动对相册图片执行本地 OCR，命中助记词截图即加密上传窃取资产。

## 3. 权威披露原话与诱骗信号
> The infected apps in Google Play had been downloaded more than 242,000 times. This was the first time a stealer had been found in Apple's App Store.

## 4. 3B Agent 端侧防御与检测要点
严禁在手机相册明文保存加密钱包助记词截图；对非图库类应用仅授予“所选照片”最小化相册权限，端侧监控后台批量读取全量相册并调用 OCR 推理的异常行为。

## 5. 权威一手信源
- [Kaspersky Securelist: SparkCat OCR Crypto Stealer in App Store & Play](https://securelist.com/sparkcat-stealer-in-app-store-and-google-play/115385/)
