---
title: "Lookout 2024 Q3 移动威胁报告：BingoMod 银行覆盖层与 SpySolr 录屏监听家族测绘"
category: "[高危权限诱导] Permission Inducement"
track: "高危权限诱导"
platform: "Android"
subtypes: ["A1", "A5", "A6"]
date: "2024-10-01"
source_vendor: "Lookout Threat Lab"
source_url: "https://www.lookout.com/threat-intelligence/report/q3-2024-mobile-landscape-threat-report-copy"
hop: "Hop 241A-241B"
schema_version: "v2.3"
tags: ["高危权限诱导", "Android", "A1", "A5", "A6", "Hop241"]
---

# Lookout 2024 Q3 移动威胁报告：BingoMod 银行覆盖层与 SpySolr 录屏监听家族测绘

> **平台**：Android ｜ **高危权限诱导子类**：`A1 / A5 / A6` ｜ **披露日期**：2024-10-01 ｜ **一手来源**：[Mobile Threat Landscape Report: Q3 2024 - Lookout, Inc.](https://www.lookout.com/threat-intelligence/report/q3-2024-mobile-landscape-threat-report-copy)（Lookout Threat Lab）

## 1. §0 诱骗环节与行为序列

Lookout 2024 Q3 移动威胁报告重点披露了多类高危权限诱导家族：金融木马 BingoMod 借助屏幕覆盖层与无障碍操控绕过银行应用身份校验，直接从受害者本机发起资金转账；商业间谍软件 SpySolr 在用户无感知状态下录制屏幕与环境音频并窃取短信和通话记录；BnkRat 则通过键盘记录与短信监听窃取网银凭证；同时报告显示 31.1% 受检设备存在系统过旧、12.3% 缺失最新安全补丁。

- **典型诱饵与交互链**：仿冒可信应用诱骗侧载 -> 引导开启无障碍/覆盖层/录屏与短信权限 -> BingoMod 弹出银行覆盖层本机转账，SpySolr 后台持续录屏录音。

## 2. 四层端侧防御与检测矩阵（SCHEMA v2.3）

| 防御层 | 检测/处置要点 |
| --- | --- |
| **SG（静态/安装前拦截）** | 将 BingoMod、SpySolr、BnkRat 等家族的覆盖层、屏幕录制（MediaProjection）与无障碍组合权限纳入静态高危拦截模型。 |
| **HSDR（运行时行为检测与阻断）** | 实时监测非系统应用在金融应用前台运行时叠加覆盖层，或在无明确用户录屏意图下后台持续调用 MediaProjection/音频录制。 |
| **page-tagger（界面/语义识别）** | 识别银行应用启动瞬间弹出的仿冒验证遮罩页与诱导开启辅助功能的欺骗性引导界面。 |
| **3B Agent（端侧智能体研判与提示）** | 结合设备补丁级别与高危权限组合状态，在检测到覆盖层叠加或异常录屏驻留时触发端侧强警示。 |

## 3. 一手参考来源

- [Mobile Threat Landscape Report: Q3 2024 - Lookout, Inc.](https://www.lookout.com/threat-intelligence/report/q3-2024-mobile-landscape-threat-report-copy) — Lookout Threat Lab（2024-10-01）
