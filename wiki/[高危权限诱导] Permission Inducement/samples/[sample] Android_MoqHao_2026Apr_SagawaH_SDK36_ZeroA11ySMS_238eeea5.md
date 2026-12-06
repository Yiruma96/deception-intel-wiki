---
title: "[sample] Android_MoqHao_2026Apr_SagawaH_SDK36_ZeroA11ySMS_238eeea5（2026-04-15 Android 16 SDK 36 日本佐川快递木马MoqHao Sagawa-H：18权限免无障碍短信劫持+单字段C=AR畸形证书）"
category: 高危权限诱导
platform: Android/APK
family: MoqHao
sha256: 238eeea51b2d53ff08b3129fe6d6be75a13c12090e4063a1455fad614054d4b3
archive_sha256: 36ceddada26f61b9de739a96a1de9d070b9c40252d1f075fd02f307ca40e5256
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\238eeea51b2d53ff\238eeea51b2d53ff08b3129fe6d6be75a13c12090e4063a1455fad614054d4b3.apk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\238eeea51b2d53ff08b3129fe6d6be75a13c12090e4063a1455fad614054d4b3.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface:
  - android_sms_interception_and_smishing
  - android_zero_a11y_courier_trojan
coercion_mechanisms:
  - japanese_sagawa_express_delivery_sms_lure
evasion_techniques:
  - android16_sdk36_targeting_apr2026
  - single_field_country_ar_minimal_cert
  - zero_accessibility_manifest_18_perms
solvable_layers:
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[事件] MoqHao物流短信木马弹出虚假防垃圾短信提示诱导设为默认短信应用拦截验证码案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-36
---

# [sample] Android_MoqHao_2026Apr_SagawaH_SDK36_ZeroA11ySMS_238eeea5（2026-04-15 Android 16 SDK 36 日本佐川快递木马MoqHao Sagawa-H：18权限免无障碍短信劫持+单字段C=AR畸形证书）

> **一句话画像**：**2026-04-15** 捕获的 **Android 16 (`SDK 36`) 日本快递主题 `MoqHao`（Roaming Mantis）最新实样 `sagawa.apk`**（随机包名 `uo4ly9a4bo.lab58y_dks.h16n0i8vl1gg`，显示名 **`Sagawa-H`** 仿日本佐川急便）：签名证书仅含孤立单字段 **`Country: AR`**，虽彻底放弃无障碍服务（`a11y=0`），却精准面向 Android 16 申请 18 项权限集中夺取 `READ/RECEIVE/SEND_SMS`、`POST_NOTIFICATIONS` 与外部存储，用于截获银行短信 OTP 并群发钓鱼短信扩散。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `238eeea51b2d53ff08b3129fe6d6be75a13c12090e4063a1455fad614054d4b3` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android/APK` / `MoqHao` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `sagawa.apk` / `2026-04-15` / `3,016,263` 字节 |
| 包名 / 显示名 / TargetSDK | `uo4ly9a4bo.lab58y_dks.h16n0i8vl1gg` / `'Sagawa-H'` / `SDK 36` |
| 权限数 / 无障碍 / 设备管理 / VPN | `18` 项 / `a11y=0` / `admin=0` / `vpn=0` |
| 签名证书 Subject | `Country: AR` |
| DEX 高危原语命中 | `packed_or_minimal` |
| 本地解包实体路径 | [238eeea51b2d53ff08b3129fe6d6be75a13c12090e4063a1455fad614054d4b3.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/238eeea51b2d53ff/238eeea51b2d53ff08b3129fe6d6be75a13c12090e4063a1455fad614054d4b3.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\238eeea51b2d53ff\238eeea51b2d53ff08b3129fe6d6be75a13c12090e4063a1455fad614054d4b3.apk`) |
| 本地加密归档包（密码 `infected`） | [238eeea51b2d53ff08b3129fe6d6be75a13c12090e4063a1455fad614054d4b3.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/238eeea51b2d53ff08b3129fe6d6be75a13c12090e4063a1455fad614054d4b3.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\238eeea51b2d53ff08b3129fe6d6be75a13c12090e4063a1455fad614054d4b3.zip`) |
| 挂载主事件档案 | [[[事件] MoqHao物流短信木马弹出虚假防垃圾短信提示诱导设为默认短信应用拦截验证码案]] |

## 2. 实际攻击手法与静态逆向实证

- **本库第 6 份 2026 Android 16 (`SDK 36`) 真样本**：证实东亚主力移动木马 `MoqHao` 已快速适配 Android 16，并采用“零无障碍 + 精准 SMS 劫持 + 极简异常证书（仅 `C=AR`）”的低噪声策略。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_sms_interception_and_smishing, android_zero_a11y_courier_trojan`
  - 诱导/胁迫机制：`japanese_sagawa_express_delivery_sms_lure`
  - 规避与对抗特征：`android16_sdk36_targeting_apr2026, single_field_country_ar_minimal_cert, zero_accessibility_manifest_18_perms`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：检出高熵随机三段包名 + 仅含 `C=AR` 异常证书 + 仿冒日本佐川急便 `Sagawa-H` + 申请 `READ/RECEIVE/SEND_SMS` 全套短信权限。
  - **HSDR（高敏行为识别）**：拦截物流查件类侧载应用请求设为默认短信应用或后台高频外发短信。
  - **3B-Agent**：在伪造快递送达异常短信跳转侧载安装阶段即刻警示拦截。
