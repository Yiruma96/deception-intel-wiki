---
title: "Android 15（SDK 35）2026-12 俄语 GolosRu 零无障碍 11 权限投放器（VpnService + Session 实样）"
type: sample_analysis
track: "高危权限诱导"
platform: "Android"
family: "GolosRu-SessionDropper"
sha256: "799636d72b0b0d09b41c971754d248b55045a4cdd14bf903737e95d1a959b52f"
first_seen: "2026-12-06"
source_pool: "live_malwarebazaar"
parent_event: "[事件] 2026年Q2至Q3安卓Mamont与Creduz银行木马大规模转向Dropper壳化分发绕过受限设置统计实证.md"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\799636d72b0b0d09\799636d72b0b0d09b41c971754d248b55045a4cdd14bf903737e95d1a959b52f.apk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\799636d72b0b0d09b41c971754d248b55045a4cdd14bf903737e95d1a959b52f.zip"
attack_surface: ["Android-PackageInstaller-Session-Dropper", "Android-VpnService-Lure"]
coercion_mechanisms: ["russian-media-voice-app-lure", "percentage-install-progress-coaching"]
evasion_techniques: ["sdk35-zero-a11y-11perm-dropper", "package-installer-session-restricted-bypass", "obfuscated-r-prefix-arsc-keys"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# Android 15（SDK 35）2026-12 俄语 GolosRu 零无障碍 11 权限投放器（VpnService + Session 实样）

> **实测定位**：Wave 42 真实在野样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `799636d72b0b0d09b41c971754d248b55045a4cdd14bf903737e95d1a959b52f` |
| **原始交付文件名 / 归档** | `aether_s2_25u5At2fk_799636d72b0b.apk` |
| **归属家族 / 赛道** | `GolosRu-SessionDropper` / **高危权限诱导**（`Android`） |
| **首次捕获 / 归档日期** | `2026-12-06`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `108,866` 字节 |
| **本地落盘路径（永久留存）** | [799636d72b0b0d09b41c971754d248b55045a4cdd14bf903737e95d1a959b52f.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/799636d72b0b0d09/799636d72b0b0d09b41c971754d248b55045a4cdd14bf903737e95d1a959b52f.apk) |
| **本地归档路径** | [799636d72b0b0d09b41c971754d248b55045a4cdd14bf903737e95d1a959b52f.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/799636d72b0b0d09b41c971754d248b55045a4cdd14bf903737e95d1a959b52f.zip) |
| **父级事件档案** | [[[事件] 2026年Q2至Q3安卓Mamont与Creduz银行木马大规模转向Dropper壳化分发绕过受限设置统计实证]] |

## 2. 核心发现摘要

2026-12-06 捕获的俄语媒体/语音题材 Android 15 极简投放器 **`GolosRu`**（`pkg=com.dataflow.tracker`，`targetSdk=35`，11 权限，`a11y=0`，`vpn=1`）。与同日 `BestVPN` 一阶段（`a2ca87cf`）及 `WWVPN`（`4bd98941`）采用完全一致的 `r_<12字符>` ARSC 混淆模板（`r_kfhbvhdbxxao -> Installing (%1$d%%...)`），并在 DEX 命中 `package_installer_session`、`vpn_service_prepare` 与 `webview_js_interface`，证明同一俄语地下 Android 15 Dropper 生成器已横向赋能多类本土媒体与 VPN 马甲。

## 3. 逆向与静态结构实证

- 跨题材共享 Android 15 Dropper 工厂：包名 `com.dataflow.tracker`（同产线 `WWVPN` 用 `com.dataflow.pro`），均以 11 权限 `SDK 35` + `vpn=1` + `package_installer_session` + `r_<12字符>` 进度条文案绕过受限设置。

## 4. 完整诱导与攻击链还原

以俄语新闻/语音客户端 `GolosRu` 诱导侧载 -> 展示百分比安装进度条掩护调用 `PackageInstaller$Session` 释放二阶段高权远控主体 -> 同步诱导开启 `VpnService` 劫持流量。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`Android-PackageInstaller-Session-Dropper`, `Android-VpnService-Lure`
- **诱导心理机制**：`russian-media-voice-app-lure`, `percentage-install-progress-coaching`
- **对抗逃逸特征**：`sdk35-zero-a11y-11perm-dropper`, `package-installer-session-restricted-bypass`, `obfuscated-r-prefix-arsc-keys`
- **分层落地判定**：`SG` 针对 `com.dataflow.*` + `r_<12字符>` 混淆 ARSC + `SDK 35` 极简 `package_installer_session` 投放器一网打尽整个同源产线；`HSDR` 阻断 `Session.commit()` 静默释包。
