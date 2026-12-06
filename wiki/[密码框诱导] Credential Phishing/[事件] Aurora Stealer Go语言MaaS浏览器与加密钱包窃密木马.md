---
title: "[事件] Aurora Stealer Go语言MaaS浏览器与加密钱包窃密木马"
category: "密码框诱导"
hop: "Hop 24A"
active_period: "2023–2025"
region: "欧美及全球加密/个人用户"
target_os: "Windows"
schema_version: v2.1
status: verified
sources_count: 1
tags:
  - 事件档案
  - 密码框诱导
  - "Hop 24A"
---

# [事件] Aurora Stealer Go语言MaaS浏览器与加密钱包窃密木马

> **归属类别**：`[密码框诱导] Credential Phishing` ｜ **活跃周期**：2023–2025 ｜ **主要波及地区**：欧美及全球加密/个人用户 ｜ **目标端侧**：Windows ｜ **关联组织/家族**：Aurora Stealer MaaS（Go 语言）

## 一、事件核心摘要

Brandefense 分析的 Go 语言商业窃密木马 Aurora Stealer（地下按月订阅），常借破解软件、假 Telegram/加密工具站点分发，不仅窃取 40+ 浏览器与加密钱包，还内置 PowerShell 载荷执行与文件抓取器模块。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 破解工具/假官网引流：通过 YouTube 破解教程或仿冒加密项目官网诱导下载安装包。
- 2. Go 二进制抗逆向落地：体积较大的 Go 编译二进制执行后绕过基础静态特征扫描。
- 3. 全量浏览器与钱包扫荡：提取浏览器 Cookie/凭据、Telegram 会话、MetaMask/Exodus 钱包及桌面文档。
- 4. 二次载荷投递：内置下载器模块可按 C2 指令继续拉取远控或勒索载荷。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 开发语言：Go；商业模式：MaaS 面板 + 自定义文件抓取器（File Grabber）。

## 四、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 检测非预期 Go 二进制批量读取多浏览器用户数据目录与加密钱包扩展目录。

## 五、一手权威信源

- [Aurora Stealer Threat Intelligence Profile - Brandefense](https://brandefense.io/odin-research/what-is/aurora-stealer/)

### 实测在野样本逆向剖析（直接挂载）
- [[[sample] MacStealer_Go124CloudMeta_f07f6f5f]] — 9.33 MB Go 1.24 编译的 macOS 凭据窃密器，静态同时包含 **AWS (`169.254.169.254`)、阿里云 (`100.100.100.200`)、Azure (`vmId`) 与 GCP (`metadata/v1/id`)** 四大公有云元数据探针，兼顾本地浏览器/钱包窃取与云端 macOS CI/CD 节点凭据收割。
- [[[sample] MacStealer_GoDoHBrowserStealer_77938e7d]] — 7.73 MB 未签名 Go 语言 macOS 窃密载荷，链接 `Security.framework`，静态命中 `browser_or_wallet_theft`、`b64_gzip_loader` 及 DNS-over-HTTPS 查询模板 `hxxps://%s%s?name=%s&type=A` 以规避传统明文 DNS 审计。
- [[[sample] MacStealer_GoNginxPersist_88d88b49]] — 7.68 MB 未签名 Go 语言 macOS 窃密与驻留载荷，链接 `Security.framework`，融合浏览器/钱包凭据提取与 `LaunchAgents` 持久化回连，面向同时安装开发与运维工具的 Mac 终端。
