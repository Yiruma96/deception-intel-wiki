---
title: "[事件] 供应商邮箱入侵BEC篡改发票与收款账号截留企业货款案"
schema_version: "2.2"
hop: "Hop-36A"
category: "[金融欺诈] Financial Fraud"
is_apt: false
region: "全球/美国"
date: "2026-03"
tactics: ["Initial Access", "Impact"]
tags:
  - "Hop-36A"
  - "RealWorldCase"
---

# [事件] 供应商邮箱入侵BEC篡改发票与收款账号截留企业货款案

## 1. 事件摘要与核心载体
FBI 2025 IC3 年度报告显示商业邮件诈骗（BEC）全年报告损失高达 30.47 亿美元；Proofpoint 统计 98% 的组织在过去两年内至少有一家第三方供应商邮箱遭遇入侵。攻击者潜伏在真实供应商邮箱内监控报价与账期，在付款前夕切入原线程发送篡改后的“银行账户变更通知”截留大额货款。

## 2. 端侧交互行为链（4 阶段）
1. 通过钓鱼或凭证窃取入侵上游合法供应商的真实企业邮箱 → 2. 潜伏监控往来报价与结算邮件线程，精准掌握付款周期与财务联系人 → 3. 在即将付款节点接管原邮件线程，发送伪造的“收款银行账号变更通知”与篡改发票 → 4. 合作企业财务基于历史往来信任直接将大额货款汇入攻击者账户。

## 3. 权威披露原话与诱骗信号
> The rise of Vendor Email Compromise (VEC) represents a significant emerging threat. A vast majority (98%) of organizations have at least one third-party vendor that has experienced a breach in the last two years.

## 4. 3B Agent 端侧防御与检测要点
凡涉及供应商收款银行账号变更，必须强制通过历史留存电话进行带外人工双人复核，严禁仅凭邮件指令修改付款账户。

## 5. 权威一手信源
- [FBI 2025 IC3 Annual Report (PDF)](https://www.ic3.gov/AnnualReport/Reports/2025_IC3Report.pdf)
- [Proofpoint: Business Email Compromise & Vendor Email Compromise](https://www.proofpoint.com/us/threat-reference/business-email-compromise)
