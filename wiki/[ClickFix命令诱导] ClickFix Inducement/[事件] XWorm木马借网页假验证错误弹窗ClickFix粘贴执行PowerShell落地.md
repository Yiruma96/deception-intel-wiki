---
title: "[事件] XWorm木马借网页假验证错误弹窗ClickFix粘贴执行PowerShell落地"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-51B"
category: "[ClickFix命令诱导] ClickFix Inducement"
is_apt: false
region: "全球"
date: "2025-08"
ui_self_check: "受害者在网页假验证/错误弹窗界面，被“修复或身份核验”话术诱导按提示粘贴剪贴板命令执行加载 XWorm。"
tags:
  - "Hop-51B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] XWorm木马借网页假验证错误弹窗ClickFix粘贴执行PowerShell落地

## 0. §四.4 界面诱骗一句话自检
> 受害者在网页假验证/错误弹窗界面，被“修复或身份核验”话术诱导按提示粘贴剪贴板命令执行加载 XWorm。

## 1. 事件摘要与核心载体
微软 2025 年 8 月 ClickFix 全景分析指出每日波及全球数千终端，其中常见远控木马 XWorm 大量通过网页假验证与修复弹窗诱导用户打开 `Win+R` 粘贴执行 PowerShell 命令直接上线。

## 2. 端侧交互行为链（4 阶段）
1. 访问被注入或仿冒诱饵网页 → 2. 点击页面弹出的假验证或修复框 → 3. 按提示打开 `Win+R` 运行框 → 4. 粘贴执行隐藏剪贴板命令下载运行 XWorm 远控。

## 3. 权威披露原话与界面诱骗信号
> Remote access tools (RATs) such as Xworm, AsyncRAT, NetSupport, and SectopRAT

## 4. 3B Agent 端侧防御与检测要点
端侧阻断浏览器写入剪贴板的高危命令在系统运行框或终端中被直接粘贴执行。

## 5. 权威一手信源
- [Microsoft Security Blog: ClickFix Delivering XWorm & RATs](https://www.microsoft.com/en-us/security/blog/2025/08/21/think-before-you-clickfix-analyzing-the-clickfix-social-engineering-technique/)
