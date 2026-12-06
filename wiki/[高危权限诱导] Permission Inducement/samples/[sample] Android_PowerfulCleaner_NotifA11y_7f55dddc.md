---
title: "[sample] Android_PowerfulCleaner_NotifA11y_7f55dddc（Powerful Cleaner Antivirus 32权限双权劫持样本：伪Google Inc.证书+无障碍与通知监听联动）"
category: 高危权限诱导
platform: Android
family: Cleaner-A11yNotif
sha256: 7f55dddcfad05403f71580ec2e5acafdc8c9555e72f724eb1f9e37bf09b8cc0c
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\7f55dddcfad05403\7f55dddcfad05403f71580ec2e5acafdc8c9555e72f724eb1f9e37bf09b8cc0c.apk"
local_archive_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\7f55dddcfad05403f71580ec2e5acafdc8c9555e72f724eb1f9e37bf09b8cc0c.zip"
source_pool: MalwareBazaar_Live
first_seen: "2025-2026"
attack_surface:
  - android_cleaner_a11y_and_notif_listener_coercion
coercion_mechanisms:
  - fake_antivirus_cleaner_dual_permission_lure
evasion_techniques:
  - forged_google_inc_cert_sdk30
  - combined_a11y_global_action_and_notif_listener_jump
solvable_layers:
  - SG
  - HSDR
  - page-tagger
  - 3B-Agent
parent_event: "[事件] ExobotCompact（Fast Cleaner 2021）清垃圾伪装Android银行木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-23
---

# [sample] Android_PowerfulCleaner_NotifA11y_7f55dddc（Powerful Cleaner Antivirus 32权限双权劫持样本：伪Google Inc.证书+无障碍与通知监听联动）

> **一句话画像**：14.1 MB 伪装清理杀毒软件 `Powerful Cleaner, Antivirus`（`com.pagnotto28.sellsourcecode.supercleaner`，32 权限，SDK 30，伪造 `O=Google Inc.` 证书）：在商业换皮源码模板（`sellsourcecode`）中同时植入无障碍全局操作（`a11y_global_action`、`a11y_window_content`）与通知监听跳转（`notif_listener_jump`），收割短信/通知验证码并自动操作设置。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `7f55dddcfad05403f71580ec2e5acafdc8c9555e72f724eb1f9e37bf09b8cc0c` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android` / `Cleaner-A11yNotif` |
| 样本来源池 | `MalwareBazaar_Live`（实样已永久落盘本地仓库） |
| 原始文件名 / 首次捕获 / 体积 | `7f55dddcfad05403f71580ec2e5acafdc8c9555e72f724eb1f9e37bf09b8cc0c.apk` / `2025-2026` / `14,112,506` 字节 |
| 包名 / 显示名 / SDK / 权限数 | `com.pagnotto28.sellsourcecode.supercleaner` / `Powerful Cleaner, Antivirus` / `SDK 30` / `32 项` |
| 签名证书 / BadPack / DEX 命中 | `Common Name: Android, Organizational Unit: Android, Organization: Google Inc., Locality: Mountain View, State/` / `badpack=False` / `a11y_find_by_id, a11y_find_by_text, a11y_global_action, a11y_window_content, notif_listener_jump` |
| 本地解包实体路径 | [7f55dddcfad05403f71580ec2e5acafdc8c9555e72f724eb1f9e37bf09b8cc0c.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/7f55dddcfad05403/7f55dddcfad05403f71580ec2e5acafdc8c9555e72f724eb1f9e37bf09b8cc0c.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\7f55dddcfad05403\7f55dddcfad05403f71580ec2e5acafdc8c9555e72f724eb1f9e37bf09b8cc0c.apk`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [7f55dddcfad05403f71580ec2e5acafdc8c9555e72f724eb1f9e37bf09b8cc0c.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/7f55dddcfad05403f71580ec2e5acafdc8c9555e72f724eb1f9e37bf09b8cc0c.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\7f55dddcfad05403f71580ec2e5acafdc8c9555e72f724eb1f9e37bf09b8cc0c.zip`) |
| 挂载主事件档案 | [[[事件] ExobotCompact（Fast Cleaner 2021）清垃圾伪装Android银行木马]] |

## 2. 实际攻击手法与静态逆向实证

- **地下成品模板重打包实证**：包名保留 `sellsourcecode.supercleaner` 商业模板痕迹却挂伪造 Google Inc. 签名，结合无障碍与通知监听双高危通道实施权限劫持。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_cleaner_a11y_and_notif_listener_coercion`
  - 诱导/胁迫机制：`fake_antivirus_cleaner_dual_permission_lure`
  - 规避与对抗特征：`forged_google_inc_cert_sdk30, combined_a11y_global_action_and_notif_listener_jump`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验官方包名-真证书绑定、泄露 AOSP 测试密钥 / NP 南京默认证书 / `CN=Th` 团伙指纹、Unicode 跨字符集同形字归一化、BadPack ZIP 篡改、零无障碍极简 `HCE`/`VpnService`/`InMemoryDexLoader` 结构及 SVG/HTML 混淆脚本特征。
  - **HSDR（高敏行为识别）**：实时监测 `BlackoutVpnService` 本地流量黑洞、纯内存 DEX 加载、`PackageInstaller` 会话安装、NFC APDU 转发、LaunchAgents 驻留及可疑后台遥测回传。
  - **page-tagger / 3B-Agent（语义研判）**：在真实渲染态识别 Booking Extranet 克隆、反 Burp 解码后的外贸登录页、MIME 德语发票域背离、假 `TWINT ID` 贴卡引导及假 `Google Meet` 安全补丁恐吓（并对无可见 UI 的浏览器内存漏洞路由页诚实划界为 `Out-of-Scope-UI-Boundary`）。
