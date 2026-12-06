---
title: "[事件] 仿冒企业IT帮助台与Okta验证故障页诱导员工运行命令植入NetSupport远控"
category: "[ClickFix命令诱导] ClickFix Inducement"
prefix: "[事件]"
hop: "Hop-63B"
region: "全球（企业办公网）"
date: "2026-02"
created: "2026-12-06"
tags:
  - "ClickFix命令诱导"
  - "Hop-63B"
  - "端侧界面诱骗"
---

# [事件] 仿冒企业IT帮助台与Okta验证故障页诱导员工运行命令植入NetSupport远控

## 0. §四.4 界面诱骗一句话自检

> 企业员工在仿冒IT帮助台（account-helpdesk等）或假Okta单点登录验证故障页面，被账号修复与诊断话术诱导粘贴执行恶意命令，导致办公主机被植入NetSupport RAT等远控后门。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-63B` ｜ **活跃地区**：全球（企业办公网） ｜ **时间**：`2026-02`
- **核心摘要**：2025至2026年Unit 42与Recorded Future持续观测到仿冒Okta认证页及企业IT帮助台域名的ClickFix战役，借账号修复名义诱骗Windows与macOS员工粘贴命令，植入NetSupport RAT等远控。

## 2. 端侧用户诱导行为链（四步法）

1. 员工误入仿冒Okta或企业IT帮助台的钓鱼页面 → 2. 页面提示登录或账户异常需运行修复校验 → 3. 诱导通过运行框或终端粘贴执行剪贴板命令 → 4. 下载并驻留NetSupport RAT或跨平台窃密负载

## 3. 一手通报与诱骗话术原话

> Your session requires verification. Copy and run the diagnostic command to restore access.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

企业IT支持与身份认证平台绝不会通过网页弹窗要求员工自行粘贴系统命令，遇异常应通过内部官方工单渠道二次核实。

## 5. 一手核验信源

1. [WindowsおよびmacOSを標的としたClickFixキャンペーン - Recorded Future](https://www.recordedfuture.com/jp/research/clickfix-campaigns-targeting-windows-and-macos)
2. [Fix the Click: Preventing the ClickFix Attack Vector - Palo Alto Networks Unit 42](https://unit42.paloaltonetworks.com/preventing-clickfix-attack-vector/)
