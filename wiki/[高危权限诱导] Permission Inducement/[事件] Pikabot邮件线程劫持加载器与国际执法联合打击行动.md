---
title: "[事件] Pikabot邮件线程劫持加载器与国际执法联合打击行动"
schema_version: "2.2"
hop: "Hop-33B"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "全球/欧美"
date: "2024-05"
tactics: ["Initial Access", "Command and Control"]
tags:
  - "Hop-33B"
  - "RealWorldCase"
---

# [事件] Pikabot邮件线程劫持加载器与国际执法联合打击行动

## 1. 事件摘要与核心载体
TA577 等初始访问代理团伙利用邮件线程劫持向企业员工回复伪造发票或报价链接投放 Pikabot 加载器，为勒索软件铺路；2024 年 5 月国际联合“终局行动（Operation Endgame）”查封其大量基础设施实现重创。

## 2. 端侧交互行为链（4 阶段）
1. 利用先前失窃的企业邮件上下文发起高度逼真的会话劫持回复 → 2. 诱导收件人点击附带链接下载伪装财务单据的压缩包或脚本 → 3. 运行后在端侧静默解包加载 Pikabot 核心模块 → 4. 建立加密回连并下发远控或勒索软件二阶段载荷。

## 3. 权威披露原话与诱骗信号
> 未在公开摘要中披露逐字邮件回复原文（依托真实历史邮件主题插入伪造附件链接）。

## 4. 3B Agent 端侧防御与检测要点
对异常回复历史线程且突然引导外部下载压缩包/脚本的邮件保持警惕；端侧默认禁用脚本类文件双击直接执行。

## 5. 权威一手信源
- [Proofpoint: Major Botnets Disrupted in Operation Endgame](https://www.proofpoint.com/us/blog/threat-insight/major-botnets-disrupted-global-law-enforcement-takedown)
- [Sekoia: Pikabot Deep Secrets and Operations](https://www.sekoia.com/blog/pikabot-a-guide-to-its-deep-secrets-and-operations)
