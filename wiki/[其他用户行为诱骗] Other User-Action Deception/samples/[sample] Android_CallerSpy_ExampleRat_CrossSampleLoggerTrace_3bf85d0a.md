---
title: "[sample] Android_CallerSpy_ExampleRat_CrossSampleLoggerTrace_3bf85d0a（CallerSpy键录实样com.example.rat：空白闪退保活+零引导裸名无障碍+跨样本抄袭痕迹eventcapture/camacc+虚拟屏录屏全套原语）"
category: 密码框诱导
platform: Android
family: CallerSpy
sha256: 3bf85d0aff5ddc0c57e43b879631ee692d98d01f5c964336471f1cdfe0d291f8
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\CallerSpy__3bf85d0aff.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\CallerSpy__3bf85d0aff"
source_pool: Pool03_StaticOnly
attack_surface: ["sms_contacts_harvest", "mic_camera_capture"]
coercion_mechanisms: ["blank_crash_facade_lurk", "zero_in_app_guidance"]
evasion_techniques: ["dual_test_signing_cert", "boot_persistence"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-31
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] Android_CallerSpy_ExampleRat_CrossSampleLoggerTrace_3bf85d0a（CallerSpy键录实样com.example.rat：空白闪退保活+零引导裸名无障碍+跨样本抄袭痕迹eventcapture/camacc+虚拟屏录屏全套原语）

> **一句话画像**：`CallerSpy` 间谍/键录实样 `rat`（`com.example.rat`，21 项权限，双 `CN=test` 证书）：启动页空白闪退后台保活，零应用内引导与跳转，但其静态 `logger.xml` 遗留抄袭自他人样本的目标包 `com.example.andres.eventcapture`、运行期 `onServiceConnected` 又动态改写目标为 `com.camacc`，并全套内置 `keyguard_pin_check`、`mediaprojection_capture`、`type_accessibility_overlay` 与 `virtual_display` 等高危凭据窃取原语。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `3bf85d0aff5ddc0c57e43b879631ee692d98d01f5c964336471f1cdfe0d291f8` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android/APK` / `CallerSpy` |
| 样本来源池 / 年份 / 静态可见性 | `Pool03_StaticOnly` / `2019` / `clear` |
| 包名 / 显示名 / TargetSDK | `com.example.rat` / `rat` / `SDK 22` |
| 权限数 / 无障碍 / 设备管理 / VPN | `21` 项 / `a11y=0` / `admin=0` / `vpn=0` |
| 签名证书 Subject | `Common Name: test, Organizational Unit: test, Organization: test, Locality: test, State/Province: test, Country: test; Common Name: test, Organizational Unit: test, Organization: test, Locality: test, State/Province: test, Country: test` |
| DEX 高危原语命中 | `a11y_find_by_id, a11y_find_by_text, keyguard_pin_check, mediaprojection_capture, type_accessibility_overlay, virtual_display` |
| 本地 APK 实体路径 | [CallerSpy__3bf85d0aff.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/CallerSpy__3bf85d0aff.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\CallerSpy__3bf85d0aff.apk`) |
| 本地 UTG/静态审计目录 | [CallerSpy__3bf85d0aff](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/CallerSpy__3bf85d0aff) · [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/CallerSpy__3bf85d0aff/静态审计报告.md) |
| 挂载主事件档案 | [[[事件] Snake Keylogger 假SWIFT回单XLS附件键盘记录窃密木马]] |

## 2. 实际攻击手法与静态逆向实证

- **运行期动态覆写 `AccessibilityServiceInfo` 目标包实证**：静态 XML 写死监听单一无关包名（易欺骗浅层静态范围审计），实际在 `onServiceConnected()` 运行期重写 `packageNames` 扩展窃密目标。
- **全套截屏/覆盖/锁屏原语**：虽表现为简陋测试版（`com.example.rat` / `CN=test`），但已完整装配锁屏与虚拟屏凭据截取 API。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_accessibility_passive_keylogger, android_mediaprojection_capture, android_virtual_display_hijack`
  - 诱导/胁迫机制：`blank_crash_facade_background_lurk, bare_rat_unlabelled_a11y_entry`
  - 规避与对抗特征：`cross_sample_copy_paste_package_target_override, dual_cn_test_signing_certs, zero_in_app_guidance_lurk`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：检出 `CN=test` 测试证书 + `logger.xml` 无说明裸配置 + 代码内调用 `setServiceInfo` 动态篡改监听包名 + 虚拟屏/录屏/覆盖组合。
  - **HSDR（高敏行为识别）**：在运行期捕获无障碍服务动态扩大监听包名范围并读取密码框/发起录屏。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 不含 SG：实测 ui_pwd_hits、urls、html_assets 均为空，无任何用户可见密码框、网页登录页或覆盖层，属纯后台窃密面，SG 无可判定表面。
- **落盘二进制精确校验**：`SHA-256 = 3bf85d0aff5ddc0c57e43b879631ee692d98d01f5c964336471f1cdfe0d291f8` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/CallerSpy__3bf85d0aff.apk)

**实证复核摘要**：该样本为未加固的单 dex Android APK，权限集中于短信/联系人/通话记录/麦克风/摄像头等后台采集面，但静态实测不存在任何密码框、登录页或覆盖层，不能归入密码框诱导子轨。受静态审计边界限制，MD 所述无障碍键录与跨样本抄袭证据无法由 ground_truth 复核。

**本地磁盘实测证据锚点**：
- 实测为单 dex APK（classes.dex，总 3,473,436 字节，packer_hits 为空，sha256 与 MD 一致），manifest 22 项权限含 READ_SMS、READ_CONTACTS、READ_CALL_LOG、RECORD_AUDIO、CAMERA、PROCESS_OUTGOING_CALLS。
- ui_pwd_hits、urls、html_assets 均为空，META-INF 存在双 RSA 证书文件（5EB78A10.RSA/FDC4ADE0.RSA），且含 RECEIVE_BOOT_COMPLETED、FOREGROUND_SERVICE 保活权限。

**自查纠偏记录（较旧版报告修正项）**：
- 分类为[密码框诱导]且 flags 含 CRED_NO_OVERLAY，实测 ui_pwd_hits 为空、无任何密码 UI 资产，类目与行为不符。
- MD 声称无障碍被动键录，但 a11y_and_perm_hits 仅含 READ_SMS/READ_CONTACTS，未检出 BIND_ACCESSIBILITY_SERVICE/AccessibilityService，无障碍滥用口径无法复核。
- MD 所列 mediaprojection/虚拟屏录屏与跨样本目标包字符串在 ground_truth 中无 URL/HTML 等对应证据，无法核实。
<!-- CLAUDE_AUDIT_END -->
