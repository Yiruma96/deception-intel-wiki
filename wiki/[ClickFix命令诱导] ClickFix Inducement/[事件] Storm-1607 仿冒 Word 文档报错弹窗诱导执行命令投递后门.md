---
title: "[事件] Storm-1607 仿冒 Word 文档报错弹窗诱导执行命令投递后门"
category: "[ClickFix命令诱导] ClickFix Inducement"
prefix: "[事件]"
hop: "Hop-59A"
region: "美国/加拿大/全球"
date: "2024-06"
created: "2026-12-06"
tags:
  - "ClickFix命令诱导"
  - "Hop-59A"
  - "端侧界面诱骗"
---

# [事件] Storm-1607 仿冒 Word 文档报错弹窗诱导执行命令投递后门

## 0. §四.4 界面诱骗一句话自检

> 受害者打开钓鱼邮件HTML附件后，在伪装Word文档与“缺少扩展组件”报错对话框中被点击修复话术诱导复制并执行PowerShell命令，植入DarkGate与WarmCookie后门。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-59A` ｜ **活跃地区**：美国/加拿大/全球 ｜ **时间**：`2024-06`
- **核心摘要**：攻击者群发含恶意 HTML 附件的商务邮件，打开后伪装 Microsoft Word 渲染报错并提示缺少扩展组件，诱导点击修复按钮复制执行命令，进而投放 DarkGate 与 WarmCookie 后门。

## 2. 端侧用户诱导行为链（四步法）

1. 攻击者以财务报表或发票主题发送携带恶意 HTML 附件的钓鱼邮件 → 2. 打开附件后背景伪装 Word 文档并弹出扩展缺失或渲染报错对话框 → 3. 诱导用户点击修复按钮复制命令并粘贴至系统脚本环境执行 → 4. 拉取 DarkGate 或 WarmCookie 后门窃取主机信息并持久化驻留

## 3. 一手通报与诱骗话术原话

> When opened, the HTML loaded a page with a fake Microsoft Word new document image and a dialog box showing an error message and prompting the user to click the How to fix button.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

在邮件网关隔离可疑 HTML 附件，并在终端侧对浏览器或邮件附件触发的系统脚本执行链实施强监控与阻断。

## 5. 一手核验信源

1. [Think before you Click(Fix): Analyzing the ClickFix social engineering technique - Microsoft](https://www.microsoft.com/en-us/security/blog/2025/08/21/think-before-you-clickfix-analyzing-the-clickfix-social-engineering-technique/)
2. [Dipping into Danger: The WARMCOOKIE backdoor - Elastic Security Labs](https://www.elastic.co/security-labs/threat-command/dipping-into-danger)
3. [TA584 Innovates Initial Access with ClickFix and WarmCookie History - Proofpoint](https://www.proofpoint.com/jp/blog/threat-insight/cant-stop-wont-stop-ta584-innovates-initial-access)
