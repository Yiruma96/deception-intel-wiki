---
title: "[事件] 仿冒 GitHub 安全漏洞通知借剪贴板劫持诱导开发者执行恶意命令"
category: "[ClickFix命令诱导] ClickFix Inducement"
prefix: "[事件]"
hop: "Hop-59A"
region: "全球"
date: "2024-09"
created: "2026-12-06"
tags:
  - "ClickFix命令诱导"
  - "Hop-59A"
  - "端侧界面诱骗"
---

# [事件] 仿冒 GitHub 安全漏洞通知借剪贴板劫持诱导开发者执行恶意命令

## 0. §四.4 界面诱骗一句话自检

> 开发者点击伪装安全漏洞警报的GitHub通知跳转高仿验证页，被剪贴板劫持与隐藏文本诱导在运行框粘贴执行恶意命令，感染Lumma窃密器。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-59A` ｜ **活跃地区**：全球 ｜ **时间**：`2024-09`
- **核心摘要**：攻击者滥用 GitHub 评论通知发送假安全漏洞警报，将开发者引流至高仿站点并触发 ClickFix 剪贴板劫持，以隐藏文本掩盖恶意命令，诱导粘贴运行并感染 Lumma 窃密器，波及逾三百家机构。

## 2. 端侧用户诱导行为链（四步法）

1. 攻击者在 GitHub 仓库评论区触发合法邮件通知并伪装安全漏洞警报 → 2. 开发者点击链接跳转至高仿 GitHub 验证页并遭遇剪贴板劫持 → 3. 诱导将尾部伪装为验证提示的恶意命令粘贴至运行框执行 → 4. 后台下载执行 Lumma 窃密器窃取开发环境令牌、密钥与浏览器凭据

## 3. 一手通报与诱骗话术原话

> Because the ClickFix technique asks users to paste the content, this is sometimes referred to as pastejacking.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

在粘贴网页复制内容至终端前先于纯文本编辑器核查隐藏字符，并在研发终端启用剪贴板恶意命令防护与最小权限运行策略。

## 5. 一手核验信源

1. [ClickFix Malware & Social Engineering Threat Grows - Proofpoint](https://www.proofpoint.com/us/blog/threat-insight/security-brief-clickfix-social-engineering-technique-floods-threat-landscape)
2. [Fix the Click: Preventing the ClickFix Attack Vector - Palo Alto Networks Unit 42](https://unit42.paloaltonetworks.com/preventing-clickfix-attack-vector/)
