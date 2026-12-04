---
title: "[事件] SpinOk 伪装小游戏SDK潜伏101款Play应用剪贴板窃密木马"
category: "高危权限诱导"
hop: "Hop 23A"
active_period: "2023–2024"
region: "全球（累计 4.21 亿次安装）"
target_os: "Android"
schema_version: v2.1
status: verified
sources_count: 1
tags:
  - 事件档案
  - 高危权限诱导
  - "Hop 23A"
---

# [事件] SpinOk 伪装小游戏SDK潜伏101款Play应用剪贴板窃密木马

> **归属类别**：`[高危权限诱导] Permission Inducement` ｜ **活跃周期**：2023–2024 ｜ **主要波及地区**：全球（累计 4.21 亿次安装） ｜ **目标端侧**：Android ｜ **关联组织/家族**：SpinOk 恶意广告 SDK 供应链

## 一、事件核心摘要

Dr.Web 披露伪装成合法营销抽奖小游戏 SDK 的间谍模块 `SpinOk`（`com.spin.ok.gp`），潜伏于 101 款上架 Google Play 的热门应用中（总安装量超 4.21 亿次），在后台静默读取与篡改系统剪贴板并窃取本地文件。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 供应链嵌入合法应用：向开发者提供带每日抽奖/小游戏变现功能的商业 SDK，随 101 款正常应用上架商店。
- 2. 传感器反沙箱校验：启动后检测陀螺仪、磁力计与模拟器特征，规避安全分析环境。
- 3. 后台窃取本地文件：连接 C2 获取指令，遍历并上传指定目录中的图片、文档等敏感文件。
- 4. 剪贴板监听与劫持：持续监控系统剪贴板，窃取密码或将加密货币钱包地址替换为攻击者地址。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 典型标识：`com.spin.ok.gp`；波及规模：101 款 Google Play 应用，累计安装超 4.21 亿次。

## 四、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 对后台非聚焦状态高频访问 `ClipboardManager` 与枚举外部存储文件的第三方 SDK 发出告警。

## 五、一手权威信源

- [Dr.Web Discovers SpinOk Spyware Module in 101 Google Play Apps (421M+ Installs)](https://news.drweb.com/show/?i=14705)
