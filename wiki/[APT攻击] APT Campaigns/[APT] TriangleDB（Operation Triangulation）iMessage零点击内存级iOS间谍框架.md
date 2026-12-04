---
title: "[APT] TriangleDB（Operation Triangulation）iMessage零点击内存级iOS间谍框架"
category: "高危权限诱导"
hop: "Hop 26B"
active_period: "2023–2025（2025-04 纳入 MITRE ATT&CK）"
region: "定向企业与研究人员 iOS 设备"
target_os: "iOS"
schema_version: v2.1
actor_type: "APT"
incubation_mechanism: "Zero-Click / 1-Click Exploit Delivery"
status: verified
sources_count: 2
tags:
  - 事件档案
  - 高危权限诱导
  - "Hop 26B"
---

# [APT] TriangleDB（Operation Triangulation）iMessage零点击内存级iOS间谍框架

> **归属类别**：`[APT攻击] APT Campaigns`（候选孵化手法：零点击与 1-Click 漏洞利用链） ｜ **活跃周期**：2023–2025（2025-04 纳入 MITRE ATT&CK） ｜ **主要波及地区**：定向企业与研究人员 iOS 设备 ｜ **目标端侧**：iOS ｜ **关联组织/家族**：Operation Triangulation APT

## 一、事件核心摘要

卡巴斯基深度剖析的 iOS 内存级间谍植入物 `TriangleDB`，经含恶意附件的 iMessage 零点击触发字体、内存映射与硬件特性组合漏洞链获取内核 root 权限，纯内存驻留（重启即失、默认 30 天自毁）并自动清除初始投递痕迹。

## 二、4 阶段端侧诱骗与交互行为链

- 1. iMessage 零点击投递：向目标设备发送含特制恶意附件的不可见 iMessage。
- 2. 多阶段漏洞链提权：无交互依次利用字体渲染、内核与硬件绕过漏洞获取 root 权限。
- 3. 纯内存驻留并清痕：在内存中部署 `TriangleDB` 并删除原始消息附件，避免磁盘落盘暴露。
- 4. 钥匙串与定位窃取：窃取 iOS 钥匙串凭据/证书、地理位置、进程列表并按需加载内存模块。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 植入物名称：`TriangleDB`；驻留特性：纯内存运行（重启丢失、默认 30 天自毁）。

## 四、一手权威报告逐字原话

> The implant, which we dubbed TriangleDB, is deployed after the attackers obtain root privileges on the target iOS device by exploiting a kernel vulnerability. It is deployed in memory, meaning that all traces of the implant are lost when the device gets rebooted.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 结合系统诊断日志（shutdown.log/网络流异常）检测零点击消息解析后的异常提权与未知域外连。

## 六、一手权威信源

- [Dissecting TriangleDB, a Triangulation spyware implant - Securelist](https://securelist.com/triangledb-triangulation-implant/110050/)
- [Operation Triangulation: iOS devices targeted with previously unknown malware - Securelist](https://securelist.com/operation-triangulation/109842/)
