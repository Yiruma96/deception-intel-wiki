---
title: "[事件] GitHub 假冒 Windows 激活指南借一键复制命令诱导运行窃密木马"
category: "[ClickFix命令诱导] ClickFix Inducement"
prefix: "[事件]"
hop: "Hop-59A"
region: "全球"
date: "2026-12"
created: "2026-12-06"
tags:
  - "ClickFix命令诱导"
  - "Hop-59A"
  - "端侧界面诱骗"
---

# [事件] GitHub 假冒 Windows 激活指南借一键复制命令诱导运行窃密木马

## 0. §四.4 界面诱骗一句话自检

> 受害者在GitHub评论区与盗版游戏页看到的伪装Windows快捷激活教程中，被“一分钟免费激活”话术诱导复制并粘贴远程恶意脚本至终端执行，导致窃密木马落地。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-59A` ｜ **活跃地区**：全球 ｜ **时间**：`2026-12`
- **核心摘要**：攻击者在 GitHub 评论区与盗版游戏页伪装热心网友发布 Windows 快捷激活教程，承诺一分钟完成激活并引导关闭杀软，实则诱导用户复制运行远程恶意脚本以窃取账户与敏感数据。

## 2. 端侧用户诱导行为链（四步法）

1. 攻击者在 GitHub 讨论区或热门游戏下载页发布伪装的 Windows 激活与客户端教程 → 2. 以一分钟免费激活为诱饵展示精简命令并诱导提前放行杀软拦截 → 3. 用户主动复制命令并粘贴至系统终端执行 → 4. 终端从远程服务器拉取并执行隐藏恶意载荷，窃取凭证并篡改防护排除项

## 3. 一手通报与诱骗话术原话

> Attackers are posting malicious commands disguised as Windows activation instructions in GitHub Gist comments.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

拒绝使用非官方系统激活命令与盗版游戏客户端，对要求添加杀软排除项或从未知域名直接拉取执行的终端命令一律零容忍。

## 5. 一手核验信源

1. [Fake Windows activation replies on GitHub lure users into ClickFix attacks - Bitdefender](https://www.bitdefender.com/en-gb/blog/hotforsecurity/fake-windows-activation-github-clickfix)
