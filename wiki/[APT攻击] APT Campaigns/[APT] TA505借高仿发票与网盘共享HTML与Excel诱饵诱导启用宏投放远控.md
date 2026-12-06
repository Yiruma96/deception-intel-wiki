---
title: "[APT] TA505借高仿发票与网盘共享HTML与Excel诱饵诱导启用宏投放远控"
category: "[APT攻击] APT Campaigns"
prefix: "[APT]"
hop: "Hop-66B"
region: "欧洲 / 韩国 / 全球企业"
date: "2021-10"
created: "2026-12-06"
tags:
  - "APT攻击"
  - "Hop-66B"
  - "端侧界面诱骗"
  - "APT"
---

# [APT] TA505借高仿发票与网盘共享HTML与Excel诱饵诱导启用宏投放远控

## 0. §四.4 界面诱骗一句话自检

> 受害者在仿冒OneDrive文件共享页或财务发票主题Excel文档界面中，被微软官方徽标与文档解密提示诱导，下载并点击黄色宏横幅“启用内容”或运行ISO内快捷方式植入远控。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-66B` ｜ **活跃地区**：欧洲 / 韩国 / 全球企业 ｜ **时间**：`2021-10`
- **核心摘要**：TA505向企业发送仿冒财务发票与OneDrive共享邮件，通过HTML页或Excel附件以微软徽标界面诱导点击“启用内容”，下载MSI安装包植入FlawedAmmyy与ServHelper远控。

## 2. 端侧用户诱导行为链（四步法）

1. 向金融与制造企业群发冒充财务发票、机票确认或OneDrive共享的邮件 → 2. 受害者点击HTML跳转页下载Excel或挂载ISO压缩镜像 → 3. 受微软徽标界面诱导点击“启用内容”运行宏或双击ISO内LNK文件 → 4. 自动拉取MSI安装包释放FlawedAmmyy、ServHelper或FlawedGrace远控

## 3. 一手通报与诱骗话术原话

> A shared invoice document is ready for your review — open in Excel and Enable Content to view.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

在邮件网关隔离外部HTML与ISO附件，并在企业终端全面阻止Office宏调用脚本引擎下载MSI安装包。

## 5. 一手核验信源

1. [Trend Micro: TA505: Variety in Use of ServHelper and FlawedAmmyy](https://www.trendmicro.com/en/research/19/h/ta505-at-it-again-variety-is-the-spice-of-servhelper-and-flawedammyy.html)
2. [Proofpoint: Whatta TA: TA505 Ramps Up Activity, Delivers New FlawedGrace Variant](https://www.proofpoint.com/us/blog/threat-insight/whatta-ta-ta505-ramps-activity-delivers-new-flawedgrace-variant)
