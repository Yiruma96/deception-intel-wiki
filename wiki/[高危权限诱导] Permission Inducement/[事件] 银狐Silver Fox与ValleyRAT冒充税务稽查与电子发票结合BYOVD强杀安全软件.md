---
title: "[事件] 银狐Silver Fox与ValleyRAT冒充税务稽查与电子发票结合BYOVD强杀安全软件"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-42B"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "中国台湾/亚太财务"
date: "2025-10"
tactics: ["Initial Access", "Defense Evasion"]
tags:
  - "Hop-42B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] 银狐Silver Fox与ValleyRAT冒充税务稽查与电子发票结合BYOVD强杀安全软件

## 1. 事件摘要与核心载体
Check Point 与 Fortinet 2025 年披露银狐（Silver Fox / Winos 4.0）密集瞄准华语区企业财税人员，发送仿冒税务稽查通知、报税软件安装包与云端电子发票链接，落地后加载带合法签名的漏洞驱动（BYOVD，如 `amsdk.sys`）强行终止 EDR/杀软并植入 ValleyRAT 远控。

## 2. 端侧交互行为链（4 阶段）
1. 通过即时通讯或邮件向企业财务定向投递“税务稽查/电子发票/报税更新”诱饵 → 2. 诱导解压并双击伪装文档的 ZIP/LNK/EXE 安装包 → 3. 加载自带脆弱签名驱动（BYOVD）强行关停端侧杀软与 EDR 防护 → 4. 植入 ValleyRAT 长期潜伏监控网银与微信实施财务诈骗。

## 3. 权威披露原话与诱骗信号
> The lures mimic official communications, such as tax audit notifications, tax filing software installers, and cloud-based e-invoice downloads.

## 4. 3B Agent 端侧防御与检测要点
企业财务终端严禁从聊天软件直接运行“报税安装器”或伪装发票压缩包；操作系统开启内核驱动脆弱签名阻断清单（HVCI/Blocklist）防制 BYOVD。

## 5. 权威一手信源
- [Check Point Research: Silver Fox Vulnerable Drivers (BYOVD)](https://research.checkpoint.com/2025/silver-fox-apt-vulnerable-drivers/)
- [Fortinet: Massive Winos 4.0 / ValleyRAT Campaigns](https://www.fortinet.com/blog/threat-research/massive-winos-40-campaigns-target-taiwan)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Windows_SilverFox_ValleyRAT_202603_ChineseTaxAudit_PDF_TencentCOS_e2b75bae|国内银狐 SilverFox / ValleyRAT 2026-03 税务抽查涉税企业名单 PDF（直链腾讯云广州 COS 桶下载 7z 与木马实样）]]（`e2b75baeb7ed`，`Windows`，永久落盘验证）
