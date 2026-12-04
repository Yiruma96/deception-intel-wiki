---
title: "[APT] Andariel（Onyx Sleet）劫持企业内部更新与医疗勒索筹资间谍链"
category: "APT攻击"
hop: "Hop 27A"
active_period: "2024–2025"
region: "美、韩、日、印及中东国防、核能与医疗机构"
target_os: "Windows"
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

# [APT] Andariel（Onyx Sleet）劫持企业内部更新与医疗勒索筹资间谍链

> **归属类别**：`[APT攻击] APT Campaigns`（候选孵化手法：长周期养号与定向武器化载体） ｜ **活跃周期**：2024–2025 ｜ **主要波及地区**：美、韩、日、印及中东国防、核能与医疗机构 ｜ **目标端侧**：Windows ｜ **关联组织/家族**：Andariel / Onyx Sleet / APT45

## 一、事件核心摘要

CISA AA24-207A 与微软联合披露朝鲜侦察总局第 3 局 Andariel 双轨作战模式：一方面利用公网漏洞（Log4j/TeamCity/PaperCut）或含宏文档切入并劫持韩国制造/国防企业内部软件更新推送 TigerRAT/SmallTiger/DurianBeacon 窃取军工图纸，另一方面向美国医院投放 Maui 勒索软件为情报行动筹资。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 漏洞突破或宏文档切入：利用公网组件漏洞或鱼叉宏文档进入目标企业边界。
- 2. 劫持内部软件更新分发：篡改内网软件更新服务器向终端静默推送伪装更新包。
- 3. 提权部署定制后门：投放 TigerRAT、SmallTiger 或 DurianBeacon 后门窃取凭据并横向扩展。
- 4. 军工窃密与医疗勒索双收割：窃取国防/核能技术图纸，同时对美国医疗机构发动勒索筹资。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 载荷家族：TigerRAT、SmallTiger、DurianBeacon、Maui 勒索软件。

## 四、一手权威报告逐字原话

> RGB 3rd Bureau actors fund their espionage activity through ransomware operations against U.S. healthcare entities.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 监控企业内网软件更新进程派生未知后门二进制及非预期凭据转储行为。

## 六、一手权威信源

- [North Korea Cyber Group Conducts Global Espionage Campaign - CISA AA24-207A](https://www.cisa.gov/news-events/cybersecurity-advisories/aa24-207a)
- [Onyx Sleet uses array of malware to gather intelligence for North Korea - Microsoft](https://www.microsoft.com/en-us/security/blog/2024/07/25/onyx-sleet-uses-array-of-malware-to-gather-intelligence-for-north-korea/)
