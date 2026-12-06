---
title: "[APT] Monokle重打包流行应用诱导无障碍权限窃取聊天与锁屏密码行动"
category: "[高危权限诱导] Permission Inducement"
prefix: "[APT]"
hop: "Hop-58B"
region: "高加索地区及叙利亚等"
date: "2019-07"
created: "2026-12-06"
tags:
  - "高危权限诱导"
  - "Hop-58B"
  - "端侧界面诱骗"
  - "APT"
---

# [APT] Monokle重打包流行应用诱导无障碍权限窃取聊天与锁屏密码行动

## 0. §四.4 界面诱骗一句话自检

> 受害者在重打包的常用安卓应用正常外观界面掩护下，被诱导授予无障碍服务权限，导致第三方加密聊天屏幕内容与锁屏PIN/图案密码被实时抓取窃录。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-58B` ｜ **活跃地区**：高加索地区及叙利亚等 ｜ **时间**：`2019-07`
- **核心摘要**：Lookout披露与俄罗斯防务承包商STC关联的定向间谍软件Monokle，通过重打包常用安卓应用呈现正常外观以降低戒心，诱导目标授予无障碍服务权限，借此免Root实时读取第三方加密聊天屏幕内容并录制锁屏解锁密码。

## 2. 端侧用户诱导行为链（四步法）

1. 将恶意载荷重打包植入常用安卓应用并定向投递目标 → 2. 借完整正常界面降低防备并诱导开启无障碍服务权限 → 3. 利用无障碍持续抓取WhatsApp与微信等第三方屏幕文本 → 4. 监听解锁事件录屏窃取设备PIN或图案密码并可植入根证书

## 3. 一手通报与诱骗话术原话

> Monokle makes extensive use of Android accessibility services to exfiltrate data from third party applications by reading text displayed on a device's screen at any point in time.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧应对非官方签名渠道安装的重打包应用实施无障碍服务授权强校验，并阻断后台应用在锁屏解锁阶段调用录屏与证书安装接口。

## 5. 一手核验信源

1. [Monokle Mobile Surveillanceware Security Research Report - Lookout](https://www.lookout.com/documents/threat-reports/lookout-discovers-monokle-threat-report.pdf)
