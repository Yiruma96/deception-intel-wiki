---
title: "[APT] Mustang Panda Earth Preta外交议程诱饵与USB蠕虫传播ToneShell内核后门"
schema_version: "2.3"
entry_type: "APT"
hop: "Hop-38B"
category: "[APT攻击] APT Campaigns"
is_apt: true
region: "欧洲外交/东南亚政务"
date: "2025-12"
tactics: ["Initial Access", "Defense Evasion"]
tags:
  - "Hop-38B"
  - "APT"
---

# [APT] Mustang Panda Earth Preta外交议程诱饵与USB蠕虫传播ToneShell内核后门

## 1. 事件摘要与核心载体
卡巴斯基与 CERT-EU 2025–2026 年披露 Mustang Panda（Earth Preta / HoneyMyte）持续针对欧洲外交与东南亚政务机构，利用仿冒欧盟委员会会议议程诱饵与 ToneDisk USB 蠕虫借 DLL 侧加载部署 ToneShell/PlugX，并自 2025 年起搭配签名内核驱动 Rootkit 隐藏恶意进程。

## 2. 端侧交互行为链（4 阶段）
1. 通过仿冒外交会议议程的鱼叉邮件或受感染 U 盘触达目标内网主机 → 2. 借助合法白程序 DLL 侧加载启动恶意加载器 → 3. 植入 ToneShell/PlugX 后门并加载签名内核驱动隐藏文件与进程 → 4. 建立长期隐蔽反向 Shell 窃取外交与政务机密。

## 3. 权威披露原话与诱骗信号
> In one campaign, the actor leveraged this method alongside a decoy document masquerading as an official European Commission meeting agenda to lure targets into initiating the infection chain.

## 4. 3B Agent 端侧防御与检测要点
对外交涉密终端严格管控 U 盘接入与白程序目录完整性，及时更新内核驱动吊销列表以阻断恶意签名驱动加载。

## 5. 权威一手信源
- [Kaspersky Securelist: HoneyMyte Kernel-Mode Rootkit & ToneShell](https://securelist.com/honeymyte-kernel-mode-rootkit/118590/)
- [CERT-EU: Threat Landscape Report 2025 (PDF)](https://www.cert.europa.eu/publications/threat-intelligence/tlr2025/pdf)
