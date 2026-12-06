---
title: "[事件] ThiefQuest捆绑盗版软件DMG安装向导诱导忽略告警实施勒索窃密"
category: "[高危权限诱导] Permission Inducement"
prefix: "[事件]"
hop: "Hop-59B"
region: "全球"
date: "2020-06"
created: "2026-12-06"
tags:
  - "高危权限诱导"
  - "Hop-59B"
  - "端侧界面诱骗"
---

# [事件] ThiefQuest捆绑盗版软件DMG安装向导诱导忽略告警实施勒索窃密

## 0. §四.4 界面诱骗一句话自检

> 受害者在盗版Little Snitch与音频软件DMG安装向导界面中，被破解使用需求诱导强行忽略macOS未签名告警并点击安装，导致文件遭勒索加密且密钥钱包被窃。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-59B` ｜ **活跃地区**：全球 ｜ **时间**：`2020-06`
- **核心摘要**：ThiefQuest（又名EvilQuest）藏身于BT论坛传播的盗版Little Snitch与音频软件DMG安装包中，利用用户急于破解软件的心理诱导忽略未签名告警并点击安装，随即植入持久化木马窃取钥匙钱包并加密勒索文件。

## 2. 端侧用户诱导行为链（四步法）

1. 从盗版资源站下载含木马的Little Snitch或音频软件DMG → 2. 忽略macOS未签名风险提示强行运行安装向导 → 3. 后台释放伪装系统进程的持久组件并窃取密钥钱包 → 4. 加密本地用户文件并弹出勒索说明

## 3. 一手通报与诱骗话术原话

> This package is from an unidentified developer — open anyway to install the cracked app.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

杜绝下载安装盗版或破解版macOS软件，遇到系统拦截未签名安装包时切勿为了“破解补丁”强行放行。

## 5. 一手核验信源

1. [OSX.EvilQuest Uncovered - Objective-See](https://objective-see.org/blog/blog_0x59.html)
2. [New Mac ransomware spreading through piracy - Malwarebytes ThreatDown](https://www.threatdown.com/blog/new-mac-ransomware-spreading-through-piracy/)
