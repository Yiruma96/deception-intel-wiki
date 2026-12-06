---
title: "[APT] ValleyRAT（Winos 4.0 / 银狐）假税务稽查与单字节篡改签名内核Rootkit"
category: "高危权限诱导"
hop: "Hop 26B"
active_period: "2024–2026（2025 下半年激增）"
region: "中国大陆、中国台湾及南亚财务税务人员"
target_os: "Windows"
schema_version: v2.1
actor_type: "APT"
status: verified
sources_count: 3
tags:
  - 事件档案
  - 高危权限诱导
  - "Hop 26B"
---

# [APT] ValleyRAT（Winos 4.0 / 银狐）假税务稽查与单字节篡改签名内核Rootkit

> **归属类别**：`[高危权限诱导] Permission Inducement` ｜ **活跃周期**：2024–2026（2025 下半年激增） ｜ **主要波及地区**：中国大陆、中国台湾及南亚财务税务人员 ｜ **目标端侧**：Windows ｜ **关联组织/家族**：银狐（Silver Fox / Void Arachne）

## 一、事件核心摘要

Check Point Research（2025-08）与 Sekoia 深度拆解中文财务远控黑产“银狐”主力木马 ValleyRAT（Winos 4.0）：2025 下半年样本爆发（约 85% 检出集中于近 6 个月），借“税务稽查抽查”PDF 或仿冒办公软件落地，利用含有效签名或单字节篡改签名的脆弱内核驱动（如 `wamsdk.sys`）强杀 AV/EDR 并实现内核级隐藏。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 精准财税与办公软件诱骗：冒充税务机关发送“税务稽查抽查”邮件/PDF，或借仿冒 WPS/办公软件下载页诱导财务人员运行。
- 2. 内核驱动 Rootkit 强杀杀软：加载带有效签名驱动插件或单字节篡改签名脆弱驱动 `wamsdk.sys`，禁用 AV/EDR 并隐藏进程注册表。
- 3. 插件化上线阿里云节点：先部署 `Online Module` 与 `Login Module` 连回阿里云香港等 C2 节点。
- 4. 屏幕监控与财务诈骗：按需下发远控与窃密插件，实时监视微信/企微与网银操作，伺机篡改收款信息或群发诈骗。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 带毒驱动：`wamsdk.sys`；样本 SHA-256：`57f37bc0519557cf3f4c375fd04900a4d5afb82e3b723c6b9d0f96dc08eea84d`、`b26aecc21da159c0073ecde31cc292d87c8674af8c312776d2cc9827e5c1ad6a`。

## 四、一手权威报告逐字原话

> The “Driver Plugin” contains an embedded kernel-mode rootkit that, in some cases, retains valid signatures and remains loadable on fully updated Windows 11 systems, bypassing built-in protection features.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 拦截税务稽查 PDF/非官方办公安装包加载未知或脆弱签名 `.sys` 内核驱动及尝试卸载杀软微过滤驱动。

## 六、一手权威信源

- [Cracking ValleyRAT: From Builder Secrets to Kernel Rootkits - Check Point Research](https://research.checkpoint.com/2025/cracking-valleyrat-from-builder-secrets-to-kernel-rootkits/)
- [Chasing the Silver Fox: Cat & Mouse in Kernel Shadows - Check Point Research](https://research.checkpoint.com/2025/silver-fox-apt-vulnerable-drivers/)
- [Silver Fox: The only Tax Audit Where Fine Print Installs Malware - Sekoia](https://www.sekoia.com/blog/silver-fox-the-only-tax-audit-where-the-fine-print-installs-malware)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Windows_ValleyRAT_202611_SOA_PowerISO_MotWBypass_665MB_01154a77|银狐 ValleyRAT 2026-11 对账单 SOA.iso（6.65MB PowerISO 打包光盘镜像绕过 MotW 投放 PE 实样）]]（`01154a7727e5`，`Windows`，永久落盘验证）
- [[samples/[sample] Windows_ValleyRAT_SilverFox_TaxNotice_ISO_UDF_FakeDMG_202607_5823135e|银狐 ValleyRAT 2026-07 税务通知跨扩展名伪装镜像 Notice from Tax Departmen.dmg（实为 ISO-9660/UDF 内嵌 PE 实样）]]（`5823135e1fae`，`Windows`，永久落盘验证）
