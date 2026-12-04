---
title: "[事件] 假冒Telegram Safeguard验证机器人诱导ClickFix命令窃取私钥"
schema_version: "2.2"
hop: "Hop-35B"
category: "[ClickFix命令诱导] ClickFix Inducement"
is_apt: false
region: "全球/Web3社区"
date: "2025-02"
tactics: ["Initial Access", "Execution"]
tags:
  - "Hop-35B"
  - "RealWorldCase"
---

# [事件] 假冒Telegram Safeguard验证机器人诱导ClickFix命令窃取私钥

## 1. 事件摘要与核心载体
慢雾 2025 上半年报告披露，2025 年初 Telegram 爆发大规模假冒群验证机器人 Safeguard 骗局：攻击者借仿冒 KOL 账号或空投群引流，在所谓“人机验证”环节暗中将恶意 PowerShell 命令写入剪贴板，诱骗用户按 ClickFix 步骤在系统运行框粘贴执行，进而窃取钱包插件与私钥。

## 2. 端侧交互行为链（4 阶段）
1. 盗用或仿冒加密 KOL 社交账号发帖引流至虚假 Telegram 内部群 → 2. 群内假 Safeguard 验证机器人弹出校验引导并悄悄向剪贴板写入恶意命令 → 3. 诱骗受害者打开 Windows 运行框粘贴并回车执行以“完成群验证” → 4. 静默拉取窃密木马盗取浏览器钱包数据与本地助记词清空资产。

## 3. 权威披露原话与诱骗信号
> 2025 年初，大量用户在Telegram 平台遭遇假Safeguard 骗局，最终导致资产被盗或设备中毒。

## 4. 3B Agent 端侧防御与检测要点
任何 Telegram 群验证绝不会要求在电脑运行框粘贴执行系统命令；端侧 3B Agent 实时阻断聊天应用触发浏览器写入命令剪贴板并拉起终端执行的行为链。

## 5. 权威一手信源
- [SlowMist: 2025 上半年区块链安全与反洗钱报告 (CN PDF)](https://www.slowmist.com/report/SlowMist-first-half-of-the-2025-report(CN).pdf)
- [SlowMist: 2025 Mid-year Blockchain Security Report (EN PDF)](https://www.slowmist.com/report/SlowMist-first-half-of-the-2025-report(EN).pdf)
