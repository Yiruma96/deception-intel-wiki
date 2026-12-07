---
title: "[sample] SharkBot (com.ltdevelopergroups.litecleaner.m / 218c6e23) Play商店假清理杀软LiteCleaner M+25套Lottie动效与A4+Session投放器逆向剖析"
category: "[高危权限诱导] Permission Inducement"
date: "2026-12-06"
family: "SharkBot"
platform: Android
sha256: 218c6e2327c8342192dc58c6e793fc3d5cba7f15e4b2f188c98cd4ba48bf244a
package: "com.ltdevelopergroups.litecleaner.m"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] SharkBot 假杀软上架Play商店与本机ATS自动填单转账木马.md"
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\218c6e2327c83421\\218c6e2327c8342192dc58c6e793fc3d5cba7f15e4b2f188c98cd4ba48bf244a.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\218c6e2327c8342192dc58c6e793fc3d5cba7f15e4b2f188c98cd4ba48bf244a.zip"
sample_on_disk: true
attack_surface: ["android_play_store_dropper", "android_overlay"]
coercion_mechanisms: ["fake_cleaner_antivirus_lure", "notification_cleanup_lure"]
evasion_techniques: ["zero_a11y_manifest", "large_polished_shell"]
solvable_layers: ["HSDR", "3B-Agent"]
track: 高危权限诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] SharkBot 假杀软上架Play商店与本机ATS自动填单转账木马.md"
deception_subtype: android_zero_a11y_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] SharkBot (`com.ltdevelopergroups.litecleaner.m` / `218c6e23`) Play 商店假清理杀软 `LiteCleaner M` + 25 套 Lottie 动效与 A4 + Session 投放器逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 归属事件 | **SharkBot Dropper (2022-11-24)** → [SharkBot 假杀软上架 Play 商店与 ATS 自动转账木马案](../[事件]%20SharkBot%20假杀软上架Play商店与本机ATS自动填单转账木马.md) |
| 完整 SHA-256 | `218c6e2327c8342192dc58c6e793fc3d5cba7f15e4b2f188c98cd4ba48bf244a` |
| 包名 / SDK / 大小 | `com.ltdevelopergroups.litecleaner.m` / `minSdk=21 → targetSdk=30` / `16,492,770` 字节 |
| 桌面伪装名 / 签名 | **`LiteCleaner M`**（曾上架 Google Play 的高拟真手机清理/杀毒外壳）｜ 证书：`CN=Romans Makarovs, C=XX` |
| 关键组件与 DEX 能力 | **Manifest 零无障碍服务！** 仅挂 `NotificationListener`（A4）；33 项权限含 `REQUEST_INSTALL_PACKAGES`, `PACKAGE_USAGE_STATS`, `SYSTEM_ALERT_WINDOW`, `WRITE_SETTINGS`；DEX 命中 `package_installer_session`, `notif_listener_jump`, `dynamic_dex_loader`, `a11y_find_by_text`, `webview_js_interface` |
| 视觉包装与诱导语料 | **25 套 Lottie 动画 JSON**（`antivirus_result.json`, `battery_scan.json`, `blue_done.json`）＋ **80 条精细诱导文案** |
| 本地落盘样本路径 | [218c6e23...apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/218c6e2327c83421/218c6e2327c8342192dc58c6e793fc3d5cba7f15e4b2f188c98cd4ba48bf244a.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\218c6e2327c83421\218c6e2327c8342192dc58c6e793fc3d5cba7f15e4b2f188c98cd4ba48bf244a.apk`) |
| 本地加密归档包 | [218c6e23...zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/218c6e2327c8342192dc58c6e793fc3d5cba7f15e4b2f188c98cd4ba48bf244a.zip)（密码 `infected`） |

## 2. Play 商店一阶段“假清理 + 真投放”的双重话术包装剖析

1. **25 套商业级 Lottie 动画打造假杀软/电池清理信任感**：样本投入高达 16.5 MB 的精细 UI 与 25 套 Lottie 动画（病毒扫描结果、电池优化、蓝勾完成），规避商店上架审核并让用户误信为专业清理工具。
2. **借“一键清理垃圾通知”诱开 A4 通知监听，再经 Session 投递二阶段无障碍银行木马**：
   - A4 诱导逐字原文：`Notificationbarcleanup_Guide1="Sort out spam notifications and clear them in one tap"` + 按钮 `Enable now`（触发 `notif_listener_jump` 窃取银行 OTP 与推送回复）；
   - 预埋无障碍引导语料：`accessibility_service_description="Tap on top right use to Accessiblility service."`、`accessibility_setting_permission="Grant permission to use accessibility service"`，配合 `package_installer_session` + `REQUEST_INSTALL_PACKAGES` 以“插件更新”名义拉起安装二阶段完整 SharkBot ATS 银行木马。

## 3. 面向检测体系的分层可解决性与评审边界

- **四层协同覆盖 Play Store 供应链一阶段 Dropper（✅）**：该样本精准刻画了高拟真商店投放器特征——虽然 Manifest 零无障碍，但 **SG** 检出“清理类应用同时具备 `NotificationListener` + `PackageInstaller.Session` + `dynamic_dex_loader` + 内含无障碍开关引导字符串”；**HSDR + 3B-Agent** 盯防其“诱导开启通知读取 + 后续拉起未知来源 APK 安装”的二阶段投递链。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 文档声称的无障碍引导字符串与 Lottie 动效未获 ground_truth 印证，仅有 password 字符串命中，SG 证据不足。
- **落盘二进制精确校验**：`SHA-256 = 218c6e2327c8342192dc58c6e793fc3d5cba7f15e4b2f188c98cd4ba48bf244a` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/218c6e2327c83421/218c6e2327c8342192dc58c6e793fc3d5cba7f15e4b2f188c98cd4ba48bf244a.apk)

**实证复核摘要**：同包名 LiteCleaner M 的另一变体（16.49MB、1204 条目），权限画像与 idx=0 一致，仍为零无障碍 Play 商店投放器壳。文档的 Lottie 与无障碍引导字符串等行为主张缺乏 ground_truth 证据，需按静态实测重写证据。

**本地磁盘实测证据锚点**：
- 实测 SHA256 218c6e23…48bf244a 匹配；APK 共 1204 条目、仅 1 个 classes.dex、16.49MB、无 so/html 资产、packer_hits 为空。
- a11y_and_perm_hits 与 idx=0 完全一致（SYSTEM_ALERT_WINDOW/REQUEST_INSTALL_PACKAGES/QUERY_ALL_PACKAGES/WRITE_SETTINGS/PACKAGE_USAGE_STATS），manifest 含 BIND_NOTIFICATION_LISTENER_SERVICE，无 BIND_ACCESSIBILITY_SERVICE。

**自查纠偏记录（较旧版报告修正项）**：
- 文档声称 a11y_grant_coaching_strings 与 25 套 Lottie 动效，但 ground_truth 仅给出 ui_pwd_hits 中的 password，相关字符串与资源计数未获实测印证
- MD 节选缺少 source 源池字段（E8-MISSING-SOURCE-POOL），证据溯源需补充
- 该样本与 idx=0 同包名 com.ltdevelopergroups.litecleaner.m 但哈希与体积不同（16.49MB），为同源多版本换壳且未在 MD 标注
<!-- CLAUDE_AUDIT_END -->
