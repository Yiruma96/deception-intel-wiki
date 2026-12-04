---
title: "[APT] 朝鲜远程IT员工笔记本农场冒用美国公民身份渗透三百余企业创收千七百万"
schema_version: "2.3"
entry_type: "APT"
hop: "Hop-40A"
category: "[APT攻击] APT Campaigns"
is_apt: true
region: "美国/300+企业"
date: "2025-07"
tactics: ["Initial Access", "Persistence"]
tags:
  - "Hop-40A"
  - "APT"
---

# [APT] 朝鲜远程IT员工笔记本农场冒用美国公民身份渗透三百余企业创收千七百万

## 1. 事件摘要与核心载体
美国司法部 2025 年 7 月与 2026 年 10 月连续重拳查处朝鲜远程 IT 员工欺诈网络：主谋 Christina Chapman 运营“笔记本农场”盗用 68 名美国公民身份渗透 309 家美企与 2 家跨国公司非法创收超 1,700 万美元并获刑 102 个月。攻击者借 AI 优化简历与硬件 KVM 远程伪装本土办公，直接危及企业源码与内网安全。

## 2. 端侧交互行为链（4 阶段）
1. 结合被盗美国公民身份与 AI 生成简历投递远程软件开发岗位 → 2. 通过线上面试拿到录用，要求企业将配发办公笔记本寄往美国境内协助者地址 → 3. 协助者在“笔记本农场”开机并接入硬件 KVM 或远控软件供境外人员远程登录内网 → 4. 薪资经洗钱通道汇往朝鲜，同时企业内网与代码库持续暴露风险。

## 3. 权威披露原话与诱骗信号
> Christina Chapman perpetrated a years' long scheme that resulted in millions of dollars raised for the DPRK regime, exploited more than 300 American companies and government agencies, and stole dozens of identities of American citizens,

## 4. 3B Agent 端侧防御与检测要点
远程招聘必须强化现场/活体身份证件核验与设备邮寄地址交叉审计，端侧 EDR 重点检测企业配发笔记本接入非授权硬件 KVM 与异常远程桌面软件的行为。

## 5. 权威一手信源
- [U.S. DOJ: Arizona Woman Sentenced for $17M DPRK IT Worker Scheme](https://www.justice.gov/opa/pr/arizona-woman-sentenced-17m-information-technology-worker-fraud-scheme-generated-revenue)
- [U.S. DOJ: Coordinated Actions Against DPRK Remote IT Workers](https://www.justice.gov/opa/pr/justice-department-announces-coordinated-actions-combat-north-korean-remote-it-worker)
