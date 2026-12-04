---
title: "[APT] SideWinder APT海事与核能主题文档远程模板注入投放StealerBot框架"
schema_version: "2.3"
entry_type: "APT"
hop: "Hop-38B"
category: "[APT攻击] APT Campaigns"
is_apt: true
region: "南亚/海事与核能"
date: "2025-03"
tactics: ["Initial Access", "Collection"]
tags:
  - "Hop-38B"
  - "APT"
---

# [APT] SideWinder APT海事与核能主题文档远程模板注入投放StealerBot框架

## 1. 事件摘要与核心载体
卡巴斯基 2024–2025 年披露 SideWinder APT 从传统南亚外交政务进一步扩张至海事港口与核能行业，投递高度定制的 Office 诱饵文档触发远程模板注入拉取恶意 RTF 漏洞文件，经 `mshta.exe` 落地多阶段加载器与 StealerBot 窃密框架。

## 2. 端侧交互行为链（4 阶段）
1. 向海事港口、核能或外交人员投递高度贴合业务的 Office 诱饵文档 → 2. 打开即触发远程模板注入下载并执行恶意 RTF 漏洞载荷 → 3. 调用系统 `mshta.exe` 拉取远端 HTA 与脚本加载器 → 4. 规避安全环境检测后部署 StealerBot 执行截屏、键盘记录与凭证窃取。

## 3. 权威披露原话与诱骗信号
> All the documents use the remote template injection technique to download an RTF file that is stored on a remote server controlled by the attacker.

## 4. 3B Agent 端侧防御与检测要点
阻断 Office 文档自动访问外部不可信域名的远程模板，并禁用或严格监控办公软件子进程调用 `mshta.exe` 的行为链。

## 5. 权威一手信源
- [Kaspersky Securelist: SideWinder Updates Toolset & Targets Nuclear Sector](https://securelist.com/sidewinder-apt-updates-its-toolset-and-targets-nuclear-sector/115847/)
- [Kaspersky Securelist: SideWinder Post-Exploitation Framework](https://securelist.com/sidewinder-apt/114089/)
