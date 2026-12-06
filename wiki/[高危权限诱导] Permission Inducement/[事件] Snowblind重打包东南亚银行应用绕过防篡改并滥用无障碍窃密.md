---
title: "[事件] Snowblind重打包东南亚银行应用绕过防篡改并滥用无障碍窃密"
category: "[高危权限诱导] Permission Inducement"
prefix: "[事件]"
hop: "Hop-63A"
region: "东南亚"
date: "2024-06"
created: "2026-12-06"
tags:
  - "高危权限诱导"
  - "Hop-63A"
  - "端侧界面诱骗"
---

# [事件] Snowblind重打包东南亚银行应用绕过防篡改并滥用无障碍窃密

## 0. §四.4 界面诱骗一句话自检

> 受害者被社工诱导从非官方渠道下载重打包的东南亚银行应用，并在应用运行后的权限弹窗中授予无障碍服务权限，导致木马在利用seccomp绕过完整性校验的同时，通过无障碍与覆盖层窃取网银登录凭据与交易信息。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-63A` ｜ **活跃地区**：东南亚 ｜ **时间**：`2024-06`
- **核心摘要**：2024年6月Promon披露针对东南亚银行的安卓木马Snowblind，通过重打包正规银行APK并滥用Linux seccomp机制绕过防篡改检测，进而诱导开启无障碍服务与覆盖层窃取用户登录凭据与敏感交易数据。

## 2. 端侧用户诱导行为链（四步法）

1. 社工引流诱导用户从第三方渠道安装重打包银行APK → 2. 利用seccomp过滤器拦截系统调用绕过防篡改与重打包检测 → 3. 诱骗用户授予无障碍权限并削弱生物识别或双因素保护 → 4. 监控屏幕内容与输入行为窃取网银账号及交易凭据

## 3. 一手通报与诱骗话术原话

> Snowblind uses the attack vector to easily bypass strong anti-tampering mechanisms like repackage detection even if strong obfuscation and integrity checks are in place.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧应拒绝安装签名与官方不符的重打包金融APK，并对声称是银行应用却索要无障碍服务的异常授权弹窗予以拦截。

## 5. 一手核验信源

1. [Promon: Snowblind Android Malware](https://promon.io/app-threat-reports/snowblind)
2. [DoveRunner: Understanding Snowblind Malware: Threats, Prevention, and Protection](https://doverunner.com/blogs/understanding-snowblind-malware-threats-prevention-and-protection/)
