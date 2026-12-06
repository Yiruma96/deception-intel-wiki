---
title: "[事件] TerminalFix诱导Win+X打开Windows Terminal绕过运行框策略植入内网隧道"
category: "[ClickFix命令诱导] ClickFix Inducement"
prefix: "[事件]"
hop: "Hop-63B"
region: "全球（企业多行业）"
date: "2026-08"
created: "2026-12-06"
tags:
  - "ClickFix命令诱导"
  - "Hop-63B"
  - "端侧界面诱骗"
---

# [事件] TerminalFix诱导Win+X打开Windows Terminal绕过运行框策略植入内网隧道

## 0. §四.4 界面诱骗一句话自检

> 受害者在被入侵网站的假Cloudflare验证覆盖层，被诱导使用Win+X直接打开Windows Terminal或PowerShell粘贴多行脚本，绕过企业运行框禁用策略并植入反向隧道后门。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-63B` ｜ **活跃地区**：全球（企业多行业） ｜ **时间**：`2026-08`
- **核心摘要**：2026年8月Microsoft披露TerminalFix新型变种，针对企业禁用Win+R的防御措施，改诱受害者通过Windows Terminal粘贴多行脚本，借DLL侧载与PNG隐写部署域内侦察及Python反向隧道。

## 2. 端侧用户诱导行为链（四步法）

1. 被入侵站点展示假Cloudflare验证覆盖层 → 2. 诱导按Win+X打开Windows Terminal粘贴脚本 → 3. 下载ZIP借LockScreenContentServer.exe侧载恶意DLL → 4. 隐写拉取二阶段负载开展AD侦察并建立加密反向隧道

## 3. 一手通报与诱骗话术原话

> Open Windows Terminal or PowerShell and paste the Cloudflare verification script to continue.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

仅禁用Win+R已不足以防御ClickFix，企业应同步启用Windows Terminal多行粘贴警告、受限语言模式与脚本块日志审计。

## 5. 一手核验信源

1. [TerminalFix campaign deploys a reverse tunnel through multistage intrusion - Microsoft Security Blog](https://www.microsoft.com/en-us/security/blog/2026/08/28/terminalfix-campaign-deploys-reverse-tunnel-through-multistage-intrusion/)
2. [The numbers behind ClickFix attacks in H2 2026 - Push Security](https://pushsecurity.com/blog/the-state-of-clickfix-by-detection-data)
