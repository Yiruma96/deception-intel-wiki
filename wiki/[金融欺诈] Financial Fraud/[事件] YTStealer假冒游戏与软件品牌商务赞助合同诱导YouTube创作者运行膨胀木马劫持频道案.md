---
title: "[事件] YTStealer假冒游戏与软件品牌商务赞助合同诱导YouTube创作者运行膨胀木马劫持频道案"
schema_version: "2.3"
entry_type: "事件"
category: "[金融欺诈] Financial Fraud"
region: "全球"
date: "2023-06"
hop: "Hop-73B"
ui_self_check: "视频博主在公开商务邮箱收到的品牌合作邮件及本地解压文件夹界面中，被高额游戏软件商单推广合同及抢先体验包审阅的话术利诱，输入密码解压数百兆文件并双击伪装成PDF合同的会话窃密木马。"
---

# [事件] YTStealer假冒游戏与软件品牌商务赞助合同诱导YouTube创作者运行膨胀木马劫持频道案

## 0. §四.4 界面诱骗一句话自检
> 视频博主在公开商务邮箱收到的品牌合作邮件及本地解压文件夹界面中，被高额游戏软件商单推广合同及抢先体验包审阅的话术利诱，输入密码解压数百兆文件并双击伪装成PDF合同的会话窃密木马。

## 1. 事件摘要与核心载体
卡巴斯基与CloudSEK披露针对YouTube创作者的YTStealer劫持链：骗子假冒知名游戏或生产力软件厂商洽谈高价赞助，发送带解压密码且填充空字节至数百兆以绕过杀软的伪装合同包，博主双击运行后频道会话令牌即被窃取并改名直播双倍返币骗局。

## 2. 端侧交互行为链（4 阶段）
1. 伪装知名游戏或软件品牌公关通过频道商务邮箱洽谈高价推广报价 → 2. 发送带解压密码的云盘压缩包声称内含保密赞助合同与宣传素材 → 3. 创作者解压后双击伪装PDF图标且经空字节增肥至数百兆的木马程序 → 4. 窃取YouTube会话Cookie劫持百万粉频道改名开启加密货币诈骗直播

## 3. 权威披露原话与界面诱骗信号
> In it, the scammers send an archive supposedly containing a contract, or a link to a cloud service to download it, as well as the password for this archive.

## 4. 3B Agent 端侧防御与检测要点
端侧防护引擎应剥离尾部零字节填充扫描超大体积伪装文档二进制头，并阻止非浏览器进程解密读取浏览器会话数据库。

## 5. 权威一手信源
- [Hijacking a YouTube channel without a password - Kaspersky](https://www.kaspersky.com/blog/youtubers-takeovers/48375/)
- [YTStealer Harvesting YouTube Account Credentials - CloudSEK](https://www.cloudsek.com/threatintelligence/ytstealer-harvesting-youtube-account-credentials)
