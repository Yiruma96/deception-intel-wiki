---
title: "[APT] APT41（Winnti）窃取签名证书与官方软件更新供应链投毒"
category: "APT攻击"
hop: "Hop 27A"
active_period: "2012–2025"
region: "全球 14+ 国家软件、游戏、医疗、电信与高科技"
target_os: "Windows / Linux"
actor_type: "APT"
incubation_mechanism: "长周期养号与定向武器化载体"
schema_version: v2.2
status: verified
sources_count: 2
tags:
  - APT档案
  - APT攻击
  - "Hop 27A"
---

# [APT] APT41（Winnti）窃取签名证书与官方软件更新供应链投毒

> **归属类别**：`[APT攻击] APT Campaigns`（候选孵化手法：长周期养号与定向武器化载体） ｜ **活跃周期**：2012–2025 ｜ **主要波及地区**：全球 14+ 国家软件、游戏、医疗、电信与高科技 ｜ **目标端侧**：Windows / Linux ｜ **关联组织/家族**：APT41 / Winnti / Double Dragon

## 一、事件核心摘要

Mandiant 与美国司法部起诉材料披露，兼具情报搜集与逐利犯罪特征的 APT41 擅长入侵上游软件与游戏厂商构建环境，窃取至少 19 张合法代码签名证书并向官方更新包注入恶意模块，在终端借官方信任通过校验后仅对筛选出的高价值目标下发二阶段载荷。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 入侵上游软件商：攻破软件/游戏开发商生产构建环境并窃取合法代码签名证书。
- 2. 官方更新通道投毒：将恶意后门注入正规服务器软件或游戏客户端官方更新包并有效签名。
- 3. 信任绕过与目标筛选：全球终端正常更新安装后回连，攻击者仅向特定高价值企业下发二阶段载荷。
- 4. 窃密与逐利双轨变现：窃取源代码与商业机密，或盗取游戏虚拟货币实施勒索变现。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 滥用合法游戏/软件签名证书 ≥19 张；标志性手法：官方软件更新供应链定向投毒。

## 四、一手权威报告逐字原话

> The operation injects malware into legitimate server software packages used by hundreds of companies worldwide but limits deployment of additional payloads to select targets.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 对带合法签名但突然触发非官方域名外连或异常进程注入的软件更新程序实施行为基线告警。

## 六、一手权威信源

- [APT41, A Dual Espionage and Cyber Crime Operation - Mandiant (PDF)](https://services.google.com/fh/files/misc/apt41-a-dual-espionage-and-cyber-crime-operation.pdf)
- [U.S. Justice Department Charges APT41 Hackers over Global Cyberattacks - Trend Micro](https://www.trendmicro.com/en/research/20/i/u-s--justice-department-charges-apt41-hackers-over-global-cyberattacks.html)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] APT_202604_APT41_Winnti_417MB_WeaponizedMSI_1b3577d4|APT 2026-04 APT41（Winnti，首次入库组织）4.17 MB 武器化安装包 luoma.msi 实样]]（`1b3577d4ef4e` · `Windows` · 本地实样已落盘）
