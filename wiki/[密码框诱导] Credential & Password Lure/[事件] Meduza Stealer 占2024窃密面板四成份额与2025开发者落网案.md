---
title: "[事件] Meduza Stealer 占2024窃密面板四成份额与2025开发者落网案"
category: "密码框诱导"
hop: "Hop 24A"
active_period: "2024–2025"
region: "全球（非独联体目标）"
target_os: "Windows"
schema_version: v2.1
status: verified
sources_count: 2
tags:
  - 事件档案
  - 密码框诱导
  - "Hop 24A"
---

# [事件] Meduza Stealer 占2024窃密面板四成份额与2025开发者落网案

> **归属类别**：`[密码框诱导] Credential & Password Lure` ｜ **活跃周期**：2024–2025 ｜ **主要波及地区**：全球（非独联体目标） ｜ **目标端侧**：Windows ｜ **关联组织/家族**：Meduza Stealer 团伙（2025 年 10 月 3 名嫌疑人落网）

## 一、事件核心摘要

FortiGuard 与 The Record 披露，Meduza Stealer 在 2024 年曾占据全球窃密木马面板活跃份额逾 40%，借 `CVE-2024-21412` 漏洞与破解软件大肆收割 19 款密码管理器与 76 款加密扩展数据；2025 年 10 月俄罗斯警方逮捕 3 名疑似核心开发者。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 漏洞与仿冒软件投递：借助 `CVE-2024-21412` SmartScreen 绕过或 SEO 假软件站分发 Meduza 载荷。
- 2. 地理过滤避开独联体：启动后校验系统语言/区域，遇到独联体国家配置即退出。
- 3. 全维度高价值窃密：重点瞄准 19 款密码管理器、76 款浏览器加密钱包扩展及 Discord/Steam 会话。
- 4. 面板自动解析变现：回传至高交互 Web 面板并按资产价值自动分类转售（至 2025 年 10 月核心成员被捕）。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 份额：2024 年超 40% 窃密面板占比；执法进展：2025 年 10 月 3 名疑似开发者被捕。

## 四、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 检测非白名单进程集中枚举多种密码管理器与浏览器扩展存储目录。

## 五、一手权威信源

- [Exploiting CVE-2024-21412: Stealer Campaign Unleashed - FortiGuard Labs](https://www.fortinet.com/blog/threat-research/exploiting-cve-2024-21412-stealer-campaign-unleashed)
- [Meduza Stealer Suspected Developers Arrested in Russia - The Record](https://therecord.media/meduza-stealer-malware-suspected-developers-arrested-russia)
