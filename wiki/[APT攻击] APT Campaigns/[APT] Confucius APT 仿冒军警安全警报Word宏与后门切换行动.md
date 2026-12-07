---
title: "[APT] Confucius APT 仿冒军警安全警报Word宏与后门切换行动"
schema_version: "2.2"
hop: "Hop-32B"
category: "[APT攻击] APT Campaigns"
is_apt: true
region: "南亚/巴基斯坦"
date: "2025-02"
tactics: ["Initial Access", "Collection"]
tags:
  - "Hop-32B"
  - "APT"
---

# [APT] Confucius APT 仿冒军警安全警报Word宏与后门切换行动

## 1. 事件摘要与核心载体
Confucius APT 借“监控软件安全警报”或军政内部文件等高紧迫度话题投递 Word 宏与 LNK 诱饵，并逐步从传统窃密木马（WooperStealer）演进为跨平台轻量后门（AnonDoor），提升对目标终端的长期控守能力。

## 2. 端侧交互行为链（4 阶段）
1. 发送伪造监控软件检测预警或军政公文的鱼叉钓鱼邮件 → 2. 诱导受害者打开附件文档或快捷方式并启用内容执行 → 3. 落地窃密或轻量后门组件绕过常规查杀 → 4. 按指令定向筛选并外传敏感文档与终端信息。

## 3. 权威披露原话与诱骗信号
> 未在公开摘要中披露逐字钓鱼邮件原文（典型诱饵涵盖安全警报及内部公文）。

## 4. 3B Agent 端侧防御与检测要点
对标榜“紧急安全检测/反监控工具”的外部附件保持零信任；端侧强制限制邮件客户端启动的文档调用脚本引擎。

## 5. 权威一手信源
- [FortiGuard Labs: Confucius Espionage From Stealer to Backdoor](https://www.fortinet.com/blog/threat-research/confucius-espionage-from-stealer-to-backdoor)
- [Trend Micro: Confucius Uses Spyware-Related Lures](https://www.trendmicro.com/en/research/21/h/confucius-uses-pegasus-spyware-related-lures-to-target-pakistani.html)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Windows_202102_Confucius_DualOLEPackage_UpdateBin_RTF_8ecf1c27|Windows 2021-02 南亚 Confucius APT 双 OLE Package 嵌套武器化 RTF（update.bin 234 KB 内嵌双 \objemb \objclass Package 漏洞载荷实样）]]（`2021-02-07` | `Windows` | `8ecf1c276e10`）
- [[samples/[sample] APT_202108_Confucius_PegasusList_AES256Encrypted_Docm_dacf7868|APT 2021-08 南亚 Confucius（首次入库组织）热点诱饵 Pegasus_List.docm（AES-256 邮件口令加密绕过网关扫描实样）]]（`dacf7868a714` · `Windows` · 本地实样已落盘）
