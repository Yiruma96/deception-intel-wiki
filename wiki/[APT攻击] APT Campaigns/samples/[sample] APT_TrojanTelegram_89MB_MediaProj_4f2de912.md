---
title: "[sample] APT_TrojanTelegram_89MB_MediaProj_4f2de912（89.9MB重打包官方包名org.telegram.messenger：零无障碍声明+MediaProjection录屏+设备管理改密+动态DEX）"
category: APT攻击
platform: Android
family: Trojanized-Telegram-APT
sha256: 4f2de912db0bed6a882b61766e45a5f07003c040505456d36135a9d61c4a7e42
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\4f2de912db0bed6a\4f2de912db0bed6a882b61766e45a5f07003c040505456d36135a9d61c4a7e42.apk"
local_archive_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\4f2de912db0bed6a882b61766e45a5f07003c040505456d36135a9d61c4a7e42.zip"
source_pool: MalwareBazaar_Live
first_seen: "2025-2026"
attack_surface:
  - apt_trojanized_telegram_official_pkg
  - android_mediaprojection_and_device_admin_spyware
coercion_mechanisms:
  - full_functional_telegram_89mb_impersonation
evasion_techniques:
  - zero_manifest_a11y_60_perms_sdk31
  - forged_single_char_cert_cn_je_o_1
  - mediaprojection_plus_device_admin_reset_pwd_plus_dynamic_dex
solvable_layers:
  - SG
  - HSDR
parent_event: "[APT] 木马化Telegram官方包名与区域定向Kodular间谍应用的免无障碍静默窃密行动.md"
analyzed_at: 2026-12-07
wave: overnight-wave-23
---

# [sample] APT_TrojanTelegram_89MB_MediaProj_4f2de912（89.9MB重打包官方包名org.telegram.messenger：零无障碍声明+MediaProjection录屏+设备管理改密+动态DEX）

> **一句话画像**：89.9 MB 完整重打包官方包名 **`org.telegram.messenger`** 的高危间谍实样（60 权限，SDK 31，伪造极简证书 `CN=je, OU=1, O=1, C=1`）：**Manifest 零无障碍服务注册**以绕过无障碍审查，却同时暗植 `mediaprojection_capture` 录屏、`device_admin_reset_pwd`、`package_installer_session` 与 `dynamic_dex_loader`，借真实可用聊天界面长期潜伏监控。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `4f2de912db0bed6a882b61766e45a5f07003c040505456d36135a9d61c4a7e42` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `Android` / `Trojanized-Telegram-APT` |
| 样本来源池 | `MalwareBazaar_Live`（实样已永久落盘本地仓库） |
| 原始文件名 / 首次捕获 / 体积 | `4f2de912db0bed6a882b61766e45a5f07003c040505456d36135a9d61c4a7e42.apk` / `2025-2026` / `89,981,574` 字节 |
| 包名 / 显示名 / SDK / 权限数 | `org.telegram.messenger` / `Telegram` / `SDK 31` / `60 项` |
| 签名证书 / BadPack / DEX 命中 | `Common Name: je, Organizational Unit: 1, Organization: 1, Locality: 1, State/Province: 1, Country: 1` / `badpack=False` / `a11y_find_by_text, device_admin_reset_pwd, dynamic_dex_loader, keyguard_pin_check, mediaprojection_capture, package_installer_session` |
| 本地解包实体路径 | [4f2de912db0bed6a882b61766e45a5f07003c040505456d36135a9d61c4a7e42.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/4f2de912db0bed6a/4f2de912db0bed6a882b61766e45a5f07003c040505456d36135a9d61c4a7e42.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\4f2de912db0bed6a\4f2de912db0bed6a882b61766e45a5f07003c040505456d36135a9d61c4a7e42.apk`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [4f2de912db0bed6a882b61766e45a5f07003c040505456d36135a9d61c4a7e42.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/4f2de912db0bed6a882b61766e45a5f07003c040505456d36135a9d61c4a7e42.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\4f2de912db0bed6a882b61766e45a5f07003c040505456d36135a9d61c4a7e42.zip`) |
| 挂载主事件档案 | [[[APT] 木马化Telegram官方包名与区域定向Kodular间谍应用的免无障碍静默窃密行动]] |

## 2. 实际攻击手法与静态逆向实证

- **官方包名签名错配 + 零无障碍全功能重打包实证**：对标 `SG`“头部即时通讯官方包名-真证书强绑定”规则可 100% 检出，同时揭示仅盯 `AccessibilityService` 必然漏报此类重打包间谍客户端。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`apt_trojanized_telegram_official_pkg, android_mediaprojection_and_device_admin_spyware`
  - 诱导/胁迫机制：`full_functional_telegram_89mb_impersonation`
  - 规避与对抗特征：`zero_manifest_a11y_60_perms_sdk31, forged_single_char_cert_cn_je_o_1, mediaprojection_plus_device_admin_reset_pwd_plus_dynamic_dex`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验官方包名-真证书绑定、泄露 AOSP 测试密钥 / NP 南京默认证书 / `CN=Th` 团伙指纹、Unicode 跨字符集同形字归一化、BadPack ZIP 篡改、零无障碍极简 `HCE`/`VpnService`/`InMemoryDexLoader` 结构及 SVG/HTML 混淆脚本特征。
  - **HSDR（高敏行为识别）**：实时监测 `BlackoutVpnService` 本地流量黑洞、纯内存 DEX 加载、`PackageInstaller` 会话安装、NFC APDU 转发、LaunchAgents 驻留及可疑后台遥测回传。
  - **page-tagger / 3B-Agent（语义研判）**：在真实渲染态识别 Booking Extranet 克隆、反 Burp 解码后的外贸登录页、MIME 德语发票域背离、假 `TWINT ID` 贴卡引导及假 `Google Meet` 安全补丁恐吓（并对无可见 UI 的浏览器内存漏洞路由页诚实划界为 `Out-of-Scope-UI-Boundary`）。
