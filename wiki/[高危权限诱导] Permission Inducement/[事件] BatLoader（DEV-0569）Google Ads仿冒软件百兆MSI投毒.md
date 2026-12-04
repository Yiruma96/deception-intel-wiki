---
title: "[事件] BatLoader（DEV-0569）Google Ads仿冒软件百兆MSI投毒"
category: "高危权限诱导"
hop: "Hop 23B"
active_period: "2022–2024"
region: "欧美企业与个人用户"
target_os: "Windows"
schema_version: v2.1
status: verified
sources_count: 2
tags:
  - 事件档案
  - 高危权限诱导
  - "Hop 23B"
---

# [事件] BatLoader（DEV-0569）Google Ads仿冒软件百兆MSI投毒

> **归属类别**：`[高危权限诱导] Permission Inducement` ｜ **活跃周期**：2022–2024 ｜ **主要波及地区**：欧美企业与个人用户 ｜ **目标端侧**：Windows ｜ **关联组织/家族**：DEV-0569 / Storm-0569

## 一、事件核心摘要

微软与 eSentire 披露 DEV-0569 通过投放 Google Ads 竞价广告仿冒 Zoom、TeamViewer、Adobe Reader 等高频软件官网，诱导下载体积膨胀至 100MB 以上（绕过杀软云查杀大小限制）的恶意 `.msi` 安装包投放 BatLoader。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 搜索广告精准截流：购买高频软件关键词广告，展示几乎与官网一致的仿冒下载着陆页。
- 2. 诱导运行百兆 MSI 安装包：利用垃圾字节填充使 `.msi` 超过 100MB 以逃避常规沙箱与 AV 上传扫描。
- 3. 批处理与 PowerShell 解密：MSI 自定义动作调用混淆批处理与 PowerShell 脚本关闭 Defender 排除项。
- 4. 投放窃密与勒索载荷：在运行正版软件掩人耳目的同时，后台拉取 Vidar/RedLine 窃密木马或 Royal 勒索软件。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 攻击者编号：DEV-0569；载荷特征：100MB+ 体积膨胀 `.msi` 安装包 + 自定义批处理动作。

## 四、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- SG: 校验热门软件下载域名与官方证书一致性；HSDR: 拦截 `msiexec.exe` 派生 PowerShell 添加杀软排除目录。

## 五、一手权威信源

- [DEV-0569 finds new ways to deliver Royal ransomware, various payloads - Microsoft](https://www.microsoft.com/en-us/security/blog/2022/11/17/dev-0569-finds-new-ways-to-deliver-royal-ransomware-various-payloads/)
- [Threat Intelligence Malware Analysis: BatLoader - eSentire](https://www.esentire.com/blog/esentire-threat-intelligence-malware-analysis-batloader)
