---
title: "[事件] 越南冒充公安以行政区划调整诱装仿冒VNeID恶意APK盗转案"
category: "[高危权限诱导] Permission Inducement"
prefix: "[事件]"
hop: "Hop-66A"
region: "越南"
date: "2025-07"
created: "2026-12-06"
tags:
  - "高危权限诱导"
  - "Hop-66A"
  - "端侧界面诱骗"
---

# [事件] 越南冒充公安以行政区划调整诱装仿冒VNeID恶意APK盗转案

## 0. §四.4 界面诱骗一句话自检

> 受害者在安装仿冒越南国家电子身份应用VNeID后的系统权限与人脸核验界面，被假冒社区警官以“行政区划合并需线上更新户籍信息”话术诱导，授予设备控制权并配合人脸识别与OTP验证致网银存款被盗。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-66A` ｜ **活跃地区**：越南 ｜ **时间**：`2025-07`
- **核心摘要**：越南不法分子借行政区划合并名义冒充社区警官，诱导民众点击链接安装含木马的仿冒VNeID国家电子身份APK，接管设备控制权后诱骗获取OTP与人脸生物识别并盗转网银。

## 2. 端侧用户诱导行为链（四步法）

1. 冒充社区警官以行政区划调整更新资料为由致电受害者 → 2. 发送链接诱导下载安装含木马的仿冒VNeID应用 → 3. 诱骗开启高危权限接管手机控制权 → 4. 借操作指引窃取银行OTP与人脸生物识别数据盗转资金

## 3. 一手通报与诱骗话术原话

> Đối tượng yêu cầu người dân truy cập vào đường dẫn do chúng cung cấp hoặc cài đặt ứng dụng VNeID, dịch vụ công giả mạo có chứa mã độc.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

仅通过Google Play或App Store官方渠道下载带政府标识的VNeID，切勿按陌生来电指引安装外部APK。

## 5. 一手核验信源

1. [Bộ Công an Việt Nam：Cảnh báo thủ đoạn lừa đảo cài ứng dụng VNeID giả mạo](https://bocongan.gov.vn/bai-viet/canh-bao-thu-doan-lua-dao-cai-ung-dung-vneid-gia-mao-d22-t45880)
