---
title: "[事件] Sturnus借HTML覆盖层与无障碍窃取欧洲网银凭据及加密聊天"
category: "[密码框诱导] Credential Phishing"
prefix: "[事件]"
hop: "Hop-63A"
region: "南欧与中欧"
date: "2025-11"
created: "2026-12-06"
tags:
  - "密码框诱导"
  - "Hop-63A"
  - "端侧界面诱骗"
---

# [事件] Sturnus借HTML覆盖层与无障碍窃取欧洲网银凭据及加密聊天

## 0. §四.4 界面诱骗一句话自检

> 受害者在开启欧洲银行应用时弹出的高仿HTML登录覆盖层及此前权限引导界面，被正常网银登录与授权话术诱导授予无障碍权限并输入账号密码及PIN，导致木马窃取网银凭据、实时读取加密聊天明文并黑屏后台转账。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-63A` ｜ **活跃地区**：南欧与中欧 ｜ **时间**：`2025-11`
- **核心摘要**：2025年11月ThreatFabric披露针对南欧与中欧银行的安卓木马Sturnus，利用HTML钓鱼覆盖层与无障碍UI树监听窃取网银凭据及解锁PIN，并直接读取WhatsApp、Telegram与Signal解密内容。

## 2. 端侧用户诱导行为链（四步法）

1. 诱导侧载安装并获取无障碍与设备管理权限 → 2. 监测银行应用启动并弹出定制HTML WebView覆盖层 → 3. 拦截输入的网银凭据、解锁PIN及加密通讯明文 → 4. 借黑屏遮罩与远程控屏在后台隐蔽发起转账

## 3. 一手通报与诱骗话术原话

> The malware relies on two tightly integrated mechanisms—HTML overlays and accessibility-based keylogging—to capture and exfiltrate user credentials and other sensitive data.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧检测到金融应用前台被第三方WebView覆盖或无障碍服务高频读取敏感应用UI树时，应立即终止覆盖窗口并告警。

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_Alien_GymFitnessTrainer_BlackScreen_WebViewJS_d0c32e4c|Android Alien 仿健身应用 Gym and Fitness Trainer（28 权限三高危组件 + 黑屏 + WebView JS 注入实样）]]（`d0c32e4c17de`，`Android`，永久落盘验证）

| 家族 / 实测包名 | SHA-256 | 深度逆向提取的诱骗话术、权限与代码特征 | 单包详情 |
| :--- | :--- | :--- | :--- |
| `Sturnus` / `com.uvxuthoq.noscjahae` | `0cf970d2ee94c444...` | 伪装 `Preemix Box` 且证书冒充 `Google Chrome` + 三重特权服务 + 实测提取 `assets/black.html` 假系统更新黑屏页与 `overlay.html` + 13 项高危 API | [查看完整逆向](./samples/%5Bsample%5D%20Sturnus_com.uvxuthoq.noscjahae_0cf970d2.md) |

## 5. 一手核验信源

1. [ThreatFabric: Sturnus: Mobile Banking Malware bypassing WhatsApp, Telegram and Signal Encryption](https://www.threatfabric.com/blogs/sturnus-banking-trojan-bypassing-whatsapp-telegram-and-signal)
