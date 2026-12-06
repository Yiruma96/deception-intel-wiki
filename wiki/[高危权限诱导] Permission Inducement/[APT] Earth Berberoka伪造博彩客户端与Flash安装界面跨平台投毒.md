---
title: "[APT] Earth Berberoka伪造博彩客户端与Flash安装界面跨平台投毒"
category: "[高危权限诱导] Permission Inducement"
prefix: "[APT]"
hop: "Hop-62A"
region: "东亚及东南亚在线博彩与科技机构"
date: "2022-05"
created: "2026-12-06"
tags:
  - "高危权限诱导"
  - "Hop-62A"
  - "端侧界面诱骗"
  - "APT"
---

# [APT] Earth Berberoka伪造博彩客户端与Flash安装界面跨平台投毒

## 0. §四.4 界面诱骗一句话自检

> 访客在高仿在线博彩与软件下载网页被诱导下载伪装客户端或假Flash安装程序，并在合法安装界面掩护下点击运行，后台释放跨平台PlugX等远控木马。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-62A` ｜ **活跃地区**：东亚及东南亚在线博彩与科技机构 ｜ **时间**：`2022-05`
- **核心摘要**：Earth Berberoka架设高仿在线博彩、加密交易与软件下载网站，诱导Windows、macOS及Linux访客下载并运行伪装客户端或假冒Adobe Flash安装器，借合法安装界面掩护植入多平台木马。

## 2. 端侧用户诱导行为链（四步法）

1. 架设高仿在线博彩或软件下载站点并借跳转引流访客 → 2. 诱导不同系统访客下载伪装客户端或假Flash安装程序 → 3. 受害者双击运行安装器并看到合法安装界面以降低警惕 → 4. 后台释放PuppetLoader与PlugX等跨平台远控木马

## 3. 一手通报与诱骗话术原话

> After that, the loader decrypts a legitimate Adobe Flash Player installer and executes it, in order to deceive the victim into thinking that the executable is a legitimate installer.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧应拦截已停服插件（如Flash）的伪造下载安装界面，并对非可信来源的跨平台客户端安装包强制校验开发者数字签名。

## 5. 一手核验信源

1. [Trend Micro: New APT Group Earth Berberoka Targets Gambling Websites With Old and New Malware](https://www.trendmicro.com/en/research/22/d/new-apt-group-earth-berberoka-targets-gambling-websites-with-old.html)
2. [Trend Micro / TrendAI: Exposing Earth Berberoka: A Multiplatform APT Campaign Targeting Online Gambling Sites](https://www.trendaisecurity.com/en-us/resources-insights/research/exposing-earth-berberoka-a-multiplatform-apt-campaign-targeting-online-gambling-sites)
