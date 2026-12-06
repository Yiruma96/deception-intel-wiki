---
title: "[APT] Mustang Panda（Earth Preta）外交公文ZIP与白加黑DLL侧载PlugX"
category: "APT攻击"
hop: "Hop 27A"
active_period: "2021–2025"
region: "东南亚、中国台湾及全球外交与政府机构"
target_os: "Windows"
actor_type: "APT"
incubation_mechanism: "长周期养号与定向武器化载体"
schema_version: v2.2
status: verified
sources_count: 3
tags:
  - APT档案
  - APT攻击
  - "Hop 27A"
---

# [APT] Mustang Panda（Earth Preta）外交公文ZIP与白加黑DLL侧载PlugX

> **归属类别**：`[APT攻击] APT Campaigns`（候选孵化手法：长周期养号与定向武器化载体） ｜ **活跃周期**：2021–2025 ｜ **主要波及地区**：东南亚、中国台湾及全球外交与政府机构 ｜ **目标端侧**：Windows ｜ **关联组织/家族**：Mustang Panda / Earth Preta / Stately Taurus

## 一、事件核心摘要

Trend Micro（2025）与 Unit 42 追踪显示 Mustang Panda 持续以涉外/政府公文压缩包（经鱼叉邮件或 Google Drive 投递）为饵，将合法签名程序（如 `PwmTower.exe`、`GUP.exe`、`BDReinit.exe`）与恶意 DLL 捆绑实施白加黑侧载，前台弹出正常 PDF 掩护、后台持久化 PlugX / TONESHELL / ShadowPad。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 涉政外交公文投递：发送外交/政府主题鱼叉邮件附 ZIP/RAR 或 Google Drive 链接。
- 2. 伪装文档诱导运行：解压后诱导双击伪装成文档的合法签名宿主程序，同步打开正常 PDF 转移视线。
- 3. 白加黑 DLL 侧载激活：合法进程加载同目录恶意 DLL，遇特定杀软则结合系统工具隐藏注入。
- 4. 长期持久化窃密：部署 PlugX / TONESHELL / ShadowPad 打包外传政府敏感文件。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 滥用合法宿主：`PwmTower.exe`、`GUP.exe`、`BDReinit.exe`；载荷：PlugX、TONESHELL、ShadowPad。

## 四、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 拦截从压缩包解压目录运行的第三方签名 EXE 加载同目录无签名 DLL。

## 五、一手权威信源

- [Earth Preta Updated Stealthy Strategies - Trend Micro](https://www.trendmicro.com/zh_hk/research/23/c/earth-preta-updated-stealthy-strategies.html)
- [Earth Preta Mixes Legitimate and Malicious Components to Sidestep Detection - Trend Micro (2025)](https://www.trendmicro.com/ja_jp/research/25/c/earth-preta-mixes-legitimate-and-malicious-components-to-sidestep-detection.html)
- [Cyberespionage Attacks Against Southeast Asian Government Linked to Stately Taurus - Unit 42](https://unit42.paloaltonetworks.com/stately-taurus-attacks-se-asian-government/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] APT_MustangPanda_202606_AnkaraSummit_AliceRufo_ZipOffset_LNK_2e879dd6|Mustang Panda APT 2026-06 安卡拉峰会简报诱饵 LNK（跨目录反搜父 ZIP 偏移 1029 字节切片提取实样）]]（`2e879dd65f29`，`Windows`，永久落盘验证）
