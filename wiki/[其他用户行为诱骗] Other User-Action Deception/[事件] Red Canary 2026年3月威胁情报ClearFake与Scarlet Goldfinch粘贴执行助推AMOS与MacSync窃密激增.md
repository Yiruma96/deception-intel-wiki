---
title: "Red Canary 2026 年 3 月威胁情报：ClearFake 与 Scarlet Goldfinch 粘贴执行助推 AMOS 与 MacSync 窃密激增"
category: "[高危权限诱导] Permission Inducement"
track: "高危权限诱导"
platform: "macOS"
subtypes: ["M3", "M4"]
date: "2026-03-19"
source_vendor: "Red Canary (Zscaler)"
source_url: "https://redcanary.com/blog/threat-intelligence/intelligence-insights-march-2026/"
hop: "Hop 239A-239B"
schema_version: "v2.3"
tags: ["高危权限诱导", "macOS", "M3", "M4", "Hop239"]
---

# Red Canary 2026 年 3 月威胁情报：ClearFake 与 Scarlet Goldfinch 粘贴执行助推 AMOS 与 MacSync 窃密激增

> **平台**：macOS ｜ **高危权限诱导子类**：`M3 / M4` ｜ **披露日期**：2026-03-19 ｜ **一手来源**：[Intelligence Insights: March 2026 - Zscaler, Inc.](https://redcanary.com/blog/threat-intelligence/intelligence-insights-march-2026/)（Red Canary (Zscaler)）

## 1. §0 诱骗环节与行为序列

Red Canary 2026 年 3 月威胁情报显示，ClearFake 与 Scarlet Goldfinch 两大被入侵网站挂马集群大规模采用假验证码“复制粘贴执行（Paste-and-Run / ClickFix）”诱骗手法，直接将 Atomic Stealer（AMOS）与 MacSync Stealer 推升至月度活跃威胁榜并列第二。受害者被诱导将恶意命令粘贴至终端执行，借终端下载绕过浏览器隔离标记与 Gatekeeper 拦截，随后通过仿冒系统密码框窃取登录密码、浏览器凭证、支付卡、钥匙串与加密钱包。

- **典型诱饵与交互链**：被挂马网站弹出假人机验证 -> 诱导复制命令粘贴到 macOS Terminal 执行 -> 绕过 Gatekeeper 落地 AMOS/MacSync 并弹假密码框窃密。

## 2. 四层端侧防御与检测矩阵（SCHEMA v2.3）

| 防御层 | 检测/处置要点 |
| --- | --- |
| **SG（静态/安装前拦截）** | 拦截由浏览器剪贴板复制后在终端执行的 curl/osascript 管道载荷及 AMOS/MacSync 典型 AppleScript/Mach-O 特征。 |
| **HSDR（运行时行为检测与阻断）** | 实时检测终端进程在粘贴执行后立即触发 osascript display dialog 隐藏输入密码框与钥匙串/浏览器目录遍历的复合链。 |
| **page-tagger（界面/语义识别）** | 识别网页端诱导用户打开 Terminal 并按 Command+V 粘贴修复命令的 ClickFix 假验证界面。 |
| **3B Agent（端侧智能体研判与提示）** | 在用户将含 curl/bash/zsh/base64 特征的剪贴板内容粘贴至终端前弹出高危拦截提示，阻断无文件落盘感染。 |

## 3. 一手参考来源

- [Intelligence Insights: March 2026 - Zscaler, Inc.](https://redcanary.com/blog/threat-intelligence/intelligence-insights-march-2026/) — Red Canary (Zscaler)（2026-03-19）
