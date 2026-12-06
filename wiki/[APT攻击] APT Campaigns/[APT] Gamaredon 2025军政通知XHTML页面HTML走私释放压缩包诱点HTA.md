---
title: "[APT] Gamaredon 2025军政通知XHTML页面HTML走私释放压缩包诱点HTA"
schema_version: "2.3"
entry_type: "APT"
hop: "Hop-51A"
category: "[APT攻击] APT Campaigns"
is_apt: true
region: "乌克兰政军"
date: "2025-10"
ui_self_check: "受害者在军政鱼叉邮件/XHTML 页面，被公文诱饵诱导下载自动释放的压缩包并运行 HTA/LNK 拉取 PteroSand。"
tags:
  - "Hop-51A"
  - "APT"
  - "UI诱骗合标"
---

# [APT] Gamaredon 2025军政通知XHTML页面HTML走私释放压缩包诱点HTA

## 0. §四.4 界面诱骗一句话自检
> 受害者在军政鱼叉邮件/XHTML 页面，被公文诱饵诱导下载自动释放的压缩包并运行 HTA/LNK 拉取 PteroSand。

## 1. 事件摘要与核心载体
ESET 2025 年最新追踪披露 Gamaredon 广泛利用军政通知主题的鱼叉邮件附带 `.xhtml` 文件实施 HTML 走私，浏览器打开即自动释放压缩包，诱骗双击内含恶意 HTA/LNK 拉取 PteroSand 窃密。

## 2. 端侧交互行为链（4 阶段）
1. 收到伪造军政公文的鱼叉邮件及 `.xhtml` 附件 → 2. 浏览器打开触发 HTML 走私落地压缩包 → 3. 诱骗双击包内 HTA 或伪装文档 LNK → 4. 拉取 PteroSand 后门窃取涉密文档。

## 3. 权威披露原话与界面诱骗信号
> most campaigns used archive attachments or XHTML files employing HTML smuggling to deliver malicious HTA downloaders

## 4. 3B Agent 端侧防御与检测要点
邮件网关剥离外部 `.xhtml` 附件，终端全面禁用 `mshta.exe` 并拦截浏览器自动释放的可疑压缩包。

## 5. 权威一手信源
- [ESET Research: Gamaredon in 2025 - New Alliances](https://www.eset.com/blog/en/research/gamaredon-2025-leveraging-tunnels-workers-dead-drops-new-alliances/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] APT_Gamaredon_2025Dec_PterodoChunkedVBS_7e370c8d|[sample] APT_Gamaredon_2025Dec_PterodoChunkedVBS_7e370c8d（2025-12-20 俄FSB Gamaredon APT Pterodo VBS实样：26.7KB碎片化字符串拼接与垃圾代码插花混淆持久化间谍脚本）]]（`sha256:7e370c8d16a9` · 本地实样已落盘）
