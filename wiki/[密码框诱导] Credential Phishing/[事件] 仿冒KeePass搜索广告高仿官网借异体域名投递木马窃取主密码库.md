---
title: "[事件] 仿冒KeePass搜索广告高仿官网借异体域名投递木马窃取主密码库"
category: "[密码框诱导] Credential Phishing"
prefix: "[事件]"
hop: "Hop-65B"
region: "全球 / 密码管理器用户"
date: "2023-10"
created: "2026-12-06"
tags:
  - "密码框诱导"
  - "Hop-65B"
  - "端侧界面诱骗"
---

# [事件] 仿冒KeePass搜索广告高仿官网借异体域名投递木马窃取主密码库

## 0. §四.4 界面诱骗一句话自检

> 受害者在Google搜索结果顶部的仿冒KeePass广告跳转的高仿官网下载界面中，被几乎肉眼难辨的Punycode异体域名与官方下载按钮诱导下载并运行带签名的恶意安装包，危及本地密码库与主机安全。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-65B` ｜ **活跃地区**：全球 / 密码管理器用户 ｜ **时间**：`2023-10`
- **核心摘要**：攻击者投放冒充KeePass的Google搜索广告并注册肉眼难辨的Punycode异体域名高仿官网，诱导用户点击下载含FakeBat木马的签名安装包；另有团伙伪造1Password泄露告警邮件钓鱼主密码。

## 2. 端侧用户诱导行为链（四步法）

1. 用户搜索KeePass时点击排在首位的仿冒Google赞助广告 → 2. 经隐蔽跳转进入使用异体字符域名的1:1高仿官网下载页 → 3. 受害者点击下载并执行带数字签名的篡改MSIX安装程序 → 4. 载荷静默植入FakeBat木马并伺机窃取密码库及主机凭据

## 3. 一手通报与诱骗话术原话

> Download the latest official KeePass Password Safe installer for Windows.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

通过手动输入已知官网域名或书签访问密码管理器下载页，避免点击搜索引擎赞助广告，并对要求紧急重设主密码的邮件保持高度警惕。

## 5. 一手核验信源

1. [Malwarebytes: Clever malvertising attack uses Punycode to look like KeePass's official website](https://www.malwarebytes.com/blog/threat-intel/2023/10/clever-malvertising-attack-uses-punycode-to-look-like-legitimate-website)
2. [Malwarebytes: Phishers target 1Password users with convincing fake breach alert](https://www.malwarebytes.com/blog/news/2025/10/phishers-target-1password-users-with-convincing-fake-breach-alert)
