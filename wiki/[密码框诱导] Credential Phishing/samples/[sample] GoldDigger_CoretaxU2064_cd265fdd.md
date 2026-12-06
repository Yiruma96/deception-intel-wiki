---
title: "[sample] GoldDigger_CoretaxU2064_cd265fdd（印尼税务CORETAX仿冒木马：U+2064不可见别名+libgod.so+简体中文校验串泄露）"
category: 密码框诱导
platform: Android
family: GoldDigger
sha256: cd265fdd6e67fc10aa0de3e2622762bbb5333bc1d782d57b4cf79434b2764abb
first_seen: 2025-2026
parent_event: "[[[事件] GoldDigger与GoldFactory印尼税务CORETAX及M-Pajak木马滥用不可见Unicode别名窃密]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\cd265fdd6e67fc10\cd265fdd6e67fc10aa0de3e2622762bbb5333bc1d782d57b4cf79434b2764abb.apk"
local_archive_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\cd265fdd6e67fc10aa0de3e2622762bbb5333bc1d782d57b4cf79434b2764abb.zip"
attack_surface: ["android_accessibility", "android_device_admin", "android_banking_overlay_phish"]
coercion_mechanisms: ["fake_indonesia_tax_portal_coretax_lure", "chinese_password_rule_phish_form"]
evasion_techniques: ["unicode_u2064_invisible_plus_alias_label", "custom_base64_bracket_string_cipher", "native_libgod_so_protection", "google_alias_camouflage"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, Android, 密码框诱导, GoldDigger]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] GoldDigger_CoretaxU2064_cd265fdd（印尼税务CORETAX仿冒木马：U+2064不可见别名+libgod.so+简体中文校验串泄露）

> **一句话核心结论**：18.1 MB GoldDigger 印尼税务木马（伪装官方新税制门户 `CORETAX`，47 权限），休眠桌面别名 `AliasTmpActivity` 刻意采用不可见 Unicode 字符 `U+2064`（Invisible Plus）实现无名隐藏，内嵌 `libgod.so` 与加密串 `[.WBh]`，并泄露简体中文密码提示 `'请输入6–12位，最少1个字母+数字组合'`。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `cd265fdd6e67fc10aa0de3e2622762bbb5333bc1d782d57b4cf79434b2764abb` |
| 威胁家族 / 平台 | **GoldDigger** / Android |
| 捕获日期（MalwareBazaar） | `2025-2026` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] GoldDigger与GoldFactory印尼税务CORETAX及M-Pajak木马滥用不可见Unicode别名窃密]] |
| 包名 / 应用名 | `com.vwyu.fvdgms` / `CORETAX` |
| SDK 范围 / 权限数 | `minSdk=26 -> targetSdk=32` / 共 `47` 项 |
| 签名证书 | `Common Name: Th, Organizational Unit: 40d48a151b884613b8d45f7cccd5810a, Organization: 40d48a151b884613b8d45f7cccd5810a, Locality: ` |
| 本地样本实体路径 | [cd265fdd6e67fc10aa0de3e2622762bbb5333bc1d782d57b4cf79434b2764abb.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/cd265fdd6e67fc10/cd265fdd6e67fc10aa0de3e2622762bbb5333bc1d782d57b4cf79434b2764abb.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\cd265fdd6e67fc10\cd265fdd6e67fc10aa0de3e2622762bbb5333bc1d782d57b4cf79434b2764abb.apk`) |
| 本地加密归档包（密码 `infected`） | [cd265fdd6e67fc10aa0de3e2622762bbb5333bc1d782d57b4cf79434b2764abb.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/cd265fdd6e67fc10aa0de3e2622762bbb5333bc1d782d57b4cf79434b2764abb.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\cd265fdd6e67fc10aa0de3e2622762bbb5333bc1d782d57b4cf79434b2764abb.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **不可见 Unicode `U+2064` 别名隐身**：除主入口外注册 `asd.fgh.component.AliasTmpActivity`（`label='\u2064'` 零宽不可见数学运算符）与 `AliasGoogleActivity`，支持感染后一键切换为无文字隐形图标或伪 Google 图标。
- **华语 GoldFactory 团伙铁证**：集成 `libgod.so`、`libASDFGHJ.so`、`libwechatbacktrace.so`、`libtrace-canary.so`（腾讯 Matrix 开源栈），`allow` 字符串经定制加密并带后缀 `[.WBh]`，而 `account_no_number` 直接泄露简体中文 `'请输入6–12位，最少1个字母+数字组合'`；同时注册 `FocusService` 无障碍服务与 `asd.kkalive.com.daemon.receiver.DeviceReceiver`。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 不可见字符 `U+2064` 别名 + `libgod.so` + `asd.kkalive.com` 组件 + 印尼政务名却含简体中文密码提示 | **直接命中** |
| `HSDR` / `3B-Agent` | 监测假税务应用索取 `FocusService` 无障碍与设备管理器权限并弹出凭据收集框 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_device_admin`, `android_banking_overlay_phish`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_indonesia_tax_portal_coretax_lure`, `chinese_password_rule_phish_form`
- **对抗规避手法（`evasion_techniques`）**：`unicode_u2064_invisible_plus_alias_label`, `custom_base64_bracket_string_cipher`, `native_libgod_so_protection`, `google_alias_camouflage`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
