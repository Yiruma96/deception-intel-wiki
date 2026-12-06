---
title: "[APT] APT28 Forest Blizzard GooseEgg提权与恶意二维码劫持Signal关联设备"
schema_version: "2.3"
entry_type: "APT"
hop: "Hop-38B"
category: "[APT攻击] APT Campaigns"
is_apt: true
region: "乌克兰/欧美外交"
date: "2025-02"
tactics: ["Privilege Escalation", "Collection"]
tags:
  - "Hop-38B"
  - "APT"
---

# [APT] APT28 Forest Blizzard GooseEgg提权与恶意二维码劫持Signal关联设备

## 1. 事件摘要与核心载体
微软与 Google GTIG 2024–2025 年连续披露俄罗斯 GRU 关联组织 APT28（Forest Blizzard）：桌面端使用 GooseEgg 利用打印后台漏洞（CVE-2022-38028）提权窃密；移动端则伪造 Signal 群组邀请与安全通知内嵌恶意“已关联设备”二维码，诱骗扫码即实时同步窃取加密聊天记录。

## 2. 端侧交互行为链（4 阶段）
1. 桌面端借漏洞工具 GooseEgg 提权，或移动端向目标发送伪造 Signal 群邀二维码 → 2. 诱导受害者在 Signal 内扫描二维码静默绑定攻击者控制的新设备 → 3. 桌面端高权部署后门窃密，移动端实时同步接收受害者端到端加密聊天消息 → 4. 实现长期隐蔽监听与横向渗透。

## 3. 权威披露原话与诱骗信号
> crafting malicious QR codes

## 4. 3B Agent 端侧防御与检测要点
严禁扫描来源不明的即时通讯“群组/安全验证”二维码，并定期检查 Signal/WhatsApp 等加密通信工具中的“已关联设备”清单。

## 5. 权威一手信源
- [Microsoft Security Blog: Forest Blizzard GooseEgg Tool](https://www.microsoft.com/en-us/security/blog/2024/04/22/analyzing-forest-blizzards-custom-post-compromise-tool-for-exploiting-cve-2022-38028-to-obtain-credentials/)
- [Google GTIG: Russia Targeting Signal Messenger via QR Codes](https://cloud.google.com/blog/topics/threat-intelligence/russia-targeting-signal-messenger)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] APT28_202603_WindowsUpdateDiagnostic_XML_LNK_54c6c97c|俄 GRU APT28 2026-03 诊断快捷方式 WindowsUpdateDiagnostic.xml.LNK（滥用 Windows 诊断索引 XML 实样）]]（`54c6c97c1349`，`Windows`，永久落盘验证）
