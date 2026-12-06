---
title: "[事件] 仿冒Google Authenticator搜索广告高仿下载页投递窃密木马案"
category: "[密码框诱导] Credential Phishing"
prefix: "[事件]"
hop: "Hop-65B"
region: "全球 / 桌面用户"
date: "2024-07"
created: "2026-12-06"
tags:
  - "密码框诱导"
  - "Hop-65B"
  - "端侧界面诱骗"
---

# [事件] 仿冒Google Authenticator搜索广告高仿下载页投递窃密木马案

## 0. §四.4 界面诱骗一句话自检

> 受害者在Google搜索结果顶部的仿冒验证器广告跳转的高仿下载网页中，被经验证广告标识与Google Authenticator桌面版下载按钮诱导下载并运行托管于GitHub的恶意安装程序，导致系统感染窃密木马。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-65B` ｜ **活跃地区**：全球 / 桌面用户 ｜ **时间**：`2024-07`
- **核心摘要**：攻击者滥用已验证广告主身份投放仿冒Google Authenticator的Google搜索广告，将用户重定向至高仿官网下载页，诱导点击下载名为Authenticator.exe的签名窃密木马窃取凭据与会话。

## 2. 端侧用户诱导行为链（四步法）

1. 用户搜索Google Authenticator时点击顶部伪造官方品牌的搜索广告 → 2. 经中间域名跳转至域名近似的高仿验证器下载页面 → 3. 受害者点击下载并运行伪装成桌面版验证器的可执行文件 → 4. 窃密木马落地执行并收割浏览器凭据与敏感会话数据

## 3. 一手通报与诱骗话术原话

> Download Google Authenticator to protect your accounts with two-step verification.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

Google Authenticator仅通过官方移动端应用商店分发而无桌面安装版，下载安全工具前应核实产品官方支持平台与真实域名。

## 5. 一手核验信源

1. [Malwarebytes: Threat actor impersonates Google via fake ad for Authenticator](https://www.malwarebytes.com/blog/threat-intel/2024/07/threat-actor-impersonates-google-via-fake-ad-for-authenticator)
