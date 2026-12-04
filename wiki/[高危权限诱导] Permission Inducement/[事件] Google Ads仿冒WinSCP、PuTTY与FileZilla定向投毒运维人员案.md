---
title: "[事件] Google Ads仿冒WinSCP、PuTTY与FileZilla定向投毒运维人员案"
category: "高危权限诱导"
hop: "Hop 30B"
active_period: "2024-04 – 2024-05"
region: "北美及全球企业 IT 系统管理员"
target_os: "Windows"
schema_version: v2.2
status: verified
sources_count: 2
tags:
  - 事件档案
  - 高危权限诱导
  - "Hop 30B"
---

# [事件] Google Ads仿冒WinSCP、PuTTY与FileZilla定向投毒运维人员案

> **归属类别**：`[高危权限诱导] Permission Inducement` ｜ **活跃周期**：2024-04 – 2024-05 ｜ **主要波及地区**：北美及全球企业 IT 系统管理员 ｜ **目标端侧**：Windows ｜ **关联组织/家族**：Nitrogen 初始访问恶意广告团伙

## 一、事件核心摘要

Malwarebytes ThreatDown 与 Devolutions 披露：攻击者通过 Google 竞价广告与斗篷页面仿冒运维高频工具 WinSCP、PuTTY、FileZilla（形近域如 `puutty.org`、`wnscp.net`、`vvinscp.net`），诱导企业管理员运行捆绑 Nitrogen 初始访问木马的安装包，直接沦为内网勒索软件跳板。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 品牌词竞价+斗篷绕过审核：精准投放北美系统管理员搜索词广告，审查员见正常页、目标见假下载页。
- 2. 形近域名误导运维下载：管理员误入 `puutty.org`/`wnscp.net` 下载木马化 SSH/SFTP 客户端。
- 3. 借管理员高权限落地 Nitrogen：运行安装包后静默植入 Nitrogen 初始访问后门。
- 4. 窃取域凭据部署勒索软件：依托运维终端高权限横向渗透并移交勒索软件团伙。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 仿冒形近域：`puutty.org`、`wnscp.net`、`vvinscp.net`；载荷：Nitrogen 初始访问木马。

## 四、一手权威报告逐字原话

> Victims were tricked into running the Nitrogen malware, which threat actors use to gain initial access to private networks before stealing data and deploying ransomware.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- SG: 对运维工具（PuTTY/WinSCP/FileZilla/Notepad++）搜索广告跳转非官方域名的安装包下载强阻断。

## 六、一手权威信源

- [Malvertising: how fake ads target sysadmin tools - Devolutions](https://devolutions.net/blog/malvertising-how-fake-ads-target-sysadmin-tools/)
- [Ransomware attacks Windows administrators via Google Ads - Bkav](https://www.bkav.com/top-new/-/view-content/2040986/ransomware-virus-attacks-windows-administrators-by-taking-advantage-of-google-advertising)
