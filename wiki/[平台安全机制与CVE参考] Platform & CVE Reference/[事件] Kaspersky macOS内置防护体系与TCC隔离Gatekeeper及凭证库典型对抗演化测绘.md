---
title: "Kaspersky macOS 内置防护体系与 TCC、文件隔离、Gatekeeper 及凭证库典型对抗演化测绘"
category: "[高危权限诱导] Permission Inducement"
track: "高危权限诱导"
platform: "macOS"
subtypes: ["M1", "M3", "M4"]
date: "2025-08-29"
source_vendor: "Kaspersky Securelist"
source_url: "https://securelist.com/macos-security-and-typical-attacks/117367/"
hop: "Hop 239A-239B"
schema_version: "v2.3"
tags: ["高危权限诱导", "macOS", "M1", "M3", "M4", "Hop239"]
---

# Kaspersky macOS 内置防护体系与 TCC、文件隔离、Gatekeeper 及凭证库典型对抗演化测绘

> **平台**：macOS ｜ **高危权限诱导子类**：`M1 / M3 / M4` ｜ **披露日期**：2025-08-29 ｜ **一手来源**：[How attackers adapt to built-in macOS protection - Securelist](https://securelist.com/macos-security-and-typical-attacks/117367/)（Kaspersky Securelist）

## 1. §0 诱骗环节与行为序列

卡巴斯基系统测绘了针对 macOS 七层内置防护（钥匙串、TCC、SIP、File Quarantine、Gatekeeper、XProtect、XProtect Remediator）的实战对抗演化：面对 AES-256-GCM 加密与系统级校验，现代 macOS 恶意软件不再依赖高成本内核漏洞，而是转向界面级社工诱导——通过假安装器与终端命令绕过 File Quarantine/Gatekeeper，通过仿冒系统密码弹窗骗取用户明文主密码以解密钥匙串，并诱导用户在隐私设置中为恶意进程放开 TCC 完全磁盘访问或辅助功能权限。

- **典型诱饵与交互链**：假安装器/终端命令规避 File Quarantine 与 Gatekeeper -> 仿冒系统密码框骗取主密码解锁钥匙串 -> 诱导放开 TCC 隐私授权。

## 2. 四层端侧防御与检测矩阵（SCHEMA v2.3）

| 防御层 | 检测/处置要点 |
| --- | --- |
| **SG（静态/安装前拦截）** | 将 File Quarantine 缺失、自签名/无公证应用与 osascript 密码弹窗脚本纳入端侧综合静态高危评分模型。 |
| **HSDR（运行时行为检测与阻断）** | 串联监测非系统进程发起仿冒密码对话框、读取 ~/Library/Keychains/ 及异常申请 TCC 权限的完整攻击链。 |
| **page-tagger（界面/语义识别）** | 区分 macOS 原生系统授权弹窗与第三方进程调用 AppleScript/自定义窗体绘制的仿冒密码输入框。 |
| **3B Agent（端侧智能体研判与提示）** | 围绕 macOS 七层防线建立统一端侧状态感知，向用户实时揭示试图要求输入开机密码或绕过 Gatekeeper 的高危操作。 |

## 3. 一手参考来源

- [How attackers adapt to built-in macOS protection - Securelist](https://securelist.com/macos-security-and-typical-attacks/117367/) — Kaspersky Securelist（2025-08-29）
