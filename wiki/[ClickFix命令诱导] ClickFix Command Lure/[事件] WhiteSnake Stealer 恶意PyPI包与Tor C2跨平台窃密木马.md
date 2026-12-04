---
title: "[事件] WhiteSnake Stealer 恶意PyPI包与Tor C2跨平台窃密木马"
category: "ClickFix命令诱导"
hop: "Hop 24A"
active_period: "2023–2025"
region: "全球开发者与 Windows/Linux 用户"
target_os: "Windows / Linux"
schema_version: v2.1
status: verified
sources_count: 1
tags:
  - 事件档案
  - ClickFix命令诱导
  - "Hop 24A"
---

# [事件] WhiteSnake Stealer 恶意PyPI包与Tor C2跨平台窃密木马

> **归属类别**：`[ClickFix命令诱导] ClickFix Command Lure` ｜ **活跃周期**：2023–2025 ｜ **主要波及地区**：全球开发者与 Windows/Linux 用户 ｜ **目标端侧**：Windows / Linux ｜ **关联组织/家族**：WhiteSnake Stealer MaaS

## 一、事件核心摘要

SonicWall 披露具备 Windows 与 Linux 双平台能力的 WhiteSnake Stealer，除传统破解软件诱饵外，还通过恶意 PyPI 包（如 `nigpal`、`figflix`）投毒开发者环境，并采用 Tor 匿名网络作为 C2 通道抗溯源。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 开发者供应链投毒：在 PyPI 发布伪装工具包（`nigpal`、`figflix` 等），在 `setup.py` 安装阶段触发恶意脚本。
- 2. 跨平台环境适配：在 Linux 下执行 Python 窃密脚本，在 Windows 下释放混淆 .NET 窃密主程序。
- 3. 广谱采集凭据与密钥：窃取浏览器密码/Cookie、加密货币钱包、SSH/云凭证及 Telegram 会话。
- 4. Tor 匿名回传：将加密打包的窃密档案通过 Tor 隐藏服务回传至攻击者控制面板。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 恶意 PyPI 包示例：`nigpal`、`figflix`；C2 通道：Tor 匿名网络。

## 四、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 监控 `pip install` 子进程访问非项目目录（浏览器配置/钱包/SSH）及发起 Tor 代理外连。

## 五、一手权威信源

- [WhiteSnake Stealer: Unveiling the Latest Version — Less Obfuscated, More Dangerous - SonicWall](https://www.sonicwall.com/blog/whitesnake-stealer-unveiling-the-latest-version-less-obfuscated-more-dangerous)
