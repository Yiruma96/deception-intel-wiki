---
title: "[事件] Anatsa TeaBot借Play商店PDF与清理工具热更新波及831家金融机构"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-42A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "欧美/加拿大/韩国"
date: "2025-07"
tactics: ["Initial Access", "Privilege Escalation"]
tags:
  - "Hop-42A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] Anatsa TeaBot借Play商店PDF与清理工具热更新波及831家金融机构

## 1. 事件摘要与核心载体
ThreatFabric 与 Zscaler 2024–2025 年持续追踪 Anatsa（TeaBot）多波次重返 Google Play：先上架完全无害的 PDF 阅读器或清理工具积累数万下载量，随后通过热更新植入恶意滴管下载 Anatsa 核心载荷，滥用无障碍对逾 831 家银行与加密平台实施覆盖窃密与 DTO 盗刷。

## 2. 端侧交互行为链（4 阶段）
1. 上架功能正常的 PDF 阅读器或手机清理工具通过商店审核并养量至数万下载 → 2. 推送恶意热更新将应用转化为滴管下载器 → 3. 诱导授予未知来源安装与无障碍服务权限落地 Anatsa 主载荷 → 4. 按设备应用列表拉取目标库实施覆盖钓鱼与端侧自动转账。

## 3. 权威披露原话与诱骗信号
> Once the application gains a substantial user base – often in the thousands or tens of thousands of downloads – an update is deployed, embedding malicious code into the app.

## 4. 3B Agent 端侧防御与检测要点
对文档阅读与清理类工具在版本更新后突然新增未知来源安装或无障碍权限请求的行为实施增量风险重评与高危拦截。

## 5. 权威一手信源
- [ThreatFabric: Anatsa Targets North America via Play Droppers](https://www.threatfabric.com/blogs/anatsa-targets-north-america-uses-proven-mobile-campaign-process)
- [Zscaler: Tracking Latest Updates of Anatsa](https://www.zscaler.com/jp/blogs/security-research/android-document-readers-and-deception-tracking-latest-updates-anatsa)

---

### 实测在野样本逆向剖析（直接挂载）

- [`[sample] Anatsa_AndroidCoreOS_e6e4ae66.md`](./samples/%5Bsample%5D%20Anatsa_AndroidCoreOS_e6e4ae66.md) — 2024-01 实测样本（AOSP + NP Manager 南京双签名 + `res/xml/asclllservizio.xml` 空白描述 + 31 份淘宝/支付宝/芒果 TV 中文噪声配置文件）
