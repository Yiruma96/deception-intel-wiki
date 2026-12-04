---
title: "[事件] 假冒免费在线PDF转换与合并网站窃密投毒（FBI Denver 2025预警）"
category: "高危权限诱导"
hop: "Hop 22A"
active_period: "2025-03"
region: "美国及全球桌面用户"
target_os: "Windows / macOS / Web"
schema_version: v2.1
status: verified
sources_count: 2
tags:
  - 事件档案
  - 高危权限诱导
  - "Hop 22A"
---

# [事件] 假冒免费在线PDF转换与合并网站窃密投毒（FBI Denver 2025预警）

> **归属类别**：`[高危权限诱导] Permission Inducement` ｜ **活跃周期**：2025-03 ｜ **主要波及地区**：美国及全球桌面用户 ｜ **目标端侧**：Windows / macOS / Web ｜ **关联组织/家族**：SEO 投毒与恶意工具站黑产

## 一、事件核心摘要

FBI 丹佛外勤局于 2025 年 3 月预警：攻击者搭建高仿免费在线 PDF/文档格式转换与合并网站，在后台刮取用户上传文件中的 PII 与加密助记词，同时在转换回传文件中捆绑恶意软件或窃密载荷。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 搜索广告/SEO 精准引流：用户搜索“免费 PDF 转 Word / 合并 PDF”时点击置顶的恶意在线工具站。
- 2. 诱导上传敏感文档：受害者将含身份证、税单、银行账单或加密助记词的文档上传至工具站。
- 3. 静默刮取与载荷捆绑：后台自动解析并窃取上传文档中的敏感数据，同时生成含木马或恶意下载器的伪装文件。
- 4. 端侧落地感染：用户下载并运行返回文件后触发窃密木马或勒索软件感染。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 预警时间：2025-03-07（FBI Denver）；主要风险：上传文件数据泄露 + 下载回传恶意可执行文件/脚本。

## 四、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- SG: 拦截新注册低信誉免费文档转换域名与返回 `.exe`/`.msi`/`.zip` 的异常转换下载；page-tagger: 标记“免费格式转换”类高风险上传页；3B Agent: 检测用户上传含敏感证照/助记词文件并预警。

## 五、一手权威信源

- [FBI Denver Warns of Online File Converter Scam - FBI](https://www.fbi.gov/contact-us/field-offices/denver/news/fbi-denver-warns-of-online-file-converter-scam)
- [Warning over free online file converters that actually install malware - Malwarebytes](https://www.malwarebytes.com/blog/news/2025/03/warning-over-free-online-file-converters-that-actually-install-malware)
