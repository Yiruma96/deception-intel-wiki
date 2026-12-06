---
title: "[事件] ClearFake滥用BSC智能合约托管ClickFix假验证盗取24类加密钱包"
category: "[ClickFix命令诱导] ClickFix Inducement"
prefix: "[事件]"
hop: "Hop-63B"
region: "全球"
date: "2026-06"
created: "2026-12-06"
tags:
  - "ClickFix命令诱导"
  - "Hop-63B"
  - "端侧界面诱骗"
---

# [事件] ClearFake滥用BSC智能合约托管ClickFix假验证盗取24类加密钱包

## 0. §四.4 界面诱骗一句话自检

> 受害者在加载了区块链智能合约诱饵代码的网页假reCAPTCHA界面，被“证明非机器人”话术诱导在系统运行框或终端粘贴执行命令，导致24款加密钱包扩展数据被盗。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-63B` ｜ **活跃地区**：全球 ｜ **时间**：`2026-06`
- **核心摘要**：2026年Trend Micro与Vega披露ClearFake利用BSC测试网智能合约实施EtherHiding，动态下发跨平台假reCAPTCHA ClickFix界面，诱骗执行命令后投放SectopRAT与ACRStealer洗劫多链钱包。

## 2. 端侧用户诱导行为链（四步法）

1. 被入侵网页调用BSC智能合约拉取诱饵脚本 → 2. 渲染高仿reCAPTCHA并按系统写入剪贴板命令 → 3. 诱导用户在运行框或Mac终端粘贴执行 → 4. 投放SectopRAT与ACRStealer窃取24类钱包扩展与会话

## 3. 一手通报与诱骗话术原话

> I'm not a robot — complete verification by pasting the copied command.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

在Web代理层监测异常区块链RPC调用并限制网页剪贴板写入权限，加密资产用户切勿按网页提示运行本地系统命令。

## 5. 一手核验信源

1. [C&Cサーバとして悪用されるブロックチェーン：BSCテストネットに「堂々と」隠しこまれたClearFake攻撃 - Trend Micro](https://www.trendmicro.com/ja_jp/research/26/f/smart-contracts-for-command-and-control.html)
2. [Fake CAPTCHAs, Real Risk: A ClickFix Campaign Delivering SectopRAT - Vega](https://vega.io/blog/clickfix-sectoprat-campaign)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Windows_202609_ClearFake_ZigClipper_136MB_ForgedMSCorp2026_ReflectionEmitPInvoke_PS1_48ff473b|Windows 2026-09 ClearFake 投递 ZigClipper（首次入库剪贴板劫持家族）1.36 MB .ps1（伪造微软 2026 官方帮助文档 + Reflection.Emit 零盘 P/Invoke 实样）]]（`2026-09-23` | `Windows` | `48ff473b3f8e`）
