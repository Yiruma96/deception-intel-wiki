---
title: "Android 2026-03 BankBot 土耳其相册诱饵 Fotoğraf（8 权限 Jetpack Compose Session 投放器实样）"
type: sample_analysis
track: 高危权限诱导
platform: Android
family: "BankBot"
sha256: cadcce6d4088c72fd0779d59d00f5753eaab585a263e3c92374df29ae767ac15
first_seen: "2026-03-23"
source_pool: live_malwarebazaar
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Tornado手电筒与纸牌游戏上架Google Play潜伏两小时定时弹窗诱导侧载安装BankBot银行木马案.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\cadcce6d4088c72f\\cadcce6d4088c72fd0779d59d00f5753eaab585a263e3c92374df29ae767ac15.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\cadcce6d4088c72fd0779d59d00f5753eaab585a263e3c92374df29ae767ac15.zip"
attack_surface: ["apk_install_session", "overlay_permission"]
coercion_mechanisms: ["turkish_photo_lure", "material3_clean_ui_camouflage"]
evasion_techniques: ["minimal_permission_profile", "compose_bloat_camouflage"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Tornado手电筒与纸牌游戏上架Google Play潜伏两小时定时弹窗诱导侧载安装BankBot银行木马案.md"
deception_subtype: android_zero_a11y_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Android 2026-03 BankBot 土耳其相册诱饵 Fotoğraf（8 权限 Jetpack Compose Session 投放器实样）

> **实测定位**：Wave 38 真实在野样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `cadcce6d4088c72fd0779d59d00f5753eaab585a263e3c92374df29ae767ac15` |
| **原始交付文件名 / 归档** | `Chrome.apk` |
| **归属家族 / 赛道** | `BankBot` / **高危权限诱导**（`Android`） |
| **首次捕获 / 归档日期** | `2026-03-23`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `2,441,463` 字节 |
| **本地落盘路径（永久留存）** | [cadcce6d4088c72fd0779d59d00f5753eaab585a263e3c92374df29ae767ac15.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/cadcce6d4088c72f/cadcce6d4088c72fd0779d59d00f5753eaab585a263e3c92374df29ae767ac15.apk) |
| **本地归档路径** | [cadcce6d4088c72fd0779d59d00f5753eaab585a263e3c92374df29ae767ac15.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/cadcce6d4088c72fd0779d59d00f5753eaab585a263e3c92374df29ae767ac15.zip) |
| **父级事件档案** | [[[事件] Tornado手电筒与纸牌游戏上架Google Play潜伏两小时定时弹窗诱导侧载安装BankBot银行木马案]] |

## 2. 核心发现摘要

2026-03-23 捕获的土耳其语相册诱饵 `BankBot` 一阶段 Dropper `Fotoğraf`（`pkg=com.android.bvyavue`，`targetSdk=34`，仅 8 项权限、`a11y=0`）。样本刻意采用现代 **Jetpack Compose + Material3** 框架构建外观干净的现代 UI（ARSC 充满标准 Material3 日期组件资源，证书 `CN=key_bvyavue` 与随机包名一一对应），掩护底层 `PackageInstaller$Session` 投放核心，与 Wave 36 `8166dfba` 共同实证 2026 年土耳其 `BankBot` 投放器的自动化“一包一签”工业化产线。

## 3. 逆向与静态结构实证

- 工业化一包一签铁证：包名后缀 `bvyavue` 与证书 `CN=key_bvyavue, OU=Development, O=AndroidDev` 严格联动，表明构建脚本每次编译均自动生成独立包名与匹配密钥库以对抗证书黑名单。
- 现代框架伪装降噪：引入完整 Jetpack Compose / Material3 库（含 `goo.gle/compose-feedback`、Material3 日期选择器资源），显著拉低恶意代码占比并模拟正规应用工程特征。
- 极简 8 权限投放器：零无障碍声明却同时命中 `package_installer_session` 与 `a11y_find_by_text`（为二阶段或引导点击“允许安装”服务）。

## 4. 完整诱导与攻击链还原

借短信/社交消息发送伪装照片查看器的 `Fotoğraf` APK -> 仅申请 8 项低敏权限降低警惕 -> 借现代 Material3 界面掩护引导授权未知来源安装并通过 `PackageInstaller$Session` 释放二阶段 `BankBot` 银行木马。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`Android-PackageInstaller-Session-Dropper`, `Android-Compose-UI-Camouflage`
- **诱导心理机制**：`turkish-photo-viewer-lure`, `clean-material3-ui-disguise`
- **对抗逃逸特征**：`minimal-8-permission-dropper`, `jetpack-compose-material3-bloat`, `package-installer-session-restricted-bypass`, `per-build-unique-cert`
- **分层落地判定**：`SG` 识别 `com.android.<随机7字符>` 冒充系统命名空间 + `CN=key_<同随机串>` 自动化构建指纹 + `PackageInstaller$Session`；`HSDR` 在运行期拦截未签名于官方商店的 Compose 应用执行 `Session.commit()` 释放未知 APK；`3B-Agent` 综合命名空间伪冒与二阶段释放行为阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 明文 manifest 与单一 dex 中可静态提取 SYSTEM_ALERT_WINDOW、REQUEST_INSTALL_PACKAGES 及包安装会话相关字符串，存在 SG 的静态检测面；但无 UI 密码框、无真实无障碍声明，SG 只能依据权限组合与投放器结构判断，信号强度中等。
- **落盘二进制精确校验**：`SHA-256 = cadcce6d4088c72fd0779d59d00f5753eaab585a263e3c92374df29ae767ac15` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/cadcce6d4088c72f/cadcce6d4088c72fd0779d59d00f5753eaab585a263e3c92374df29ae767ac15.apk)

