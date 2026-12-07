---
title: "LightSpy APT WifiList.framework（泄露中文注释混淆脚本 confuse.sh 与 Wi-Fi 钥匙串窃取插件实样）"
type: sample_analysis
track: APT攻击
platform: iOS
family: "LightSpy"
sha256: a933b89ec88f0fea6fa2d6f137a7393fe270ef4a294b8fdb3fe73e307614247f
archive_sha256: "65061258e65d68d42835180845767763868cb3e6b2fd8262c0148a015d0b4ad5"
first_seen: "2025-02-18"
source_pool: local_malwarebazaar_mac
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] LightSpy iOS WebKit漏洞模块化插件监控与破坏行动.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\a933b89ec88f0fea\\WifiList.framework.zip"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\a933b89ec88f0fea6fa2d6f137a7393fe270ef4a294b8fdb3fe73e307614247f.zip"
attack_surface: ["ios_framework_plugin", "objc_symbol_obfuscation_pipeline", "wifi_reconnaissance_surface"]
coercion_mechanisms: ["no_user_facing_coercion_verified", "post_compromise_reconnaissance"]
evasion_techniques: ["bash_symbol_obfuscation_confuse_sh", "sqlite_symbol_dedup", "modular_framework_plugin_architecture"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] LightSpy iOS WebKit漏洞模块化插件监控与破坏行动.md"
deception_subtype: other
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# LightSpy APT WifiList.framework（泄露中文注释混淆脚本 confuse.sh 与 Wi-Fi 钥匙串窃取插件实样）

> **实测定位**：Wave 37 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `a933b89ec88f0fea6fa2d6f137a7393fe270ef4a294b8fdb3fe73e307614247f` |
| **原始交付文件名 / 归档** | `WifiList.framework.zip` |
| **归属家族 / 赛道** | `LightSpy` / **APT攻击**（`iOS/macOS`） |
| **首次捕获 / 归档日期** | `2025-02-18`（来源：`local_malwarebazaar_mac`） |
| **实测样本大小** | `95,614` 字节 |
| **本地落盘路径（永久留存）** | [WifiList.framework.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/a933b89ec88f0fea/WifiList.framework.zip) |
| **本地归档路径** | [a933b89ec88f0fea6fa2d6f137a7393fe270ef4a294b8fdb3fe73e307614247f.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/malwarebazaar/a933b89ec88f0fea6fa2d6f137a7393fe270ef4a294b8fdb3fe73e307614247f.zip) |
| **父级事件档案** | [[[APT] LightSpy iOS WebKit漏洞模块化插件监控与破坏行动]] |

## 2. 核心发现摘要

2025-02-18 捕获的 **`LightSpy` APT** 无线网络侦察与密码窃取框架 `WifiList.framework.zip`（93 KB，39 成员，`CFBundleIdentifier=xxxxxx.WifiList`，针对 `iphoneos14.3` / `MinimumOSVersion 11.0`）。该样本出现重大 **OPSEC 打包失误**：构建目录中的符号混淆流水线 **`confuse.sh`** 与未混淆函数清单 **`func.list`** 竟被原样打入生产 Framework，脚本内直接保留中文开发注释 **`#维护数据库方便日后作排重`**，完整揭示了 LightSpy 团队采用 SQLite + `#define` 头文件自动化混淆 ObjC 符号的工程内幕。

## 3. 逆向与静态结构实证

