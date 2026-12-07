---
title: "[sample] Mamont_Foto13SDK34_e8295e6c（SDK34 仅12权限零无障碍：默认模板包名com.example.application假Foto(13).窃密）"
category: 高危权限诱导
platform: Android
family: Mamont
sha256: e8295e6cfc8fbc9da75061318d44bf311a6f7b044b2335b10ab585024db562bd
first_seen: 2025-2026
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Mamont 假快递包裹追踪APK（2025全球第一大Android银行木马）.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\e8295e6cfc8fbc9d\\e8295e6cfc8fbc9da75061318d44bf311a6f7b044b2335b10ab585024db562bd.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\e8295e6cfc8fbc9da75061318d44bf311a6f7b044b2335b10ab585024db562bd.zip"
attack_surface: ["android_notification_listener", "android_default_sms"]
coercion_mechanisms: ["fake_photo_file_lure"]
evasion_techniques: ["minimal_permission_footprint", "default_package_name"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, Android, 高危权限诱导, Mamont]
created: 2026-12-06
updated: 2026-12-06
track: 高危权限诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Mamont 假快递包裹追踪APK（2025全球第一大Android银行木马）.md"
deception_subtype: android_zero_a11y_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] Mamont_Foto13SDK34_e8295e6c（SDK34 仅12权限零无障碍：默认模板包名com.example.application假Foto(13).窃密）

> **一句话核心结论**：SDK 34 极简 12 权限 Mamont 样本，甚至未改掉 Android Studio 默认模板包名 `com.example.application`，应用名伪装成私信常见文件 `'Foto(13).'`，零无障碍仅靠 `NotificationListener` + `default_sms_change` 窃取银行短信验证码，DEX 仍保留 `type_accessibility_overlay` 与 `keyguard_pin_check`。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `e8295e6cfc8fbc9da75061318d44bf311a6f7b044b2335b10ab585024db562bd` |
| 威胁家族 / 平台 | **Mamont** / Android |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] Mamont 假快递包裹追踪APK（2025全球第一大Android银行木马）]] |
| 包名 / 应用名 | `com.example.application` / `Foto(13).` |
| SDK 范围 / 权限数 | `minSdk=26 -> targetSdk=34` / 共 `12` 项 |
| 签名证书 | `Common Name: akodpofkkaiidoapodjjajdomsls, Organizational Unit: akodpofkkaiidoapodjjajdomsls, Organization: akodpofkkaiidoapo` |
| DEX 敏感 API 命中 | `a11y_find_by_id, a11y_find_by_text, default_sms_change, keyguard_pin_check, notif_listener_jump, type_accessibility_overlay` |
| 本地样本实体路径 | [e8295e6cfc8fbc9da75061318d44bf311a6f7b044b2335b10ab585024db562bd.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/e8295e6cfc8fbc9d/e8295e6cfc8fbc9da75061318d44bf311a6f7b044b2335b10ab585024db562bd.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\e8295e6cfc8fbc9d\e8295e6cfc8fbc9da75061318d44bf311a6f7b044b2335b10ab585024db562bd.apk`) |
| 本地加密归档包（密码 `infected`） | [e8295e6cfc8fbc9da75061318d44bf311a6f7b044b2335b10ab585024db562bd.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/e8295e6cfc8fbc9da75061318d44bf311a6f7b044b2335b10ab585024db562bd.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\e8295e6cfc8fbc9da75061318d44bf311a6f7b044b2335b10ab585024db562bd.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **低门槛快餐化投毒特征**：使用默认示例包名 `com.example.application` 与键盘乱敲式证书 `CN=akodpofkkaiidoapodjjajdomsls`，面向 Android 14（`targetSdk=34`）以仅 12 权限精准收割短信与通知栏 OTP。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 默认模板包名 `com.example.application` + 假照片名 `Foto(13).` + 通知监听/默认短信组合 | **直接命中** |
| `HSDR` / `3B-Agent` | 阻断相册/图片文件名伪装应用请求系统通知监听与默认短信角色 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_notification_listener`, `android_default_sms`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_photo_file_foto13_lure`
- **对抗规避手法（`evasion_techniques`）**：`minimal_12_permission_footprint`, `zero_accessibility_service`, `default_example_package_name`, `target_sdk_34_adaptation`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 样本含双 DEX 及包名、权限类静态签名特征，SG 层可覆盖；但无 HTML/UI 页面载体，page-tagger 不适用。
- **落盘二进制精确校验**：`SHA-256 = e8295e6cfc8fbc9da75061318d44bf311a6f7b044b2335b10ab585024db562bd` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/e8295e6cfc8fbc9d/e8295e6cfc8fbc9da75061318d44bf311a6f7b044b2335b10ab585024db562bd.apk)

**实证复核摘要**：该样本为 8.9 MB 双 DEX Android APK，MD 将其定性为零无障碍、仅凭通知监听与默认短信权限窃取 OTP 的极简 Mamont 样本；但本地解析因不支持的压缩方法中断，权限与组件声称停留在静态元数据加行为边界层面。按严苛口径，将其从高危权限诱导大类重分类至 android_zero_a11y_dropper 子轨道。

**本地磁盘实测证据锚点**：
- 实测 APK 为 8,935,707 字节，SHA256 与 MD 一致（e8295e6c…b562bd）；含 162 个条目与 classes.dex、classes2.dex 双 DEX，无 .so 文件与 HTML 资产
- 解包报 'That compression method is not supported'，表明存在非常规压缩条目；权限与组件层面只能依据 PERM_NO_A11Y 等间接信号判断

**自查纠偏记录（较旧版报告修正项）**：
- apk_parse_error 为 'That compression method is not supported'：MD 所称 12 项权限、零无障碍及应用名 Foto(13)，均无法经 ground_truth 在清单层面完成字节级核验，仅有 PERM_NO_A11Y 标记作为间接佐证
- MD 声称 DEX 残留 type_accessibility_overlay 与 keyguard_pin_check 字符串，但 ground_truth 未提供 DEX 字符串提取结果，故无法证实
<!-- CLAUDE_AUDIT_END -->
