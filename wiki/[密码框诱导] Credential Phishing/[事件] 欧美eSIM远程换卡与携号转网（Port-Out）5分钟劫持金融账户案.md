---
title: "[事件] 欧美eSIM远程换卡与携号转网（Port-Out）5分钟劫持金融账户案"
category: "密码框诱导"
hop: "Hop 31A"
active_period: "2024–2026"
region: "美、英、澳及全球"
target_os: "eSIM 远程配置 / 运营商携号转网 / SMS OTP"
schema_version: v2.2
status: verified
sources_count: 2
tags:
  - 事件档案
  - 密码框诱导
  - "Hop 31A"
---

# [事件] 欧美eSIM远程换卡与携号转网（Port-Out）5分钟劫持金融账户案

> **归属类别**：`[密码框诱导] Credential Phishing` ｜ **活跃周期**：2024–2026 ｜ **主要波及地区**：美、英、澳及全球 ｜ **目标端侧**：eSIM 远程配置 / 运营商携号转网 / SMS OTP ｜ **关联组织/家族**：远程 eSIM 配置欺诈与运营商内鬼团伙

## 一、事件核心摘要

FCC 与行业统计（汇总 FBI IC3 与英国 Cifas 数据）显示：FBI IC3 2024 年录得 982 起 SIM Swap 损失 $2,598 万、2025 年 971 起损失 $1,737 万，英国 Cifas 2024 年未授权换卡激增 1,055%；借助 eSIM 远程下发与内鬼贿赂，攻击者将换卡接管周期压缩至 5 分钟以内。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 黑产库拼凑 PII 与运营商账号：收集受害者实名、地址及运营商登录/客服核验信息。
- 2. 远程社工或贿赂触发 eSIM 下发：诱骗运营商客服或通过内鬼触发远程 eSIM 激活或携号转网。
- 3. 5 分钟内受害者断网失联：号码瞬时迁移至攻击者手机，原机主突然失去蜂窝信号。
- 4. 截获短信 OTP 掏空网银/交易所：利用接管号码接收银行与加密交易所短信验证码重置密码转走资金。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- FBI IC3 损失：2024 年 $2,598 万、2025 年 $1,737 万；英国 Cifas 2024 暴增 1,055%。

## 四、一手权威报告逐字原话

> The eSIM cards are much smaller and hardwired inside the phone, so they're not removable, eliminating some of the security risk for physical SIM swaps. However, port-out scams remain a security concern.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 监测设备无故突然掉网无服务（SOS Only）同时收到“SIM/eSIM 已变更”邮件告警时触发紧急冻结引导。

## 六、一手权威信源

- [Cell Phone Fraud & eSIM/Port-Out Guidance - FCC](https://www.fcc.gov/cell-phone-fraud)
- [SIM Swap Scam Statistics 2026 - DeepStrike](https://deepstrike.io/blog/sim-swap-scam-statistics-2025)
