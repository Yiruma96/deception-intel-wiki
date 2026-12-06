---
title: "[事件] 假Facebook安全页滥用FileFix诱导资源管理器地址栏植入StealC"
category: "[ClickFix命令诱导] ClickFix Inducement"
prefix: "[事件]"
hop: "Hop-63B"
region: "全球（多语种定向）"
date: "2025-09"
created: "2026-12-06"
tags:
  - "ClickFix命令诱导"
  - "Hop-63B"
  - "端侧界面诱骗"
---

# [事件] 假Facebook安全页滥用FileFix诱导资源管理器地址栏植入StealC

## 0. §四.4 界面诱骗一句话自检

> 受害者在多语种假冒Facebook账号安全解锁网页，被要求点击打开文件资源管理器并按Ctrl+L粘贴看似PDF路径的字符串，实则触发恶意PowerShell下载StealC窃密器。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-63B` ｜ **活跃地区**：全球（多语种定向） ｜ **时间**：`2025-09`
- **核心摘要**：2025年9月Acronis披露在野FileFix实战战役，假冒Facebook安全页借空白字符将PowerShell伪装成文件路径，诱骗用户在资源管理器地址栏粘贴执行，经JPG隐写投递StealC窃密器。

## 2. 端侧用户诱导行为链（四步法）

1. 误入多语种假Facebook安全解锁页 → 2. 点击打开文件资源管理器并按Ctrl+L定位地址栏 → 3. 粘贴尾部伪装为Identity.pdf的恶意指令 → 4. 拉取隐写JPG图像并解密执行Go加载器与StealC

## 3. 一手通报与诱骗话术原话

> Click Open File Explorer, paste the copied file path into the address bar, and press Enter.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

警惕任何要求向Windows文件资源管理器地址栏粘贴长路径的网页指引，并通过EDR监控explorer.exe派生的脚本解释器进程。

## 5. 一手核验信源

1. [FileFix in the wild! New FileFix campaign goes beyond POC and leverages steganography - Acronis](https://www.acronis.com/en/tru/posts/filefix-in-the-wild-new-filefix-campaign-goes-beyond-poc-and-leverages-steganography/)
2. [【2025年11月 マルウェアレポート】ソーシャル・エンジニアリング手法「FileFix」とは - ESET/Canon ITS](https://eset-info.canon-its.jp/malware_info/malware_topics/detail/malware2511.html)
