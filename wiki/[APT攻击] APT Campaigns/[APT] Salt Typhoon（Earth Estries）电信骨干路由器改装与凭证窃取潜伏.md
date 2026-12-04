---
title: "[APT] Salt Typhoon（Earth Estries）电信骨干路由器改装与凭证窃取潜伏"
category: "APT攻击"
hop: "Hop 27A"
active_period: "2023–2025"
region: "美、澳、加、英、新、亚太及中东电信与关键设施"
target_os: "网络设备（PE/CE 路由器）/ Windows / Linux"
actor_type: "APT"
incubation_mechanism: "零点击与边界潜伏渗透"
schema_version: v2.2
status: verified
sources_count: 2
tags:
  - APT档案
  - APT攻击
  - "Hop 27A"
---

# [APT] Salt Typhoon（Earth Estries）电信骨干路由器改装与凭证窃取潜伏

> **归属类别**：`[APT攻击] APT Campaigns`（候选孵化手法：零点击与边界潜伏渗透） ｜ **活跃周期**：2023–2025 ｜ **主要波及地区**：美、澳、加、英、新、亚太及中东电信与关键设施 ｜ **目标端侧**：网络设备（PE/CE 路由器）/ Windows / Linux ｜ **关联组织/家族**：Salt Typhoon / Earth Estries / GhostEmperor

## 一、事件核心摘要

CISA AA25-239A 与 Trend Micro 披露 Salt Typhoon 重点突破电信运营商大型骨干网、PE/CE 路由器与企业边缘设备，利用被盗特权凭据与受信任网络互联关系横向枢转，改装路由器配置并部署 GHOSTSPIDER/MASOL RAT 实现长达数年的静默监听。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 边缘漏洞与凭据收割：利用公网边缘设备漏洞切入并窃取运维管理员特权凭据。
- 2. 信任互联横向枢转：借有效凭据与运营商/企业间受信任连接以合法运维身份滑入核心网。
- 3. 路由器改装与后门驻留：修改核心路由器配置持久驻留，在内网主机部署 GHOSTSPIDER/SNAPPYBEE/MASOL RAT。
- 4. 长期通信情报监听：静默窃取通话详单（CDR）与特定高价值目标的敏感通信数据。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 定制后门：GHOSTSPIDER、SNAPPYBEE、MASOL RAT；重点目标：PE/CE 电信核心路由器。

## 四、一手权威报告逐字原话

> While these actors focus on large backbone routers of major telecommunications providers, as well as provider edge (PE) and customer edge (CE) routers, they also leverage compromised devices and trusted connections to pivot into other networks. These actors often modify routers to maintain persistent, long-term access to networks.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 监控特权账号异常跨网段登录及边缘设备/路由器非授权配置变更。

## 六、一手权威信源

- [Countering Chinese State-Sponsored Actors Compromise of Networks Worldwide - CISA AA25-239A](https://www.cisa.gov/news-events/cybersecurity-advisories/aa25-239a)
- [Game of Emperor: Unveiling Long Term Earth Estries Cyber Intrusions - Trend Micro](https://www.trendmicro.com/en/research/24/k/earth-estries.html)
