---
title: "[sample] Android_AhMyth_2025Sep_AllOnesCert_15PermSpyware_cdd0d2e6（2025-09-13 AhMyth免无障碍远控实样hhh.apk：全1畸形自签证书+15权限通话录音拍照短信全监控）"
category: 高危权限诱导
platform: Android/APK
family: AhMyth
sha256: cdd0d2e6639bfb11299b168748c77bced8821075c6cb04ed4b1f888a369228fd
archive_sha256: 93d87a36e33964b03183f9aa380c276eee83108af9e505402611fa7582433a9b
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\cdd0d2e6639bfb11\cdd0d2e6639bfb11299b168748c77bced8821075c6cb04ed4b1f888a369228fd.apk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\cdd0d2e6639bfb11299b168748c77bced8821075c6cb04ed4b1f888a369228fd.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface:
  - android_zero_a11y_audio_camera_sms_spy
  - android_open_source_rat_abuse
coercion_mechanisms:
  - sideloaded_spyware_runtime_permission_grant_lure
evasion_techniques:
  - all_ones_x509_cert_cn1_ou1_o1_c1
  - sdk23_legacy_15_perms_zero_a11y
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] AhMyth开源远控伪装俾路支音乐电台Radio Balouch两度打入Google Play诱导通讯与录音权限案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-36
---

# [sample] Android_AhMyth_2025Sep_AllOnesCert_15PermSpyware_cdd0d2e6（2025-09-13 AhMyth免无障碍远控实样hhh.apk：全1畸形自签证书+15权限通话录音拍照短信全监控）

> **一句话画像**：**2025-09-13** 捕获的开源移动远控 **`AhMyth`** 在野实样 `hhh.apk`（`ahmyth.mine.king.ahmyth`，`SDK 23`，15 项权限，`a11y=0`）：证书全部 6 个字段敷衍填写为 **`1`（`CN=1, OU=1, O=1, L=1, ST=1, C=1`）**，仅凭 15 项常规隐私权限（`CAMERA`、`RECORD_AUDIO`、`READ_CALL_LOG`、`READ/SEND_SMS`）即完成全面间谍监控，代表免无障碍开源 RAT 生态的持续活跃。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `cdd0d2e6639bfb11299b168748c77bced8821075c6cb04ed4b1f888a369228fd` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android/APK` / `AhMyth` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `hhh.apk` / `2025-09-13` / `269,899` 字节 |
| 包名 / 显示名 / TargetSDK | `ahmyth.mine.king.ahmyth` / `'AhMyth'` / `SDK 23` |
| 权限数 / 无障碍 / 设备管理 / VPN | `15` 项 / `a11y=0` / `admin=0` / `vpn=0` |
| 签名证书 Subject | `Common Name: 1, Organizational Unit: 1, Organization: 1, Locality: 1, State/Province: 1, Country: 1` |
| DEX 高危原语命中 | `packed_or_minimal` |
| 本地解包实体路径 | [cdd0d2e6639bfb11299b168748c77bced8821075c6cb04ed4b1f888a369228fd.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/cdd0d2e6639bfb11/cdd0d2e6639bfb11299b168748c77bced8821075c6cb04ed4b1f888a369228fd.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\cdd0d2e6639bfb11\cdd0d2e6639bfb11299b168748c77bced8821075c6cb04ed4b1f888a369228fd.apk`) |
| 本地加密归档包（密码 `infected`） | [cdd0d2e6639bfb11299b168748c77bced8821075c6cb04ed4b1f888a369228fd.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/cdd0d2e6639bfb11299b168748c77bced8821075c6cb04ed4b1f888a369228fd.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\cdd0d2e6639bfb11299b168748c77bced8821075c6cb04ed4b1f888a369228fd.zip`) |
| 挂载主事件档案 | [[[事件] AhMyth开源远控伪装俾路支音乐电台Radio Balouch两度打入Google Play诱导通讯与录音权限案]] |

## 2. 实际攻击手法与静态逆向实证

- **全 `1` 敷衍证书 + 低 SDK 降级**：与本库 Wave 31 全空证书 `TrickMo`、全 `test` 证书 `CallerSpy` 共同印证黑产自签证书的统计异常分布（`SG` 证书质量评分高价值特征）。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_zero_a11y_audio_camera_sms_spy, android_open_source_rat_abuse`
  - 诱导/胁迫机制：`sideloaded_spyware_runtime_permission_grant_lure`
  - 规避与对抗特征：`all_ones_x509_cert_cn1_ou1_o1_c1, sdk23_legacy_15_perms_zero_a11y`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接命中 `ahmyth.mine.king.ahmyth` 家族包名 + 全 `1` 异常自签证书 + `SDK 23` 隐私全量监控权限集。
  - **HSDR（高敏行为识别）**：拦截无前台交互的后台服务调用麦克风录音、静默拍照及外传短信/通话记录。
