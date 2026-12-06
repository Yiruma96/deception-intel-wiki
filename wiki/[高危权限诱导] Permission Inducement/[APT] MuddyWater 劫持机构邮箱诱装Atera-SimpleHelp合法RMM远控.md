---
title: "[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控"
category: "高危权限诱导"
hop: "Hop 27B"
active_period: "2017–2025"
region: "以色列、沙特、土耳其、阿塞拜疆等中东政企关键设施"
target_os: "Windows"
actor_type: "APT"
schema_version: v2.2
status: verified
sources_count: 2
tags:
  - APT档案
  - 高危权限诱导
  - "Hop 27B"
---

# [APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控

> **归属类别**：`[高危权限诱导] Permission Inducement` ｜ **活跃周期**：2017–2025 ｜ **主要波及地区**：以色列、沙特、土耳其、阿塞拜疆等中东政企关键设施 ｜ **目标端侧**：Windows ｜ **关联组织/家族**：MuddyWater / Boggy Serpens（伊朗 MOIS）

## 一、事件核心摘要

Check Point（2024）与 Unit 42 披露伊朗 MOIS 旗下 MuddyWater 频繁利用先前攻陷的合法机构邮箱发送地域业务通知钓鱼邮件，绕过传统木马查杀，直接诱导收件人安装攻击者预配置的合法 RMM 工具（Atera Agent、ScreenConnect、SimpleHelp）或定制后门 BugSleep。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 借被控合法邮箱发信：使用已沦陷的真实机构邮箱发送区域/业务通知类鱼叉邮件。
- 2. 诱发下载安装程序：通过官方或合作方业务口吻引导点击链接或附件下载。
- 3. 落地合法 RMM 离地控机：诱导安装预绑定攻击者租户的 Atera Agent / ScreenConnect / SimpleHelp 或 BugSleep。
- 4. 长期隐蔽远控与文件传输：利用合法商用远控通道规避杀软拦截，实施持续命令执行与窃密。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 滥用合法 RMM：Atera Agent、ScreenConnect、SimpleHelp；定制后门：BugSleep。

## 四、一手权威报告逐字原话

> The threat actors consistently use phishing campaigns sent from compromised organizational email accounts. The phishing campaigns typically lead to the deployment of legitimate Remote Management Tools (RMM) such as Atera Agent and Screen Connect.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 拦截普通办公终端在非 IT 运维审批下由邮件链接安装 Atera/ScreenConnect/SimpleHelp 等商用 RMM 客户端。

## 六、一手权威信源

- [New BugSleep Backdoor Deployed in Recent MuddyWater Campaigns - Check Point Research](https://research.checkpoint.com/2024/new-bugsleep-backdoor-deployed-in-recent-muddywater-campaigns/)
- [Boggy Serpens Threat Assessment - Unit 42](https://unit42.paloaltonetworks.com/boggy-serpens-threat-assessment/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Windows_SimpleHelp_RMM_WordIcon_UNC_WSF_HTA_202604_b0caf70b|Windows 2026-04 SimpleHelp 合法 RMM 滥用 Document.hta（高仿 Word 图标加载动画 + UNC 远程执行 run.wsf 实样）]]（`b0caf70b59a8`，`Windows`，永久落盘验证）
