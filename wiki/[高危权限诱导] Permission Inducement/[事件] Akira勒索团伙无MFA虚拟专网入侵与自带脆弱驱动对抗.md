---
title: "[事件] Akira勒索团伙无MFA虚拟专网入侵与自带脆弱驱动对抗"
schema_version: "2.2"
hop: "Hop-33B"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "北美/欧洲/澳洲"
date: "2024-04"
tactics: ["Initial Access", "Defense Evasion"]
tags:
  - "Hop-33B"
  - "RealWorldCase"
---

# [事件] Akira勒索团伙无MFA虚拟专网入侵与自带脆弱驱动对抗

## 1. 事件摘要与核心载体
CISA 联合预警披露 Akira 勒索软件团伙高度偏好攻击未开启多因素认证（MFA）的企业 VPN 入口，入网后使用自带脆弱驱动（BYOVD，如 POORTRY）强行终止端侧安全软件，最快约 2 小时即可完成数据外泄并启动加密。

## 2. 端侧交互行为链（4 阶段）
1. 利用窃取凭证或暴力破解登录未配置 MFA 的企业 VPN 网关 → 2. 迅速在内网提取高权限凭据并横向扩展至核心服务器 → 3. 加载脆弱签名驱动尝试关闭端侧防病毒与 EDR 防护 → 4. 在约两小时内完成核心数据外传并全面加密实施双重勒索。

## 3. 权威披露原话与诱骗信号
> 未在公开摘要中披露逐字勒索对话（聚焦无 MFA 边界突破与快速数据外泄）。

## 4. 3B Agent 端侧防御与检测要点
所有 VPN 与远程访问入口强制启用 MFA；端侧启用驱动签名阻断清单（Blocklist）防制 BYOVD 恶意卸载防护软件。

## 5. 权威一手信源
- [CISA Advisory AA24-109A: #StopRansomware Akira Ransomware](https://www.cisa.gov/news-events/cybersecurity-advisories/aa24-109a)
