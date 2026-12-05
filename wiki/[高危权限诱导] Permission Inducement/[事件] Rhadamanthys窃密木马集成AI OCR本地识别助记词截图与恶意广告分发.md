---
title: "[事件] Rhadamanthys窃密木马集成AI OCR本地识别助记词截图与恶意广告分发"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-42B"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "全球"
date: "2025-11"
tactics: ["Collection", "Exfiltration"]
tags:
  - "Hop-42B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] Rhadamanthys窃密木马集成AI OCR本地识别助记词截图与恶意广告分发

## 1. 事件摘要与核心载体
Recorded Future 与 Proofpoint 披露，Rhadamanthys Stealer（月租 250–500 美元，2025 年 11 月遭 Operation Endgame 打击）自 v0.7.0 起集成端侧 AI OCR 图像识别模块，通过 Google Ads 恶意广告、被黑网站 ClickFix 与假 MSI 分发，自动扫描受害者电脑图片提取加密助记词。

## 2. 端侧交互行为链（4 阶段）
1. 借 Google Ads 恶意广告或被入侵站点 ClickFix 诱骗下载假 MSI 或执行 PowerShell → 2. 内存加载 Rhadamanthys 窃密载荷规避传统落盘检测 → 3. 调用内置 AI OCR 模块自动扫描本机图片与截图识别加密钱包助记词 → 4. 打包凭据与提取的助记词回传控制端。

## 3. 权威披露原话与诱骗信号
> This allows Rhadamanthys to extract cryptocurrency wallet seed phrases from images

## 4. 3B Agent 端侧防御与检测要点
严禁在电脑本地以截图或照片形式存放助记词与密码本；端侧检测未知进程批量遍历图片目录并加载推理库的行为。

## 5. 权威一手信源
- [Recorded Future: Rhadamanthys Adds AI OCR Feature](https://www.recordedfuture.com/research/rhadamanthys-stealer-adds-innovative-ai-feature-version)
- [Proofpoint: Operation Endgame Quakes Rhadamanthys](https://www.proofpoint.com/us/blog/threat-insight/operation-endgame-quakes-rhadamanthys)
