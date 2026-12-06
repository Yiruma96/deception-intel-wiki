---
title: "[事件] 假冒美国社会保障局SSA政务门户ClickFix验证页诱导执行窃密脚本"
category: "[ClickFix命令诱导] ClickFix Inducement"
prefix: "[事件]"
hop: "Hop-63B"
region: "北美"
date: "2025-08"
created: "2026-12-06"
tags:
  - "ClickFix命令诱导"
  - "Hop-63B"
  - "端侧界面诱骗"
---

# [事件] 假冒美国社会保障局SSA政务门户ClickFix验证页诱导执行窃密脚本

## 0. §四.4 界面诱骗一句话自检

> 受害者在仿冒美国社会保障局（SSA）的钓鱼门户界面，被政务身份核验话术诱导点击备用验证并按指引粘贴执行恶意命令，导致主机植入远控与信息窃取木马。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-63B` ｜ **活跃地区**：北美 ｜ **时间**：`2025-08`
- **核心摘要**：2025年8月Microsoft安全团队披露多起政务仿冒ClickFix战役，其中假冒美国社会保障局（SSA）的钓鱼页诱导访问者执行剪贴板PowerShell指令，通过混淆VBS与计划任务植入远控及窃密器。

## 2. 端侧用户诱导行为链（四步法）

1. 钓鱼邮件导流至仿冒SSA政务域名的登录页 → 2. 弹出假身份核验框并静默复制恶意指令 → 3. 诱导用户打开运行框或终端粘贴执行 → 4. 下载混淆VBScript写入临时目录并建隐藏计划任务持久化

## 3. 一手通报与诱骗话术原话

> Click the Alternate verification button and follow the instructions to complete human verification.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

访问税务、社保等政务服务时应手动核对官方顶级域名，任何要求粘贴系统命令进行身份校验的政务页面均属钓鱼攻击。

## 5. 一手核验信源

1. [Think before you Click(Fix): Analyzing the ClickFix social engineering technique - Microsoft Security Blog](https://www.microsoft.com/en-us/security/blog/2025/08/21/think-before-you-clickfix-analyzing-the-clickfix-social-engineering-technique/)
