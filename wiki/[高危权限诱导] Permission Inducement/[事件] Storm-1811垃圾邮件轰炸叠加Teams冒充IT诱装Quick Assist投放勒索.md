---
title: "[事件] Storm-1811垃圾邮件轰炸叠加Teams冒充IT诱装Quick Assist投放勒索"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-40B"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "欧美/全球企业"
date: "2025-01"
tactics: ["Initial Access", "Execution"]
tags:
  - "Hop-40B"
  - "RealWorldCase"
---

# [事件] Storm-1811垃圾邮件轰炸叠加Teams冒充IT诱装Quick Assist投放勒索

## 1. 事件摘要与核心载体
Sophos MDR（2025 年 1 月）与微软（2025 年 10 月）披露，关联 Black Basta 勒索软件的 Storm-1811 等团伙先用自动化脚本向员工邮箱轰炸数千封垃圾订阅邮件制造收件箱瘫痪，随即通过外部 Microsoft Teams 冒充“IT Help Desk”主动致电提出协助清理，诱骗打开原生 Quick Assist 或 AnyDesk 交出桌面控制权。

## 2. 端侧交互行为链（4 阶段）
1. 自动化订阅数千个邮件列表对目标员工收件箱发起垃圾邮件轰炸 → 2. 趁员工焦头烂额之际，经外部 Teams 致电冒充公司 IT 服务台主动“排障” → 3. 诱导按下快捷键打开 Windows 原生 Quick Assist 或安装 AnyDesk 交出桌面权限 → 4. 远程投递侧加载后门横向移动并部署勒索软件。

## 3. 权威披露原话与诱骗信号
> both follow versions of the same attack pattern: email bombing and fake tech support social engineering with the delivery of malware

## 4. 3B Agent 端侧防御与检测要点
在 Teams 中限制未知外部租户直连并显著高亮“外部来源”警示；遇到突然邮件轰炸紧跟外部自称 IT 要求开远程协助的 100% 为勒索前奏，直接挂断并报安全团队。

## 5. 权威一手信源
- [Sophos X-Ops: Email Bombing & Microsoft Teams Vishing Ransomware](https://www.sophos.com/en-us/blog/sophos-mdr-tracks-two-ransomware-campaigns-using-email-bombing-microsoft-teams-vishing)
- [Microsoft Security Blog: Disrupting Threats Targeting Microsoft Teams](https://www.microsoft.com/en-us/security/blog/2025/10/07/disrupting-threats-targeting-microsoft-teams/)
