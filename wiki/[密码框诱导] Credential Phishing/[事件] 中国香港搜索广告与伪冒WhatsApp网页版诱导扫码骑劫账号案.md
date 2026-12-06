---
title: "[事件] 中国香港搜索广告与伪冒WhatsApp网页版诱导扫码骑劫账号案"
category: "[密码框诱导] Credential Phishing"
prefix: "[事件]"
hop: "Hop-66A"
region: "中国香港"
date: "2026-06"
created: "2026-12-06"
tags:
  - "密码框诱导"
  - "Hop-66A"
  - "端侧界面诱骗"
---

# [事件] 中国香港搜索广告与伪冒WhatsApp网页版诱导扫码骑劫账号案

## 0. §四.4 界面诱骗一句话自检

> 受害者在通过搜索置顶广告或安全警告进入的高仿WhatsApp网页版界面，被“扫码登录或输入8位代码解锁账户”话术诱导，在“已连结装置”扫码授权致WhatsApp账号遭骑劫并向亲友骗财。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-66A` ｜ **活跃地区**：中国香港 ｜ **时间**：`2026-06`
- **核心摘要**：骗徒在搜索引擎投放置顶广告或发送账户锁定警示，将香港市民引至高仿WhatsApp网页版，诱导在“已连结装置”扫描恶意二维码或输入配对码，骑劫账号后向亲友借钱行骗。

## 2. 端侧用户诱导行为链（四步法）

1. 借搜索引擎置顶广告或账户锁定消息导流至假WhatsApp网页 → 2. 页面索取手机号并展示恶意二维码或8位配对码 → 3. 诱导用户在“已连结装置”扫码或输入代码 → 4. 骗徒同步接管账号并冒充受害者向亲友借钱

## 3. 一手通报与诱骗话术原话

> 一旦受害人按指示掃描QR Code 或輸入代碼，騙徒便可將受害人的WhatsApp 帳戶連結至其控制的裝置，從而取得未經授權的存取權限。

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

切勿点击搜索推广登录WhatsApp网页版或向不明页面提供配对码，应定期核查并移除“已连结装置”中的陌生设备。

## 5. 一手核验信源

1. [HKCERT：釣魚警報 - 提防偽冒「WhatsApp 安全中心」網頁騎劫帳戶](https://www.hkcert.org/tc/security-bulletin/phishing-alert-beware-of-fraudulent-whatsapp-security-centre-pages-hijacking-accounts_20260612)
2. [香港警方守网者(CyberDefender)：網上帳戶騎劫（WhatsApp網頁版）](https://cyberdefender.hk/online-account-hijacking/)
