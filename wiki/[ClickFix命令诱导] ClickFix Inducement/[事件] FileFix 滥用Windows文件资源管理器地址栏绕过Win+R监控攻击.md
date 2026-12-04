---
title: "[事件] FileFix 滥用Windows文件资源管理器地址栏绕过Win+R监控攻击"
category: "ClickFix命令诱导"
hop: "Hop 28B"
active_period: "2025-06 – 2025-09"
region: "全球 Windows 用户"
target_os: "Windows"
schema_version: v2.2
status: verified
sources_count: 1
tags:
  - 事件档案
  - ClickFix命令诱导
  - "Hop 28B"
---

# [事件] FileFix 滥用Windows文件资源管理器地址栏绕过Win+R监控攻击

> **归属类别**：`[ClickFix命令诱导] ClickFix Inducement` ｜ **活跃周期**：2025-06 – 2025-09 ｜ **主要波及地区**：全球 Windows 用户 ｜ **目标端侧**：Windows ｜ **关联组织/家族**：KongTuke 等 ClickFix 演进团伙

## 一、事件核心摘要

Huntress（2025-09）深度剖析 2025 年 6 月公开并迅速进入在野利用（`Trojan:HTML/FileFix.DSK!ams`）的 FileFix 变种：借标准 HTML 文件上传按钮直接拉起原生 Windows 资源管理器，诱骗用户在地址栏粘贴执行 PowerShell 命令，成功绕过 `Win+R`（`RunMRU`）与 MotW 监控，仅在 `TypedPaths` 留痕。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 钓鱼页呈现标准文件上传按钮：显示伪装的 `Choose File`/`Browse...` 按钮诱导点击。
- 2. 唤起资源管理器并写剪贴板：点击按钮直接弹出原生 File Explorer 窗口，同时 JS 将 PowerShell 写入剪贴板。
- 3. 地址栏粘贴绕过 `Win+R`：诱导用户按 `Ctrl+L` → `Ctrl+V` → `Enter` 在地址栏执行伪装“路径”。
- 4. 浏览器直接派生 PowerShell：由 `chrome.exe`/`msedge.exe` 直接派生 PowerShell 从 Cloudflare Tunnel 拉取载荷。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 微软检测名：`Trojan:HTML/FileFix.DSK!ams`；取证痕迹：注册表 `TypedPaths` + 浏览器直接派生 PowerShell。

## 四、一手权威报告逐字原话

> FileFix was showcased earlier in June of this year by security researcher mr.d0x. This takes the same playbook from ClickFix, but chooses Windows File Explorer's address bar instead of the Run dialog for the affected user to execute their malicious code.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 将防 ClickFix 规则从 `explorer.exe`/`RunMRU` 扩展至监测浏览器进程直接派生 PowerShell 及 `TypedPaths` 异常写入。

## 六、一手权威信源

- [ClickFix Attack: Variants, Detection & How It Works (FileFix analysis) - Huntress](https://www.huntress.com/blog/dont-sweat-clickfix-techniques)
