---
title: "[事件] NotLockBit勒索软件诱导授予目录访问与系统事件控制权限加密勒索案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-10"
hop: "Hop-84A"
ui_self_check: "受害者在运行伪装工具触发的系统隐私与安全性权限弹窗中，被程序正常运行所需的目录访问与系统事件自动化控制请求误导，逐一点击允许授予了用户目录读写及桌面控制权限。"
---

# [事件] NotLockBit勒索软件诱导授予目录访问与系统事件控制权限加密勒索案

## 0. §四.4 界面诱骗一句话自检
> 受害者在运行伪装工具触发的系统隐私与安全性权限弹窗中，被程序正常运行所需的目录访问与系统事件自动化控制请求误导，逐一点击允许授予了用户目录读写及桌面控制权限。

## 1. 事件摘要与核心载体
NotLockBit勒索程序诱导用户运行后触发多次系统隐私授权弹窗，骗取受保护目录遍历与系统事件控制权限，先借云存储外传数据再批量加密文件并篡改壁纸。

## 2. 端侧交互行为链（4 阶段）
1. 投递伪装实用工具的可执行程序诱导目标主动运行 → 2. 触发系统隐私保护弹窗诱导用户点击允许访问受保护目录与系统事件 → 3. 利用内置云存储凭据将用户敏感文件批量外传至攻击者存储桶 → 4. 非对称加密本地文档后投放勒索信并调用脚本篡改桌面壁纸

## 3. 权威披露原话与界面诱骗信号
> Multiple alerts require consent as the malware attempts to traverse certain directories and control processes such as System Events.

## 4. 3B Agent 端侧防御与检测要点
关联监控未知进程的密集目录遍历授权请求、批量文件重命名高熵写入及桌面壁纸篡改行为。

## 5. 权威一手信源
- [macOS NotLockBit | Evolving Ransomware Samples Suggest a Threat Actor Sharpening Its Tools - SentinelOne](https://www.sentinelone.com/blog/macos-notlockbit-evolving-ransomware-samples-suggest-a-threat-actor-sharpening-its-tools/)
- [Fake LockBit Real Damage Ransomware Samples Abuse Amazon S3 to Steal Data - Trend Micro](https://www.trendmicro.com/en/research/24/j/fake-lockbit-real-damage-ransomware-samples-abuse-aws-s3-to-stea.html)
