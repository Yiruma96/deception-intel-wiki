---
title: "[事件] Hook v3安卓木马假冒Google Pay与NFC及勒索覆盖层诱导输PIN卡密"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-47A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "全球/EMEA"
date: "2025-08"
ui_self_check: "受害者在仿冒 Google Pay/锁屏/NFC 及勒索覆盖层界面，被警告与验证话术诱授无障碍并输入 PIN 卡密，遭全屏窃密。"
tags:
  - "Hop-47A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] Hook v3安卓木马假冒Google Pay与NFC及勒索覆盖层诱导输PIN卡密

## 0. §四.4 界面诱骗一句话自检
> 受害者在仿冒 Google Pay/锁屏/NFC 及勒索覆盖层界面，被警告与验证话术诱授无障碍并输入 PIN 卡密，遭全屏窃密。

## 1. 事件摘要与核心载体
Zimperium 2025 年 8 月披露 Hook v3 集成 107 条远控指令、覆盖 385 款银行应用，新增假 Google Pay/NFC/锁屏与 "*WARNING*" 勒索覆盖层及 "please wait" 透明 HVNC 遮罩。

## 2. 端侧交互行为链（4 阶段）
1. 钓鱼站/GitHub 诱装 APK → 2. 索取无障碍服务权限 → 3. 弹出假 Google Pay/锁屏/NFC 覆盖层套取 PIN 卡密 → 4. 透明遮罩录屏手势劫持。

## 3. 权威披露原话与界面诱骗信号
> enabling them to observe all user activity... *WARNING* / please wait

## 4. 3B Agent 端侧防御与检测要点
3B Agent 识别金融/支付应用前台被异常半透明遮罩或假系统锁屏页面覆盖并拦截输入。

## 5. 权威一手信源
- [Zimperium: Hook Version 3 Banking Trojan Analysis](https://zimperium.com/blog/hook-version-3-the-banking-trojan-with-the-most-advanced-capabilities)

### 实测在野样本逆向剖析（直接挂载）
- [Hook (`com.weruzepufalo.mavimibe` / `341c5b8d`) — BBVA银行伪装+10品牌别名矩阵与type=2006悬浮WebView拒权死循环实测逆向](samples/[sample]%20Hook_com.weruzepufalo.mavimibe_341c5b8d.md)
- [Hook (`com.xcytrjoux.cqhfynogu` / `9ba6ece1`) — 2025-01 Chrome Update三联特权服务+单空格DeviceAdmin与全密文加壳实测逆向](samples/[sample]%20Hook_com.xcytrjoux.cqhfynogu_9ba6ece1.md)
