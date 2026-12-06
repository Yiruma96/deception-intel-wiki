---
title: "[APT] APT28 XAgent macOS跨平台间谍木马窃取Firefox密码与TCC监控"
category: APT攻击
tags: [APT攻击, APT28, XAgent, macOS间谍木马, TCC, Firefox密码窃取, 辅助功能]
created: 2026-12-06
updated: 2026-12-06
---

# [APT] APT28 XAgent macOS跨平台间谍木马窃取Firefox密码与TCC监控

## 1. 威胁背景与活动脉络
XAgent（又称 Sofacy / Komplex 二阶段载荷）是俄罗斯军事情报背景组织 **APT28（Fancy Bear）** 针对 macOS 终端打造的模块化间谍框架，常由 Komplex 伪装 PDF 应用包投递落地，具备静默截屏、辅助功能窗口枚举、TCC 权限探测、Firefox 密码库定向抽取与系统备份文件回传能力。

## 2. 端侧检测切入点
- **SG 静态能力图谱**：未签名 Mach-O 同时链接 `ApplicationServices`、`Carbon`、`AppKit` 并含 `TCC.db`、`AXUIElement`、`AuthorizationExecuteWithPrivileges` 及 `moz_logins` 密码 SQL 查询语句与仿冒苹果 C2 域名（`apple-iclods[.]org` 等）。
- **HSDR 运行时拦截**：捕获非浏览器进程读取 Firefox 凭据库、探测 TCC 数据库及创建截屏/事件监听会话。

### 实测在野样本逆向剖析（直接挂载）
- [[[sample] APT_APT28_XAgent_2a854997]] — 真实 Objective-See `Xagent.zip` 实测 APT28 macOS 间谍木马（`2a854997a44f`，116 KB），一次命中六大高危能力面：辅助功能 API、TCC 数据库探测、提权接口、截屏/击键监听、直查 `moz_logins` 窃取 Firefox 密码，并以 `apple-iclods[.]org` 等仿冒苹果域名隐蔽回传。
