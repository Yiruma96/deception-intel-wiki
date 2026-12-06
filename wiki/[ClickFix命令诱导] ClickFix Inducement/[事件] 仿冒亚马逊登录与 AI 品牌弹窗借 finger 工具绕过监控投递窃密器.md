---
title: "[事件] 仿冒亚马逊登录与 AI 品牌弹窗借 finger 工具绕过监控投递窃密器"
category: "[ClickFix命令诱导] ClickFix Inducement"
prefix: "[事件]"
hop: "Hop-59A"
region: "北美/全球"
date: "2026-10"
created: "2026-12-06"
tags:
  - "ClickFix命令诱导"
  - "Hop-59A"
  - "端侧界面诱骗"
---

# [事件] 仿冒亚马逊登录与 AI 品牌弹窗借 finger 工具绕过监控投递窃密器

## 0. §四.4 界面诱骗一句话自检

> 受害者在仿冒亚马逊登录与AI品牌钓鱼页的假人机验证弹窗中，被诱导在Windows运行框粘贴执行调用冷门内置工具finger.exe的命令，绕过脚本监控投递窃密器。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-59A` ｜ **活跃地区**：北美/全球 ｜ **时间**：`2026-10`
- **核心摘要**：2026 年新型 ClickFix 战役仿冒亚马逊登录与 AI 工具验证页，诱导用户在运行框粘贴调用冷门系统工具 finger.exe 获取远程载荷，绕过常规脚本监控并投递 Lumma 与 NetSupport。

## 2. 端侧用户诱导行为链（四步法）

1. 受害者访问托管于云建站或仿冒域名的亚马逊登录及 AI 品牌钓鱼页 → 2. 提交信息后弹出假人机验证并将恶意命令静默写入剪贴板 → 3. 诱导用户在运行框粘贴执行冷门内置工具 finger.exe 与攻击者服务器通信 → 4. 拉取后续载荷部署 Lumma 窃密器或 NetSupport 远控实现隐蔽入侵

## 3. 一手通报与诱骗话术原话

> The entered commands launch the built-in utility finger.exe to communicate with a specific user account on the attacker-controlled domain.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

在终端与边界防火墙封禁非业务必需的 finger 协议端口与老旧内置网络工具执行，并持续监控运行框触发的冷门系统进程。

## 5. 一手核验信源

1. [Amazon-Themed ClickFix Campaign Serves Up Finger-Licking Malware - Huntress](https://www.huntress.com/blog/amazon-clickfix-finger)
2. [Fake AI, real malware: Attackers impersonating AI brands - Sophos](https://www.sophos.com/en-us/blog/fake-ai-real-malware-attackers-impersonating-ai-brands)
