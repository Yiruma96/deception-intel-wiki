---
title: "[事件] 全屏高仿Windows Update蓝屏卡95%诱导Win+R运行mshta加载Rhadamanthys"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-48A"
category: "[ClickFix命令诱导] ClickFix Inducement"
is_apt: false
region: "全球/Windows"
date: "2025-11"
ui_self_check: "受害者在全屏高仿 Windows Update 蓝屏页，被“安装关键安全更新”话术诱导按 Win+R 运行 `mshta`，致 Rhadamanthys 感染。"
tags:
  - "Hop-48A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] 全屏高仿Windows Update蓝屏卡95%诱导Win+R运行mshta加载Rhadamanthys

## 0. §四.4 界面诱骗一句话自检
> 受害者在全屏高仿 Windows Update 蓝屏页，被“安装关键安全更新”话术诱导按 Win+R 运行 `mshta`，致 Rhadamanthys 感染。

## 1. 事件摘要与核心载体
Malwarebytes 2025 年 11 月披露 ClickFix 结合全屏恐吓新变种：浏览器强入全屏高仿 Windows 更新蓝屏并故意卡在 95%，引导按 `Win+R` 粘贴执行 `mshta` 从图片隐写中加载 Rhadamanthys。

## 2. 端侧交互行为链（4 阶段）
1. 网页触发浏览器全屏模拟 Windows Update 界面 → 2. 卡在 "Check security 95% complete" 提示手动修复 → 3. 按 Win+R 粘贴运行 `mshta` 命令 → 4. 提取图片隐写载荷加载 Rhadamanthys。

## 3. 权威披露原话与界面诱骗信号
> Working on updates. Please do not turn off your computer. Part 3 of 3: Check security 95% complete.

## 4. 3B Agent 端侧防御与检测要点
浏览器全屏状态下出现伪造系统更新界面时按 ESC 退出，端侧视觉 Agent 直接识别并终止全屏假蓝屏标签页。

## 5. 权威一手信源
- [Malwarebytes: ClickFix Fake Windows Updates & Hidden Malware in Images](https://www.malwarebytes.com/blog/news/2025/11/new-clickfix-wave-infects-users-with-hidden-malware-in-images-and-fake-windows-updates)
