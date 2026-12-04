---
title: "[事件] Google Ads仿冒Homebrew官网夹带Base64命令投递macOS窃密木马案"
category: "ClickFix命令诱导"
hop: "Hop 30B"
active_period: "2025-01 – 2026-11"
region: "全球 macOS 开发者（追踪 85+ 钓鱼域）"
target_os: "macOS"
schema_version: v2.2
status: verified
sources_count: 1
tags:
  - 事件档案
  - ClickFix命令诱导
  - "Hop 30B"
---

# [事件] Google Ads仿冒Homebrew官网夹带Base64命令投递macOS窃密木马案

> **归属类别**：`[ClickFix命令诱导] ClickFix Inducement` ｜ **活跃周期**：2025-01 – 2026-11 ｜ **主要波及地区**：全球 macOS 开发者（追踪 85+ 钓鱼域） ｜ **目标端侧**：macOS ｜ **关联组织/家族**：被盗企业广告账户运维投毒团伙

## 一、事件核心摘要

Cato Networks 披露攻击者滥用疑似被盗企业 Google Ads 账户仿冒 macOS 包管理器 Homebrew（如 `brewe.sh`、`hombrewe.sh`、`nomeibrew.com`），在页面“一键复制”安装命令前置入 Base64 编码的 `pirloz.com` 下载脚本，随后再执行真实 `brew.sh` 掩人耳目，静默植入 AMOS/Odyssey。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 滥用被盗广告账户置顶假站：在 Google 搜索 Homebrew 置顶仿冒官网（`brewe.sh` 等 85+ 域）。
- 2. 一键复制夹带 Base64 载荷：开发者点击复制安装命令时，剪贴板被前置注入加密恶意下载指令。
- 3. 伪装正常安装掩盖异常：终端粘贴运行后先拉取窃密载荷，随后正常执行真实 `brew.sh` 安装流程。
- 4. 窃取开发者钥匙串与钱包：静默落地 AMOS/Odyssey 收割 macOS Keychain、SSH 与浏览器凭据。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 仿冒域：`brewe.sh`、`hombrewe.sh`、`nomeibrew.com`；载荷站：`pirloz.com`；关联 85+ 域。

## 四、一手权威报告逐字原话

> The response supplied a genuine brew.sh redirect and a custom command that placed a Base64-encoded pirloz[.]com download before the real Homebrew installation command.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- SG/page-tagger: 校验 `brew.sh` 等开发工具官方域一致性；HSDR: 拦截复制粘贴含 Base64 解码管道的 `curl|sh` 命令。

## 六、一手权威信源

- [Threat Actors Abuse Suspected Compromised Google Ads Accounts to Target Developers - Cato Networks](https://www.catonetworks.com/blog/threat-actors-abuse-suspected-compromised-google-ads-accounts-to-target-developers-with-fake-tools/)
