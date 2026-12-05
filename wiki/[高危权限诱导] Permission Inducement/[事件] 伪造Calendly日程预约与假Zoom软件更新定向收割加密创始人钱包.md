---
title: "[事件] 伪造Calendly日程预约与假Zoom软件更新定向收割加密创始人钱包"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-46B"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "全球/Web3创始人"
date: "2025-07"
tactics: ["Initial Access", "Execution"]
tags:
  - "Hop-46B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] 伪造Calendly日程预约与假Zoom软件更新定向收割加密创始人钱包

## 1. 事件摘要与核心载体
SlowMist 2025 半年报与 OWASP 披露，攻击者劫持行业熟人或媒体人的 X/Telegram 账号后，发送伪造 Calendly 预约链接安排视频采访，进入假 Zoom 会场后借深伪画面或故障提示诱导下载木马化“会议更新软件”，瞬间接管设备盗空创始人全部本地钱包。

## 2. 端侧交互行为链（4 阶段）
1. 劫持加密媒体人或知名投资人社交账号私信项目创始人约谈 → 2. 发送高仿 Calendly 预约页与伪造会议室链接建立真实感 → 3. 会场内故意制造音视频故障诱骗下载木马化“会议软件更新包” → 4. 后门接管电脑窃取浏览器钱包插件、助记词与多签权限。

## 3. 权威披露原话与诱骗信号
> tricking victims into downloading trojan-laced “meeting software.”

## 4. 3B Agent 端侧防御与检测要点
Web3 从业者参加陌生外部视频会议尽量使用网页版浏览器或与资产完全隔离的备用设备，绝不运行会议对方发来的任何更新包。

## 5. 权威一手信源
- [SlowMist: 2025 Mid-year Blockchain Security Report (PDF)](https://www.slowmist.com/report/SlowMist-first-half-of-the-2025-report(EN).pdf)
- [OWASP: Web3 Attack Vectors Top 15](https://scs.owasp.org/sctop10/Web3-Attack-Vectors-Top15/)
