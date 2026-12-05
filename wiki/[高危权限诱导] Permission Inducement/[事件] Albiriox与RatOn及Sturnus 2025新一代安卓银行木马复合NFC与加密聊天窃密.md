---
title: "[事件] Albiriox与RatOn及Sturnus 2025新一代安卓银行木马复合NFC与加密聊天窃密"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-42A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "欧洲/全球400+应用"
date: "2025-11"
tactics: ["Privilege Escalation", "Collection"]
tags:
  - "Hop-42A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] Albiriox与RatOn及Sturnus 2025新一代安卓银行木马复合NFC与加密聊天窃密

## 1. 事件摘要与核心载体
Cleafy 与 ThreatFabric 2025 年底连续披露三款新一代安卓银行木马：Albiriox（俄语 MaaS 覆盖 400+ 金融/加密 App）、RatOn（捷克/斯洛伐克融合 NFC 中继与 ATS）及 Sturnus（南/中欧借无障碍在端侧直接读取 WhatsApp/Telegram/Signal 端到端加密聊天明文并黑屏转账）。

## 2. 端侧交互行为链（4 阶段）
1. 经钓鱼页或社工投递滴管侧载安装包 → 2. 诱导授予未知来源安装、无障碍与设备管理权限 → 3. 动态下发覆盖页、黑屏 VNC 远控、NFC 中继或加密聊天屏幕明文读取模块 → 4. 黑屏掩护下静默完成银行转账或窃取敏感通信。

## 3. 权威披露原话与诱骗信号
> enabling them to observe all user activity, inject text without physical interaction, and even black out the device screen while executing fraudulent transactions in the background

## 4. 3B Agent 端侧防御与检测要点
端到端加密聊天在设备被授予恶意无障碍权限后即在渲染层失效；3B Agent 需同时守住金融应用与即时通讯应用不被第三方无障碍静默读取与黑屏遮罩。

## 5. 权威一手信源
- [Cleafy Labs: Albiriox RAT Targeting Global Finance & Crypto](https://www.cleafy.com/cleafy-labs/albiriox-rat-mobile-malware-targeting-global-finance-and-crypto-wallets)
- [ThreatFabric: Sturnus Bypassing WhatsApp, Telegram & Signal](https://www.threatfabric.com/blogs/sturnus-banking-trojan-bypassing-whatsapp-telegram-and-signal)
