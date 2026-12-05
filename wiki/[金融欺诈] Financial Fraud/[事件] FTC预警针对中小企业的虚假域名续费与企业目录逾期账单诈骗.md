---
title: "[事件] FTC预警针对中小企业的虚假域名续费与企业目录逾期账单诈骗"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-43B"
category: "[金融欺诈] Financial Fraud"
is_apt: false
region: "美国/全球中小企业"
date: "2026-05"
tactics: ["Initial Access", "Impact"]
tags:
  - "Hop-43B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] FTC预警针对中小企业的虚假域名续费与企业目录逾期账单诈骗

## 1. 事件摘要与核心载体
FTC 2026 年 5 月发布中小企业防骗专项预警（关联 FBI IC3 2025 BEC 总损 30.47 亿美元）：骗子批量抓取公开域名 WHOIS 与企业注册信息，冒充域名注册商、商标机构或知名供应商寄送标红“Past Due（逾期）”的未订购虚假账单，诱导粗心财务直接付款或点击钓鱼链接。

## 2. 端侧交互行为链（4 阶段）
1. 自动化抓取公开企业工商、商标与域名注册到期信息 → 2. 伪造高度逼真的域名续费、企业目录收录或 SEO 服务“逾期催款单” → 3. 利用“Past Due”加急警示制造服务中断恐慌 → 4. 诱骗中小企业财务未经采购核对直接付款，或点击账单内钓鱼链接泄露内网凭证。

## 3. 权威披露原话与诱骗信号
> Adding to the confusion and urgency, some invoices arrive with a “past due” notice.

## 4. 3B Agent 端侧防御与检测要点
中小企业财务应建立严格的供应商白名单与采购单（PO）三单匹配审批流程，对任何未曾下单的“逾期域名/目录续费单”一律拒付。

## 5. 权威一手信源
- [FTC Consumer Alert: Small Business Fake Invoices (May 2026)](https://consumer.ftc.gov/consumer-alerts/2026/05/run-small-business-pay-your-bills-not-scammers)
- [FBI IC3: 2025 Internet Crime Report (PDF)](https://www.ic3.gov/AnnualReport/Reports/2025_IC3Report.pdf)
