---
title: "[事件] macOS ClickFix网页诱骗打开Terminal粘贴curl命令并弹helper假密码框"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-48A"
category: "[ClickFix命令诱导] ClickFix Inducement"
is_apt: false
region: "全球/macOS"
date: "2026-05"
ui_self_check: "受害者在假 macOS 工具页，被诱导粘贴 `curl` 命令至 Terminal 执行并填假 \"helper\" 密码框，致 AMOS 窃密提权。"
tags:
  - "Hop-48A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] macOS ClickFix网页诱骗打开Terminal粘贴curl命令并弹helper假密码框

## 0. §四.4 界面诱骗一句话自检
> 受害者在假 macOS 工具页，被诱导粘贴 `curl` 命令至 Terminal 执行并填假 "helper" 密码框，致 AMOS 窃密提权。

## 1. 事件摘要与核心载体
微软 2026 年 5 月披露针对 macOS 的 ClickFix 浪潮（直接促使苹果在 macOS 26.4 新增 Terminal 粘贴拦截提示 `Possible malware, Paste blocked`）：诱骗复制 `curl | sh` 命令至终端执行并弹假密码框窃密。

## 2. 端侧交互行为链（4 阶段）
1. 访问仿冒 macOS 实用工具网页 → 2. 按分步指引打开 Terminal 粘贴运行 `curl` 命令 → 3. 弹出假 "helper" 密码框校验 `dscl` 口令 → 4. 窃取钥匙串与钱包并写 LaunchDaemon。

## 3. 权威披露原话与界面诱骗信号
> Possible malware, Paste blocked

## 4. 3B Agent 端侧防御与检测要点
升级至支持终端危险命令粘贴拦截的系统版本，端侧监控浏览器向剪贴板写入 `curl | bash` 命令链。

## 5. 权威一手信源
- [Microsoft Security Blog: ClickFix Uses Fake macOS Utilities Lures](https://www.microsoft.com/en-us/security/blog/2026/05/06/clickfix-campaign-uses-fake-macos-utilities-lures-deliver-infostealers/)
