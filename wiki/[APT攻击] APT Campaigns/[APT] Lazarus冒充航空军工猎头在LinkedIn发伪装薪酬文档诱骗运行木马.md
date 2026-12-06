---
title: "[APT] Lazarus冒充航空军工猎头在LinkedIn发伪装薪酬文档诱骗运行木马"
category: "[APT攻击] APT Campaigns"
prefix: "[APT]"
hop: "Hop-66B"
region: "欧洲 / 中东 / 全球航空军工"
date: "2020-06"
created: "2026-12-06"
tags:
  - "APT攻击"
  - "Hop-66B"
  - "端侧界面诱骗"
  - "APT"
---

# [APT] Lazarus冒充航空军工猎头在LinkedIn发伪装薪酬文档诱骗运行木马

## 0. §四.4 界面诱骗一句话自检

> 受害者在LinkedIn私信与本地文件解压界面中，被冒充欧美知名防务航空企业猎头的高薪职位与薪酬方案话术诱导，下载并双击运行伪装职位说明文档或阅读器的恶意程序。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-66B` ｜ **活跃地区**：欧洲 / 中东 / 全球航空军工 ｜ **时间**：`2020-06`
- **核心摘要**：Lazarus在Operation In(ter)ception行动中于LinkedIn冒充国防航空猎头，以高薪职位与薪酬方案为饵发送伪装文档及工具压缩包，诱骗双击运行后门窃取企业机密。

## 2. 端侧用户诱导行为链（四步法）

1. 在LinkedIn伪造欧美知名防务航空企业HR账号私信接触目标工程师 → 2. 经多轮专业沟通建立信任后发送含“薪酬方案/职位说明”的加密压缩包或链接 → 3. 受害者在工作电脑解压并双击伪装文档或阅读器程序查看详情 → 4. 触发Inception等定制后门持久化驻留，窃取防务技术资料与企业财务信息

## 3. 一手通报与诱骗话术原话

> We have an exciting senior aerospace position for you — please open the attached salary and job details file.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

严禁在企业涉密或办公终端打开来自社交求职渠道的未知压缩包与可执行阅读器，所有求职附件应在隔离沙箱审阅。

## 5. 一手核验信源

1. [ESET WeLiveSecurity: Operation In(ter)ception: Aerospace and military companies in the crosshairs of cyberspies](https://www.welivesecurity.com/2020/06/17/operation-interception-aerospace-military-companies-cyberspies/)
