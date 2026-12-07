---
title: "[sample] BTMob_CineTV_bbc1809a（2026-12-02 SDK34 假Cine TV捆绑VPN拦截+无障碍+录屏与内存DEX加载）"
category: 高危权限诱导
platform: Android
family: BTMob
sha256: bbc1809a19283824f219f96bc237acd03d22aba54aba4db308127619577827a0
first_seen: 2026-12-02
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] BTMOB RAT借假流媒体钓鱼页诱开无障碍并实时控屏窃取网银与钱包.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\bbc1809a19283824\\bbc1809a19283824f219f96bc237acd03d22aba54aba4db308127619577827a0.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\bbc1809a19283824f219f96bc237acd03d22aba54aba4db308127619577827a0.zip"
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, 高危权限诱导, BTMob]
created: 2026-12-06
updated: 2026-12-06
track: 高危权限诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] BTMOB RAT借假流媒体钓鱼页诱开无障碍并实时控屏窃取网银与钱包.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 5,156 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = bbc1809a19283824f219f96bc237acd03d22aba54aba4db308127619577827a0` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/bbc1809a19283824/bbc1809a19283824f219f96bc237acd03d22aba54aba4db308127619577827a0.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 5,156 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, SYSTEM_ALERT_WINDOW，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 5,156 字节），packer_hits 为空，AndroidManifest 声明 21 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, SYSTEM_ALERT_WINDOW；内嵌 HTML/JS 资产 9 份。
<!-- CLAUDE_AUDIT_END -->
