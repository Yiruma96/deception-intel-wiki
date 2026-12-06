---
title: "[APT] ScarCruft冒充官员记者投递伪装Word图标LNK诱导双击窃密"
category: "[APT攻击] APT Campaigns"
prefix: "[APT]"
hop: "Hop-62A"
region: "韩国/涉朝记者与外交研究机构"
date: "2022-04"
created: "2026-12-06"
tags:
  - "APT攻击"
  - "Hop-62A"
  - "端侧界面诱骗"
  - "APT"
---

# [APT] ScarCruft冒充官员记者投递伪装Word图标LNK诱导双击窃密

## 0. §四.4 界面诱骗一句话自检

> 涉朝记者从高仿新闻站下载解压ZIP后，在资源管理器中被带有Microsoft Word图标与文档备注的巨型LNK快捷方式诱导双击，释放诱饵文档并植入Goldbackdoor。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-62A` ｜ **活跃地区**：韩国/涉朝记者与外交研究机构 ｜ **时间**：`2022-04`
- **核心摘要**：ScarCruft（APT37）盗用前情报官员邮箱向涉朝记者发送高仿新闻网站下载链接，诱导解压获取伪装成Microsoft Word图标与文档备注的LNK快捷方式，用户双击后释放诱饵文档并植入Goldbackdoor后门。

## 2. 端侧用户诱导行为链（四步法）

1. 冒充前官员发送涉朝稿件修改邮件与仿冒新闻站链接 → 2. 受害者下载解压ZIP看到伪装Word图标的LNK文件 → 3. 双击快捷方式后弹出正常诱饵文档掩盖异常 → 4. 后台静默部署Goldbackdoor并借云盘回传敏感文件

## 3. 一手通报与诱骗话术原话

> The attackers masqueraded this shortcut as a document, using both the icon for Microsoft Word and adding comments similar to a Word document.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧文件系统应强制显示真实文件扩展名，对压缩包内图标与实际可执行属性不符的异常LNK快捷方式实施双击前强拦截。

## 5. 一手核验信源

1. [The Hacker News (citing Stairwell): North Korean Hackers Target Journalists with GOLDBACKDOOR Malware](https://thehackernews.com/2022/04/north-korean-hackers-target-journalists.html)
2. [Check Point Research: Chain Reaction: ROKRAT's Missing Link](https://research.checkpoint.com/2023/chain-reaction-rokrats-missing-link/)
