---
title: "[事件] Ginp 两步信用卡覆盖与假新冠追踪器Android木马"
category: "密码框诱导"
hop: "Hop 23A"
active_period: "2019–2024"
region: "西班牙、欧洲多国"
target_os: "Android"
schema_version: v2.1
status: verified
sources_count: 2
tags:
  - 事件档案
  - 密码框诱导
  - "Hop 23A"
---

# [事件] Ginp 两步信用卡覆盖与假新冠追踪器Android木马

> **归属类别**：`[密码框诱导] Credential Phishing` ｜ **活跃周期**：2019–2024 ｜ **主要波及地区**：西班牙、欧洲多国 ｜ **目标端侧**：Android ｜ **关联组织/家族**：Ginp 运营团伙（借鉴 Anubis）

## 一、事件核心摘要

ThreatFabric 与卡巴斯基联合追踪的 Android 银行木马 Ginp（代码借鉴 Anubis），以伪造 Google Play 账单两步信用卡覆盖钓鱼及热点事件（如 `Coronavirus Finder`）诱导付款著称。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 热点事件/工具伪装引流：伪装成 `Coronavirus Finder` 等热点查询工具或假更新诱导安装。
- 2. 索取无障碍与短信权限：诱导开启无障碍服务并接管默认短信权限拦截验证码。
- 3. 伪造两步信用卡绑定页：弹出高仿 Google Play 或“支付 0.75 欧元查询附近病例”两步信用卡收集界面。
- 4. 实时截码盗刷：窃取完整卡号、有效期、CVV 与短信 3DS 验证码后立即盗刷。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 典型诱饵：`Coronavirus Finder`；标志性手法：两步式伪造信用卡验证覆盖页。

## 四、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- page-tagger: 识别非商店进程弹出的伪造 Google Play 信用卡绑定悬浮窗。

## 五、一手权威信源

- [Ginp: A Malware Patchwork Borrowing From Anubis - ThreatFabric](https://www.threatfabric.com/blogs/ginp_a_malware_patchwork_borrowing_from_anubis)
- [Ginp Trojan Coronavirus Finder - Kaspersky](https://www.kaspersky.com/blog/ginp-trojan-coronavirus-finder/34338/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_GinpBanker_CovidFakeGPay_cdae6402|[sample] Android_GinpBanker_CovidFakeGPay_cdae6402（假新冠追踪器Coronavirus Finder：解密assets/db_dex.nmp并内藏GPay支付卡窃密覆盖素材）]]（`sha256:cdae640237fa` · 本地APK与审计目录已落盘）
