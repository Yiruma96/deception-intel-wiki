---
title: "[事件] Cuckoo macOS窃密间谍木马伪装免费音乐转换器无限重弹假密码框"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-37B"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "全球"
date: "2024-05"
tactics: ["Credential Access", "Defense Evasion"]
tags:
  - "Hop-37B"
  - "RealWorldCase"
---

# [事件] Cuckoo macOS窃密间谍木马伪装免费音乐转换器无限重弹假密码框

## 1. 事件摘要与核心载体
Kandji（Iru）与 SentinelOne 披露的通用二进制木马 Cuckoo 伪装为免费 Spotify 音乐转换工具，核心对抗特征为即使用户点击“取消”也会无限循环重弹假系统设置密码框直至校验通过，随后静音、重置 AppleEvents TCC 记录并窃取钥匙串、Safari 与 Apple Notes。

## 2. 端侧交互行为链（4 阶段）
1. 伪装免费音乐转换站诱导下载并右键打开自签名 DMG 安装包 → 2. 清除隔离属性并无限循环弹出假系统设置密码框（点取消无效）直至拿到正确开机口令 → 3. 静音系统、重置 AppleEvents TCC 记录并写入 LaunchAgent 持久化 → 4. 批量窃取钥匙串、浏览器、备忘录与桌面文档回传。

## 3. 权威披露原话与诱骗信号
> With Cuckoo Stealer, if the user enters anything other than a valid admin password, the malware will repeatedly display the dialog until the right password is provided. This remains true even if the user presses the 'Cancel' button.

## 4. 3B Agent 端侧防御与检测要点
拒权后仍无限重弹密码框是极高置信度恶意信号；端侧 Agent 监测密码弹窗关闭后的循环拉起与异常重置 TCC 数据库行为。

## 5. 权威一手信源
- [Iru (Kandji): Cuckoo Behaves Like Cross Between Infostealer and Spyware](https://www.iru.com/blog/malware-cuckoo-infostealer-spyware)
- [SentinelOne: macOS Cuckoo Stealer Detection and Defense](https://www.sentinelone.com/blog/macos-cuckoo-stealer-ensuring-detection-and-defense-as-new-samples-rapidly-emerge/)
