---
title: "[sample] Android_TurkishInatTV_A11yVpnBanker_5e0eb996（土耳其热门影视马甲İnat TV银行木马：泄露AOSP测试密钥+无障碍手势自动点击+VPN+设备管理员锁机）"
category: 密码框诱导
platform: Android
family: Turkish-A11yVpnBanker
sha256: 5e0eb996bb8b15c4de184678e4cc0b022529d0aaa95e6b42ccf652ff2bd30a83
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\5e0eb996bb8b15c4\5e0eb996bb8b15c4de184678e4cc0b022529d0aaa95e6b42ccf652ff2bd30a83.apk"
local_archive_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\5e0eb996bb8b15c4de184678e4cc0b022529d0aaa95e6b42ccf652ff2bd30a83.zip"
source_pool: MalwareBazaar_Live
first_seen: "2025-2026"
attack_surface:
  - android_fake_iptv_streaming_banker
  - android_a11y_gesture_and_vpn_hijack
coercion_mechanisms:
  - popular_turkish_inat_tv_free_streaming_lure
evasion_techniques:
  - leaked_aosp_test_key_signing
  - dual_a11y_plus_vpn_service_and_device_admin_lock
solvable_layers:
  - SG
  - HSDR
  - page-tagger
  - 3B-Agent
parent_event: "[事件] 土耳其仿冒HGS高速过路费欠费短信高仿政务网页盗刷银行卡.md"
analyzed_at: 2026-12-07
wave: overnight-wave-23
---

# [sample] Android_TurkishInatTV_A11yVpnBanker_5e0eb996（土耳其热门影视马甲İnat TV银行木马：泄露AOSP测试密钥+无障碍手势自动点击+VPN+设备管理员锁机）

> **一句话画像**：冒充土耳其国民级免费影视/球赛应用 **`İnat TV`** 的银行窃密木马（`spiritual.validity.catering`，31 权限，SDK 29，泄露 AOSP 测试密钥 `android@android.com` 签名）：同时注册 `AccessibilityService` 与 `VpnService`，静态命中 `a11y_dispatch_gesture`、`a11y_global_action`、`a11y_window_content` 与 `device_admin_lock`，以黑屏/手势自动化盗转土耳其网银。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `5e0eb996bb8b15c4de184678e4cc0b022529d0aaa95e6b42ccf652ff2bd30a83` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android` / `Turkish-A11yVpnBanker` |
| 样本来源池 | `MalwareBazaar_Live`（实样已永久落盘本地仓库） |
| 原始文件名 / 首次捕获 / 体积 | `5e0eb996bb8b15c4de184678e4cc0b022529d0aaa95e6b42ccf652ff2bd30a83.apk` / `2025-2026` / `3,952,999` 字节 |
| 包名 / 显示名 / SDK / 权限数 | `spiritual.validity.catering` / `İnat TV` / `SDK 29` / `31 项` |
| 签名证书 / BadPack / DEX 命中 | `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android,` / `badpack=False` / `a11y_dispatch_gesture, a11y_find_by_id, a11y_find_by_text, a11y_global_action, a11y_window_content, device_admin_lock` |
| 本地解包实体路径 | [5e0eb996bb8b15c4de184678e4cc0b022529d0aaa95e6b42ccf652ff2bd30a83.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/5e0eb996bb8b15c4/5e0eb996bb8b15c4de184678e4cc0b022529d0aaa95e6b42ccf652ff2bd30a83.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\5e0eb996bb8b15c4\5e0eb996bb8b15c4de184678e4cc0b022529d0aaa95e6b42ccf652ff2bd30a83.apk`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [5e0eb996bb8b15c4de184678e4cc0b022529d0aaa95e6b42ccf652ff2bd30a83.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/5e0eb996bb8b15c4de184678e4cc0b022529d0aaa95e6b42ccf652ff2bd30a83.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\5e0eb996bb8b15c4de184678e4cc0b022529d0aaa95e6b42ccf652ff2bd30a83.zip`) |
| 挂载主事件档案 | [[[事件] 土耳其仿冒HGS高速过路费欠费短信高仿政务网页盗刷银行卡]] |

## 2. 实际攻击手法与静态逆向实证

- **土耳其本地热门消费应用投毒实证**：依托高需求盗版影视入口绕过官方商店分发，结合无障碍手势点击与本地 VPN 拦截银行风控通信。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_fake_iptv_streaming_banker, android_a11y_gesture_and_vpn_hijack`
  - 诱导/胁迫机制：`popular_turkish_inat_tv_free_streaming_lure`
  - 规避与对抗特征：`leaked_aosp_test_key_signing, dual_a11y_plus_vpn_service_and_device_admin_lock`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验官方包名-真证书绑定、泄露 AOSP 测试密钥 / NP 南京默认证书 / `CN=Th` 团伙指纹、Unicode 跨字符集同形字归一化、BadPack ZIP 篡改、零无障碍极简 `HCE`/`VpnService`/`InMemoryDexLoader` 结构及 SVG/HTML 混淆脚本特征。
  - **HSDR（高敏行为识别）**：实时监测 `BlackoutVpnService` 本地流量黑洞、纯内存 DEX 加载、`PackageInstaller` 会话安装、NFC APDU 转发、LaunchAgents 驻留及可疑后台遥测回传。
  - **page-tagger / 3B-Agent（语义研判）**：在真实渲染态识别 Booking Extranet 克隆、反 Burp 解码后的外贸登录页、MIME 德语发票域背离、假 `TWINT ID` 贴卡引导及假 `Google Meet` 安全补丁恐吓（并对无可见 UI 的浏览器内存漏洞路由页诚实划界为 `Out-of-Scope-UI-Boundary`）。
