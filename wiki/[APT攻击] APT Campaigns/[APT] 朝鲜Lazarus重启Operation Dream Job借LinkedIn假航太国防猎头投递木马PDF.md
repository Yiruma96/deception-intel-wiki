---
title: "[APT] 朝鲜Lazarus重启Operation Dream Job借LinkedIn假航太国防猎头投递木马PDF"
schema_version: "2.3"
entry_type: "APT"
hop: "Hop-45A"
category: "[APT攻击] APT Campaigns"
is_apt: true
region: "欧洲/印度/航太国防"
date: "2026-08"
tactics: ["Initial Access", "Privilege Escalation"]
tags:
  - "Hop-45A"
  - "APT"
  - "UI诱骗合标"
---

# [APT] 朝鲜Lazarus重启Operation Dream Job借LinkedIn假航太国防猎头投递木马PDF

## 1. 事件摘要与核心载体
Check Point 与 Unit 42 披露朝鲜 Lazarus 持续演进“梦想工作行动（Operation Dream Job）”，在 LinkedIn 冒充知名航太与国防企业猎头精准联系核心工程师，通过多轮寒暄建信后投递带毒职位描述 PDF 或木马化 PDF 阅读器，结合 DLL 侧载与零日提权绕过 EDR 长期窃密。

## 2. 端侧交互行为链（4 阶段）
1. 在 LinkedIn 冒充国际顶级航太/防务公司招聘官向目标工程师抛出高薪诱饵 → 2. 经过多轮专业沟通建立深度信任后发送加密职位描述 PDF 或定制阅读器 → 3. 打开后触发 DLL 侧载与本地零日漏洞提权绕过安全防护 → 4. 在涉密研发终端长期驻留窃取核心图纸与技术机密。

## 3. 权威披露原话与诱骗信号
> Victims are lured through fake recruiter messages and tricked into opening a malicious PDF or installing a trojanized PDF viewer

## 4. 3B Agent 端侧防御与检测要点
涉密与航太研发人员严禁在工作电脑登录外部求职社交平台或打开猎头发来的压缩包/专用阅读器；端侧监控 PDF 阅读器异常侧载未签名 DLL。

## 5. 权威一手信源
- [Check Point: Fake Job Offers Deliver Zero-Day Exploit (Dream Job)](https://blog.checkpoint.com/research/state-sponsored-hackers-use-fake-job-offers-to-deliver-new-zero-day-exploit/)
- [Unit 42: North Korea Campaigns Targeting Job Hunters](https://unit42.paloaltonetworks.com/two-campaigns-by-north-korea-bad-actors-target-job-hunters/)
