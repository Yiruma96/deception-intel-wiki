---
title: "[事件] Venom Spider 借假求职简历下载页与伪装 LNK 诱导 HR 植入后门"
category: "[高危权限诱导] Permission Inducement"
prefix: "[事件]"
hop: "Hop-62B"
region: "North America / Global"
date: "2025-05"
created: "2026-12-06"
tags:
  - "高危权限诱导"
  - "Hop-62B"
  - "端侧界面诱骗"
---

# [事件] Venom Spider 借假求职简历下载页与伪装 LNK 诱导 HR 植入后门

## 0. §四.4 界面诱骗一句话自检

> 企业HR在假求职者发送的个人简历下载页勾选CAPTCHA下载ZIP后，在资源管理器中被伪装文档图标的LNK快捷方式诱导双击，内存中植入More_eggs后门。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-62B` ｜ **活跃地区**：North America / Global ｜ **时间**：`2025-05`
- **核心摘要**：Venom Spider 伪装求职者在 LinkedIn 与招聘平台联系企业 HR，发送指向个人简历网站的链接；页面要求勾选 CAPTCHA 后下载 ZIP 简历包，诱使招聘人员双击内含的伪装 LNK 快捷方式，进而植入 More_eggs 模块化后门。

## 2. 端侧用户诱导行为链（四步法）

1. 招聘平台私信发送伪造的求职者简历下载链接 → 2. 网页弹窗要求勾选 CAPTCHA 验证以获取简历 → 3. 下载解压 ZIP 并双击伪装为文档的 LNK 文件 → 4. 触发脚本链路在内存加载 More_eggs 持久后门

## 3. 一手通报与诱骗话术原话

> On the site, the visitor is required to check a CAPTCHA box before downloading the resume.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

HR 终端应强制显示完整文件扩展名并禁止直接执行来自外部压缩包的 LNK/WSC 文件，优先在云端沙箱预览求职简历。

## 5. 一手核验信源

1. [Venom Spider Uses Server-Side Polymorphism to Weave a Web Around Victims - Arctic Wolf](https://arcticwolf.com/resources/blog/venom-spider-uses-server-side-polymorphism-to-weave-a-web-around-victims/)
2. [Hackers Spearphish Corporate Hiring Managers with Poisoned Resumes, Infecting Them with the More_Eggs Malware - eSentire](https://www.esentire.com/blog/hackers-spearphish-corporate-hiring-managers-with-poisoned-resumes-infecting-them-with-the-more-eggs-malware)
