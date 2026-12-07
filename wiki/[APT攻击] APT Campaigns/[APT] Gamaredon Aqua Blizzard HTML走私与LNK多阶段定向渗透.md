---
title: "[APT] Gamaredon Aqua Blizzard HTML走私与LNK多阶段定向渗透"
schema_version: "2.2"
hop: "Hop-32A"
category: "[APT攻击] APT Campaigns"
is_apt: true
region: "乌克兰/东欧"
date: "2024-11"
tactics: ["Initial Access", "Command and Control"]
tags:
  - "Hop-32A"
  - "APT"
---

# [APT] Gamaredon Aqua Blizzard HTML走私与LNK多阶段定向渗透

## 1. 事件摘要与核心载体
Gamaredon（Aqua Blizzard / Trident Ursa）针对乌克兰政务与军方持续开展高频率鱼叉钓鱼，结合 HTML 走私、恶意快捷方式（LNK）与 HTA 脚本绕过邮件网关，并滥用 Telegram、Telegraph 与 Dropbox 动态解析控制节点。

## 2. 端侧交互行为链（4 阶段）
1. 冒充政务公文或军事通知发送含 HTML 走私附件或云盘链接的鱼叉邮件 → 2. 受害者打开后自动释放伪装文档的压缩包与恶意 LNK/HTA → 3. 双击触发多阶段脚本落地并感染可移动存储介质横向扩散 → 4. 借合法社交与网盘平台动态获取指令并持续窃取涉密文档。

## 3. 权威披露原话与诱骗信号
> 未在公开摘要中披露逐字邮件正文（以政务公文与战时通知为主题）。

## 4. 3B Agent 端侧防御与检测要点
禁用高危脚本宿主（HTA/WScript）并拦截邮件附件自动释放压缩包；3B Agent 对伪装文档图标的 LNK 快捷方式执行强制拦截。

## 5. 权威一手信源
- [ESET White Paper: Gamaredon in 2024](https://web-assets.esetstatic.com/wls/en/papers/white-papers/gamaredon-in-2024.pdf)
- [Unit 42: Trident Ursa (Gamaredon) Analysis](https://unit42.paloaltonetworks.com/trident-ursa/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Windows_202512_Gamaredon_FSB_171KB_PolymorphicEnglishVar_ADODB_VBS_28431f09|Windows 2025-12 俄罗斯 FSB Gamaredon（Aqua Blizzard）171 KB 高度多态英文词变量 VBS 载荷（碎片化拼装 adodb + 直连 107[.]189[.]19[.]48 实样）]]（`2025-12-02` | `Windows` | `28431f09c871`）
