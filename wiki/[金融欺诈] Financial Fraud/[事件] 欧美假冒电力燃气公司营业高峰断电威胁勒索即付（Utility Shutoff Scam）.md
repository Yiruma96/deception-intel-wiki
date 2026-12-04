---
title: "[事件] 欧美假冒电力燃气公司营业高峰断电威胁勒索即付（Utility Shutoff Scam）"
category: "金融欺诈"
hop: "Hop 26A"
active_period: "2024–2026"
region: "美国与加拿大（小餐馆、小微商户与居民）"
target_os: "改号语音电话 / Robocall / 预付卡与不可逆转账"
schema_version: v2.1
status: verified
sources_count: 2
tags:
  - 事件档案
  - 金融欺诈
  - "Hop 26A"
---

# [事件] 欧美假冒电力燃气公司营业高峰断电威胁勒索即付（Utility Shutoff Scam）

> **归属类别**：`[金融欺诈] Financial Fraud` ｜ **活跃周期**：2024–2026 ｜ **主要波及地区**：美国与加拿大（小餐馆、小微商户与居民） ｜ **目标端侧**：改号语音电话 / Robocall / 预付卡与不可逆转账 ｜ **关联组织/家族**：公用事业冒充勒索团伙

## 一、事件核心摘要

FTC 小微企业反诈指引与 BBB 2024 年 6 月预警披露：诈骗者精准挑选餐饮午晚高峰或极端寒暑季致电商户收银/店长，冒充电力或燃气公司谎称欠费、工程车已在路上“1 小时内强制断电”，借停业与食材变质恐慌胁迫即刻用预付卡或不可逆转账缴费（典型单案损失 $150–$1,500）。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 精准卡点营业高峰来电：在午晚市最忙时段伪造本地电力/燃气公司来电显示致电小餐馆。
- 2. 1 小时断电高压恐吓：声称账户欠费且维修车已在途中，1 小时内将强制切断水电燃气。
- 3. 阻断核实制造慌乱：催促不得挂断或联系常规客服，放大停业损失与冷链食材腐坏焦虑。
- 4. 预付卡/不可逆转账变现：要求立即购买预付卡/礼品卡报卡密，或通过 Zelle/加密 ATM 缴纳“滞纳金”。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 典型单案损失：$150–$1,500；核心威胁措辞：`the utility will shut off within the hour`。

## 四、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- 3B Agent: 识别通话中“electricity/gas company + shut off within the hour + prepaid card/Zelle”高压勒索脚本。

## 五、一手权威信源

- [FTC Small Business Guidance: Utility Scams and Your Small Business](https://www.ftc.gov/media/79946)
- [BBB Scam Alert: Utility impostor scam (2024-06-20)](https://www.bbb.org/article/scams/16907-bbb-tip-utility-impostor-scam)
