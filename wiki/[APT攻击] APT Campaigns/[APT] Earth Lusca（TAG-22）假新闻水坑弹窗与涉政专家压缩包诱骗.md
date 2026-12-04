---
title: "[APT] Earth Lusca（TAG-22）假新闻水坑弹窗与涉政专家压缩包诱骗"
category: "APT攻击"
hop: "Hop 27A"
active_period: "2021–2024"
region: "全球政府、媒体、科研及地缘政治专家"
target_os: "Windows / Web"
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

# [APT] Earth Lusca（TAG-22）假新闻水坑弹窗与涉政专家压缩包诱骗

> **归属类别**：`[APT攻击] APT Campaigns`（候选孵化手法：长周期养号与定向武器化载体） ｜ **活跃周期**：2021–2024 ｜ **主要波及地区**：全球政府、媒体、科研及地缘政治专家 ｜ **目标端侧**：Windows / Web ｜ **关联组织/家族**：Earth Lusca / TAG-22

## 一、事件核心摘要

Trend Micro 披露 Earth Lusca 结合两类高隐蔽诱骗：一是克隆合法新闻/组织网站构建水坑（或劫持目标 HR 系统）弹出虚假 Flash 更新或 DNS 错误修复框；二是盗用真实地缘政治专家报告打包为 `China_s gray zone warfare against Taiwan.7z` 精准钓鱼，投递 Cobalt Strike、ShadowPad 与 Winnti。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 水坑建站或盗用真报告：仿冒新闻门户挂马，或在选举等关键节点分发窃取的真实专家分析压缩包。
- 2. 虚假更新/报错弹窗：访客打开水坑或内部系统时弹出“Flash 更新”或“DNS 错误”修复提示。
- 3. 诱导下载执行载荷：受害者点击下载假修复程序或解压运行 `.7z` 内恶意组件。
- 4. 内网长期横向潜伏：落地 Cobalt Strike / ShadowPad / Winnti 窃取政策与情报资料。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 典型诱饵文件名：`China_s gray zone warfare against Taiwan.7z`；载荷：Cobalt Strike、ShadowPad、Winnti。

## 四、一手权威报告逐字原话

> China_s gray zone warfare against Taiwan.7z

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- page-tagger: 识别新闻/内部门户中异常弹出的“Flash 过期/DNS 错误需下载修复”覆盖层。

## 六、一手权威信源

- [Earth Lusca Employs Sophisticated Infrastructure, Varied Tools and Techniques - Trend Micro](https://www.trendmicro.com/en/research/22/a/earth-lusca-sophisticated-infrastructure-varied-tools-and-techni.html)
- [Earth Lusca Uses Geopolitical Lure to Target Taiwan Before Elections - Trend Micro](https://www.trendmicro.com/en_us/research/24/b/earth-lusca-uses-geopolitical-lure-to-target-taiwan.html)
