---
title: "Android 2026-11 AndroRAT 伪装 Google Service Framework（SDK 22 降级 + 录屏/虚拟屏/锁屏 PIN 6 项 DEX 原语实样）"
type: sample-analysis
track: "高危权限诱导"
platform: "Android"
family: "AndroRAT-ScreenSpy"
sha256: "b3ae61c01e9a1be1cc1c6b39d2bb6158f2a0f99de7ab16bff2c48973b3885e40"
first_seen: "2026-11-18"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\b3ae61c01e9a1be1\b3ae61c01e9a1be1cc1c6b39d2bb6158f2a0f99de7ab16bff2c48973b3885e40.apk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\b3ae61c01e9a1be1cc1c6b39d2bb6158f2a0f99de7ab16bff2c48973b3885e40.zip"
parent_page: "[事件] BankBot-YNRK仿冒数字身份核验覆盖层诱开无障碍并输入银行凭据.md"
attack_surface: ["Android-MediaProjection-ScreenSpy", "Android-VirtualDisplay-Abuse", "Android-Legacy-SDK22-Downgrade"]
coercion_mechanisms: ["fake-google-service-framework-system-disguise"]
evasion_techniques: ["targetsdk22-runtime-permission-bypass", "zero-a11y-manifest-6dex-screen-control", "android-debug-cert-signing"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# Android 2026-11 AndroRAT 伪装 Google Service Framework（SDK 22 降级 + 录屏/虚拟屏/锁屏 PIN 6 项 DEX 原语实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `b3ae61c01e9a1be1cc1c6b39d2bb6158f2a0f99de7ab16bff2c48973b3885e40` |
| **归档 SHA-256（MalwareBazaar）** | `b3ae61c01e9a1be1cc1c6b39d2bb6158f2a0f99de7ab16bff2c48973b3885e40` |
| **原始文件名 / 类型** | `test.apk` / `apk`（`2,332,330` B） |
| **所属赛道 / 平台 / 家族** | `高危权限诱导` / `Android` / `AndroRAT-ScreenSpy` |
| **首次捕获日期 / 情报标签** | `2026-11-18` / `androrat, apk, opendir, signed` |
| **本地解包实样路径** | [b3ae61c01e9a1be1cc1c6b39d2bb6158f2a0f99de7ab16bff2c48973b3885e40.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/b3ae61c01e9a1be1/b3ae61c01e9a1be1cc1c6b39d2bb6158f2a0f99de7ab16bff2c48973b3885e40.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\b3ae61c01e9a1be1\b3ae61c01e9a1be1cc1c6b39d2bb6158f2a0f99de7ab16bff2c48973b3885e40.apk`) |
| **本地原始加密归档路径** | [b3ae61c01e9a1be1cc1c6b39d2bb6158f2a0f99de7ab16bff2c48973b3885e40.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/b3ae61c01e9a1be1cc1c6b39d2bb6158f2a0f99de7ab16bff2c48973b3885e40.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\b3ae61c01e9a1be1cc1c6b39d2bb6158f2a0f99de7ab16bff2c48973b3885e40.zip`) |
| **挂载父页面** | [[[事件] BankBot-YNRK仿冒数字身份核验覆盖层诱开无障碍并输入银行凭据]] |

## 2. 实样深度逆向摘要

2026-11-18 实时捕获的 `AndroRAT` 演进实样 `Google Service Framework`（`pkg=com.example.reverseshell2`）。样本故意将 **`targetSdk` 降级至 `22`（Android 5.1）** 以在老旧设备绕过运行时动态弹窗，且 Manifest 中 `a11y=0`、仅 16 项权限，但 DEX 内仍集成 **`mediaprojection_capture`、`virtual_display`、`type_accessibility_overlay`、`keyguard_pin_check`、`a11y_find_by_id`、`a11y_find_by_text` 共 6 项高危交互劫持原语**，并使用 `CN=Android Debug` 证书签发。

## 3. 二进制 / 静态结构硬证据

- **包名 / 应用名**：`com.example.reverseshell2` / `Google Service Framework`（`targetSdk=22`, `minSdk=16`）
- **权限与关键组件**：总计 **16 项权限**；`Accessibility=0`、`DeviceAdmin=0`、`NotificationListener=0`、`VpnService=0`、`HCE_NFC=0`、`Launchers=1`
- **DEX 高敏行为命中**：`a11y_find_by_id, a11y_find_by_text, keyguard_pin_check, mediaprojection_capture, type_accessibility_overlay, virtual_display`
- **签名证书主体**：`Common Name: Android Debug, Organizational Unit: Android, Organization: US, Locality: US, State/Province: US, Country: US`（SHA-256: `1E 08 A9 03 AE F9 C3 A7 21 51 0B 64 EC 76 4D 01 D3 D0 94 EB 95 41 61 B6 25 44 EA 8F 18 7B 59 53`）
- 系统服务名伪装 + 调试证书：`app_name = Google Service Framework`，包名暴露源码原型 `com.example.reverseshell2`，签名 `CN=Android Debug, O=US`。
- 零无障碍清单声明但含全套录屏与虚拟屏 DEX 原语：`a11y=0` 却命中 `mediaprojection_capture` + `virtual_display` + `keyguard_pin_check`。

## 4. 真实诱导与攻击链还原

以系统组件更新名义诱骗安装 `Google Service Framework` -> 借低 SDK 绕过部分权限弹窗 -> 后台建立反向 Shell 并触发录屏/虚拟屏窃取锁屏密码与敏感画面。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对 `Google Service Framework` 仿冒名 + `Android Debug` 证书 + `reverseshell` 包名与录屏原语直接判黑；`HSDR` 阻断非系统应用申请 `MediaProjection`。
