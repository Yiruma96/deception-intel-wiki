---
title: "Android 2026-02 FantasyHub 西里尔同形字 ТikТоk18.（9 权限零无障碍 PackageInstaller Session 投放器实样）"
type: sample_analysis
track: 高危权限诱导
platform: Android
family: "FantasyHub"
sha256: 2a5f808f305334a0cfec1daa7290ace649079ab9c6dbed43f77ffdccb55c6e31
first_seen: "2026-02-06"
source_pool: live_malwarebazaar
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] TikTok Pro利用应用下架热点借短信链接诱装骗取相机电话权限并弹高仿Facebook登录页监控案.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\2a5f808f305334a0\\2a5f808f305334a0cfec1daa7290ace649079ab9c6dbed43f77ffdccb55c6e31.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\2a5f808f305334a0cfec1daa7290ace649079ab9c6dbed43f77ffdccb55c6e31.zip"
attack_surface: ["android_session_dropper", "native_loader_so"]
coercion_mechanisms: ["homoglyph_app_name_lure", "adult_app_lure"]
evasion_techniques: ["encrypted_manifest", "zero_a11y_dropper"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] TikTok Pro利用应用下架热点借短信链接诱装骗取相机电话权限并弹高仿Facebook登录页监控案.md"
deception_subtype: android_zero_a11y_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Android 2026-02 FantasyHub 西里尔同形字 ТikТоk18.（9 权限零无障碍 PackageInstaller Session 投放器实样）

> **实测定位**：Wave 38 真实在野样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `2a5f808f305334a0cfec1daa7290ace649079ab9c6dbed43f77ffdccb55c6e31` |
| **原始交付文件名 / 归档** | `TikTok18.apk` |
| **归属家族 / 赛道** | `FantasyHub` / **高危权限诱导**（`Android`） |
| **首次捕获 / 归档日期** | `2026-02-06`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `8,633,097` 字节 |
| **本地落盘路径（永久留存）** | [2a5f808f305334a0cfec1daa7290ace649079ab9c6dbed43f77ffdccb55c6e31.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/2a5f808f305334a0/2a5f808f305334a0cfec1daa7290ace649079ab9c6dbed43f77ffdccb55c6e31.apk) |
| **本地归档路径** | [2a5f808f305334a0cfec1daa7290ace649079ab9c6dbed43f77ffdccb55c6e31.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/2a5f808f305334a0cfec1daa7290ace649079ab9c6dbed43f77ffdccb55c6e31.zip) |
| **父级事件档案** | [[[事件] TikTok Pro利用应用下架热点借短信链接诱装骗取相机电话权限并弹高仿Facebook登录页监控案]] |

## 2. 核心发现摘要

2026-02-06 捕获的俄语地下 MaaS **`FantasyHub`** 一阶段投放器（`pkg=com.pc07b68963.ikk18`，应用名 **`ТikТоk18.`** 混入西里尔字母 `Т`/`о` 逃避品牌监控）。该样本仅申报 9 项权限、`targetSdk=34`、`a11y=0`，核心职责是通过 **`PackageInstaller$Session`** API 以会话流方式静默/半自动释放二阶段高危木马，从而绕过 Android 13–15 对直接侧载 APK 的 Restricted Settings 限制。

## 3. 逆向与静态结构实证

- 经典受限设置绕过架构：仅 9 项极简权限且零无障碍声明，DEX 精准命中 `package_installer_session`，ARSC 内置多语言安装闭环提示（`error_prepare_install`、`install_cancelled_message`、`app_already_installed_message`、`Erreur`/`Error`），用户取消安装即反复催促重试。
- 同形字与区域证书：应用名 `ТikТоk18.` 检出 `CYRILLIC + LATIN` 同形混排；签名证书来自塞尔维亚地区标识（`CN=main_app, O=Org, C=RS`），符合俄语/东欧 Telegram 黑产分发特征。
- 与 Wave 31 Android 16 零无障碍 `TikTok18+`（`a1416a25`）形成跨家族印证：成人短视频诱饵已成为 2026 年 Android Session Dropper 最主流社工入口之一。

## 4. 完整诱导与攻击链还原

Telegram 群组以“成人版 TikTok18”诱导下载仅 9 权限的极简外衣 APK -> 规避商店与静态无障碍查杀 -> 运行后请求“允许安装未知应用”并通过 `PackageInstaller$Session` 释放二阶段真正远控/银行木马以绕过 Restricted Settings。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Android-PackageInstaller-Session-Dropper`, `Android-Homoglyph-Social-Engineering`
- **诱导心理机制**：`adult-tiktok18-app-lure`, `cyrillic-latin-homoglyph-app-name`, `multi-language-install-retry-prompt`
- **对抗逃逸特征**：`zero-a11y-9perm-dropper`, `package-installer-session-restricted-bypass`, `mixed-cyrillic-latin-label`, `serbian-self-signed-cert`
- **分层落地判定**：`SG` 针对极简权限（<=10）+ 热门品牌西里尔同形字 + `PackageInstaller$Session` 投放原语构建 Dropper 专项模型；`HSDR` 在侧载应用触发 `PackageInstaller.Session.commit()` 释放隐藏内置 APK 时立即阻断二阶段落地；`page-tagger` 拦截反复弹窗催促“继续安装更新”的循环引导；`3B-Agent` 关联安装源与内置加密 APK 负载定性。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 清单加密，ground_truth 没有可核验的 UI 密码框或钓鱼页证据，SG 判定不成立。
- **落盘二进制精确校验**：`SHA-256 = 2a5f808f305334a0cfec1daa7290ace649079ab9c6dbed43f77ffdccb55c6e31` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/2a5f808f305334a0/2a5f808f305334a0cfec1daa7290ace649079ab9c6dbed43f77ffdccb55c6e31.apk)

**实证复核摘要**：8.63MB APK 内含 metamasam_loader 原生库与单一 dex，形态符合一阶段投放器；但清单加密导致权限声明和 UI 文案无法从 ground_truth 字节核验，零无障碍判定依赖批次标记且缺少 a11y 命中，静态结论有边界。

**本地磁盘实测证据锚点**：
- APK 共 8,633,097 字节，只含 1 个 classes.dex，并带有 lib/arm64-v8a 与 lib/armeabi-v7a 两套 libmetamask_loader.so 原生加载器
- 实测 META-INF/A95F5A45.RSA 自签证书；AndroidManifest.xml 被告知加密，无法提取，权限与无障碍声明只能凭批次标记 PERM_NO_A11Y 旁证

**自查纠偏记录（较旧版报告修正项）**：
- MD 所述“9 权限 + 西里尔同形字”无法核验：实测 AndroidManifest.xml 加密（apk_parse_error），ground_truth 未提供 manifest_permissions 与 a11y_and_perm_hits
- ground_truth 缺少 total_dex_bytes/packer_hits 字段，无法确认是否加固
<!-- CLAUDE_AUDIT_END -->
