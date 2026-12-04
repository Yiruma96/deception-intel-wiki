---
title: "[事件] 欧美房产交割过户电汇劫持（Real Estate Wire Fraud / BEC）"
category: "金融欺诈"
hop: "Hop 26A"
active_period: "2024–2025"
region: "美国及全球（IC3 累计 BEC 损失 $554.99 亿）"
target_os: "企业邮箱 / PDF 汇款指令 / 银行电汇"
schema_version: v2.1
status: verified
sources_count: 2
tags:
  - 事件档案
  - 金融欺诈
  - "Hop 26A"
---

# [事件] 欧美房产交割过户电汇劫持（Real Estate Wire Fraud / BEC）

> **归属类别**：`[金融欺诈] Financial Fraud` ｜ **活跃周期**：2024–2025 ｜ **主要波及地区**：美国及全球（IC3 累计 BEC 损失 $554.99 亿） ｜ **目标端侧**：企业邮箱 / PDF 汇款指令 / 银行电汇 ｜ **关联组织/家族**：跨国 BEC 与房产交割电汇劫持团伙

## 一、事件核心摘要

FBI IC3 2025 年度报告录得全美 BEC 投诉 24,768 起、损失 $30.466 亿美元，其中房地产交割电汇欺诈（Real Estate）12,368 起、损失 $2.751 亿美元（同比暴增约 58%）；攻击者入侵托管行或产权公司邮箱，在过户前夕篡改电汇收款账号截走全额房款。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 入侵交割参与方邮箱潜伏：借钓鱼或窃密木马控制房产经纪、律所或托管行邮箱并静默监控交易进度。
- 2. 临近过户日发送变更指令：使用被控邮箱或形近域名发送“托管账户紧急变更”邮件及伪造 PDF 电汇单。
- 3. 催促买家加急发起电汇：以错过交割截止日将违约为由，施压买家按新账号发起不可逆银行电汇。
- 4. 骡子账户拆分洗白：资金入账后迅速跨境拆分或经加密货币交易所洗白。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- FBI IC3 2025 统计：BEC 总损失 $3,046,598,558；Real Estate 专项 12,368 起、损失 $275,110,419。

## 四、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- 3B Agent: 检测涉及房产过户/大额付款邮件中出现“临时变更银行电汇账号”指令时，强制提示通过独立渠道电话回拨核实。

## 五、一手权威信源

- [FBI IC3 2025 Annual Report (PDF)](https://www.ic3.gov/AnnualReport/Reports/2025_IC3Report.pdf)
- [FBI IC3 PSA240911: Business Email Compromise: The $55 Billion Scam](https://www.ic3.gov/PSA/2024/PSA240911)
