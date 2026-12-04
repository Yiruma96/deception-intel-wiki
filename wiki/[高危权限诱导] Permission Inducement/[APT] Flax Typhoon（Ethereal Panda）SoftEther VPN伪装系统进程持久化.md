---
title: "[APT] Flax Typhoon（Ethereal Panda）SoftEther VPN伪装系统进程持久化"
category: "高危权限诱导"
hop: "Hop 27A"
active_period: "2021–2026"
region: "台湾地区及全球政府、教育与关键制造"
target_os: "Windows / Linux"
actor_type: "APT"
schema_version: v2.2
status: verified
sources_count: 2
tags:
  - APT档案
  - 高危权限诱导
  - "Hop 27A"
---

# [APT] Flax Typhoon（Ethereal Panda）SoftEther VPN伪装系统进程持久化

> **归属类别**：`[高危权限诱导] Permission Inducement` ｜ **活跃周期**：2021–2026 ｜ **主要波及地区**：台湾地区及全球政府、教育与关键制造 ｜ **目标端侧**：Windows / Linux ｜ **关联组织/家族**：Flax Typhoon / Ethereal Panda

## 一、事件核心摘要

微软与 CISA AA26-281A 披露 Flax Typhoon 极少使用高特征自研木马，而是借公网漏洞植入 Web Shell 切入后，将合法的 SoftEther VPN Bridge 重命名为系统进程 `conhost.exe` 或 `dllhost.exe` 注册为服务并篡改远程桌面策略，经 HTTPS 隧道无感长期控机。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 边界漏洞植入 Web Shell：利用公网 VPN/Web/SQL 漏洞部署 China Chopper 等轻量 Web Shell。
- 2. 拉取合法 VPN 并改配置：调用系统自带工具下载 SoftEther VPN 客户端并修改注册表/RDP 策略。
- 3. 伪装系统核心进程：将 SoftEther VPN Bridge 重命名为 `conhost.exe` 或 `dllhost.exe` 持久化。
- 4. HTTPS 加密隧道长控：借合法 VPN 通道与窃取凭据持续访问内网数据库与邮件。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 进程伪装：`SoftEther VPN bridge` → `conhost.exe` / `dllhost.exe`。

## 四、一手权威报告逐字原话

> SoftEther VPN bridge renamed to “conhost.exe” or “dllhost.exe”

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 检测非 `%SystemRoot%\System32` 路径下名为 `conhost.exe`/`dllhost.exe` 的进程建立持续外连 VPN 隧道。

## 六、一手权威信源

- [Flax Typhoon using legitimate software to quietly access Taiwanese organizations - Microsoft](https://www.microsoft.com/en-us/security/blog/2023/08/24/flax-typhoon-using-legitimate-software-to-quietly-access-taiwanese-organizations/)
- [Chinese Government-linked Cyber Threat Actors Combine Automated and Hands-on Hacking Tools - CISA AA26-281A](https://www.cisa.gov/news-events/cybersecurity-advisories/aa26-281a)
