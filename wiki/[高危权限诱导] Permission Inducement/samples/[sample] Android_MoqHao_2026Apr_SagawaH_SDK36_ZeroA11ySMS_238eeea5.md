---
title: "[sample] Android_MoqHao_2026Apr_SagawaH_SDK36_ZeroA11ySMS_238eeea5（2026-04-15 Android 16 SDK 36 日本佐川快递木马MoqHao Sagawa-H：18权限免无障碍短信劫持+单字段C=AR畸形证书）"
category: 高危权限诱导
platform: Android
family: MoqHao
sha256: 238eeea51b2d53ff08b3129fe6d6be75a13c12090e4063a1455fad614054d4b3
archive_sha256: 36ceddada26f61b9de739a96a1de9d070b9c40252d1f075fd02f307ca40e5256
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\238eeea51b2d53ff\\238eeea51b2d53ff08b3129fe6d6be75a13c12090e4063a1455fad614054d4b3.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\238eeea51b2d53ff08b3129fe6d6be75a13c12090e4063a1455fad614054d4b3.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface: ["sms_interception", "smishing"]
coercion_mechanisms: ["courier_delivery_lure"]
evasion_techniques: ["minimal_dex_native_payload", "zero_a11y_manifest"]
solvable_layers: ["HSDR"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] MoqHao物流短信木马弹出虚假防垃圾短信提示诱导设为默认短信应用拦截验证码案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-36
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] MoqHao物流短信木马弹出虚假防垃圾短信提示诱导设为默认短信应用拦截验证码案.md"
deception_subtype: android_zero_a11y_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR` — a11y_and_perm_hits 仅覆盖 SMS 权限，无 UI 文案或密码框命中，因此 SG 不适用。
- **落盘二进制精确校验**：`SHA-256 = 238eeea51b2d53ff08b3129fe6d6be75a13c12090e4063a1455fad614054d4b3` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/238eeea51b2d53ff/238eeea51b2d53ff08b3129fe6d6be75a13c12090e4063a1455fad614054d4b3.apk)

**实证复核摘要**：这是以快递短信为诱饵的零无障碍短信木马；静态可确认其 SMS 收发与电话状态权限面。6KB dex 不足以承载主要逻辑，核心行为应位于 libzln.so，当前仅达元数据与行为边界。

**本地磁盘实测证据锚点**：
- a11y_and_perm_hits 仅 READ_SMS、RECEIVE_SMS、SEND_SMS，无任何 AccessibilityService 相关命中。
- manifest_permissions 实列 19 项（含 READ_PHONE_STATE、DUMP、REQUEST_IGNORE_BATTERY_OPTIMIZATIONS），dex_count=1、total_dex_bytes=6,072，另含 lib/arm64-v8a/libzln.so。

**自查纠偏记录（较旧版报告修正项）**：
- MD 标题称 18 权限，ground_truth manifest_permissions 实列 19 项
- MD 的 targetSdk=36 与单字段 C=AR 证书未在 ground_truth 字段中体现
- total_dex_bytes=6,072，主要逻辑应位于 libzln.so，短信劫持行为未字节验证
<!-- CLAUDE_AUDIT_END -->
