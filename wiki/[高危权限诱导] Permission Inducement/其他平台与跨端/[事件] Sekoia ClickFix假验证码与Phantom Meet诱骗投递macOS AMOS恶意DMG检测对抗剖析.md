---
title: "Sekoia ClickFix 假验证码与 Phantom Meet 诱骗投递 macOS AMOS 恶意 DMG 检测对抗剖析"
category: "[高危权限诱导] Permission Inducement"
track: "高危权限诱导"
platform: "macOS"
subtypes: ["M2", "M3"]
date: "2024-11-05"
source_vendor: "Sekoia TDR"
source_url: "https://blog.sekoia.io/clickfix-tactic-revenge-of-detection/"
hop: "Hop 239A-239B"
schema_version: "v2.3"
tags: ["高危权限诱导", "macOS", "M2", "M3", "Hop239"]
---

# Sekoia ClickFix 假验证码与 Phantom Meet 诱骗投递 macOS AMOS 恶意 DMG 检测对抗剖析

> **平台**：macOS ｜ **高危权限诱导子类**：`M2 / M3` ｜ **披露日期**：2024-11-05 ｜ **一手来源**：[ClickFix tactic: Revenge of detection – Detect Fake CAPTCHA - Sekoia](https://blog.sekoia.io/clickfix-tactic-revenge-of-detection/)（Sekoia TDR）

## 1. §0 诱骗环节与行为序列

Sekoia TDR 拆解了跨平台 ClickFix 活动的 macOS 分支链路：不同于 Windows 端以 PowerShell 剪贴板执行为主，攻击者在伪造的 Google Meet 故障页（Phantom Meet）与假 CAPTCHA 页面针对 macOS 访客展示“Fix it”修复按钮，点击后直接下载并诱导用户打开伪装为修复程序的 AMOS Stealer 恶意 .dmg 镜像，再配合镜像内引导文案绕过 Gatekeeper 完成窃密感染。

- **典型诱饵与交互链**：仿冒 Google Meet 报错或假 CAPTCHA 页 -> 点击“Fix it”直接下载 AMOS .dmg -> 镜像内步骤引导用户绕过 Gatekeeper 运行窃密体。

## 2. 四层端侧防御与检测矩阵（SCHEMA v2.3）

| 防御层 | 检测/处置要点 |
| --- | --- |
| **SG（静态/安装前拦截）** | 建立针对假 CAPTCHA 与 Phantom Meet 模板的 DOM/JS 静态检测规则，并对下载的未公证 .dmg 镜像实施前置阻断。 |
| **HSDR（运行时行为检测与阻断）** | 监控浏览器从新注册或异常域名下载 .dmg 后短时间内挂载并启动未签名/自签名 Mach-O 或 osascript 的行为序列。 |
| **page-tagger（界面/语义识别）** | 精准识别以“浏览器/会议异常修复”或“人机验证失败”为由触发桌面端安装包下载的欺骗性交互页面。 |
| **3B Agent（端侧智能体研判与提示）** | 在用户从网页故障提示下载并挂载 .dmg 镜像时，结合来源页语义提示其高度疑似 ClickFix/AMOS 伪装攻击。 |

## 3. 一手参考来源

- [ClickFix tactic: Revenge of detection – Detect Fake CAPTCHA - Sekoia](https://blog.sekoia.io/clickfix-tactic-revenge-of-detection/) — Sekoia TDR（2024-11-05）
