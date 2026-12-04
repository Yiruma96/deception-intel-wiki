---
title: "[事件] BianLian（Android版）五模块动态加载银行木马"
category: "高危权限诱导"
hop: "Hop 23A"
active_period: "2020–2024"
region: "欧洲及全球多国"
target_os: "Android"
schema_version: v2.1
status: verified
sources_count: 1
tags:
  - 事件档案
  - 高危权限诱导
  - "Hop 23A"
---

# [事件] BianLian（Android版）五模块动态加载银行木马

> **归属类别**：`[高危权限诱导] Permission Inducement` ｜ **活跃周期**：2020–2024 ｜ **主要波及地区**：欧洲及全球多国 ｜ **目标端侧**：Android ｜ **关联组织/家族**：BianLian Android 运营团伙

## 一、事件核心摘要

ThreatFabric 披露原本作为 Dropper 的 Android 版 BianLian 演进为 5 大独立功能模块（屏幕锁、USSD、SMS、SOCKS5 代理、WebView 覆盖）的成熟银行木马。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 轻量化壳应用渗透：以极简代码结构绕过检测并诱导用户安装。
- 2. 动态拉取五大模块：上线后按目标地区下发覆盖钓鱼、短信拦截、USSD 指令与代理模块。
- 3. 锁屏遮罩与凭据窃取：触发银行覆盖层窃密，必要时启用锁屏模块阻止受害者操作。
- 4. 借壳代理与资金转移：利用受害者设备住宅 IP 代理登录网银规避风控并窃取动态短信码。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 架构特征：5 模块化插件架构（含 SOCKS5 住宅代理、USSD、SMS 与覆盖注入）。

## 四、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 检测非预期动态加载 DEX/APK 模块及后台静默开启本地代理隧道。

## 五、一手权威信源

- [BianLian: From Rags to Riches, the Malware Dropper That Had a Dream - ThreatFabric](https://www.threatfabric.com/blogs/bianlian_from_rags_to_riches_the_malware_dropper_that_had_a_dream)
