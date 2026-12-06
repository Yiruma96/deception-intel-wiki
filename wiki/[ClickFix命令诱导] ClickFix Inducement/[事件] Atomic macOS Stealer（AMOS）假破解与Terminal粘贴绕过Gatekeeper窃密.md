---
title: "[事件] Atomic macOS Stealer（AMOS）假破解与Terminal粘贴绕过Gatekeeper窃密"
category: "ClickFix命令诱导"
hop: "Hop 31B"
active_period: "2023–2026-08"
region: "全球 macOS 个人与企业用户"
target_os: "macOS"
schema_version: v2.2
status: verified
sources_count: 2
tags:
  - 事件档案
  - ClickFix命令诱导
  - "Hop 31B"
---

# [事件] Atomic macOS Stealer（AMOS）假破解与Terminal粘贴绕过Gatekeeper窃密

> **归属类别**：`[ClickFix命令诱导] ClickFix Inducement` ｜ **活跃周期**：2023–2026-08 ｜ **主要波及地区**：全球 macOS 个人与企业用户 ｜ **目标端侧**：macOS ｜ **关联组织/家族**：AMOS MaaS 商业窃密生态

## 一、事件核心摘要

Unit 42（2026-08）与 Trend Micro 持续追踪 macOS 头号商业窃密器 AMOS：通过恶意广告、假破解 `.dmg` 及仿冒 `macOS toolkit` 的 ClickFix 终端粘贴页（`getmacouscloud.com`）绕过 Gatekeeper，落地 `AccountsHelper` 持久化，弹窗套取管理员密码并打包外传钥匙串、Binance/TonKeeper 与 AWS/Docker 配置。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 恶意广告/破解页诱导粘贴终端：借假工具箱或破解软件诱导在 macOS Terminal 粘贴混淆 Zsh 命令。
- 2. 解码落盘 Mach-O 持久化：下载 `/tmp/helper` 并写入 `Library/Application Support/.com.apple.accountsd/AccountsHelper`。
- 3. 伪造弹窗套取系统口令：诱导输入管理员密码并借 Terminal 请求访问桌面、文稿与备忘录权限。
- 4. 分阶段外传云与加密资产：将钥匙串、钱包、AWS/Docker/GCloud 配置与 Telegram 打包 `/tmp/out.zip` 外传。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 2026-08 Zsh SHA-256：`71781ad8adefb499aee9bcbe1a166e69ccc37a47066682f617d65c76d8cde88c`；`/tmp/helper`：`a598fcdcd49247312861ff90c16cb4a5d49fede6072e30e7416dd276668fa2a9`。

## 四、一手权威报告逐字原话

> Malware that we've assessed as AMOS stealer has been distributed through ClickFix campaigns as well as through malicious ads.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 拦截 Zsh 解码下载 `/tmp/helper` 写入隐藏 LaunchAgent 并弹窗索取 macOS 系统密码。

## 六、一手权威信源

- [Atomic macOS (AMOS) Stealer Activity - Unit 42](https://unit42.paloaltonetworks.com/atomic-macos-amos-stealer-activity/)
- [An MDR Analysis of the AMOS Stealer Campaign - Trend Micro](https://www.trendmicro.com/ja_jp/research/25/i/an-mdr-analysis-of-the-amos-stealer-campaign.html)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] ClickFix_macOS_GitHubDarkMode_DMG_or_Bash_AMOS_202509_0cc15a50|ClickFix 2025-09 macOS 高仿 GitHub 暗黑下载页（DMG 与一键复制 Base64 Bash 双轨投递 AMOS 实样）]]（`0cc15a5078a1`，`macOS`，永久落盘验证）
