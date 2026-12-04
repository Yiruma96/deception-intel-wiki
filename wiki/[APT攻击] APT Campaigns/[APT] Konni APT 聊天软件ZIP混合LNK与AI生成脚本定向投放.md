---
title: "[APT] Konni APT 聊天软件ZIP混合LNK与AI生成脚本定向投放"
schema_version: "2.2"
hop: "Hop-32B"
category: "[APT攻击] APT Campaigns"
is_apt: true
region: "东亚/全球开发者"
date: "2026-01"
tactics: ["Initial Access", "Execution"]
tags:
  - "Hop-32B"
  - "APT"
---

# [APT] Konni APT 聊天软件ZIP混合LNK与AI生成脚本定向投放

## 1. 事件摘要与核心载体
Check Point 2026 年披露 Konni APT 定向针对区块链与软件开发者，借助 Discord 等渠道投递内含诱饵 PDF 与恶意快捷方式（LNK）的压缩包，触发执行具有 AI 辅助编写特征的 PowerShell 脚本并部署合法远控工具 SimpleHelp 维持控制。

## 2. 端侧交互行为链（4 阶段）
1. 借聊天软件或项目合作名义向开发者投递含 PDF 诱饵与 LNK 的压缩文件 → 2. 受害者双击伪装快捷方式触发解码释放隐藏脚本 → 3. 执行结构工整、带 AI 编写痕迹的自动化脚本建立计划任务持久化 → 4. 部署远控工具接管开发环境并搜集项目敏感资产与凭证。

## 3. 权威披露原话与诱骗信号
> 未在公开摘要中披露逐字社工对话原文（以项目文档与合作资料压缩包为主要诱饵）。

## 4. 3B Agent 端侧防御与检测要点
在操作系统中强制显示文件完整扩展名并对压缩包内 LNK 文件高危拦截；端侧监控陌生脚本自动注册持久化任务与下载第三方远控的行为。

## 5. 权威一手信源
- [Check Point Research (2026): Konni Targets Developers with AI Malware](https://research.checkpoint.com/2026/konni-targets-developers-with-ai-malware/)
