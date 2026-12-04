---
title: "[事件] Play与Rhysida勒索团伙高发初始访问与全球数百机构受损"
schema_version: "2.2"
hop: "Hop-33B"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "全球/欧美"
date: "2025-05"
tactics: ["Initial Access", "Impact"]
tags:
  - "Hop-33B"
  - "RealWorldCase"
---

# [事件] Play与Rhysida勒索团伙高发初始访问与全球数百机构受损

## 1. 事件摘要与核心载体
CISA 持续跟踪预警的 Play（截至 2025 年 5 月已波及约 900 家机构）与 Rhysida 勒索团伙，均依托钓鱼、外露远程服务及购买初始访问凭证侵入企业网络，结合合法管理工具窃取敏感资料后发起高破坏性加密勒索。

## 2. 端侧交互行为链（4 阶段）
1. 经钓鱼邮件、外部远程服务薄弱点或初始访问代理购入企业入口 → 2. 部署合法远控与内网扫描工具盘点域资产与备份系统 → 3. 分批外传核心业务与客户隐私数据并清除系统卷影副本 → 4. 加密终端与虚拟化宿主并留下勒索联络方式。

## 3. 权威披露原话与诱骗信号
> 未在公开摘要中披露逐字勒索通告原文（核心模式为窃密+加密双重胁迫）。

## 4. 3B Agent 端侧防御与检测要点
最小化公网暴露面并强制实施网络分段与离线备份；端侧监控异常卷影副本删除及非授权内网扫描行为。

## 5. 权威一手信源
- [CISA Advisory AA23-352A: #StopRansomware Play Ransomware](https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-352a)
- [CISA Advisory AA23-319A: #StopRansomware Rhysida Ransomware](https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-319a)
