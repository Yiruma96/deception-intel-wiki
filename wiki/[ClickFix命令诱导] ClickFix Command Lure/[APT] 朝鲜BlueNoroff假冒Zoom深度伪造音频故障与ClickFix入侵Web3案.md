---
title: "[APT] 朝鲜BlueNoroff假冒Zoom深度伪造音频故障与ClickFix入侵Web3案"
category: "ClickFix命令诱导"
hop: "Hop 26A"
active_period: "2025-06 – 2026-04"
region: "北美与全球 Web3 / 加密货币机构"
target_os: "macOS / Windows"
schema_version: v2.1
actor_type: "APT"
status: verified
sources_count: 2
tags:
  - 事件档案
  - ClickFix命令诱导
  - "Hop 26A"
---

# [APT] 朝鲜BlueNoroff假冒Zoom深度伪造音频故障与ClickFix入侵Web3案

> **归属类别**：`[ClickFix命令诱导] ClickFix Command Lure` ｜ **活跃周期**：2025-06 – 2026-04 ｜ **主要波及地区**：北美与全球 Web3 / 加密货币机构 ｜ **目标端侧**：macOS / Windows ｜ **关联组织/家族**：朝鲜 Lazarus / BlueNoroff（TA444）

## 一、事件核心摘要

Huntress（2025-06）与 Arctic Wolf（2026-04）先后披露朝鲜 BlueNoroff 利用 AI 深度伪造高管/合作方视频在仿冒 Zoom 会议（如 `support.us05web-zoom.biz`）制造音频故障或“SDK deprecated”提示，诱导 Web3 员工运行 macOS AppleScript 或 Windows ClickFix PowerShell，5 分钟内即彻底沦陷。

## 二、4 阶段端侧诱骗与交互行为链

- 1. Telegram 长期铺垫约会：冒充行业专家或投资人长期沟通，发送伪装 Google Meet/Calendly 的仿冒 Zoom 会议链接。
- 2. 深度伪造高管入会演戏：页面播放 AI 合成或窃取的高管视频（攻击者服务器存有 950+ 深度伪造素材）博取信任。
- 3. 伪造音频/SDK 故障诱导执行：弹出 `SDK deprecated` 故障提示，诱使下载 `zoom_sdk_support.scpt` 或复制执行 ClickFix PowerShell 命令。
- 4. 5 分钟极速窃密控机：弹出伪造 `Zoom was updated successfully` 掩饰，后台部署 XScreen 录屏与 CryptoBot 钱包窃密器。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 仿冒域：`support.us05web-zoom.biz`；macOS 载荷：`zoom_sdk_support.scpt`；提示词：`SDK deprecated`、`Zoom was updated successfully`。

## 四、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- SG/page-tagger: 拦截仿冒 Zoom/Teams 域名页面弹出“复制命令行修复音频/更新 SDK”提示；HSDR: 阻断剪贴板复制后立即在终端执行编码 PowerShell/AppleScript。

## 五、一手权威信源

- [Huntress: Inside the BlueNoroff Web3 macOS Intrusion Analysis (2025-06-18)](https://www.huntress.com/blog/inside-bluenoroff-web3-intrusion-analysis)
- [Arctic Wolf Labs: BlueNoroff Uses ClickFix & AI-Generated Fake Zoom Meetings (2026-04-27)](https://arcticwolf.com/resources/blog/bluenoroff-uses-clickfix-fileless-powershell-and-ai-generated-zoom-meetings-to-target-web3-sector/)