**实证复核摘要**：该样本是未加壳、仅含单个 dex 的 Android 包安装会话投放器，静态实测仅见 8 项常规权限（含 REQUEST_INSTALL_PACKAGES 与 SYSTEM_ALERT_WINDOW），且无无障碍服务声明，a11y 与 AccessibilityNodeInfo 字符串来自框架残留。该样本应归入零无障碍投放器子轨，但 ground_truth 未提供 C2 地址或 BankBot 载荷证据，其诱骗文案与真实窃密行为仍受静态边界限制。

**本地磁盘实测证据锚点**：
- 实测 APK 为 2,441,463 字节，含 175 个 zip 条目与单个 classes.dex（1,207,200 字节）；packer_hits 为空，仅含 androidx 图形 .so，说明既未加壳，也不属于零 dex 的静态不可解场景。
- manifest_permissions 共 8 项：DUMP、FOREGROUND_SERVICE、FOREGROUND_SERVICE_SPECIAL_USE、INTERNET、POST_NOTIFICATIONS、REQUEST_INSTALL_PACKAGES、SYSTEM_ALERT_WINDOW、WAKE_LOCK，不含 BIND_ACCESSIBILITY_SERVICE；实测 URL 仅 hxxps://goo[.]gle/compose-feedback 与 hxxps://issuetracker[.]google[.]com/issues/297974033、/300280216。

**自查纠偏记录（较旧版报告修正项）**：
- MD 将其归入“高危权限诱导”与无障碍相关手法，但实测 manifest_permissions 不含 BIND_ACCESSIBILITY_SERVICE；a11y_and_perm_hits 中的 AccessibilityService、AccessibilityNodeInfo 更可能来自 Compose/AndroidX 框架的字符串，PERM_NO_A11Y 标记成立，因此其实际应归为零无障碍投放器。
- ground_truth 中仅出现 Google 框架链接，未见 BankBot 载荷的 C2 地址或下载地址；MD 所称 session restricted bypass（绕过会话安装限制）与 per-build unique cert（每构建唯一证书）无法由静态实测字段直接证实，证书仅见 META-INF/KEY_BVYA.RSA。
<!-- CLAUDE_AUDIT_END -->
