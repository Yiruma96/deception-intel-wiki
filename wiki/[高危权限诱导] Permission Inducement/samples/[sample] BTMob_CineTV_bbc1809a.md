---
title: "[sample] BTMob_CineTV_bbc1809a（2026-12-02 SDK34 假Cine TV捆绑VPN拦截+无障碍+录屏与内存DEX加载）"
category: 高危权限诱导
platform: Android
family: BTMob
sha256: bbc1809a19283824f219f96bc237acd03d22aba54aba4db308127619577827a0
first_seen: 2026-12-02
parent_event: "[[[事件] BTMOB RAT借假流媒体钓鱼页诱开无障碍并实时控屏窃取网银与钱包]]"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\bbc1809a19283824\bbc1809a19283824f219f96bc237acd03d22aba54aba4db308127619577827a0.apk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\bbc1809a19283824f219f96bc237acd03d22aba54aba4db308127619577827a0.zip"
attack_surface: ["android_accessibility", "android_vpn_service", "android_media_projection", "android_overlay"]
coercion_mechanisms: ["fake_streaming_app_lure", "multi_launcher_entry_camouflage"]
evasion_techniques: ["in_memory_dex_classloader", "target_sdk_34_adaptation", "ffmpeg_media_library_bloat_9mb", "android_debug_cert_abuse"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, 高危权限诱导, BTMob]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] BTMob_CineTV_bbc1809a（2026-12-02 SDK34 假Cine TV捆绑VPN拦截+无障碍+录屏与内存DEX加载）

> **一句话核心结论**：2026-12-02 最新 BTMob 样本（SDK 34，9.6 MB），伪装免费影视应用 `Cine TV` 并夹带大量音视频开源许可证文件膨胀伪装，同时声明无障碍服务、`DomainBlockerVpnService`、`FOREGROUND_SERVICE_MEDIA_PROJECTION` 并通过 `InMemoryDexClassLoader` 内存解密加载真实远控核心。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256 | `bbc1809a19283824f219f96bc237acd03d22aba54aba4db308127619577827a0` |
| 威胁家族 / 平台 | **BTMob** / Android |
| 捕获日期（MalwareBazaar） | `2026-12-02` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] BTMOB RAT借假流媒体钓鱼页诱开无障碍并实时控屏窃取网银与钱包]] |
| 包名 / 应用名 | `net.logic.manager` / `Cine TV` |
| SDK 范围 / 权限数 | `minSdk=14 -> targetSdk=34` / 共 `19` 项 |
| 签名证书 | `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: California, Country: US` |
| 本地样本实体路径 | [bbc1809a19283824f219f96bc237acd03d22aba54aba4db308127619577827a0.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/bbc1809a19283824/bbc1809a19283824f219f96bc237acd03d22aba54aba4db308127619577827a0.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\bbc1809a19283824\bbc1809a19283824f219f96bc237acd03d22aba54aba4db308127619577827a0.apk`) |
| 本地加密归档包（密码 `infected`） | [bbc1809a19283824f219f96bc237acd03d22aba54aba4db308127619577827a0.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/bbc1809a19283824f219f96bc237acd03d22aba54aba4db308127619577827a0.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\bbc1809a19283824f219f96bc237acd03d22aba54aba4db308127619577827a0.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **流媒体应用深度伪装**：包名 `net.logic.manager`，应用名 `Cine TV`，使用通用伪造证书 `CN=Android, O=Android`，体积 9.60 MB，内含 `license_x264.txt`、`license_x265.txt`、`license_libvidstab.txt` 等 20 份音视频库许可文件营造真实播放器假象，并注册 4 个 Launcher 入口。
- **高危服务四重组合**：适配 Android 14（`targetSdk=34`），仅声明 19 项精简权限但直击核心控制面：`SYSTEM_ALERT_WINDOW`、`FOREGROUND_SERVICE_MEDIA_PROJECTION`（实时屏幕捕获）、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`CAMERA`，并注册随机名无障碍服务 `net.logic.manager.tangentghbrhibhgopr` 与 `DomainBlockerVpnService`（用于阻断安全厂商域名或监控流量）。
- **无文件内存加载核心逻辑**：静态 DEX 检出 `dynamic_dex_loader` 与 `inmemory_dex_loader`，核心无障碍控屏与银行劫持逻辑在运行期纯内存解密加载。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 影视应用身份与“无障碍+VPN+录屏+InMemoryDexClassLoader”能力组合严重不匹配 | **直接命中** |
| `HSDR` | 捕获其冷启动后连续申请无障碍、悬浮窗、VPN 与 MediaProjection 的高敏权限链 | **直接命中** |
| `3B-Agent` | 结合流媒体前台场景校验权限必要性，阻断非辅助工具类应用的无障碍开启诱导 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_vpn_service`, `android_media_projection`, `android_overlay`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_streaming_app_lure`, `multi_launcher_entry_camouflage`
- **对抗规避手法（`evasion_techniques`）**：`in_memory_dex_classloader`, `target_sdk_34_adaptation`, `ffmpeg_media_library_bloat_9mb`, `android_debug_cert_abuse`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`