- 中文开发注释 OPSEC 铁证：`WifiList.framework/confuse.sh` 原文包含 `TABLENAME=symbols`、`STRING_SYMBOL_FILE="func.list"`、`HEAD_FILE="$PROJECT_DIR/$PROJECT_NAME/codeObfuscation.h"` 与中文注释 **`#维护数据库方便日后作排重`**（通过 `sqlite3` 维护映射表防符号碰撞）。
- 未混淆功能清单全曝光：`func.list` 完整列出 `GetWifiHistroy`（含拼写错误 `Histroy`）、`GetWifiScanList`、`keychain_wifi_password`、`ConvetTime`（含拼写错误 `Convet`）、`UtilNetworksManager`、`associateWithEncNetwork`、`SendOverPackage` 等核心函数名。
- 混淆后 Mach-O 实证对照：`WifiList` 主二进制（137,264 B）中对应类与方法已被替换为 16 位随机字母（如 `-[NZcuzBfxPUMRqqwY SSID]`、`-[NZcuzBfxPUMRqqwY BSSID]`、`+[WifiList TWGKJTQvkALKTrdX:fromID:]`），仍明文保留诊断格式串 `%@ SSID: %@ Encryption Model: %@ Channel: %i CurrentNetwork: %i Hidden: %i Associating: %i`。
- 全栈模块矩阵闭环：连同 Wave 32 三插件与 Wave 34–35 三插件，本库已实测落盘 LightSpy **8 大独立 Framework 模块**。

## 4. 完整诱导与攻击链还原

水坑攻击或零日 WebKit 链加载 LightSpy 核心 `light.framework` -> 云端按需下发 `WifiList.framework` 动态装载 -> 调用私有 Wi-Fi 扫描与 `keychain_wifi_password` 提取周围 SSID/BSSID 地理指纹及已保存 Wi-Fi 密码 -> 经 `SendOverPackage` 回传 C2。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`iOS-macOS-Modular-Spyware-Framework`, `WiFi-Keychain-Location-Recon`
- **诱导心理机制**：`watering-hole-webkit-delivery`, `silent-wifi-location-harvest`
- **对抗逃逸特征**：`automated-objc-symbol-obfuscation`, `sqlite-symbol-dedup-pipeline`, `modular-plugin-architecture`
- **分层落地判定**：`SG` 针对 Apple Framework 出现占位 `CFBundleIdentifier`（`xxxxxx.*`）、随机 16 字节 ObjC 类名分布或残留 `confuse.sh`/`func.list` 直接判定为 APT 间谍模块；`HSDR` 在非系统网络偏好进程读取 Wi-Fi 钥匙串凭证与高频扫描 BSSID 时实时阻断；`3B-Agent` 关联 LightSpy 插件接口规范（`execCmd:Argv:`、`getCmdTypeWithCmd:`、`GetPluginDescribe`）实现家族全模块通杀识别。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 除构建期混淆脚本与 Info.plist 外，WifiList 主二进制无可核验窃密字符串，SG 静态层不成立。
- **落盘二进制精确校验**：`SHA-256 = a933b89ec88f0fea6fa2d6f137a7393fe270ef4a294b8fdb3fe73e307614247f` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a933b89ec88f0fea/WifiList.framework.zip)

**实证复核摘要**：本地字节核验为 95,614 字节、32 成员的 iOS Framework 归档，confuse.sh 实测为调用 sqlite3/openssl 的 Objective-C 符号混淆脚本并含中文注释『维护数据库方便日后作排重』，与原报告『泄露中文注释混淆脚本』的描述吻合。但 WifiList 主二进制无 Wi-Fi、钥匙串或位置窃取的明文证据，原报告 39 成员计数、archive_sha256 亦与实测不符。静态层仅能确认工程遗留物与模块化框架形态，无法确认窃密行为细节。

**本地磁盘实测证据锚点**：
- 归档实测 95,614 字节，解包 32 个成员，含 WifiList 主二进制、confuse.sh、func.list 与 CocoaLumberjack 头文件。
- confuse.sh（1,022 字节）实测为 bash 符号混淆脚本，内嵌中文注释『维护数据库方便日后作排重』，调用 sqlite3 建表并与 openssl rand 生成随机符号。
- Info.plist 实测 CFBundleIdentifier=xxxxxx[.]WifiList、MinimumOSVersion 11.0、Xcode 12.3（DTXcode 1230）及 arm64 平台字段。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 称 39 个成员，实测 total_members=32。
- 原 MD 的 archive_sha256 6506… 与磁盘实测 a933… 不一致。
- Wi-Fi 钥匙串/位置窃取行为无 ground_truth 二进制字符串支撑，主二进制 WifiList 未出现在可核验载荷明细中。
<!-- CLAUDE_AUDIT_END -->
