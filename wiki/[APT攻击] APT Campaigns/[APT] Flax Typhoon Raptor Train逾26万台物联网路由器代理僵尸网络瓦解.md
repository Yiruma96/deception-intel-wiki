---
title: "[APT] Flax Typhoon Raptor Train逾26万台物联网路由器代理僵尸网络瓦解"
schema_version: "2.3"
entry_type: "APT"
hop: "Hop-38B"
category: "[APT攻击] APT Campaigns"
is_apt: true
region: "美国/全球IoT"
date: "2024-09"
tactics: ["Resource Development", "Command and Control"]
tags:
  - "Hop-38B"
  - "APT"
---

# [APT] Flax Typhoon Raptor Train逾26万台物联网路由器代理僵尸网络瓦解

## 1. 事件摘要与核心载体
FBI、NSA 等机构于 2024 年 9 月联合披露并瓦解 Flax Typhoon 运营的 Raptor Train 僵尸网络（截至 2024 年 6 月受控节点超 26 万台 SOHO 路由器、防火墙与 NAS），通过多层物联网代理隐匿真实来源以掩护定向入侵与 DDoS 攻击。

## 2. 端侧交互行为链（4 阶段）
1. 自动化扫描暴露在公网的消费级路由器、NAS 与物联网设备 → 2. 利用已知漏洞或弱口令植入 Mirai 变种僵尸载荷 → 3. 将 26 万余台受控设备编入多层级住宅代理网络 → 4. 借受控节点掩护身份针对关键目标网络开展渗透或拒绝服务攻击。

## 3. 权威披露原话与诱骗信号
> As of June 2024, the botnet consisted of over 260,000 devices.

## 4. 3B Agent 端侧防御与检测要点
及时淘汰已停止安全维护的消费级路由器与 IoT 设备，禁用公网远程管理端口并强制修改默认口令。

## 5. 权威一手信源
- [FBI/NSA Joint Advisory JCSA-20240918-001: Raptor Train Botnet (PDF)](https://media.defense.gov/2024/Sep/18/2003547016/-1/-1/0/CSA-PRC-LINKED-ACTORS-BOTNET.PDF)
- [U.S. DOJ Press Release: Seizure of Scanning & Spear-Phishing Tools](https://www.justice.gov/opa/pr/justice-department-and-fbi-seize-vulnerability-scanning-and-spear-phishing-tools-operated)
