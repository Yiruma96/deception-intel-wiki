---
title: "Android 仿免费直播软件 LiveNetTV（13 权限无障碍 + 动态 DEX + PackageInstaller Session 投放实样）"
type: sample_analysis
track: "高危权限诱导"
platform: "Android"
family: "LiveNetTV-Trojan-Dropper"
sha256: "e6e736df1923c47f6624dab18bf6a341995b5e756395256aa0b3f4c43594481a"
first_seen: "2021-02-12"
source_pool: "live_malwarebazaar"
parent_event: "[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马.md"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\e6e736df1923c47f\e6e736df1923c47f6624dab18bf6a341995b5e756395256aa0b3f4c43594481a.apk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\e6e736df1923c47f6624dab18bf6a341995b5e756395256aa0b3f4c43594481a.zip"
attack_surface: ["Android-Accessibility-Abuse", "Android-PackageInstaller-Session-Dropper"]
coercion_mechanisms: ["pirated-iptv-livestream-app-lure"]
evasion_techniques: ["compact-13-permission-a11y-dropper", "dynamic-dex-loader", "package-installer-session", "leaked-aosp-testkey"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# Android 仿免费直播软件 LiveNetTV（13 权限无障碍 + 动态 DEX + PackageInstaller Session 投放实样）

> **实测定位**：Wave 41 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `e6e736df1923c47f6624dab18bf6a341995b5e756395256aa0b3f4c43594481a` |
| **原始交付文件名 / 归档** | `LiveNetTV_4.7.4_Release.apk` |
| **归属家族 / 赛道** | `LiveNetTV-Trojan-Dropper` / **高危权限诱导**（`Android`） |
| **首次捕获 / 归档日期** | `2021-02-12`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `1,341,795` 字节 |
| **本地落盘路径（永久留存）** | [e6e736df1923c47f6624dab18bf6a341995b5e756395256aa0b3f4c43594481a.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/e6e736df1923c47f/e6e736df1923c47f6624dab18bf6a341995b5e756395256aa0b3f4c43594481a.apk) |
| **本地归档路径** | [e6e736df1923c47f6624dab18bf6a341995b5e756395256aa0b3f4c43594481a.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/e6e736df1923c47f6624dab18bf6a341995b5e756395256aa0b3f4c43594481a.zip) |
| **父级事件档案** | [[[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马]] |

## 2. 核心发现摘要

冒充热门第三方免费电视直播软件 **`LiveNetTV`** 的精简无障碍投放器（随机双段十六进制包名 `com.cff4fcb7fa3ebdc13f.c8b4069c84dcba20f7`，仅 13 权限，`a11y=1`，泄露 AOSP 测试钥签发）。由于免费 IPTV 直播软件天然游离于官方应用商店之外、用户已养成自行侧载 APK 的习惯，攻击者借此高转化入口结合 `AccessibilityService`、`dynamic_dex_loader` 与 `package_installer_session` 实现免用户干预的二阶段木马静默安装。

## 3. 逆向与静态结构实证

- 双核静默投放链：仅 13 项权限即同时配备 `a11y=1` + `dynamic_dex_loader` + `package_installer_session`，获授无障碍后可自动点击二阶段 APK 安装确认框。
- 十六进制随机包名与泄露 AOSP 证书直接暴露其黑产重打包本质。

## 4. 完整诱导与攻击链还原

第三方直播站分发假 `LiveNetTV` -> 诱开无障碍声称用于遥控/切源优化 -> 后台借 `dynamic_dex_loader` 与 `PackageInstaller$Session` 静默安装二阶段银行/远控木马并由无障碍自动点选确认。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`Android-Accessibility-Abuse`, `Android-PackageInstaller-Session-Dropper`
- **诱导心理机制**：`pirated-iptv-livestream-app-lure`
- **对抗逃逸特征**：`compact-13-permission-a11y-dropper`, `dynamic-dex-loader`, `package-installer-session`, `leaked-aosp-testkey`
- **分层落地判定**：`SG` 针对免费影视/IPTV 马甲 + 十六进制随机包名 + 泄露 AOSP 证书 + `a11y + package_installer_session` 直接判黑；`HSDR` 拦截无障碍服务在系统包安装器界面执行自动点击。
