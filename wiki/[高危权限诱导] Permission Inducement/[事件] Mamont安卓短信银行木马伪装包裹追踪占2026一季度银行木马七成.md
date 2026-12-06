---
title: "[事件] Mamont安卓短信银行木马伪装包裹追踪占2026一季度银行木马七成"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-42A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "俄语区/东欧"
date: "2026-04"
tactics: ["Initial Access", "Collection"]
tags:
  - "Hop-42A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] Mamont安卓短信银行木马伪装包裹追踪占2026一季度银行木马七成

## 1. 事件摘要与核心载体
卡巴斯基披露 Mamont 银行木马自 2024 年 10 月起持续爆发，2026 年 Q1 占移动端银行木马检出量的 73.5%：伪装为批发包裹追踪 APK 或“照片”安装包经 Telegram 传播，索取后台运行与短信/通知拦截权限窃取网银凭据与验证码。

## 2. 端侧交互行为链（4 阶段）
1. 在批发网站或 Telegram 渠道以低价订单/照片诱饵引流 → 2. 发送虚假运单号与钓鱼下载链接 → 3. 诱导受害者侧载伪装追踪软件的 Mamont APK 并授予通知/短信权限 → 4. 后台静默拦截银行推送与短信验证码盗刷账户。

## 3. 权威披露原话与诱骗信号
> Mamont variants emerged as the most prevalent banking Trojans, accounting for 73.5% of detections

## 4. 3B Agent 端侧防御与检测要点
严禁在即时通讯群聊中侧载陌生人发送的“快递追踪”或“照片”APK；端侧拦截非官方渠道安装包索取短信与通知监听权限。

## 5. 权威一手信源
- [Kaspersky Securelist: Mamont Banker Disguised as Parcel App](https://securelist.com/mamont-banker-disguised-as-parcel-tracking-app/115006/)
- [Kaspersky Securelist: Q1 2026 Mobile Malware Statistics](https://securelist.com/malware-report-q1-2026-mobile-statistics/119819/)

### 实测在野样本逆向剖析（直接挂载）
- [[[sample] Mamont_SVOLists_334f4374]] — 2025-08-14 捕获的 Mamont 样本（3.18 MB）以高焦虑俄语军情名单 `'CBO Спиcки [2024-2025]'`（混排拉丁 `C`/`c` 与西里尔字母）诱导安装，完全不申请无障碍权限，改以冒充俄本土官方信使的通知服务 `ru.messenger.max.NotificationService` 与 Telegram 通知提示弹窗精准收割短信及银行验证码。
- [[[sample] Mamont_Photo9SDK35_c68b29ef]] — 适配 Android 15（`targetSdk=35`）的 Mamont 样本，以社交私信高频诱饵 `'Photo (9 штук)'`（拉丁/西里尔混排）诱导侧载，完全不声明无障碍服务，专门配置通知监听元数据 `default_filter_types="ongoing|conversations|alerting"` 精准过滤并窃取银行与聊天验证码。
