---
title: "[APT] Paragon Graphite借WhatsApp群组恶意PDF与iMessage零点击间谍软件"
category: "高危权限诱导"
hop: "Hop 26B"
active_period: "2024-12 – 2025"
region: "意大利、欧洲及全球 20+ 国约 90 名 WhatsApp 用户"
target_os: "iOS / Android（WhatsApp / iMessage）"
schema_version: v2.1
actor_type: "APT"
incubation_mechanism: "Zero-Click / 1-Click Exploit Delivery"
status: verified
sources_count: 2
tags:
  - 事件档案
  - 高危权限诱导
  - "Hop 26B"
---

# [APT] Paragon Graphite借WhatsApp群组恶意PDF与iMessage零点击间谍软件

> **归属类别**：`[APT攻击] APT Campaigns`（候选孵化手法：零点击与 1-Click 漏洞利用链） ｜ **活跃周期**：2024-12 – 2025 ｜ **主要波及地区**：意大利、欧洲及全球 20+ 国约 90 名 WhatsApp 用户 ｜ **目标端侧**：iOS / Android（WhatsApp / iMessage） ｜ **关联组织/家族**：Paragon Solutions（Graphite 运营客户）

## 一、事件核心摘要

Citizen Lab 于 2025 年首次完成 Paragon 商业零点击间谍软件 Graphite 的 iOS 取证确认：攻击者经 WhatsApp 群组投递特制恶意 PDF 或借特定 iMessage 账号触发零点击漏洞（iOS 端已分配 `CVE-2025-43200`，Android 端留存 `BIGPRETZEL` 痕迹），波及全球二十余国约 90 名目标。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 无交互群组/iMessage 投递：将目标拉入 WhatsApp 群组发送特制恶意 PDF，或经 iMessage 发起零点击推送。
- 2. 静默触发零日漏洞：无需受害者点击即可触发 `CVE-2025-43200` 等漏洞实现代码执行，界面无异常。
- 3. 注入受控进程建连 C2：将 Graphite 载荷注入 WhatsApp/系统进程并与 C2（如 `46.183.184.91`）通信。
- 4. 持续窃取加密通信：在端侧明文读取加密聊天软件内容及设备隐私数据。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- iOS 漏洞：`CVE-2025-43200`；Android 取证标识：`BIGPRETZEL`；C2：`46.183.184.91`。

## 四、一手权威报告逐字原话

> Based on our forensic analysis, we conclude that this account was used to deploy Paragon's Graphite spyware using a sophisticated iMessage zero-click attack. We believe that this infection would not have been visible to the target.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 监控即时通讯进程解析未知 PDF/消息附件后的异常崩溃重启与非预期公网外连。

## 六、一手权威信源

- [Graphite Caught: First Forensic Confirmation of Paragon's iOS Mercenary Spyware - The Citizen Lab](https://citizenlab.ca/research/first-forensic-confirmation-of-paragons-ios-mercenary-spyware-finds-journalists-targeted/)
- [Citizen Lab Letter to Paragon (March 2025, PDF)](https://citizenlab.ca/wp-content/uploads/2025/03/CL-Letter-to-Paragon-for-Comment_Redacted.pdf)
