---
title: "Eclectic Light macOS 26.4 Unified Log 视角下“文件与文件夹”授权及完全磁盘访问 TCC 机理"
category: "[高危权限诱导] Permission Inducement"
track: "高危权限诱导"
platform: "macOS"
subtypes: ["M1"]
date: "2026-04-08"
source_vendor: "The Eclectic Light Company"
source_url: "https://eclecticlight.co/2026/04/08/privacy-files-folders-or-full-disk-access/"
hop: "Hop 240A-240B"
schema_version: "v2.3"
tags: ["高危权限诱导", "macOS", "M1", "Hop240"]
---

# Eclectic Light macOS 26.4 Unified Log 视角下“文件与文件夹”授权及完全磁盘访问 TCC 机理

> **平台**：macOS ｜ **高危权限诱导子类**：`M1` ｜ **披露日期**：2026-04-08 ｜ **一手来源**：[Privacy: Files & Folders or Full Disk Access? - The Eclectic Light Company](https://eclecticlight.co/2026/04/08/privacy-files-folders-or-full-disk-access/)（The Eclectic Light Company）

## 1. §0 诱骗环节与行为序列

研究在 macOS 26.4 上通过 Unified Log 追踪了应用访问受保护用户目录（如 ~/Documents）时 RunningBoard 与 TCC 隐私子系统的完整判定流，对比了“按用户显式打开意图（open by consent）”“文件与文件夹授权”与“完全磁盘访问（FDA）”三者的权限粒度与日志可观测性差异。恶意窃密软件常利用用户分不清普通文件夹读写与 FDA 的认知盲区，诱导直接授予 FDA 以一次性静默遍历文稿、桌面、云盘与敏感应用容器。

- **典型诱饵与交互链**：应用借口读取单个文档 -> 绕开标准文件选择器（NSOpenPanel）直接诱导授予“文件与文件夹”或“完全磁盘访问” -> 静默遍历全部用户敏感目录。

## 2. 四层端侧防御与检测矩阵（SCHEMA v2.3）

| 防御层 | 检测/处置要点 |
| --- | --- |
| **SG（静态/安装前拦截）** | 检测非沙箱或工具类应用未使用系统标准文件打开对话框（open-by-consent）而直接硬编码遍历 ~/Documents、~/Desktop 的静态特征。 |
| **HSDR（运行时行为检测与阻断）** | 持续采集 TCC 与 Endpoint Security 日志，识别应用在获得单次目录访问或 FDA 后短时间内高速遍历多类隐私目录的窃密模式。 |
| **page-tagger（界面/语义识别）** | 区分正常系统文件选择授权与恶意应用自绘弹窗诱导手动勾选“完全磁盘访问”的操作路径。 |
| **3B Agent（端侧智能体研判与提示）** | 向用户解释“仅授权单个文件”与“授予整个文件夹/完全磁盘访问”的实质差异，阻止过度授权。 |

## 3. 一手参考来源

- [Privacy: Files & Folders or Full Disk Access? - The Eclectic Light Company](https://eclecticlight.co/2026/04/08/privacy-files-folders-or-full-disk-access/) — The Eclectic Light Company（2026-04-08）
