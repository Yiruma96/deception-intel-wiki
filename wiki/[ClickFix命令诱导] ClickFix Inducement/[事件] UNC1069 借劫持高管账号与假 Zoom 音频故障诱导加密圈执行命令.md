---
title: "[事件] UNC1069 借劫持高管账号与假 Zoom 音频故障诱导加密圈执行命令"
category: "[ClickFix命令诱导] ClickFix Inducement"
prefix: "[事件]"
hop: "Hop-59A"
region: "全球"
date: "2026-02"
created: "2026-12-06"
tags:
  - "ClickFix命令诱导"
  - "Hop-59A"
  - "端侧界面诱骗"
---

# [事件] UNC1069 借劫持高管账号与假 Zoom 音频故障诱导加密圈执行命令

## 0. §四.4 界面诱骗一句话自检

> 受害者在被劫持高管账号邀约进入的高仿Zoom会议网页中，被伪造视频画面与音频故障排障指引诱导在终端粘贴运行ClickFix命令，植入七款定制窃密木马。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-59A` ｜ **活跃地区**：全球 ｜ **时间**：`2026-02`
- **核心摘要**：UNC1069 劫持加密公司高管 Telegram 账号发起假 Zoom 会议，借助伪造高管视频与音频故障弹窗，诱导目标在终端粘贴运行排障命令，一次性植入七款定制木马盗窃钱包与凭证。

## 2. 端侧用户诱导行为链（四步法）

1. 攻击者利用被劫持的加密高管 Telegram 账号发送会议预约并引流至假 Zoom 网页 → 2. 会议中播放疑似 AI 伪造的高管画面并刻意制造音频故障 → 3. 弹出假排障指引诱导 macOS/Windows 目标在终端粘贴运行修复命令 → 4. 一次性部署七款定制窃密与后门家族盗取钥匙串、浏览器会话及通信数据

## 3. 一手通报与诱骗话术原话

> The intrusion relied on a social engineering scheme involving a compromised Telegram account, a fake Zoom meeting, a ClickFix infection vector, and reported usage of AI-generated video to deceive the victim.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

涉及外部临时会议链接且出现音频故障要求终端执行命令时应立即终止通话，并通过独立可信渠道向对方二次核实身份。

## 5. 一手核验信源

1. [UNC1069 Targets Cryptocurrency Sector with New Tooling and AI-Enabled Social Engineering - Google Cloud (Mandiant)](https://cloud.google.com/blog/topics/threat-intelligence/unc1069-targets-cryptocurrency-ai-social-engineering)
2. [2025 Mid-year Blockchain Security and AML Report - SlowMist](https://www.slowmist.com/report/SlowMist-first-half-of-the-2025-report(EN).pdf)
