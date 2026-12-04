---
title: "[事件] 全球PyPI与NPM拼写抢注恶意包（fabrice等）窃取AWS与SSH密钥"
category: "ClickFix命令诱导"
hop: "Hop 26A"
active_period: "2024-11 – 2026-03"
region: "全球开发者与 CI/CD 流水线"
target_os: "Linux / Windows / macOS（Python / Node.js）"
schema_version: v2.1
status: verified
sources_count: 3
tags:
  - 事件档案
  - ClickFix命令诱导
  - "Hop 26A"
---

# [事件] 全球PyPI与NPM拼写抢注恶意包（fabrice等）窃取AWS与SSH密钥

> **归属类别**：`[ClickFix命令诱导] ClickFix Command Lure` ｜ **活跃周期**：2024-11 – 2026-03 ｜ **主要波及地区**：全球开发者与 CI/CD 流水线 ｜ **目标端侧**：Linux / Windows / macOS（Python / Node.js） ｜ **关联组织/家族**：开源供应链投毒团伙（含 TeamPCP 级联投毒）

## 一、事件核心摘要

Socket.dev 2024 年 11 月披露 PyPI 拼写抢注包 `fabrice`（仿冒 2.01 亿次下载的 `fabric` 库）被下载逾 37,000 次；CSA 2026 年 3 月报告指出 2025 Q2 开源恶意包同比暴增 188%，55% 以窃取云凭证（AWS/SSH/`.env`）为首要目标（如 2026 年 3 月 `litellm` 级联投毒）。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 拼写抢注或维护者劫持：注册与热门库极近的包名（如 `fabrice` 仿 `fabric`）或劫持官方维护者凭据发布毒版本。
- 2. 安装/导入钩子静默触发：开发者执行 `pip install`/`npm install` 时通过 `postinstall` 或 `.pth` 自动激活恶意代码。
- 3. 采集云密钥与本地凭据：调用 `boto3` 并读取 `~/.aws/credentials`、`.env` 与 SSH 私钥。
- 4. 隐蔽持久化与外传：回传至 C2（如 `89.44.9.227`），在 Linux `~/.local/bin/vscode` 或 Windows 计划任务 `chromeUpdate` 建立后门。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 恶意包：`fabrice`（37,000+ 下载）、`litellm` 投毒；C2 IP：`89.44.9.227`；持久化任务名：`chromeUpdate`。

## 四、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 监控 `pip`/`npm` 安装阶段子进程读取 `~/.aws`、`~/.ssh` 或向未知公网 IP 外传环境变量。

## 五、一手权威信源

- [Socket.dev: Malicious Python Package Typosquats Popular 'fabric' SSH Library (2024-11-06)](https://socket.dev/blog/malicious-python-package-typosquats-fabric-ssh-library)
- [GitHub Advisory GHSA-9g3v-vhv9-g2vf](https://github.com/advisories/GHSA-9g3v-vhv9-g2vf)
- [Cloud Security Alliance (CSA) AI/PyPI Supply Chain Report (2026-03-29)](https://labs.cloudsecurityalliance.org/research/csa-research-note-ai-pypi-supply-chain-campaign-20260329-csa/)
