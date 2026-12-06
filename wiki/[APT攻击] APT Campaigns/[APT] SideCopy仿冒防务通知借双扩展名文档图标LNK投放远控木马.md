---
title: "[APT] SideCopy仿冒防务通知借双扩展名文档图标LNK投放远控木马"
category: "[APT攻击] APT Campaigns"
prefix: "[APT]"
hop: "Hop-62A"
region: "印度国防与军队机构"
date: "2023-06"
created: "2026-12-06"
tags:
  - "APT攻击"
  - "Hop-62A"
  - "端侧界面诱骗"
  - "APT"
---

# [APT] SideCopy仿冒防务通知借双扩展名文档图标LNK投放远控木马

## 0. §四.4 界面诱骗一句话自检

> 印度国防人员解压仿冒防务通知压缩包后，在文件管理器中被采用双扩展名与DOCX/PDF文档图标伪装的LNK文件诱导双击，触发远程HTA脚本部署ActionRAT。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-62A` ｜ **活跃地区**：印度国防与军队机构 ｜ **时间**：`2023-06`
- **核心摘要**：SideCopy持续针对印度国防与军队人员发送防务资讯或桃色诱饵邮件，在压缩包内隐藏采用双扩展名及PDF/DOCX文档图标的LNK文件，诱骗目标双击触发远程HTA脚本并释放ActionRAT等远控木马。

## 2. 端侧用户诱导行为链（四步法）

1. 向国防人员投递仿冒防务通知的钓鱼邮件与压缩包链接 → 2. 解压出现伪装为DOCX或PDF图标的双扩展名LNK → 3. 受害者双击打开后呈现诱饵文档同时拉取远程HTA → 4. 静默部署ActionRAT并窃取桌面及文档目录涉密文件

## 3. 一手通报与诱骗话术原话

> LNKs have a double extension with document icons, to trick the victim into opening the file.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧应阻断LNK快捷方式直接调用系统脚本宿主访问远程URL的行为，并对压缩包内含双扩展名图标伪装的文件进行自动隔离。

## 5. 一手核验信源

1. [Seqrite: Double Action, Triple Infection, and a New RAT: SideCopy's Persistent Targeting of Indian Defence](https://www.seqrite.com/blog/double-action-triple-infection-and-a-new-rat-sidecopys-persistent-targeting-of-indian-defence/)
2. [Seqrite Whitepaper: Operation SideCopy](https://www.seqrite.com/documents/en/white-papers/Seqrite-WhitePaper-Operation-SideCopy.pdf)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] APT_202602_Pakistan_APT36_MshtaPercent2EHostnameBypass_167MB_LNK_52943356|APT 2026-02 巴基斯坦 APT36（Transparent Tribe）1.67 MB 膨胀 LNK（mshta.exe 域名百分号编码 %2E 绕过正则实样）]]（`529433564560` · `Windows` · 本地实样已落盘）
- [[samples/[sample] APT_202505_SideCopy_IndiaPakBlackoutDrill_AdvInstaller_MSI_38384baa|APT 2025-05 巴基斯坦 SideCopy（首次入库组织）印巴停电演习热点诱饵 BlackoutRehearsalPlan.msi（Advanced Installer 19.9 实样）]]（`38384baa0c86` · `Windows` · 本地实样已落盘）
- [[samples/[sample] APT_SideCopy_2025May_IndiaBlackoutDrillLNK_90118833|[sample] APT_SideCopy_2025May_IndiaBlackoutDrillLNK_90118833（2025-05-07 南亚SideCopy APT蹭印度全国防空停电演习热点LNK Blackout-Rehearsal-Plan.pdf.lnk：Edge PDF图标+脱字符^逐字混淆msiexec远端静默安装）]]（`sha256:9011883354ae` · 本地实样已落盘）
