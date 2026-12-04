---
title: "[APT] Salt Typhoon深度渗透电信运营商骨干路由器与合法监听系统行动"
schema_version: "2.3"
entry_type: "APT"
hop: "Hop-38B"
category: "[APT攻击] APT Campaigns"
is_apt: true
region: "美国/全球电信"
date: "2025-08"
tactics: ["Initial Access", "Persistence"]
tags:
  - "Hop-38B"
  - "APT"
---

# [APT] Salt Typhoon深度渗透电信运营商骨干路由器与合法监听系统行动

## 1. 事件摘要与核心载体
CISA 等多国机构 2025 年 8 月联合预警 Salt Typhoon（Operator Panda / GhostEmperor）长期利用公网电信骨干与边缘路由器漏洞获取持久访问权，在缺乏常规监控的网络设备侧篡改配置建立隐蔽隧道，深度渗透电信、政府、交通与国防核心通信网络。

## 2. 端侧交互行为链（4 阶段）
1. 探测面向公网且监控薄弱的电信运营商骨干与边缘路由器 → 2. 利用未修补网络设备漏洞获取初始控制权 → 3. 修改路由器配置并建立隐蔽通道维持长期潜伏 → 4. 横向触达核心通信与合法监听系统窃取敏感通话与元数据。

## 3. 权威披露原话与诱骗信号
> exploiting vulnerabilities in the large backbone routers of telecommunications providers

## 4. 3B Agent 端侧防御与检测要点
强化边界与骨干路由器及时修补、配置完整性持续基线审计与管理平面严格隔离，并对敏感通信全面启用端到端加密。

## 5. 权威一手信源
- [CISA Joint Advisory: Countering State-Sponsored Actors (Salt Typhoon)](https://www.cisa.gov/news-events/alerts/2025/08/27/cisa-and-partners-release-joint-advisory-countering-chinese-state-sponsored-actors-compromise)
