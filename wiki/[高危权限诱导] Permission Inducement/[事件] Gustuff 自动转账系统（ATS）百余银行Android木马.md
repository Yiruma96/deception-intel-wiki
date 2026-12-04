---
title: "[事件] Gustuff 自动转账系统（ATS）百余银行Android木马"
category: "高危权限诱导"
hop: "Hop 23A"
active_period: "2019–2024"
region: "欧美、澳大利亚及全球"
target_os: "Android"
schema_version: v2.1
status: verified
sources_count: 1
tags:
  - 事件档案
  - 高危权限诱导
  - "Hop 23A"
---

# [事件] Gustuff 自动转账系统（ATS）百余银行Android木马

> **归属类别**：`[高危权限诱导] Permission Inducement` ｜ **活跃周期**：2019–2024 ｜ **主要波及地区**：欧美、澳大利亚及全球 ｜ **目标端侧**：Android ｜ **关联组织/家族**：Bestoffer 地下黑产团伙

## 一、事件核心摘要

Group-IB 披露的 Android 木马 Gustuff 针对全球 100 余家银行、32 款加密货币应用与主流支付平台，内置自动转账系统（ATS），可利用无障碍服务自动填充转账表单完成端到端无人值守盗刷。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 短信裂变分发：通过受感染设备向通讯录群发含恶意链接的短信诱导下载。
- 2. 滥用无障碍接管 UI：诱导开启无障碍权限并尝试禁用 Google Play Protect。
- 3. 伪造推送通知诱入：向状态栏发送高仿银行安全推送，诱骗受害者点击并输入登录凭据。
- 4. ATS 自动填单转账：利用无障碍节点遍历自动填入收款账号与金额，同步拦截短信验证码确认交易。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 目标范围：100+ 银行与 32+ 加密货币应用；标志性机制：基于无障碍服务的自动转账系统（ATS）。

## 四、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 拦截第三方应用在金融 App 内通过 `AccessibilityNodeInfo.ACTION_SET_TEXT` 自动填充转账字段。

## 五、一手权威信源

- [Group-IB Discovers Gustuff Android Banking Trojan Targeting 100+ Banks](https://www.group-ib.com/media-center/press-releases/gustuff/)
