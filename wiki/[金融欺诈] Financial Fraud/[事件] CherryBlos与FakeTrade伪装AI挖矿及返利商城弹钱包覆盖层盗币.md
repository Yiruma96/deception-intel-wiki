---
title: "[事件] CherryBlos与FakeTrade伪装AI挖矿及返利商城弹钱包覆盖层盗币"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-52B"
category: "[金融欺诈] Financial Fraud"
is_apt: false
region: "东南亚/拉美/欧美"
date: "2023-07"
ui_self_check: "受害者在伪装AI/云挖矿App弹窗及BitKeep、Binance提币覆盖层界面中，被“开启无障碍继续使用”与虚假原地址确认视图欺骗，授予无障碍权限、输入助记词或点击确认被暗中篡改收款地址的提币交易。"
tags:
  - "Hop-52B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] CherryBlos与FakeTrade伪装AI挖矿及返利商城弹钱包覆盖层盗币

## 0. §四.4 界面诱骗一句话自检
> 受害者在伪装AI/云挖矿App弹窗及BitKeep、Binance提币覆盖层界面中，被“开启无障碍继续使用”与虚假原地址确认视图欺骗，授予无障碍权限、输入助记词或点击确认被暗中篡改收款地址的提币交易。

## 1. 事件摘要与核心载体
Trend Micro 披露同一团伙运营 CherryBlos 与 FakeTrade 两大安卓战役：CherryBlos 伪装 GPTalk 等 AI 挖矿工具诱开无障碍，不仅相册 OCR 窃助记词，还在 Binance 提币页叠加显示原地址的假确认层暗换黑客地址；同时在 Google Play 上架 31 款 FakeTrade 刷单商城诱导充值锁死提现。

## 2. 端侧交互行为链（4 阶段）
1. 社媒推广假 AI 挖矿 APK 分发 CherryBlos，并在 Play 商店上架 31 款假电商返利应用 → 2. 弹窗诱导开启无障碍服务并自动点击放行存储权限与阻止卸载 → 3. 监听钱包启动拉起假助记词导入页，或在 Binance 提币页叠加假确认视图篡改底层收款地址 → 4. 劫持提币资金并利用 OCR 提取相册助记词截图。

## 3. 权威披露原话与界面诱骗信号
> Next, CherryBlos will overlay a fake withdrawal view over the Binance app and fill in a pre-recorded value based on user input.

## 4. 3B Agent 端侧防御与检测要点
端侧在加密钱包前台运行时实时比对顶层 Activity 包名归属与覆盖层 View 层级，阻断提币地址显示文本与底层输入框数值不一致的 UI 篡改。

## 5. 权威一手信源
- [Trend Micro: CherryBlos and FakeTrade Scam Campaigns](https://www.trendmicro.com/en_us/research/23/g/cherryblos-and-faketrade-android-malware-involved-in-scam-campai.html)
