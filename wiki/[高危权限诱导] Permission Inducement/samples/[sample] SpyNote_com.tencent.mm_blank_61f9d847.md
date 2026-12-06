---
title: "[sample] SpyNote (com.tencent.mm / 61f9d847) 2026-11 盗用微信包名+空白应用名+99项全量权限与剥离签名块变体逆向剖析"
category: "[高危权限诱导] Permission Inducement"
date: "2026-12-06"
family: "SpyNote"
platform: "Android"
sha256: "61f9d847f639a8d693083b01296b37e597f3a0115b3869437fbd49bf33d60736"
package: "com.tencent.mm"
parent_event: "../[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马.md"
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\61f9d847f639a8d6\\61f9d847f639a8d693083b01296b37e597f3a0115b3869437fbd49bf33d60736.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\61f9d847f639a8d693083b01296b37e597f3a0115b3869437fbd49bf33d60736.zip"
sample_on_disk: true
attack_surface: ["android_accessibility", "android_overlay", "android_sms_call_mic_camera_nfc", "android_package_install"]
coercion_mechanisms: ["stolen_wechat_package_impersonation", "blank_app_name_invisible_entry"]
evasion_techniques: ["blank_empty_app_name", "stripped_or_v2_only_cert_evasion", "packed_zero_static_dex_hits", "99_excessive_permissions"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# [sample] SpyNote (`com.tencent.mm` / `61f9d847`) 2026-11 盗用微信包名 + 空白应用名 + 99 项全量权限变体逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 首发时间 | **SpyNote (2026-11-19 首发)** → [SpyNote 等远控木马案](../[事件]%20MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马.md) |
| 完整 SHA-256 | `61f9d847f639a8d693083b01296b37e597f3a0115b3869437fbd49bf33d60736` |
| 包名 / 应用名 / 大小 | **盗用微信官方包名 `com.tencent.mm`** / **`app_name=""`（完全空白）** / `minSdk=16 → targetSdk=28` / `3,056,759` 字节 |
| 无障碍服务与权限规模 | `genoms.filter.mega.ClassGen12` ｜ 声明高达 **99 项权限**（覆盖通话接听/外呼劫持/录音/音频捕获/NFC/相机/全量短信读写/悬浮窗/未知来源安装与卸载/修改系统设置） |
| 静态对抗特征 | v1 证书解析为空（仅高版签名块或剥离签名），静态 DEX 行为命中 0（强加壳隐藏远控体） |
| 本地落盘样本路径 | [61f9d847f639a8d693083b01296b37e597f3a0115b3869437fbd49bf33d60736.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/61f9d847f639a8d6/61f9d847f639a8d693083b01296b37e597f3a0115b3869437fbd49bf33d60736.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\61f9d847f639a8d6\61f9d847f639a8d693083b01296b37e597f3a0115b3869437fbd49bf33d60736.apk`) |
| 本地加密归档包 | [61f9d847f639a8d693083b01296b37e597f3a0115b3869437fbd49bf33d60736.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/61f9d847f639a8d693083b01296b37e597f3a0115b3869437fbd49bf33d60736.zip)（密码 `infected`） |

## 2. 与 Wave 3 样本同属 2026-11 批量冒充微信构造批次

本样本与 Wave 3 分析的 2026-11 SpyNote 样本共享“盗用 `com.tencent.mm` 包名 + 空白应用名 `""` + 99 项超级权限表 + `genoms.filter.mega.ClassGen12` 构造器命名”特征，证实黑产持续针对华语及全球微信生态批量产出空白名隐身 SpyNote 变体。**SG 静态图谱**仅凭“包名 `com.tencent.mm` 签名非腾讯官方 + 空白应用名 + 99 项权限 + 无障碍服务”即可在安装前 100% 阻断。
