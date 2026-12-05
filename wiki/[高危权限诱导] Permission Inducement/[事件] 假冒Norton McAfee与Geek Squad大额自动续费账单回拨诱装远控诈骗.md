---
title: "[事件] 假冒Norton McAfee与Geek Squad大额自动续费账单回拨诱装远控诈骗"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-43B"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "美国/全球"
date: "2026-03"
tactics: ["Initial Access", "Execution"]
tags:
  - "Hop-43B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] 假冒Norton McAfee与Geek Squad大额自动续费账单回拨诱装远控诈骗

## 1. 事件摘要与核心载体
FBI IC3 2025 年报显示技术与客服支持类诈骗年损高达 **21.35 亿美元**，其中经典手法为群发冒充 Geek Squad、McAfee 或 Norton 的 $300–$600 自动续费假账单，催促 24 小时内回拨取消，电话中诱装远控软件并篡改网页 HTML 谎称“多退了钱”逼迫购礼品卡退差价。

## 2. 端侧交互行为链（4 阶段）
1. 群发高仿知名杀毒或科技支持品牌的高额自动续费扣款账单邮件/短信 → 2. 标注 24 小时内扣款制造恐慌，诱导受害者主动回拨账单上的假客服电话 → 3. 假客服引导安装远控软件进入网银，篡改页面代码制造“误多退数千美元”假象 → 4. 威逼受害者购买礼品卡或电汇“退还差价”。

## 3. 权威披露原话与诱骗信号
> If you call, the scammers ask for remote access to your computer.

## 4. 3B Agent 端侧防御与检测要点
收到陌生软件自动续费邮件先核对真实银行账单，绝不拨打邮件内电话或向陌生客服开放电脑远程控制权。

## 5. 权威一手信源
- [FTC Consumer Advice: How to Spot & Avoid Tech Support Scams](https://consumer.ftc.gov/articles/how-spot-avoid-and-report-tech-support-scams)
- [FBI IC3: 2025 Internet Crime Report (PDF)](https://www.ic3.gov/AnnualReport/Reports/2025_IC3Report.pdf)
