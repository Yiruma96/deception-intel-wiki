---
title: "Eclectic Light macOS Ventura BTM 登录项与后台守护进程管理架构及持久化排查机制"
category: "[高危权限诱导] Permission Inducement"
track: "高危权限诱导"
platform: "macOS"
subtypes: ["M4"]
date: "2023-02-15"
source_vendor: "The Eclectic Light Company"
source_url: "https://eclecticlight.co/2023/02/15/controlling-login-and-background-items-in-ventura/"
hop: "Hop 241A-241B"
schema_version: "v2.3"
tags: ["高危权限诱导", "macOS", "M4", "Hop241"]
---

# Eclectic Light macOS Ventura BTM 登录项与后台守护进程管理架构及持久化排查机制

> **平台**：macOS ｜ **高危权限诱导子类**：`M4` ｜ **披露日期**：2023-02-15 ｜ **一手来源**：[Controlling Login and Background Items in Ventura - The Eclectic Light Company](https://eclecticlight.co/2023/02/15/controlling-login-and-background-items-in-ventura/)（The Eclectic Light Company）

## 1. §0 诱骗环节与行为序列

文章剖析了 macOS Ventura 起引入的新一代后台任务管理（Background Task Management, BTM）架构，将持久化项划分为用户可增删的 Login Items 与仅能开关的 Background Items（涵盖传统 LaunchAgents/LaunchDaemons）。由于系统设置 UI 仅暴露开关而不提供直接删除与完整路径审计，残留或恶意植入的后台项极易潜伏，必须借助 BTM 转储（btm dump）才能完整还原持久化来源并彻底清理。

- **典型诱饵与交互链**：恶意安装器或窃密器写入 LaunchAgents/LaunchDaemons 进入 BTM 列表 -> 借系统设置仅可开关不可删除的 UI 限制隐匿持久化。

## 2. 四层端侧防御与检测矩阵（SCHEMA v2.3）

| 防御层 | 检测/处置要点 |
| --- | --- |
| **SG（静态/安装前拦截）** | 在安装前扫描安装包内所有 .plist 启动项声明，识别指向隐藏目录（如 /tmp、~/Library 仿冒系统目录）的持久化配置。 |
| **HSDR（运行时行为检测与阻断）** | 持续订阅 macOS BTM（ES_EVENT_TYPE_NOTIFY_BTM_LAUNCH_ITEM_ADD）事件，实时阻断未签名或仿冒 Apple 命名空间的后台项注册。 |
| **page-tagger（界面/语义识别）** | 在系统弹出“后台项目已添加”通知时，辅助用户核验通知来源是否为预期安装的合法软件。 |
| **3B Agent（端侧智能体研判与提示）** | 定期解析本地 BTM 状态并与已安装应用清单交叉核对，自动标出孤儿化或高风险未知后台守护进程。 |

## 3. 一手参考来源

- [Controlling Login and Background Items in Ventura - The Eclectic Light Company](https://eclecticlight.co/2023/02/15/controlling-login-and-background-items-in-ventura/) — The Eclectic Light Company（2023-02-15）
