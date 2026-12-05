---
title: "[事件] 假Google Meet音频驱动故障ClickFix弹窗诱复制运行命令投放Latrodectus"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-48A"
category: "[ClickFix命令诱导] ClickFix Inducement"
is_apt: false
region: "全球"
date: "2025-08"
ui_self_check: "受害者在假 Google Meet 故障弹窗，被音频/连接修复话术诱导复制执行 PowerShell，致 Latrodectus 落地。"
tags:
  - "Hop-48A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] 假Google Meet音频驱动故障ClickFix弹窗诱复制运行命令投放Latrodectus

## 0. §四.4 界面诱骗一句话自检
> 受害者在假 Google Meet 故障弹窗，被音频/连接修复话术诱导复制执行 PowerShell，致 Latrodectus 落地。

## 1. 事件摘要与核心载体
微软 2025 年 8 月专题剖析 ClickFix 技法（日均波及全球数千终端），其中高仿 Google Meet 会议室界面在参会前突然弹出 "fix audio driver" 故障框，诱导粘贴执行脚本加载 Latrodectus。

## 2. 端侧交互行为链（4 阶段）
1. 打开仿冒 Google Meet 会议链接 → 2. 页面弹出假音频驱动故障报错弹窗 → 3. 点击修复按钮自动复制恶意命令并按指引粘贴至终端 → 4. PowerShell 下载脚本落地 Latrodectus 加载器。

## 3. 权威披露原话与界面诱骗信号
> fix audio driver / Alternate verification

## 4. 3B Agent 端侧防御与检测要点
任何在线会议网页绝不会要求复制命令到系统终端“修复音频驱动”；端侧阻断会议页触发命令行执行。

## 5. 权威一手信源
- [Microsoft Security Blog: Analyzing ClickFix Social Engineering](https://www.microsoft.com/en-us/security/blog/2025/08/21/think-before-you-clickfix-analyzing-the-clickfix-social-engineering-technique/)
