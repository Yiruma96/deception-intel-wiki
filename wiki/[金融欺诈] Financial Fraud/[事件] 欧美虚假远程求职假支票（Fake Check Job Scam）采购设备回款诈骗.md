---
title: "[事件] 欧美虚假远程求职假支票（Fake Check Job Scam）采购设备回款诈骗"
category: "金融欺诈"
hop: "Hop 26A"
active_period: "2024–2026"
region: "美国为主"
target_os: "招聘网站 / 纯文字聊天面试 / 纸质或 PDF 假支票 / 手机存票"
schema_version: v2.1
status: verified
sources_count: 2
tags:
  - 事件档案
  - 金融欺诈
  - "Hop 26A"
---

# [事件] 欧美虚假远程求职假支票（Fake Check Job Scam）采购设备回款诈骗

> **归属类别**：`[金融欺诈] Financial Fraud` ｜ **活跃周期**：2024–2026 ｜ **主要波及地区**：美国为主 ｜ **目标端侧**：招聘网站 / 纯文字聊天面试 / 纸质或 PDF 假支票 / 手机存票 ｜ **关联组织/家族**：假远程招聘与超额假支票诈骗团伙

## 一、事件核心摘要

FTC 2025 年 6 月预警与 FBI IC3 2025 年报告显示，全美求职诈骗达 24,688 起、支票/信用卡欺诈损失 $2.826 亿；骗子通过纯文字面试秒发 Offer，寄出超额假支票诱导受害人存入后向“假供应商”转款买办公设备，待数周后支票跳票由受害人承担全额亏损。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 低门槛高薪远程岗秒录：经招聘站或短信冷启动，仅靠纯文字聊天面试即发出高薪居家办公录用信。
- 2. 寄发超额假支票：以“采购办公电脑与专用软件”为名邮寄纸质假支票或邮件发送 PDF 电子支票。
- 3. 利用银行释放时间差催转：在银行暂行释放可用余额后，催促受害人用支付 App/电汇向指定“供应商”汇出设备款。
- 4. 支票退票受害人背债：数日至数周后银行查明假支票并全额扣回资金，受害人实损本金与透支罚金。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- FBI IC3 2025 数据：Employment 24,688 起；Credit Card/Check Fraud $282,670,235；Overpayment $22,898,075。

## 四、一手权威报告逐字原话

> No honest potential employer will ever send you a check and then tell you to send on part of the money, or to buy gift cards with it.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- 3B Agent: 识别远程求职对话中“雇主发支票让你存卡后再转给指定供应商买设备”经典假支票诈骗。

## 六、一手权威信源

- [FTC Consumer Alert: How to avoid work-from-home job scams (2025-06-24)](https://consumer.ftc.gov/consumer-alerts/2025/06/how-avoid-work-home-job-scams)
- [FTC Fake Check Scams Hub](https://consumer.ftc.gov/fake-check-scams)
