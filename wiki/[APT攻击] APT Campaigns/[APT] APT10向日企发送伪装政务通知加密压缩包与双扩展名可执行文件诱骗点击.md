---
title: "[APT] APT10向日企发送伪装政务通知加密压缩包与双扩展名可执行文件诱骗点击"
category: "[APT攻击] APT Campaigns"
prefix: "[APT]"
hop: "Hop-66B"
region: "日本 / 全球日企子公司"
date: "2022-10"
created: "2026-12-06"
tags:
  - "APT攻击"
  - "Hop-66B"
  - "端侧界面诱骗"
  - "APT"
---

# [APT] APT10向日企发送伪装政务通知加密压缩包与双扩展名可执行文件诱骗点击

## 0. §四.4 界面诱骗一句话自检

> 受害者在邮件客户端或解压后的文件夹界面中，被冒充日本政务提言、外交讲座或知名政要通知的日语标题与文档图标诱导，输入密码解压并双击自解压程序或双扩展名可执行文件。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-66B` ｜ **活跃地区**：日本 / 全球日企子公司 ｜ **时间**：`2022-10`
- **核心摘要**：APT10针对日本政务、媒体与跨国日企发送政策提言或政要主题钓鱼邮件，附带自解压SFX、双扩展名文档或宏附件，诱导双击运行并借DLL侧加载植入LODEINFO与ANEL后门。

## 2. 端侧用户诱导行为链（四步法）

1. 向日本政务机构及跨国日企发送含日语时政或人事通知的钓鱼邮件 → 2. 受害者下载加密压缩包并看到伪装文档图标的SFX或.doc.scr文件 → 3. 双击运行后同步展示日语诱饵文档以降低警觉 → 4. 后台释放合法白程序并侧加载恶意DLL，在内存中运行LODEINFO或ANEL后门

## 3. 一手通报与诱骗话术原话

> 自民党海洋総合戦略小委員会が政府に提言申し入れ — 添付ファイルをご確認ください。

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

禁止邮件附件传递自解压可执行文件与双扩展名程序，并在终端启用DLL侧加载异常行为检测。

## 5. 一手核验信源

1. [Kaspersky Securelist: APT10: Tracking down LODEINFO 2022, part I](https://securelist.com/apt10-tracking-down-lodeinfo-2022-part-i/107742/)
2. [Google Cloud / FireEye: APT10 Targets Japanese Corporations Using Updated TTPs](https://cloud.google.com/blog/topics/threat-intelligence/apt10-targeting-japanese-corporations-using-updated-ttps)
3. [Trend Micro: The Return of ANEL in the Recent Earth Kasha Spear-phishing Campaign](https://www.trendmicro.com/en_us/research/24/k/return-of-anel-in-the-recent-earth-kasha-spearphishing-campaign.html)
