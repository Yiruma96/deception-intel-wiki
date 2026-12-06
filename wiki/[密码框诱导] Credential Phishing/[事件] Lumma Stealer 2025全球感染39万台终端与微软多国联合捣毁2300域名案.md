---
title: "[事件] Lumma Stealer 2025全球感染39万台终端与微软多国联合捣毁2300域名案"
category: "密码框诱导"
hop: "Hop 31B"
active_period: "2022–2025-05（多国联合捣毁）"
region: "全球（2025 年 3–5 月 394,000+ Windows 终端感染）"
target_os: "Windows"
schema_version: v2.2
status: verified
sources_count: 1
tags:
  - 事件档案
  - 密码框诱导
  - "Hop 31B"
---

# [事件] Lumma Stealer 2025全球感染39万台终端与微软多国联合捣毁2300域名案

> **归属类别**：`[密码框诱导] Credential Phishing` ｜ **活跃周期**：2022–2025-05（多国联合捣毁） ｜ **主要波及地区**：全球（2025 年 3–5 月 394,000+ Windows 终端感染） ｜ **目标端侧**：Windows ｜ **关联组织/家族**：Shamel / Lumma Stealer MaaS 生态

## 一、事件核心摘要

微软 DCU（2025-05-21）联合美国司法部、Europol EC3 与日本 JC3 宣布捣毁全球头号窃密生态 Lumma Stealer，扣押或沉洞阻断约 **2,300 个核心域名**；行动前仅两个月全球即有超 394,000 台 Windows 设备中招，主要经假 Booking.com 钓鱼、恶意广告与 ClickFix 假 CAPTCHA 传播。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 假品牌钓鱼与恶意广告引流：仿冒 Booking.com、Microsoft 或投放破解软件搜索广告导流。
- 2. ClickFix 假验证码触发执行：诱导用户在假 CAPTCHA 页复制粘贴命令绕过网关与常规杀软。
- 3. 全量收割浏览器与加密资产：静默提取浏览器密码、信用卡、2FA 扩展与加密货币钱包。
- 4. 面板回传供勒索团伙二次利用：数据汇总至地下交易市场，常被 Scattered Spider 等勒索团伙采购作为初始访问入口。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 主开发者代号：`Shamel`；2025-05 联合查封 ~2,300 个域名；两月内感染 394,000+ 终端。

## 四、一手权威报告逐字原话

> Microsoft's DCU seized and facilitated the takedown, suspension, and blocking of approximately 2,300 malicious domains that formed the backbone of Lumma's infrastructure.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 拦截 ClickFix 链路与非浏览器进程批量解密 Chromium `Login Data` 及钱包扩展目录。

## 六、一手权威信源

- [Disrupting Lumma Stealer: Microsoft leads global action against favored cybercrime tool - Microsoft DCU](https://blogs.microsoft.com/on-the-issues/2025/05/21/microsoft-leads-global-action-against-favored-cybercrime-tool/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] WinLNK_LummaStealer_2026DefenseGitHub_6afa4283|[sample] WinLNK_LummaStealer_2026DefenseGitHub_6afa4283（2026-11-27 LummaStealer防务研讨会LNK：伪装PDF图标+滥用GitHub Raw直链拉取VBS窃密载荷）]]（`sha256:6afa4283b216` · 本地实样已落盘）
