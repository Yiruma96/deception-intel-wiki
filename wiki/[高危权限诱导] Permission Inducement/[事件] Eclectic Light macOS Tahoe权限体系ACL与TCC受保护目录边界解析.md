---
title: "Eclectic Light macOS Tahoe 权限体系、ACL 与 TCC 受保护目录边界解析"
category: "[高危权限诱导] Permission Inducement"
track: "高危权限诱导"
platform: "macOS"
subtypes: ["M1"]
date: "2025-11-08"
source_vendor: "The Eclectic Light Company"
source_url: "https://eclecticlight.co/2025/11/08/explainer-permissions-privacy-and-tcc/"
hop: "Hop 240A-240B"
schema_version: "v2.3"
tags: ["高危权限诱导", "macOS", "M1", "Hop240"]
---

# Eclectic Light macOS Tahoe 权限体系、ACL 与 TCC 受保护目录边界解析

> **平台**：macOS ｜ **高危权限诱导子类**：`M1` ｜ **披露日期**：2025-11-08 ｜ **一手来源**：[Explainer: Permissions, privacy and TCC - The Eclectic Light Company](https://eclecticlight.co/2025/11/08/explainer-permissions-privacy-and-tcc/)（The Eclectic Light Company）

## 1. §0 诱骗环节与行为序列

文章系统厘清了 macOS Tahoe 中 POSIX 权限、访问控制列表（ACL）、签名固化 Entitlements 与 TCC 隐私保护四层机制的叠加边界：在 Tahoe 中，TCC 明确覆盖 ~/Desktop、~/Documents、~/Downloads、iCloud Drive、第三方云盘、可移动卷、网络卷与 Time Machine 备份八大隐私区域；任何非沙箱应用若未获显式用户意图或 Full Disk Access 均应被 TCC 拦截，而攻击者正是针对普通用户混淆“系统权限”与“TCC 隐私开关”的盲区实施社工诱导。

- **典型诱饵与交互链**：混淆文件读写报错与隐私权限 -> 诱导用户在“隐私与安全性”中向未沙箱化应用放开八大受保护目录或完全磁盘访问。

## 2. 四层端侧防御与检测矩阵（SCHEMA v2.3）

| 防御层 | 检测/处置要点 |
| --- | --- |
| **SG（静态/安装前拦截）** | 核查应用签名中的沙箱状态（com.apple.security.app-sandbox）与声明的隐私用途说明（UsageDescription）是否匹配其真实文件访问行为。 |
| **HSDR（运行时行为检测与阻断）** | 对未沙箱化且无合法开发商签名的进程尝试批量访问 Tahoe 八大 TCC 受保护目录的行为实施实时拦截与审计。 |
| **page-tagger（界面/语义识别）** | 识别伪装成“权限修复失败/磁盘访问受限”的假系统报错窗口，防止用户被引导错误放开隐私边界。 |
| **3B Agent（端侧智能体研判与提示）** | 在检测到应用试图跨过受保护目录（含云盘与 Time Machine 备份）访问数据时，给出清晰的四层权限风险研判。 |

## 3. 一手参考来源

- [Explainer: Permissions, privacy and TCC - The Eclectic Light Company](https://eclecticlight.co/2025/11/08/explainer-permissions-privacy-and-tcc/) — The Eclectic Light Company（2025-11-08）
