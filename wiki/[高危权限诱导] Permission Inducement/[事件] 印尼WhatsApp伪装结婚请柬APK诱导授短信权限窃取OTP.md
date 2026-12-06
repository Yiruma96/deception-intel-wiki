---
title: "[事件] 印尼WhatsApp伪装结婚请柬APK诱导授短信权限窃取OTP"
category: "[高危权限诱导] Permission Inducement"
prefix: "[事件]"
hop: "Hop-61A"
region: "印度尼西亚"
date: "2026-11"
created: "2026-12-06"
tags:
  - "高危权限诱导"
  - "Hop-61A"
  - "端侧界面诱骗"
---

# [事件] 印尼WhatsApp伪装结婚请柬APK诱导授短信权限窃取OTP

## 0. §四.4 界面诱骗一句话自检

> 受害者在WhatsApp聊天卡片中被伪装成电子结婚请柬（Undangan Pernikahan.apk）或银行通知的文件诱导侧载安装，并在权限弹窗中授予读取短信权限导致网银OTP被静默窃取。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-61A` ｜ **活跃地区**：印度尼西亚 ｜ **时间**：`2026-11`
- **核心摘要**：诈骗者在WhatsApp群发伪装成电子结婚请柬（Undangan Pernikahan.apk）或银行费率变更通知的安卓安装包，诱导受害者点击安装并在弹窗中授予读取短信权限，后台静默截获网银OTP盗刷账户。

## 2. 端侧用户诱导行为链（四步法）

1. 在WhatsApp发送伪装结婚请柬或银行通知的.apk恶意文件 → 2. 受害者误认普通文档点击并在侧载弹窗中允许安装 → 3. 恶意App弹出高危权限请求诱导授予SMS读取与转发权限 → 4. 后台静默拦截手机银行OTP令牌完成跨行盗转

## 3. 一手通报与诱骗话术原话

> Jika penerima pesan mengakses berkas .apk tersebut maka penjahat akan mendapatkan akses terhadap SMS korban termasuk token SMS-banking.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

切勿打开或安装聊天软件中传来的任何.apk后缀“请柬”或“通知”文件，关闭未知来源应用安装并仅从官方商店下载应用。

## 5. 一手核验信源

1. [Imbauan Keamanan Modus Penipuan Menggunakan Undangan Pernikahan Elektronik .APK - BSSN](https://www.bssn.go.id/imbauan-keamanan-modus-penipuan-menggunakan-undangan-pernikahan-elektronik-apk/)
2. [[HOAKS] Aplikasi Undangan Pernikahan Digital - Komdigi](https://www.komdigi.go.id/berita/berita-hoaks/detail/hoaks-aplikasi-undangan-pernikahan-digital)
