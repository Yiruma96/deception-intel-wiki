---
title: "[事件] QakBot 邮件线程劫持与勒索软件初始访问加载器"
category: "ClickFix命令诱导"
hop: "Hop 23B"
active_period: "2023–2025"
region: "欧美及全球企业"
target_os: "Windows"
schema_version: v2.1
status: verified
sources_count: 2
tags:
  - 事件档案
  - ClickFix命令诱导
  - "Hop 23B"
---

# [事件] QakBot 邮件线程劫持与勒索软件初始访问加载器

> **归属类别**：`[ClickFix命令诱导] ClickFix Command Lure` ｜ **活跃周期**：2023–2025 ｜ **主要波及地区**：欧美及全球企业 ｜ **目标端侧**：Windows ｜ **关联组织/家族**：QakBot / Black Basta 关联生态

## 一、事件核心摘要

Kroll 与 Unit 42 追踪显示，老牌银行木马 QakBot 演化为顶级勒索软件初始访问代理（IAB），其核心诱骗特征是窃取受害企业真实历史邮件线程并在原对话中“回复”投递武器化附件/链接，极大提升点击率。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 邮件线程劫持（Thread Hijacking）：从先前沦陷主机窃取真实商业邮件往来，直接回复原收件人列表发送恶意附件。
- 2. 多样化容器绕过：采用加密 ZIP、ISO、LNK、OneNote 或 PDF 内嵌链接绕过邮件安全网关。
- 3. 内存注入与持久化：诱导双击脚本/快捷方式调用 `rundll32`/`regsvr32` 将 QakBot DLL 注入合法系统进程。
- 4. 移交勒索软件：建立内网代理并横向移动，向 Black Basta 等勒索团伙移交域控权限。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 典型投递特征：Email Thread Hijacking + ISO/LNK/PDF 诱饵 → 关联 Black Basta 勒索载荷。

## 四、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- SG: 检测邮件附件解包后直接由 `explorer.exe` 拉起 `rundll32`/`wscript`/`powershell` 执行未知 DLL。

## 五、一手权威信源

- [QakBot Malware Exfiltrating Emails for Thread Hijacking Attacks - Kroll](https://www.kroll.com/en/publications/cyber/qakbot-malware-exfiltrating-emails-thread-hijacking-attacks)
- [Threat Assessment: Black Basta Ransomware (QakBot IAB) - Unit 42](https://unit42.paloaltonetworks.com/threat-assessment-black-basta-ransomware/)
