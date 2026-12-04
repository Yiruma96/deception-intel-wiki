---
title: "[事件] 恶意VS Code与Open VSX假Solidity扩展窃取加密钱包与SSH密钥案"
category: "ClickFix命令诱导"
hop: "Hop 30B"
active_period: "2026-01 – 2026-08"
region: "全球 Web3 / 区块链开发者"
target_os: "Windows / macOS / Linux（VS Code / Open VSX）"
schema_version: v2.2
status: verified
sources_count: 2
tags:
  - 事件档案
  - ClickFix命令诱导
  - "Hop 30B"
---

# [事件] 恶意VS Code与Open VSX假Solidity扩展窃取加密钱包与SSH密钥案

> **归属类别**：`[ClickFix命令诱导] ClickFix Inducement` ｜ **活跃周期**：2026-01 – 2026-08 ｜ **主要波及地区**：全球 Web3 / 区块链开发者 ｜ **目标端侧**：Windows / macOS / Linux（VS Code / Open VSX） ｜ **关联组织/家族**：IDE 市场仿冒投毒团伙

## 一、事件核心摘要

Aviatrix 与 Checkmarx（2026）连续披露针对 Web3 开发者的 IDE 扩展投毒：攻击者在 Open VSX 与 VS Code 市场上架高仿热门插件（如 `helper-beeps.solidity-pro`、`web3devtoolsx`），安装启动即释放 ScreenConnect RAT 或 Python 反向 Shell，收割加密钱包、SSH 与源码令牌，仅 `Solidity Pro` 系列即致损约 50 万美元。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 高仿热门插件上架市场：复制合法 Solidity 插件名称、描述与图标上架 Open VSX/VS Code 市场。
- 2. IDE 启动静默激活脚本：开发者安装后在打开工程时自动触发扩展内置恶意代码。
- 3. 释放持久化远控载荷：后台落地 ScreenConnect RAT 或跨平台 Python 反向 Shell。
- 4. 扫荡开发与链上资产：批量窃取浏览器配置、加密钱包、SSH 密钥、API 密钥与 Git/Telegram 令牌。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 恶意扩展 ID：`helper-beeps.solidity-pro`、`web3devtoolsx` 系列；预估损失约 $50 万美元。

## 四、一手权威报告逐字原话

> The exfiltrated data included browser profiles, crypto wallets, source-control tokens, API keys, SSH keys, and Telegram bot tokens.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 监控 IDE 扩展宿主进程（`Code.exe`/`node`）读取 `~/.ssh`、浏览器钱包目录或安装 ScreenConnect 远控。

## 六、一手权威信源

- [Malicious 'Solidity Pro' VS Code Extensions Steal Developer Credentials - Aviatrix (2026)](https://aviatrix.ai/threat-research-center/solidity-pro-vs-code-extensions-steal-crypto-wallets-api-keys-and-credentials-2026/)
- [Solidity devs targeted again: Malicious VS Code extension drops ScreenConnect RAT - Checkmarx](https://checkmarx.com/zero-post/solidity-devs-targeted-again-malicious-vs-code-extension-drops-screenconnect-based-remote-access-trojan-rat/)
