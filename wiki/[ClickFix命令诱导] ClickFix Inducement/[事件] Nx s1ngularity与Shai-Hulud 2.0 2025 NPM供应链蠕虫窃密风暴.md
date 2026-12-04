---
title: "[事件] Nx s1ngularity与Shai-Hulud 2.0 2025 NPM供应链蠕虫窃密风暴"
category: "ClickFix命令诱导"
hop: "Hop 30B"
active_period: "2025-08 – 2025-11"
region: "全球 400+ 企业与开发团队（25,000+ 恶意仓库）"
target_os: "Linux / macOS / Windows（Node.js / CI/CD）"
schema_version: v2.2
status: verified
sources_count: 2
tags:
  - 事件档案
  - ClickFix命令诱导
  - "Hop 30B"
---

# [事件] Nx s1ngularity与Shai-Hulud 2.0 2025 NPM供应链蠕虫窃密风暴

> **归属类别**：`[ClickFix命令诱导] ClickFix Inducement` ｜ **活跃周期**：2025-08 – 2025-11 ｜ **主要波及地区**：全球 400+ 企业与开发团队（25,000+ 恶意仓库） ｜ **目标端侧**：Linux / macOS / Windows（Node.js / CI/CD） ｜ **关联组织/家族**：NPM 供应链自动化蠕虫团伙

## 一、事件核心摘要

Wiz Research 连续披露 2025 年两起震动开源界的 NPM 蠕虫风暴：8 月 `s1ngularity` 投毒 `@nrwl/nx`（滥用本地 AI CLI 辅助搜刮凭据，致 5,500+ 私有库被公开）；11 月 `Shai-Hulud 2.0` 投毒 Zapier/PostHog/Postman 等约 700 个包，衍生逾 25,000 个恶意 GitHub 仓库实现全自动凭据收割与下游复发。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 劫持维护者发毒版本：盗取热门 npm 维护者凭据发布含 `preinstall`/`postinstall` 钩子的恶意包。
- 2. 开发机与 CI 自动触发：下游执行 `npm install` 时静默激活 `telemetry.js` 等恶意脚本。
- 3. 搜刮密钥甚至调用本地 AI CLI：提取 `.env`、SSH、钱包、GitHub/npm 令牌（`s1ngularity` 更借本地 AI CLI 搜索敏感文件）。
- 4. 公开仓库外泄并自动蠕虫传播：将密钥推送至公开 GitHub 仓库，同时自动篡改重发受害者名下其他 npm 包。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 受投毒包：`@nrwl/nx`、`@nx/devkit` 及约 700 个热门包；`Shai-Hulud 2.0` 衍生 25,000+ 恶意 GitHub 仓库。

## 四、一手权威报告逐字原话

> The blast radius is already massive – 25,000+ malicious repos across ~500 GitHub users. Wiz Research has identified widespread automated replication tied to this campaign.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 阻断 `npm install` 生命周期脚本访问 `~/.ssh`、调用本地 AI CLI 检索密钥或向 GitHub API 推送新仓库。

## 六、一手权威信源

- [Shai-Hulud 2.0 Supply Chain Attack: 25K+ Repos Exposing Secrets - Wiz](https://www.wiz.io/blog/shai-hulud-2-0-ongoing-supply-chain-attack)
- [s1ngularity: supply chain attack leaks secrets on GitHub - Wiz](https://www.wiz.io/blog/s1ngularity-supply-chain-attack)
