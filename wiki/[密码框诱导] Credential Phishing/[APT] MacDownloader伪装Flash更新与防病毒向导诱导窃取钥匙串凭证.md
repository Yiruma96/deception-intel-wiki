---
title: "[APT] MacDownloader伪装Flash更新与防病毒向导诱导窃取钥匙串凭证"
category: "[密码框诱导] Credential Phishing"
prefix: "[APT]"
hop: "Hop-59B"
region: "北美/中东"
date: "2017-02"
created: "2026-12-06"
tags:
  - "密码框诱导"
  - "Hop-59B"
  - "端侧界面诱骗"
  - "APT"
---

# [APT] MacDownloader伪装Flash更新与防病毒向导诱导窃取钥匙串凭证

## 0. §四.4 界面诱骗一句话自检

> 受害者在钓鱼页下载假Flash更新器后，在混用Flash与Bitdefender防病毒界面的恐吓安装向导中被“检出恶意软件需立即清理”话术诱导输入系统密码，导致钥匙串被窃。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-59B` ｜ **活跃地区**：北美/中东 ｜ **时间**：`2017-02`
- **核心摘要**：伊朗关联APT使用MacDownloader（iKitten）针对国防与人权目标，借钓鱼站“视频无法播放”诱导下载假Flash更新器，运行后混用Flash与Bitdefender防病毒界面谎称检出木马，诱骗授权以窃取钥匙串与系统信息。

## 2. 端侧用户诱导行为链（四步法）

1. 钓鱼站以视频损坏提示Flash过旧诱导下载安装器 → 2. 运行后弹出假更新窗口并谎称系统检出恶意软件 → 3. 诱导用户点击继续并输入系统权限完成清理安装 → 4. 后台收集系统配置与钥匙串密码回传攻击者

## 3. 一手通报与诱骗话术原话

> Adobe Flash Player is out of date — click Install Update to fix and remove detected threats.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

切勿点击网页内嵌的“视频损坏需更新插件”下载链接，遇到名称与界面自相矛盾的安装向导应立即关闭删除。

## 5. 一手核验信源

1. [MacDownloader malware targeting defense industry - Malwarebytes Labs](https://www.malwarebytes.com/blog/news/2017/02/macdownloader-malware-targeting-defense-industry)
2. [Mac Malware of 2017 - Objective-See](https://objective-see.org/blog/blog_0x25.html)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] macOS_MacDownloader_FakeBitdefenderFlash_7a9cdb9d|[sample] macOS_MacDownloader_FakeBitdefenderFlash_7a9cdb9d（伊朗APT关联MacDownloader：伪装Flash与Bitdefender专杀工具+dscl验密+窃取钥匙串）]]（`sha256:7a9cdb9d608b` · 本地实样已落盘）
