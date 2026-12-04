---
title: "[事件] Snowflake云数仓遭UNC5537利用窃密木马历史凭证批量入侵165家机构勒索"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-40B"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "全球/165+企业"
date: "2024-06"
tactics: ["Credential Access", "Exfiltration"]
tags:
  - "Hop-40B"
  - "RealWorldCase"
---

# [事件] Snowflake云数仓遭UNC5537利用窃密木马历史凭证批量入侵165家机构勒索

## 1. 事件摘要与核心载体
Mandiant 2024 年 6 月披露，威胁集群 UNC5537 聚合 2020 年以来 Vidar/Lumma/RedLine 窃密木马盗取的未轮换承包商与员工凭证（至少 79.7% 源自历史窃密日志），直连约 165 家未开启 MFA 且无 IP 白名单的 Snowflake 企业数仓租户大举窃取客户数据勒索。

## 2. 端侧交互行为链（4 阶段）
1. 从地下市场批量聚合历史窃密木马日志中的未轮换云数仓账号密码 → 2. 经商业 VPN 直连未启用 MFA 与网络白名单的 Snowflake 租户 → 3. 运行自研工具 `FROSTBITE` 枚举核心数据表结构 → 4. 打包导出海量客户数据至海外存储并向企业发起巨额勒索。

## 3. 权威披露原话与诱骗信号
> Mandiant identified that the majority of the credentials used by UNC5537 were available from historical infostealer infections, some of which dated as far back as 2020.

## 4. 3B Agent 端侧防御与检测要点
所有云数仓与 SaaS 账号必须强制全员启用 MFA 与网络出口 IP 白名单，并对承包商与离职/外包终端凭证建立定期强制轮换与暗网泄露监测。

## 5. 权威一手信源
- [Mandiant / Google Cloud: UNC5537 Targets Snowflake Customer Instances](https://cloud.google.com/blog/topics/threat-intelligence/unc5537-snowflake-data-theft-extortion)
