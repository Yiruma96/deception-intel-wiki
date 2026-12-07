---
title: "Android 15（SDK 35）2026-12 BestVPN 一阶段零无障碍投放器（11 权限 PackageInstaller Session + 俄英双语更新催促实样）"
type: sample_analysis
track: 高危权限诱导
platform: Android
family: "BestVPN-SessionDropper-Stage1"
sha256: a2ca87cf4506cb624e66e3c89574b41ce7e59c4ee103e46c6006fa148fc4da1b
first_seen: "2026-12-06"
source_pool: live_malwarebazaar
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] 2026年Q2至Q3安卓Mamont与Creduz银行木马大规模转向Dropper壳化分发绕过受限设置统计实证.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\a2ca87cf4506cb62\\a2ca87cf4506cb624e66e3c89574b41ce7e59c4ee103e46c6006fa148fc4da1b.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\a2ca87cf4506cb624e66e3c89574b41ce7e59c4ee103e46c6006fa148fc4da1b.zip"
attack_surface: ["android_package_installer_dropper", "android_vpn_service_lure"]
coercion_mechanisms: ["fake_vpn_update_prompt"]
evasion_techniques: ["restricted_settings_session_bypass", "query_all_packages_recon"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] 2026年Q2至Q3安卓Mamont与Creduz银行木马大规模转向Dropper壳化分发绕过受限设置统计实证.md"
deception_subtype: android_zero_a11y_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# Android 15（SDK 35）2026-12 BestVPN 一阶段零无障碍投放器（11 权限 PackageInstaller Session + 俄英双语更新催促实样）

> **实测定位**：Wave 42 真实在野样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `a2ca87cf4506cb624e66e3c89574b41ce7e59c4ee103e46c6006fa148fc4da1b` |
| **原始交付文件名 / 归档** | `bestvpn_stage2_np_ext_a2ca87cf4506.apk` |
| **归属家族 / 赛道** | `BestVPN-SessionDropper-Stage1` / **高危权限诱导**（`Android`） |
| **首次捕获 / 归档日期** | `2026-12-06`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `996,443` 字节 |
| **本地落盘路径（永久留存）** | [a2ca87cf4506cb624e66e3c89574b41ce7e59c4ee103e46c6006fa148fc4da1b.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/a2ca87cf4506cb62/a2ca87cf4506cb624e66e3c89574b41ce7e59c4ee103e46c6006fa148fc4da1b.apk) |
| **本地归档路径** | [a2ca87cf4506cb624e66e3c89574b41ce7e59c4ee103e46c6006fa148fc4da1b.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/a2ca87cf4506cb624e66e3c89574b41ce7e59c4ee103e46c6006fa148fc4da1b.zip) |
| **父级事件档案** | [[[事件] 2026年Q2至Q3安卓Mamont与Creduz银行木马大规模转向Dropper壳化分发绕过受限设置统计实证]] |

## 2. 核心发现摘要

2026-12-06 同日成对捕获的 **`BestVPN` 两阶段受限设置绕过链——一阶段投放器**（`pkg=com.nexgen.hub`，`targetSdk=35`，仅 11 项权限、`a11y=0`、`vpn=1`，配对同日二阶段 `4fc57cbb`）。该样本通过极简 11 权限 + 零无障碍声明顺利落地 Android 15，启动即向用户弹出俄/英双语强催促更新框（`UPDATE / ОБНОВИТЬ`、`To continue using the app, you need...`、`Installing... / Установка...`），借 **`PackageInstaller$Session`** 将二阶段 30 权限全能无障碍木马写入系统以绕过 Restricted Settings。

## 3. 逆向与静态结构实证

- 同日双阶段完整物证闭环：本样本 `a2ca87cf`（一阶段：`SDK 35`、`11 perms`、`a11y=0`、`launchers=1`）与同日 `4fc57cbb`（二阶段：`SDK 34`、`30 perms`、`a11y=1 + notif=1 + vpn=1`、`launchers=0`）共享完全一致的 `r_<12位随机字母>` ARSC 混淆键命名规则，实证 2026-12 最新 Android 15 投放架构。
- 精简高能 DEX 命中：仅 11 项权限却命中 `package_installer_session`、`vpn_service_prepare`、`device_admin_lock` 与 `webview_js_interface`。

## 4. 完整诱导与攻击链还原

社交/广告投递仅 11 权限的极简 `BestVPN` -> 规避 Android 15 受限设置拦截 -> 首启弹出俄英双语“必须更新才可继续使用”强制弹窗 -> 通过 `PackageInstaller$Session` 安装同家族 30 权限隐身二阶段主体（`4fc57cbb`）。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Android-PackageInstaller-Session-Dropper`, `Android-VpnService-Lure`
- **诱导心理机制**：`fake-vpn-mandatory-update-prompt`, `bilingual-en-ru-install-coaching`
- **对抗逃逸特征**：`sdk35-zero-a11y-11perm-dropper`, `package-installer-session-restricted-bypass`, `obfuscated-r-prefix-arsc-keys`
- **分层落地判定**：`SG` 针对 `r_<12字符>` 混淆 ARSC + 强制 `UPDATE/ОБНОВИТЬ` 催装话术 + `package_installer_session` 在一阶段即阻断；`HSDR` 在侧载应用通过 `Session.commit()` 释放未知高权 APK 时拦截，彻底斩断受限设置绕过链。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 含SG：VPN 强制更新催促文案与 PackageInstaller 会话安装链可形成静态/文本门控信号。
- **落盘二进制精确校验**：`SHA-256 = a2ca87cf4506cb624e66e3c89574b41ce7e59c4ee103e46c6006fa148fc4da1b` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a2ca87cf4506cb62/a2ca87cf4506cb624e66e3c89574b41ce7e59c4ee103e46c6006fa148fc4da1b.apk)

**实证复核摘要**：Android 15（SDK35）BestVPN 一阶段投放器：以 VpnService 前台服务与 PackageInstaller 会话安装实施权限诱导，manifest 未声明无障碍绑定权限，零无障碍会话投放器定性成立；实测权限数（12）与 MD 口径（11）及无障碍表述存在需修订的差异。

**本地磁盘实测证据锚点**：
- APK 实测 12 项权限，dex 2,703,292 字节、双 ABI libnativelib.so，无 packer_hits，符合 SDK35 会话投放器画像
- a11y 命中仅含 AccessibilityService 类名引用而无绑定权限声明；唯一 URL 为 hxxps://youtrack[.]jetbrains[.]com/issue/KT-67202（库引用，已 defang）

**自查纠偏记录（较旧版报告修正项）**：
- MD 标题称 11 权限，manifest_permissions 实测为 12 项（含 BIND_VPN_SERVICE 与 FOREGROUND_SERVICE_SPECIAL_USE）
- a11y_and_perm_hits 含 AccessibilityService 字符串引用，但无 BIND_ACCESSIBILITY_SERVICE 声明且带 PERM_NO_A11Y 标记，MD“零无障碍”表述需补充类名引用事实
- 唯一 URL 为 Kotlin 缺陷跟踪页（KT-67202），非 C2
<!-- CLAUDE_AUDIT_END -->
