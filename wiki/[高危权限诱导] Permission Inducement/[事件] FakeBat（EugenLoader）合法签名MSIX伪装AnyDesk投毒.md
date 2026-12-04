---
title: "[事件] FakeBat（EugenLoader）合法签名MSIX伪装AnyDesk投毒"
category: "高危权限诱导"
hop: "Hop 23B"
active_period: "2024–2025"
region: "欧美及全球企业"
target_os: "Windows"
schema_version: v2.1
status: verified
sources_count: 2
tags:
  - 事件档案
  - 高危权限诱导
  - "Hop 23B"
---

# [事件] FakeBat（EugenLoader）合法签名MSIX伪装AnyDesk投毒

> **归属类别**：`[高危权限诱导] Permission Inducement` ｜ **活跃周期**：2024–2025 ｜ **主要波及地区**：欧美及全球企业 ｜ **目标端侧**：Windows ｜ **关联组织/家族**：Eugenfest / FakeBat MaaS

## 一、事件核心摘要

Sekoia 与 Malwarebytes 披露 Loader-as-a-Service 家族 FakeBat（又名 EugenLoader）于 2024 年底高调复出，通过恶意广告分发带有效代码签名的 Windows `.msix` 安装包（如 `AnyDesk-x86.msix`），借 `StartingScriptWrapper.ps1` 静默加载窃密木马。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 恶意广告仿冒办公/远控软件：通过搜索广告仿冒 AnyDesk、Notion、Zoom、KeePass 等下载站。
- 2. 投递合法签名 MSIX 包：利用购买或窃取的企业代码签名证书签署 `.msix` 应用包（如 `AnyDesk-x86.msix`），降低 SmartScreen 警报。
- 3. 执行内嵌 PowerShell 启动脚本：用户点击 Windows App Installer“安装”后自动触发包内恶意 PowerShell 脚本。
- 4. 投放二阶段窃密/远控：向不同黑产买家按需分发 Lumma、Rhadamanthys、IcedID 或 RedLine。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 典型样本名：`AnyDesk-x86.msix`；载荷格式：带合法代码签名的 Windows MSIX 应用包。

## 四、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 对非 Microsoft Store 来源的 `.msix` 安装包触发 PowerShell 外连行为进行强阻断。

## 五、一手权威信源

- [Exposing FakeBat loader distribution methods and adversary infrastructure - Sekoia](https://www.sekoia.com/blog/exposing-fakebat-loader-distribution-methods-and-adversary-infrastructure)
- [Hello again, FakeBat: popular loader returns after months-long hiatus - Malwarebytes](https://www.malwarebytes.com/blog/threat-intel/2024/11/hello-again-fakebat-popular-loader-returns-after-months-long-hiatus)
