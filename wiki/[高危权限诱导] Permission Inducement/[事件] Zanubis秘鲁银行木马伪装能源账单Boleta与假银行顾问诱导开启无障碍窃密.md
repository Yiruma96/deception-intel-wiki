---
title: "[事件] Zanubis秘鲁银行木马伪装能源账单Boleta与假银行顾问诱导开启无障碍窃密"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-57-Daily"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "秘鲁/拉美"
date: "2025-05"
ui_self_check: "受害者在伪装成当地能源公司账单核验工具（Boleta/Factura APK）或假银行顾问发来的高仿应用界面中，被“查验未缴账单需先授予无障碍权限”的提示诱导，开启无障碍并填入客户与银行凭据。"
tags:
  - "Hop-57-Daily"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] Zanubis秘鲁银行木马伪装能源账单Boleta与假银行顾问诱导开启无障碍窃密

## 0. §四.4 界面诱骗一句话自检
> 受害者在伪装成当地能源公司账单核验工具（Boleta/Factura APK）或假银行顾问发来的高仿应用界面中，被“查验未缴账单需先授予无障碍权限”的提示诱导，开启无障碍并填入客户与银行凭据。

## 1. 事件摘要与核心载体
Kaspersky GReAT 2025 年 5 月披露秘鲁高发安卓银行木马 Zanubis 最新演进（累计监测约 1,250 名受害者，最新波次超 130 人）：从早期伪装 PDF 阅读器与政务应用升级为仿冒当地能源公司电子账单（`Boleta_XXXXXX.apk` / `Factura_XXXXXX.apk`）与银行客户端，应用内展示高仿账单核验表单并强索无障碍权限实施击键记录、录屏与加密钱包窃密。

## 2. 端侧交互行为链（4 阶段）
1. 通过仿冒能源账单文件或假银行顾问话术诱导脱离商店侧载 `Boleta/Factura` APK → 2. 启动展示带正规机构徽标的“正在核验账单”界面与高仿账单查询表单 → 3. 弹窗声称应用正常运行必须开启无障碍服务（Accessibility）诱导手动授权 → 4. 获权后后台录屏、记录击键并窃取网银凭证与数字钱包密钥。

## 3. 权威披露原话与界面诱骗信号
> When mimicking the energy company, the malicious APK is distributed under names such as “Boleta_XXXXXX.apk” ("Bill") or “Factura_XXXXXX.apk” ("Invoice")... The app requires the user to give accessibility permissions claiming that they are necessary for the app's normal operation.

## 4. 3B Agent 端侧防御与检测要点
page-tagger 识别侧载账单/发票查验类 APK 启动即索取无障碍服务与客户敏感信息的越权组合；3B Agent 阻断未知签名账单应用调用录屏与击键监听。

## 5. 权威一手信源
- [Kaspersky Press Release: Zanubis Posing as Invoice Steals Banking Credentials](https://www.kaspersky.com/about/press-releases/mobile-malware-posing-as-an-invoice-steals-banking-credentials-from-users)
- [Kaspersky Securelist: Evolution of Zanubis Banking Trojan for Android](https://securelist.com/evolution-of-zanubis-banking-trojan-for-android/116588/)
