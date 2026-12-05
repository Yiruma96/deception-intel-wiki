---
title: "[APT] MuddyWater TA450假微软紧急更新邮件诱提权运行PowerShell装RMM"
schema_version: "2.3"
entry_type: "APT"
hop: "Hop-51A"
category: "[ClickFix命令诱导] ClickFix Inducement"
is_apt: true
region: "中东/39+政企"
date: "2024-11"
ui_self_check: "受害者在仿冒微软邮件中，被“紧急安全更新”话术诱导以管理员权限打开 PowerShell 复制执行命令安装 Level RMM。"
tags:
  - "Hop-51A"
  - "APT"
  - "UI诱骗合标"
---

# [APT] MuddyWater TA450假微软紧急更新邮件诱提权运行PowerShell装RMM

## 0. §四.4 界面诱骗一句话自检
> 受害者在仿冒微软邮件中，被“紧急安全更新”话术诱导以管理员权限打开 PowerShell 复制执行命令安装 Level RMM。

## 1. 事件摘要与核心载体
Proofpoint 披露伊朗国家背景组织 MuddyWater（TA450）于 2024 年 11 月向中东金融与政务等 39 余家机构投递 ClickFix 邮件，诱骗员工先以管理员打开 PowerShell 再复制粘贴邮件正文命令安装合法 Level 远控。

## 2. 端侧交互行为链（4 阶段）
1. 收到高仿微软安全通告或紧急更新邮件 → 2. 按邮件图文指引以管理员权限启动 PowerShell → 3. 复制粘贴邮件内嵌单行安装命令 → 4. 静默部署合法 Level RMM 客户端接管终端。

## 3. 权威披露原话与界面诱骗信号
> persuading the target to first run PowerShell with administrator privileges, then copy and run a command contained in the email body

## 4. 3B Agent 端侧防御与检测要点
3B Agent 识别邮件/网页引导“管理员运行 PowerShell 粘贴命令”的 APT ClickFix 变体并阻断未审批 RMM 安装。

## 5. 权威一手信源
- [Proofpoint: State-Sponsored Actors Try ClickFix (MuddyWater)](https://www.proofpoint.com/us/blog/threat-insight/around-world-90-days-state-sponsored-actors-try-clickfix)
