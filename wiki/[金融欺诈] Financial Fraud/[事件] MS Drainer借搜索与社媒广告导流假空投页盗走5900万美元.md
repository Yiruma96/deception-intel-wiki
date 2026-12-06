---
title: "[事件] MS Drainer借搜索与社媒广告导流假空投页盗走5900万美元"
category: "[金融欺诈] Financial Fraud"
prefix: "[事件]"
hop: "Hop-61B"
region: "全球"
date: "2023-12"
created: "2026-12-06"
tags:
  - "金融欺诈"
  - "Hop-61B"
  - "端侧界面诱骗"
---

# [事件] MS Drainer借搜索与社媒广告导流假空投页盗走5900万美元

## 0. §四.4 界面诱骗一句话自检

> 受害者经Google与X赞助广告进入高仿DeFi协议与假空投前端界面，被空投申领提示诱导连接钱包并在签名弹窗中授权资产清扫，累计被盗5900万美元。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-61B` ｜ **活跃地区**：全球 ｜ **时间**：`2023-12`
- **核心摘要**：MS Drainer通过Google搜索广告与X平台广告劫持DeFi品牌关键词，利用跳转欺骗将用户导流至近万个假空投及协议克隆前端，在签名弹窗诱导授权，9个月内盗走6.3万名用户5900万美元。

## 2. 端侧用户诱导行为链（四步法）

1. 攻击者在Google与X投放仿冒Zapper、Lido等DeFi关键词的恶意广告 → 2. 利用地域定向与跳转欺骗绕过审核将访客导入假空投前端 → 3. 假页面诱导连接钱包并弹出资产清扫签名窗 → 4. 受害者确认后钱包资产被自动划转

## 3. 一手通报与诱骗话术原话

> MS Drainer in particular has stolen $59m from 63,210 victims over the past nine months.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧安全策略应标记搜索引擎赞助广告与社媒推广落地页的域名异常，对首次交互的DeFi克隆站执行强警告拦截。

## 5. 一手核验信源

1. [Crypto Drainer Steals $59m Via Google and X Ads - Infosecurity Magazine](https://www.infosecurity-magazine.com/news/crypto-drainer-steals-59m-google-x/)
2. [Malicious ads enable crypto drainer theft of $59M - SC Media](https://www.scworld.com/brief/malicious-ads-enable-crypto-drainer-theft-of-59m)
