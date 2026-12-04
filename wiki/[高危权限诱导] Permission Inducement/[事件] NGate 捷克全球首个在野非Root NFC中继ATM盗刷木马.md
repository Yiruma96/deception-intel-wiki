---
title: "[事件] NGate 捷克全球首个在野非Root NFC中继ATM盗刷木马"
category: "高危权限诱导"
hop: "Hop 22A"
active_period: "2024"
region: "捷克"
target_os: "Android"
schema_version: v2.1
status: verified
sources_count: 1
tags:
  - 事件档案
  - 高危权限诱导
  - "Hop 22A"
---

# [事件] NGate 捷克全球首个在野非Root NFC中继ATM盗刷木马

> **归属类别**：`[高危权限诱导] Permission Inducement` ｜ **活跃周期**：2024 ｜ **主要波及地区**：捷克 ｜ **目标端侧**：Android ｜ **关联组织/家族**：NGate 金融犯罪团伙

## 一、事件核心摘要

ESET 披露全球首个在野无需 Root 权限即可中继实体银行卡 NFC 通信的 Android 木马 NGate，集成开源 NFCGate 工具，诱骗捷克受害者将实体卡贴靠手机背面并将 APDU 数据实时中继至 ATM 机提现。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 短信与 PWA 钓鱼引流：群发假税务/银行安全通知短信，引导安装伪装银行 PWA 或恶意 APK（如 `rb_klic.apk`、包名 `rb.system.com`）。
- 2. 假客服来电制造恐慌：冒充银行风控致电谎称账户遭入侵，要求在“安全验证 App”中重置卡密并核验实体卡。
- 3. 贴卡读取 NFC 流量：诱导受害者输入银行卡 PIN 码并将实体芯片卡紧贴手机背部 NFC 感应区。
- 4. 实时中继 ATM 取现：木马经服务器将 NFC 流量实时转发至守候在 ATM/POS 机旁的同伙手机，完成无卡现金盗取。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 典型样本名：`rb_klic.apk`；包名：`rb.system.com`；核心技术：非 Root NFCGate APDU 实时中继。

## 四、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 检测非银行官方签名应用同时调用 `NfcAdapter` IsoDep 读卡接口并建立实时外部 Socket 连接；3B Agent: 识别“把实体银行卡贴在手机背面验证”高危物理交互指令。

## 五、一手权威信源

- [NGate Android malware relays NFC traffic to steal cash - ESET WeLiveSecurity](https://www.welivesecurity.com/en/eset-research/ngate-android-malware-relays-nfc-traffic-to-steal-cash/)
