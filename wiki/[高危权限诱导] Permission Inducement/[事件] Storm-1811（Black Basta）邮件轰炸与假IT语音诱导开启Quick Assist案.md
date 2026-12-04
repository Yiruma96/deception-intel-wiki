---
title: "[事件] Storm-1811（Black Basta）邮件轰炸与假IT语音诱导开启Quick Assist案"
category: "高危权限诱导"
hop: "Hop 31A"
active_period: "2024-04 – 2025"
region: "欧美企业办公终端"
target_os: "Windows（内置 Quick Assist / Teams）"
schema_version: v2.2
status: verified
sources_count: 2
tags:
  - 事件档案
  - 高危权限诱导
  - "Hop 31A"
---

# [事件] Storm-1811（Black Basta）邮件轰炸与假IT语音诱导开启Quick Assist案

> **归属类别**：`[高危权限诱导] Permission Inducement` ｜ **活跃周期**：2024-04 – 2025 ｜ **主要波及地区**：欧美企业办公终端 ｜ **目标端侧**：Windows（内置 Quick Assist / Teams） ｜ **关联组织/家族**：Storm-1811（Black Basta 勒索核心分发者）

## 一、事件核心摘要

微软（2024-05）与 Zscaler 深度披露 Storm-1811 组合拳：先以海量垃圾邮件轰炸（Email Bombing）瘫痪员工收件箱，再冒充公司 IT 或微软支持通过电话/Teams 主动致电“排障”，诱导打开系统原生 `Windows Quick Assist` 输入 6 位协助码接管整机，落地 RMM/Qakbot 并部署 Black Basta 勒索软件。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 邮件轰炸制造故障恐慌：短时间内向目标员工邮箱订阅发送数千封垃圾邮件瘫痪收件箱。
- 2. 假 IT 语音/Teams 主动救火：通过电话或外部 Teams 冒充公司 IT 支持声称来帮其清理垃圾邮件。
- 3. 诱导开启原生 Quick Assist：指导按快捷键打开系统内置 `Quick Assist` 并输入协助码授予完全控制权。
- 4. 落地 RMM 与 Black Basta 勒索：远程植入 ScreenConnect/NetSupport/SystemBC 持久化并横向加密内网。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 追踪集群：Storm-1811；滥用内置工具：`Windows Quick Assist`；后续载荷：Black Basta 勒索软件。

## 四、一手权威报告逐字原话

> Since mid-April 2024, Microsoft Threat Intelligence has observed the threat actor Storm-1811 misusing the client management tool Quick Assist to target users in social engineering attacks.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 监测收件箱遭遇高频邮件轰炸后 30 分钟内启动 `QuickAssist.exe` 并立即触发 PowerShell/RMM 下载。

## 六、一手权威信源

- [Threat actors misusing Quick Assist in social engineering attacks leading to ransomware - Microsoft](https://www.microsoft.com/en-us/security/blog/2024/05/15/threat-actors-misusing-quick-assist-in-social-engineering-attacks-leading-to-ransomware/)
- [Storm-1811 exploits RMM tools to drop Black Basta ransomware - Zscaler](https://www.zscaler.com/blogs/product-insights/storm-1811-black-basta)
