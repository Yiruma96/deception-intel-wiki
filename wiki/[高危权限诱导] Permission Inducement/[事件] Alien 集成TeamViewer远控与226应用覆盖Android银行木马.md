---
title: "[事件] Alien 集成TeamViewer远控与226应用覆盖Android银行木马"
category: "高危权限诱导"
hop: "Hop 23A"
active_period: "2020–2024"
region: "欧美及全球多国"
target_os: "Android"
schema_version: v2.1
status: verified
sources_count: 1
tags:
  - 事件档案
  - 高危权限诱导
  - "Hop 23A"
---

# [事件] Alien 集成TeamViewer远控与226应用覆盖Android银行木马

> **归属类别**：`[高危权限诱导] Permission Inducement` ｜ **活跃周期**：2020–2024 ｜ **主要波及地区**：欧美及全球多国 ｜ **目标端侧**：Android ｜ **关联组织/家族**：Alien MaaS 运营团伙

## 一、事件核心摘要

ThreatFabric 披露接棒 Cerberus 的 MaaS 银行木马 Alien，覆盖清单扩展至 226 款全球银行、加密与社交应用，并创新性集成合法 TeamViewer 模块实现实时远程设备接管（ATO）。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 伪装应用投毒：以系统更新、安全工具或疫情/快递助手名义诱导侧载。
- 2. 静默部署 TeamViewer：通过无障碍权限自动授予高危权限并拉起 TeamViewer 远控会话。
- 3. 226 应用覆盖与通知窃听：同步窃取银行凭据、2FA 验证码与通知栏敏感消息。
- 4. 实时远控盗转：在受害者锁屏或空闲时通过远程桌面直接操作目标金融 App。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 覆盖应用数：226 款金融/加密/社交 App；标志性能力：集成 TeamViewer 远控 + 通知窃听器。

## 四、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 监控无障碍服务自动操作 TeamViewer 授权弹窗及跨应用通知读取行为。

## 五、一手权威信源

- [Alien: The Story of Cerberus' Demise - ThreatFabric](https://www.threatfabric.com/blogs/alien_the_story_of_cerberus_demise)

### 实测在野样本逆向剖析（直接挂载）
- [Alien (`com.escape.glad` / `39ccc5d7`) — 中性名video伪装+assets/Rk.json加密载荷与印度NPCI交易密码规则实测逆向](samples/[sample]%20Alien_com.escape.glad_39ccc5d7.md)
