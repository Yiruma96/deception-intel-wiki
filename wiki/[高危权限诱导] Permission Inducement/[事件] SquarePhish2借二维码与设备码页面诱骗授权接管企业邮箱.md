---
title: "[事件] SquarePhish2借二维码与设备码页面诱骗授权接管企业邮箱"
category: "[高危权限诱导] Permission Inducement"
prefix: "[事件]"
hop: "Hop-65B"
region: "全球 / 企业办公"
date: "2025-12"
created: "2026-12-06"
tags:
  - "高危权限诱导"
  - "Hop-65B"
  - "端侧界面诱骗"
---

# [事件] SquarePhish2借二维码与设备码页面诱骗授权接管企业邮箱

## 0. §四.4 界面诱骗一句话自检

> 受害者在手机或桌面浏览器打开的伪造安全认证弹窗及跳转后的微软官方设备码授权界面上，被薪资文档安全验证与扫码绑定MFA的话术诱导输入一次性设备码，交出了企业M365访问权限。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-65B` ｜ **活跃地区**：全球 / 企业办公 ｜ **时间**：`2025-12`
- **核心摘要**：多支威胁团伙利用SquarePhish2等工具将二维码钓鱼与OAuth设备码流结合，借薪资福利文档或MFA配置名义动态生成设备码，诱导受害者在微软官方授权页点击确认以接管企业邮箱。

## 2. 端侧用户诱导行为链（四步法）

1. 发送含二维码或按钮的薪资福利共享诱饵邮件 → 2. 受害者扫码或点击后进入伪造企业品牌落地页并动态触发设备码 → 3. 页面弹窗谎称需完成安全OTP验证并跳转微软官方devicelogin → 4. 受害者输码授权后攻击者通过后台轮询夺取M365账号控制权

## 3. 一手通报与诱骗话术原话

> Complete secure authentication by entering this one-time passcode on the Microsoft device authorization page.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

在条件访问策略中全面拦截非白名单设备的OAuth设备码授权，并明确区分扫码配置验证器与跳转网页输入设备码的安全边界。

## 5. 一手核验信源

1. [Proofpoint: Access granted: phishing with device code authorization for account takeover](https://www.proofpoint.com/us/blog/threat-insight/access-granted-phishing-device-code-authorization-account-takeover)
