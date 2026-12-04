---
title: "[事件] NGate与GhostTap安卓NFC硬件中继实体银行卡近场盗刷"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-37A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "捷克/跨国"
date: "2024-08"
tactics: ["Initial Access", "Impact"]
tags:
  - "Hop-37A"
  - "RealWorldCase"
---

# [事件] NGate与GhostTap安卓NFC硬件中继实体银行卡近场盗刷

## 1. 事件摘要与核心载体
ESET 与 ThreatFabric 披露的 NGate 与 GhostTap 首次将开源 NFCGate 武器化用于移动端盗刷：受害者端无需 Root，在假银行通话诱导下安装 NGate 并将实体卡贴靠手机背面，卡片 NFC 流量即被实时中继至 ATM/POS 旁的攻击者设备完成无卡取现或刷卡。

## 2. 端侧交互行为链（4 阶段）
1. 退税钓鱼短信诱导安装恶意 PWA/WebAPK 套取网银凭据 → 2. 冒充银行风控致电称账户异常，发送短信链接诱装 NGate APK → 3. 界面套取 PIN 码并引导开启 NFC 将实体银行卡贴靠手机背面 → 4. 实时中继 NFC 流量至异地攻击者设备完成无卡取现或 POS 盗刷。

## 3. 权威披露原话与诱骗信号
> Attackers were able to clone NFC data from victims' physical payment cards using NGate and relay this data to an attacker device

## 4. 3B Agent 端侧防御与检测要点
严禁安装来历不明的“验卡/认证”APK 并按陌生人指令将实体银行卡贴靠手机背面；端侧 Agent 监测非官方支付应用调用 NFC 读卡接口并同步建立外联中继连接。

## 5. 权威一手信源
- [ESET Research: NGate Android Malware Relays NFC Traffic](https://www.welivesecurity.com/en/eset-research/ngate-android-malware-relays-nfc-traffic-to-steal-cash/)
- [ThreatFabric: Ghost Tap NFC Relay Cash-Out Tactic](https://www.threatfabric.com/blogs/ghost-tap-new-cash-out-tactic-with-nfc-relay)
