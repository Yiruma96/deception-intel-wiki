---
title: "[事件] AbstractEmu伪装密码管理与清理工具诱导授权并提权接管集群"
category: "[高危权限诱导] Permission Inducement"
prefix: "[事件]"
hop: "Hop-58B"
region: "美国及全球17国"
date: "2021-10"
created: "2026-12-06"
tags:
  - "高危权限诱导"
  - "Hop-58B"
  - "端侧界面诱骗"
---

# [事件] AbstractEmu伪装密码管理与清理工具诱导授权并提权接管集群

## 0. §四.4 界面诱骗一句话自检

> 受害者在19款伪装成密码管理与系统清理工具的应用界面中，被正常隐私保护功能掩护诱导安装与初始授权，导致木马提权激活设备管理器并窃取银行与通知隐私数据。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-58B` ｜ **活跃地区**：美国及全球17国 ｜ **时间**：`2021-10`
- **核心摘要**：Lookout披露19款伪装密码管理、数据保护与清理工具的应用潜伏Play商店及第三方市场，借完整工具界面获取用户信任并诱导运行授权，随后结合提权与设备管理器接管系统，窃取通知、短信及银行隐私数据。

## 2. 端侧用户诱导行为链（四步法）

1. 伪装密码管理与隐私工具上架应用商店吸引下载 → 2. 借助正常工具界面掩护诱导用户完成安装与初始授权 → 3. 后台触发提权并自行开启设备管理与通知读取等高危权限 → 4. 持续窃取设备隐私数据并呈现银行木马特征

## 3. 一手通报与诱骗话术原话

> Cybercriminals will try to use legitimate capabilities to obfuscate malicious activity.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧安全机制应对来源不明的清理与密码管理类应用监控权限异常提升与设备管理员激活行为，并保持系统安全补丁及时更新。

## 5. 一手核验信源

1. [AbstractEmu: Mobile Rooting Malware - Lookout](https://www.lookout.com/threat-intelligence/article/abstractemu-mobile-rooting-malware)
