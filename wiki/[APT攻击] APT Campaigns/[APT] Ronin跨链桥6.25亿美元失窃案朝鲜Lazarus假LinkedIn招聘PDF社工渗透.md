---
title: "[APT] Ronin跨链桥6.25亿美元失窃案朝鲜Lazarus假LinkedIn招聘PDF社工渗透"
schema_version: "2.3"
entry_type: "APT"
hop: "Hop-46B"
category: "[APT攻击] APT Campaigns"
is_apt: true
region: "全球/Axie Infinity"
date: "2022-03"
tactics: ["Initial Access", "Impact"]
tags:
  - "Hop-46B"
  - "APT"
  - "UI诱骗合标"
---

# [APT] Ronin跨链桥6.25亿美元失窃案朝鲜Lazarus假LinkedIn招聘PDF社工渗透

## 1. 事件摘要与核心载体
FBI 与 Elliptic 归因朝鲜 Lazarus 制造了加密史上最大跨链桥失窃案（Ronin Network 失窃 17.36 万 ETH 与 2,550 万 USDC，约 5.4 亿–6.25 亿美元）：并非智能合约技术漏洞，而是通过 LinkedIn 虚假高薪招聘多轮面试后向核心工程师投递含间谍软件的 PDF 录用函，窃取 5/9 验证者私钥清空跨链桥。

## 2. 端侧交互行为链（4 阶段）
1. 在 LinkedIn 冒充知名企业招聘官联系 Ronin 核心工程师并安排多轮逼真面试 → 2. 发送伪装为高薪正式 Offer 的含间谍软件 PDF 文件诱骗在公司电脑打开 → 3. 借工程师终端权限横向窃取 5 个验证者节点私钥（达到 5/9 多签阈值） → 4. 直接从跨链桥转走逾 6 亿美元资产并经混币器洗钱。

## 3. 权威披露原话与诱骗信号
> all evidence points to this attack being socially engineered, rather than a technical flaw

## 4. 3B Agent 端侧防御与检测要点
验证者私钥签名机必须与日常办公/联网环境物理隔离，且严禁在核心运维终端打开任何外部求职文档。

## 5. 权威一手信源
- [Elliptic: $540M–$625M Stolen from Ronin Bridge (Lazarus)](https://www.elliptic.co/insights/540-million-stolen-from-the-ronin-defi-bridge/)
- [FBI Press Release: DPRK Responsible for Ronin Bridge Theft](https://www.fbi.gov/news/press-releases/fbi-identifies-cryptocurrency-funds-stolen-by-dprk)
