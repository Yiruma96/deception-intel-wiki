---
title: "[事件] SocGholish（FakeUpdates）被入侵网站假浏览器更新JS脚本"
category: "ClickFix命令诱导"
hop: "Hop 23B"
active_period: "2023–2025"
region: "北美及全球网站访客"
target_os: "Windows"
schema_version: v2.1
status: verified
sources_count: 1
tags:
  - 事件档案
  - ClickFix命令诱导
  - "Hop 23B"
---

# [事件] SocGholish（FakeUpdates）被入侵网站假浏览器更新JS脚本

> **归属类别**：`[ClickFix命令诱导] ClickFix Command Lure` ｜ **活跃周期**：2023–2025 ｜ **主要波及地区**：北美及全球网站访客 ｜ **目标端侧**：Windows ｜ **关联组织/家族**：TA569 / SocGholish

## 一、事件核心摘要

Proofpoint 持续追踪的头部初始访问家族 SocGholish（FakeUpdates）大规模入侵合法中小网站并注入恶意 JS，向真实访客弹出高仿 Chrome/Edge/Firefox“浏览器版本过旧，请立即更新”全屏提示，诱导下载并双击 `AutoUpdater.js`。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 合法网站挂马过滤：入侵数千家正常网站，通过流量分发系统（TDS）过滤安全爬虫与沙箱。
- 2. 全屏假浏览器更新诱骗：向真实 Windows 访客渲染与当前浏览器 UI 高度匹配的紧急更新覆盖页。
- 3. 诱导双击 JS 脚本：下载名为 `Update.zip` 或 `AutoUpdater.js` 的脚本文件，用户双击后由 `wscript.exe` 执行。
- 4. 投递高危后续载荷：按受害企业价值分发 RansomHub/LockBit 勒索软件、AsyncRAT 或 NetSupport RAT。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 典型载荷名：`AutoUpdater.js`；攻击组织编号：TA569。

## 四、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- page-tagger: 识别非浏览器官方域弹出的全屏“Chrome/Edge Urgent Update”下载页面；HSDR: 拦截浏览器下载的 `.js` 文件双击执行。

## 五、一手权威信源

- [Part 1: SocGholish, a Very Real Threat From a Very Fake Update - Proofpoint](https://www.proofpoint.com/us/blog/threat-insight/part-1-socgholish-very-real-threat-very-fake-update)
