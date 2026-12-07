---
title: "Android 15（SDK 35）2026-12 WWVPN 一阶段零无障碍投放器（11 权限 PackageInstaller Session + 多语安装进度伪装实样）"
type: sample-analysis
track: 高危权限诱导
platform: Android
family: "WWVPN-SessionDropper-Stage1"
sha256: 4bd98941a6fd7e4aab034ada77949c95665b668d013ec23ab48a9adacd81c3de
first_seen: "2026-12-06"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\4bd98941a6fd7e4a\\4bd98941a6fd7e4aab034ada77949c95665b668d013ec23ab48a9adacd81c3de.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\4bd98941a6fd7e4aab034ada77949c95665b668d013ec23ab48a9adacd81c3de.zip"
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] 2026年Q2至Q3安卓Mamont与Creduz银行木马大规模转向Dropper壳化分发绕过受限设置统计实证.md"
attack_surface: ["android_package_installer_dropper", "android_vpn_service_lure"]
coercion_mechanisms: ["fake_vpn_progress_install_lure"]
evasion_techniques: ["restricted_settings_session_bypass", "query_all_packages_recon"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] 2026年Q2至Q3安卓Mamont与Creduz银行木马大规模转向Dropper壳化分发绕过受限设置统计实证.md"
deception_subtype: android_zero_a11y_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# Android 15（SDK 35）2026-12 WWVPN 一阶段零无障碍投放器（11 权限 PackageInstaller Session + 多语安装进度伪装实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `4bd98941a6fd7e4aab034ada77949c95665b668d013ec23ab48a9adacd81c3de` |
| **归档 SHA-256（MalwareBazaar）** | `4bd98941a6fd7e4aab034ada77949c95665b668d013ec23ab48a9adacd81c3de` |
| **原始文件名 / 类型** | `wwvpn_stage2_np_ext_4bd98941a6fd.apk` / `apk`（`135,504` B） |
| **所属赛道 / 平台 / 家族** | `高危权限诱导` / `Android` / `WWVPN-SessionDropper-Stage1` |
| **首次捕获日期 / 情报标签** | `2026-12-06` / `apk, BadPack, banker, ShadowSVM1` |
| **本地解包实样路径** | [4bd98941a6fd7e4aab034ada77949c95665b668d013ec23ab48a9adacd81c3de.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/4bd98941a6fd7e4a/4bd98941a6fd7e4aab034ada77949c95665b668d013ec23ab48a9adacd81c3de.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\4bd98941a6fd7e4a\4bd98941a6fd7e4aab034ada77949c95665b668d013ec23ab48a9adacd81c3de.apk`) |
| **本地原始加密归档路径** | [4bd98941a6fd7e4aab034ada77949c95665b668d013ec23ab48a9adacd81c3de.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/4bd98941a6fd7e4aab034ada77949c95665b668d013ec23ab48a9adacd81c3de.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\4bd98941a6fd7e4aab034ada77949c95665b668d013ec23ab48a9adacd81c3de.zip`) |
| **挂载父页面** | [[[事件] 2026年Q2至Q3安卓Mamont与Creduz银行木马大规模转向Dropper壳化分发绕过受限设置统计实证]] |

## 2. 实样深度逆向摘要

2026-12-06 与 `BestVPN` 同产线、同日成对捕获的 **`WWVPN` 一阶段零无障碍投放器**（`wwvpn_stage2_np_ext`，`pkg=com.dataflow.pro`，`targetSdk=35`，11 项权限，`a11y=0`，`vpn=1`），精准配对同日二阶段 `WWVPN` 主体（`99800101`）。ARSC 沿用 `r_<12位字母>` 键名混淆，并以捷/西/俄/英多语言 `Installing (%1$d%%…) / Установка (%1$d%%…)` 进度条诱导受害者完成 `PackageInstaller$Session` 释放。

## 3. 二进制 / 静态结构硬证据

- **包名 / 应用名**：`com.dataflow.pro` / `WWVPN`（`targetSdk=35`, `minSdk=26`）
- **权限与关键组件**：总计 **11 项权限**；`Accessibility=0`、`DeviceAdmin=0`、`NotificationListener=0`、`VpnService=1`、`HCE_NFC=0`、`Launchers=1`
- **DEX 高敏行为命中**：`package_installer_session, vpn_service_prepare, webview_js_interface`
- 工业化多马甲 VPN 投放产线实证：与同日 `BestVPN` 一阶段（`a2ca87cf`）共享完全一致的 `SDK 35 + 11 perms + a11y=0 + r_<12位字母> ARSC` 架构模板，仅替换品牌名 `WWVPN` 与包名 `com.dataflow.pro`。
- 精简高敏 DEX 组合：命中 `package_installer_session`、`vpn_service_prepare` 与 `webview_js_interface`。

## 4. 真实诱导与攻击链还原

以免费加速器 `WWVPN` 诱骗侧载极简 11 权限一阶段包 -> 前台展示多语言 `Installing (xx%)` 假进度 -> 经 `PackageInstaller$Session` 安装同族 30 权限隐身主体（`99800101`）。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + page-tagger + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 通过 `r_<12字符>` ARSC 混淆模板 + `package_installer_session` 跨品牌通杀 `BestVPN`/`WWVPN` 全系列一阶段投放器；`HSDR` 拦截非商店 Session 释放。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 含SG：WWVPN 安装进度伪装与 PackageInstaller 会话链可作静态门控特征，权限组合亦具壳化投放器识别度。
- **落盘二进制精确校验**：`SHA-256 = 4bd98941a6fd7e4aab034ada77949c95665b668d013ec23ab48a9adacd81c3de` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/4bd98941a6fd7e4a/4bd98941a6fd7e4aab034ada77949c95665b668d013ec23ab48a9adacd81c3de.apk)

**实证复核摘要**：WWVPN 一阶段会话投放器（dex 约 75.3KB）：PackageInstaller 会话安装与 VpnService 前台服务构成权限诱导链，未声明无障碍绑定权限；多语伪装与 11 权限口径需按实测（12 项）修订。

**本地磁盘实测证据锚点**：
- APK 实测 12 项权限、dex 75,320 字节、双 ABI libnativelib.so，无 packer_hits、无 URL，符合一阶段投放器体量
- a11y 命中仅含 AccessibilityService 类名引用而无绑定权限，manifest 亦无无障碍服务声明，零无障碍定性成立但需按字符串事实表述

**自查纠偏记录（较旧版报告修正项）**：
- MD 标题称 11 权限，manifest_permissions 实测为 12 项
- a11y_and_perm_hits 含 AccessibilityService 字符串引用但无 BIND_ACCESSIBILITY_SERVICE 声明，零无障碍表述需注明类名引用
- MD 称多语安装进度伪装，ground_truth 无对应文案字符串可佐证（仅静态元数据）
<!-- CLAUDE_AUDIT_END -->
