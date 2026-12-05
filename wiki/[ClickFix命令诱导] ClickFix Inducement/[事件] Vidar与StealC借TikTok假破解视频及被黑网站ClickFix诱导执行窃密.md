---
title: "[事件] Vidar与StealC借TikTok假破解视频及被黑网站ClickFix诱导执行窃密"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-42B"
category: "[ClickFix命令诱导] ClickFix Inducement"
is_apt: false
region: "全球"
date: "2026-03"
tactics: ["Initial Access", "Execution"]
tags:
  - "Hop-42B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] Vidar与StealC借TikTok假破解视频及被黑网站ClickFix诱导执行窃密

## 1. 事件摘要与核心载体
Malwarebytes（2026 年 3 月）与 Trend Micro 披露，Vidar（2025 年 10 月推出重写版 2.0）与 StealC 广泛通过被入侵 WordPress 伪造 Cloudflare CAPTCHA 及播放量超 50 万次的 TikTok 假软件激活视频，诱骗用户按 ClickFix 步骤执行 `mshta`/PowerShell 命令窃密。

## 2. 端侧交互行为链（4 阶段）
1. 在 TikTok 发布“免费激活 Windows/Spotify/CapCut”短视频或在被黑网站弹假 Cloudflare 验证 → 2. 诱导用户打开运行框或 PowerShell 手动粘贴执行恶意单行命令 → 3. 内存加载 Vidar/StealC 窃取浏览器凭据与钱包 → 4. 借 Telegram/Steam 死信箱解析 C2 并回传。

## 3. 权威披露原话与诱骗信号
> The page instructs the visitor to copy and run a malicious command that starts the infection chain

## 4. 3B Agent 端侧防御与检测要点
警惕短视频教程中要求复制不明 PowerShell 命令“免费激活软件”的骗局；端侧 3B Agent 实时拦截 `Win+R` / 终端执行陌生网络下载脚本链。

## 5. 权威一手信源
- [Malwarebytes: Hacked Sites Deliver Vidar Infostealer via ClickFix](https://www.malwarebytes.com/blog/threat-intel/2026/03/hacked-sites-deliver-vidar-infostealer-to-windows-users)
- [Trend Micro: TikTok Videos Distributing Infostealers](https://www.trendmicro.com/en/research/25/e/tiktok-videos-infostealers.html)
