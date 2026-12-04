---
title: "[APT] Signal与WhatsApp已关联设备（Linked Devices）二维码与URI劫持"
category: "密码框诱导"
hop: "Hop 28B"
active_period: "2024–2025"
region: "乌克兰军政、记者与全球高价值加密通讯目标"
target_os: "iOS / Android（Signal / WhatsApp / Telegram）"
actor_type: "APT"
schema_version: v2.2
status: verified
sources_count: 1
tags:
  - APT档案
  - 密码框诱导
  - "Hop 28B"
---

# [APT] Signal与WhatsApp已关联设备（Linked Devices）二维码与URI劫持

> **归属类别**：`[密码框诱导] Credential Phishing` ｜ **活跃周期**：2024–2025 ｜ **主要波及地区**：乌克兰军政、记者与全球高价值加密通讯目标 ｜ **目标端侧**：iOS / Android（Signal / WhatsApp / Telegram） ｜ **关联组织/家族**：俄方集群 UNC5792 / UNC4221 / APT44（Sandworm）

## 一、事件核心摘要

Google Threat Intelligence Group（GTIG 2025-02）披露多个俄方 APT 滥用即时通讯“已关联设备”功能：篡改假 Signal 群邀请页将 `sgnl://signal.group/` 偷换为设备绑定 URI `sgnl://linkdevice?uuid=...`，或仿冒安全告警与乌军炮兵软件展示恶意绑定二维码，无需破解端到端加密即可实时同步窃听全部消息。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 仿冒群邀请/安全告警投递：发送假 Signal 群邀请页（`signal-groups.tech`）或假安全警告页（`signal-protect.host`）。
- 2. 偷换绑定设备 URI 或二维码：JS 将加群跳转替换为 `sgnl://linkdevice?uuid=...` 或渲染绑定攻击者实例的二维码。
- 3. 端侧扫码/点击确认授权：目标在手机端扫码或点击授权，误以为在加群或完成安全登录。
- 4. 零木马实时同步窃听：攻击者端成为合法关联设备，在后台实时明文同步后续全部加密聊天记录。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 仿冒域：`signal-groups.tech`、`signal-protect.host`、`teneta.add-group.site`；恶意 URI：`sgnl://linkdevice?uuid=`。

## 四、一手权威报告逐字原话

> Because linking an additional device typically requires scanning a quick-response (QR) code, threat actors have resorted to crafting malicious QR codes that, when scanned, will link a victim's account to an actor-controlled Signal instance.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- SG/3B Agent: 拦截外部网页调用 `sgnl://linkdevice` 或展示“加群/登录验证”实为绑定新设备的二维码。

## 六、一手权威信源

- [Signals of Trouble: Multiple Russia-Aligned Threat Actors Actively Targeting Signal Messenger - Google GTIG](https://cloud.google.com/blog/topics/threat-intelligence/russia-targeting-signal-messenger)
