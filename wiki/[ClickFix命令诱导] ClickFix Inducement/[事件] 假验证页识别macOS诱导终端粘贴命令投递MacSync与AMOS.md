---
title: "[事件] 假验证页识别macOS诱导终端粘贴命令投递MacSync与AMOS"
category: "[ClickFix命令诱导] ClickFix Inducement"
prefix: "[事件]"
hop: "Hop-63B"
region: "全球（日美欧）"
date: "2026-03"
created: "2026-12-06"
tags:
  - "ClickFix命令诱导"
  - "Hop-63B"
  - "端侧界面诱骗"
---

# [事件] 假验证页识别macOS诱导终端粘贴命令投递MacSync与AMOS

## 0. §四.4 界面诱骗一句话自检

> 受害者在被入侵网站弹出的假验证提示页，被要求打开macOS终端粘贴核验命令以完成人机检查，从而绕过公证机制植入MacSync或AMOS窃密木马。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-63B` ｜ **活跃地区**：全球（日美欧） ｜ **时间**：`2026-03`
- **核心摘要**：2026年Sophos与NICT先后披露针对macOS的ClickFix战役，假验证页按User-Agent定向引导用户打开Terminal粘贴命令，绕过Gatekeeper植入MacSync、AMOS及持久化后门。

## 2. 端侧用户诱导行为链（四步法）

1. 误入被攻陷站点触发macOS专属假验证页 → 2. 页面静默写入下载执行指令至剪贴板 → 3. 引导打开Spotlight与Terminal粘贴回车 → 4. 绕过公证校验部署窃密器并窃取钥匙串与浏览器凭证

## 3. 一手通报与诱骗话术原话

> Open Terminal on your Mac, press Command + V, and press Enter to complete verification.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

切勿将网页复制的内容粘贴至macOS终端执行，并监控异常LaunchDaemon持久化项及终端发起的外部脚本下载行为。

## 5. 一手核验信源

1. [進化する悪意：ClickFix 手法と macOS を狙う情報窃取型マルウェア - Sophos](https://www.sophos.com/ja-jp/blog/evil-evolution-clickfix-and-macos-infostealers)
2. [ClickFix活动向macOS传递AMOS - SOC Prime](https://socprime.com/zh/active-threats/amos-and-backdoors-target-macos-through-clickfix/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] ClickFix_macOS_2026Mar_Oauth3API_ShToDMG_636fa90a|[sample] ClickFix_macOS_2026Mar_Oauth3API_ShToDMG_636fa90a（2026-03-21 macOS ClickFix Shell转DMG实样Oauth3API.dmg：221KB借Web3 OAuth API认证诱骗终端命令拉取并挂载恶意镜像）]]（`sha256:636fa90aebab` · 本地实样已落盘）
- [[[sample] ClickFix_macOS_TmpUpdateDropper_58cb0b62]] — 170 字节标准 macOS ClickFix 终端粘贴载荷，切换至临时目录后从 `54654[.]alphacinder[.]digital/apps.bin` 下载二阶段二进制存为 `update`，立即调用 `xattr -c` 清除 macOS Gatekeeper 隔离标记并赋权执行。
