---
title: "[事件] TrickMo变种弹出高仿安卓系统锁屏界面诱骗输入解锁图案与PIN码"
category: "[密码框诱导] Credential Phishing"
prefix: "[事件]"
hop: "Hop-63A"
region: "加拿大、阿联酋、土耳其、德国"
date: "2024-10"
created: "2026-12-06"
tags:
  - "密码框诱导"
  - "Hop-63A"
  - "端侧界面诱骗"
---

# [事件] TrickMo变种弹出高仿安卓系统锁屏界面诱骗输入解锁图案与PIN码

## 0. §四.4 界面诱骗一句话自检

> 受害者在恶意应用借助无障碍权限弹出的全屏高仿安卓系统锁屏HTML覆盖层上，误以为设备需要身份验证而输入真实锁屏图案或PIN码，导致解锁凭据被回传，攻击者可在锁屏状态下远程解锁并接管网银账户。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-63A` ｜ **活跃地区**：加拿大、阿联酋、土耳其、德国 ｜ **时间**：`2024-10`
- **核心摘要**：2024年10月Zimperium披露TrickMo新变种，除滥用无障碍拦截一次性验证码与投递网银覆盖层外，新增全屏HTML伪造安卓锁屏界面骗取解锁图案或PIN码，助力攻击者远程解锁设备实施端侧欺诈。

## 2. 端侧用户诱导行为链（四步法）

1. 借侧载释放器诱导开启无障碍服务并自动授予多项权限 → 2. 全屏加载外部HTML页面高仿安卓系统锁屏界面 → 3. 诱骗受害者输入设备解锁图案或PIN码并回传C2 → 4. 配合OTP拦截与远控远程解锁设备完成网银盗转

## 3. 一手通报与诱骗话术原话

> To obtain the necessary unlock information, the malware presents a deceptive User Interface (UI) that mimics the device's actual unlock screen.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧安全代理应识别非系统进程渲染的全屏PIN键盘或九宫格图案视图，阻断第三方应用伪造系统锁屏覆盖层。

## 5. 一手核验信源

1. [Zimperium: Expanding the Investigation: Deep Dive into Latest TrickMo Samples](https://zimperium.com/blog/expanding-the-investigation-deep-dive-into-latest-trickmo-samples)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_TrickMo_2025_GoogleServices_EmptyCert_NoIcon_b80c00bc|[sample] Android_TrickMo_2025_GoogleServices_EmptyCert_NoIcon_b80c00bc（2025 TrickMo银行木马Google services：全空字段X.509证书+抄袭Google Play服务官方说明+伪造isAccessibilityTool+无桌面图标+黑屏窃PIN）]]（`sha256:b80c00bc987e` · 本地实样已落盘）
