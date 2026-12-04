---
title: "[事件] SuperCard X中文背景NFC中继盗刷恶意软件即服务平台"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-37A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "意大利/跨国"
date: "2025-04"
tactics: ["Initial Access", "Defense Evasion"]
tags:
  - "Hop-37A"
  - "RealWorldCase"
---

# [事件] SuperCard X中文背景NFC中继盗刷恶意软件即服务平台

## 1. 事件摘要与核心载体
Cleafy 2025 年 4 月披露的 SuperCard X 是基于 NFCGate 演化的中文 MaaS 平台，分为受害者端 Reader 与攻击者端 Tapper 双模块，采用双向 TLS 通信且 Manifest 仅申请极简 `NFC` 权限，常规静态杀软极难检出。

## 2. 端侧交互行为链（4 阶段）
1. 短信或 WhatsApp 发送假银行可疑交易告警诱导回拨电话 → 2. 话术诱导受害者在正版银行 App 内找回 PIN 码并调高消费限额 → 3. 诱骗侧载伪装验卡工具（如 Verifica Carta）并登录配对 → 4. 指示实体卡贴靠手机背面，实时中继 NFC 数据至攻击者设备刷 POS 或 ATM 取现。

## 3. 权威披露原话与诱骗信号
> This campaign employs a novel NFC-relay technique, enabling Threat Actors (TAs) to fraudulently authorize Point-of-Sale (POS) payments and Automated Teller Machine (ATM) withdrawals

## 4. 3B Agent 端侧防御与检测要点
警惕任何“银行风控电话 + 调高限额 + 侧载验卡应用贴卡”组合剧本；3B Agent 对通话期间启动陌生 NFC 应用并建立实时外传通道的行为强制阻断。

## 5. 权威一手信源
- [Cleafy Labs: SuperCard X Chinese-Speaker MaaS for NFC Relay](https://www.cleafy.com/cleafy-labs/supercardx-exposing-chinese-speaker-maas-for-nfc-relay-fraud-operation)
