---
title: "[事件] XWorm木马借ClickFix反欺诈验证页面诱导执行恶意命令"
schema_version: "2.2"
hop: "Hop-33B"
category: "[ClickFix命令诱导] ClickFix Inducement"
is_apt: false
region: "全球"
date: "2025-03"
tactics: ["Initial Access", "Execution"]
tags:
  - "Hop-33B"
  - "RealWorldCase"
---

# [事件] XWorm木马借ClickFix反欺诈验证页面诱导执行恶意命令

## 1. 事件摘要与核心载体
Censys 与 Trellix 披露常见远控木马 XWorm（含 v5.6 变体）已大规模转向 ClickFix 社工分发链路，伪造所谓 `AntiFraud Authenticator` 或浏览器修复验证页，诱骗受害者手动复制并执行隐藏在剪贴板中的命令落地木马。

## 2. 端侧交互行为链（4 阶段）
1. 通过钓鱼邮件或被入侵网站将受害者引导至伪造的“反欺诈/人机验证”页面 → 2. 网页脚本暗中将混淆命令写入系统剪贴板 → 3. 页面以分步图示诱导用户打开系统运行框粘贴并回车执行 → 4. 静默拉取并运行 XWorm 远控木马接管终端与窃取凭证。

## 3. 权威披露原话与诱骗信号
> 未在公开摘要中披露逐字验证页文案（核心特征为冒充 AntiFraud Authenticator 引导快捷粘贴运行）。

## 4. 3B Agent 端侧防御与检测要点
牢记任何正常网页验证绝不会要求打开系统命令行或运行框粘贴指令；3B Agent 实时拦截“浏览器写入命令型剪贴板 + 系统运行框执行”跨应用链。

## 5. 权威一手信源
- [Censys: Technique-Based Approach Hunting Web-Delivered Malware](https://censys.com/blog/technique-based-approach-hunting-web-delivered-malware/)
- [Trellix: XWorm's Evolving Infection Chain](https://www.trellix.com/blogs/research/xworms-evolving-infection-chain-from-predictable-to-deceptive/)
