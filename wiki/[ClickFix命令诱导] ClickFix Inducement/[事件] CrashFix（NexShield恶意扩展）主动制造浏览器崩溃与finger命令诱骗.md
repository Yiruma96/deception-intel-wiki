---
title: "[事件] CrashFix（NexShield恶意扩展）主动制造浏览器崩溃与finger命令诱骗"
category: "ClickFix命令诱导"
hop: "Hop 28B"
active_period: "2026-01"
region: "欧美企业 AD 域内终端为主"
target_os: "Windows"
schema_version: v2.2
status: verified
sources_count: 1
tags:
  - 事件档案
  - ClickFix命令诱导
  - "Hop 28B"
---

# [事件] CrashFix（NexShield恶意扩展）主动制造浏览器崩溃与finger命令诱骗

> **归属类别**：`[ClickFix命令诱导] ClickFix Inducement` ｜ **活跃周期**：2026-01 ｜ **主要波及地区**：欧美企业 AD 域内终端为主 ｜ **目标端侧**：Windows ｜ **关联组织/家族**：KongTuke

## 一、事件核心摘要

Huntress（2026-01）首次披露新型 ClickFix 变种 CrashFix：通过恶意广告诱导从官方 Chrome 商店安装仿冒 uBlock Origin Lite 的扩展 `NexShield`，潜伏 60 分钟后故意发起 10 亿次端口连接制造浏览器卡死崩溃，重启后弹出假修复警告诱导运行滥用 `finger.exe` 的命令，向域控主机投递 Python 远控 ModeloRAT。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 官方商店安装假拦截器扩展：借恶意广告诱导安装 `NexShield`（扩展 ID `cpcdkmjddocikjdkbbeiaafnpdbdafmi`）。
- 2. 潜伏 60 分钟主动制造 DoS 崩溃：调用 `makeBatch()` 发起海量 `chrome.runtime` 端口连接耗尽内存迫使强杀重启。
- 3. 假安全警告与 `finger.exe` 诱骗：重启后弹出禁用右键/F12 的假崩溃修复窗，剪贴板写入滥用 `finger.exe` 管道的命令。
- 4. 域环境识别投递 ModeloRAT：识别 AD 域内主机后落地便携 WinPython 与 `ModeloRAT` 并写自启项持久化。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 扩展 ID：`cpcdkmjddocikjdkbbeiaafnpdbdafmi`；C2：`nexsnield.com`、`199.217.98.108`；LOLBin：`finger.exe`。

## 四、一手权威报告逐字原话

> a new ClickFix variant we have dubbed “CrashFix” that intentionally crashes the browser then baits users into running malicious commands, and ModeloRAT, a previously undocumented Python RAT reserved exclusively for domain-joined hosts.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 强阻断 `cmd.exe` 复制并调用 `finger.exe` 连接公网 IP 管道输出至 `cmd` 执行。

## 六、一手权威信源

- [Dissecting CrashFix: KongTuke's New Toy - Huntress (2026-01-16)](https://www.huntress.com/blog/malicious-browser-extention-crashfix-kongtuke)
