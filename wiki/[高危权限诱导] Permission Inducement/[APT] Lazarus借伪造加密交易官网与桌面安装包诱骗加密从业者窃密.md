---
title: "[APT] Lazarus借伪造加密交易官网与桌面安装包诱骗加密从业者窃密"
category: "[高危权限诱导] Permission Inducement"
prefix: "[APT]"
hop: "Hop-62A"
region: "全球/加密货币与金融业"
date: "2021-02"
created: "2026-12-06"
tags:
  - "高危权限诱导"
  - "Hop-62A"
  - "端侧界面诱骗"
  - "APT"
---

# [APT] Lazarus借伪造加密交易官网与桌面安装包诱骗加密从业者窃密

## 0. §四.4 界面诱骗一句话自检

> 加密从业者在Lazarus虚构的交易软件高仿官网及Windows/macOS桌面端GUI安装界面中，被套利交易推介话术诱导下载并手动运行木马化客户端Celas Trade Pro。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-62A` ｜ **活跃地区**：全球/加密货币与金融业 ｜ **时间**：`2021-02`
- **核心摘要**：Lazarus在AppleJeus行动中虚构加密货币交易公司并搭建高仿官网，通过邮件推荐诱骗从业者下载Celas Trade Pro等含后门的桌面客户端，借正常安装界面骗取运行权限以窃取数字资产。

## 2. 端侧用户诱导行为链（四步法）

1. 攻击者虚构交易软件公司并发送推介邮件 → 2. 受害者访问高仿官网下载Windows或macOS桌面安装包 → 3. 在伪装交易客户端安装界面点击运行完成部署 → 4. 后台静默加载后门并窃取加密资产与系统凭据

## 3. 一手通报与诱骗话术原话

> An unsuspecting employee of the company had willingly downloaded a third-party application from a legitimate looking website.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧应拦截非官方应用商店或低信誉域名签名的桌面安装包执行，并在用户点击未知金融软件安装界面时触发高危风险阻断提示。

## 5. 一手核验信源

1. [CISA: AppleJeus: Analysis of North Korea's Cryptocurrency Malware (AA21-048A)](https://www.cisa.gov/news-events/cybersecurity-advisories/aa21-048a)
2. [Kaspersky Securelist: Operation AppleJeus](https://securelist.com/operation-applejeus/87553/)
