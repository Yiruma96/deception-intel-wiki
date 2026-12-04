---
title: "[事件] StealC V2 绕过Chrome v20应用绑定加密与规则化二阶投递窃密器"
category: "密码框诱导"
hop: "Hop 31B"
active_period: "2023-01 – 2025-03+"
region: "全球非独联体地区"
target_os: "Windows"
schema_version: v2.2
status: verified
sources_count: 1
tags:
  - 事件档案
  - 密码框诱导
  - "Hop 31B"
---

# [事件] StealC V2 绕过Chrome v20应用绑定加密与规则化二阶投递窃密器

> **归属类别**：`[密码框诱导] Credential Phishing` ｜ **活跃周期**：2023-01 – 2025-03+ ｜ **主要波及地区**：全球非独联体地区 ｜ **目标端侧**：Windows ｜ **关联组织/家族**：StealC MaaS 生态

## 一、事件核心摘要

Zscaler ThreatLabz（2025）披露轻量级 C++ 窃密器 StealC 于 2025 年 3 月推出重构版 V2：常借 Amadey/MintsLoader 与 ClickFix 假验证码分发，采用双层 RC4 加密通信，支持绕过 Chrome v20 应用绑定加密（App-Bound Encryption）并按命中关键词（如 `coinbase.com`）自动下发二阶载荷后自毁。

## 二、4 阶段端侧诱骗与交互行为链

- 1. ClickFix 与加载器前置投递：经假验证码、盗版软件或 Amadey/MintsLoader 落地 x64 载荷。
- 2. 双层 RC4 解码与 CIS 过滤：解密配置与 API，校验过期时间并排除独联体语种主机。
- 3. 绕过 Chrome v20 加密窃密：绕过应用绑定加密收割浏览器、加密钱包、Outlook 与 VPN 数据并多屏截图。
- 4. 关键词触发二阶载荷与自毁：命中 `coinbase.com` 等高价值目标即下发 EXE/MSI，完毕后自删除。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- StealC V2 SHA-256：`0b921636568ee3e1f8ce71ff9c931da5675089ba796b65a6b212440425d63c8c`；C2：`45.93.20.64/c090b39aa5004512.php`。

## 四、一手权威报告逐字原话

> In March 2025, StealC version 2 (V2) was introduced with key updates, including a streamlined command-and-control (C2) communication protocol and the addition of RC4 encryption (in the latest variants).

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 检测非浏览器进程尝试注入/提权绕过 Chrome App-Bound Encryption 服务提取 Cookie。

## 六、一手权威信源

- [I StealC You: Tracking the Rapid Changes To StealC - Zscaler ThreatLabz](https://www.zscaler.com/jp/blogs/security-research/i-stealc-you-tracking-rapid-changes-stealc)
