---
title: "Android 2025-04 仿谷歌游戏组件 Play Games Extension（仅 7 权限零无障碍却藏 7 项高危 DEX 原语实样）"
type: sample_analysis
track: 高危权限诱导
platform: Android
family: "Android-MinimalPerm-SessionDropper"
sha256: 3055fc207f21d4140249a3eb3efcdea047dfe005a4c23388ab917ffe3a8515d7
first_seen: "2025-04-21"
source_pool: live_malwarebazaar
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\3055fc207f21d414\\3055fc207f21d4140249a3eb3efcdea047dfe005a4c23388ab917ffe3a8515d7.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\3055fc207f21d4140249a3eb3efcdea047dfe005a4c23388ab917ffe3a8515d7.zip"
attack_surface: ["package_installer_dropper", "boot_persistence"]
coercion_mechanisms: ["fake_official_component_lure"]
evasion_techniques: ["minimal_permission_footprint", "zero_accessibility_declaration"]
solvable_layers: ["SG", "HSDR"]
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马.md"
deception_subtype: android_zero_a11y_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Android 2025-04 仿谷歌游戏组件 Play Games Extension（仅 7 权限零无障碍却藏 7 项高危 DEX 原语实样）

> **实测定位**：Wave 41 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `3055fc207f21d4140249a3eb3efcdea047dfe005a4c23388ab917ffe3a8515d7` |
| **原始交付文件名 / 归档** | `3055fc207f21d4140249a3eb3efcdea047dfe005a4c23388ab917ffe3a8515d7.apk` |
| **归属家族 / 赛道** | `Android-MinimalPerm-SessionDropper` / **高危权限诱导**（`Android`） |
| **首次捕获 / 归档日期** | `2025-04-21`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `1,656,334` 字节 |
| **本地落盘路径（永久留存）** | [3055fc207f21d4140249a3eb3efcdea047dfe005a4c23388ab917ffe3a8515d7.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/3055fc207f21d414/3055fc207f21d4140249a3eb3efcdea047dfe005a4c23388ab917ffe3a8515d7.apk) |
| **本地归档路径** | [3055fc207f21d4140249a3eb3efcdea047dfe005a4c23388ab917ffe3a8515d7.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/3055fc207f21d4140249a3eb3efcdea047dfe005a4c23388ab917ffe3a8515d7.zip) |
| **父级事件档案** | [[[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马]] |

## 2. 核心发现摘要

2025-04-21 捕获的极简权限反差样本 `Play Games Extension`（`pkg=com.karabasstudio.nightdescent`，个人土耳其证书 `CN=Arif Onur ŞEN`，`targetSdk=26`）。表面仅申请 **7 项基础权限**且 Manifest 零无障碍/零设备管理/零通知监听声明，DEX 却实测命中高达 **7 项高危攻击原语**：`package_installer_session`、`dynamic_dex_loader`、`type_accessibility_overlay`、`webview_js_interface`、`keyguard_pin_check`、`a11y_find_by_id` 与 `a11y_find_by_text`——同日另有换皮游戏变种 `Amazing Monster Car`（`32c3c173`）共享完全相同的 7 权限 + 7 原语骨架。

## 3. 逆向与静态结构实证

- 7 权限 vs 7 高危 DEX 原语强反差：在几乎不触发常规权限告警的 7 权限清单下暗藏 `package_installer_session`、`dynamic_dex_loader`、`type_accessibility_overlay` 与 `webview_js_interface`，印证 2025 年大量投放器借游戏/扩展马甲隐藏完整金融/远控能力库。
- 品牌与个人证书背离：桌面冒充 Google 生态组件 `Play Games Extension`，包名却为独立游戏工作室 `com.karabasstudio.nightdescent`、签名主体为个人姓名 `CN=Arif Onur ŞEN`。

## 4. 完整诱导与攻击链还原

以热门手游扩展组件诱导侧载 -> 凭借仅 7 项权限轻松绕过粗粒度安装前告警 -> 运行后调用 `dynamic_dex_loader` 或 `PackageInstaller$Session` 释放二阶段载荷并利用内置 WebView/覆盖层能力展开窃密。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`Android-PackageInstaller-Session-Dropper`, `Android-Overlay-Capability-Shell`
- **诱导心理机制**：`fake-google-play-games-extension-lure`
- **对抗逃逸特征**：`minimal-7-permission-footprint`, `zero-manifest-a11y-declaration`, `personal-turkish-self-signed-cert`, `7-dex-primitives-in-shell`
- **分层落地判定**：`SG` 结合 DEX 深层原语（`package_installer_session + dynamic_dex_loader + type_accessibility_overlay + webview_js_interface`）破除“权限少即安全”假象；`HSDR` 在运行期拦截 `Session.commit()` 静默投放二阶段 APK；`3B-Agent` 结合品牌与个人证书错位判黑。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR` — manifest 已完整解析，该样本显式申请 REQUEST_INSTALL_PACKAGES，且总权限仅 7 项；SG 可依据安装会话和开机自启规则命中，但缺少代码级行为字符串。
- **落盘二进制精确校验**：`SHA-256 = 3055fc207f21d4140249a3eb3efcdea047dfe005a4c23388ab917ffe3a8515d7` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/3055fc207f21d414/3055fc207f21d4140249a3eb3efcdea047dfe005a4c23388ab917ffe3a8515d7.apk)

**实证复核摘要**：该 APK 经字节级核验完整可解析（单 DEX、未加固），静态事实仅支持「极简权限 + 安装包会话投递 + 开机自启」画像；无障碍、凭据 UI 与所谓 7 项 DEX 原语均无实测支撑，因此按严苛口径重分类为零无障碍投递器。

**本地磁盘实测证据锚点**：
- 实测 APK 1,656,334 字节、SHA-256 3055fc20…，63 个 ZIP 条目、1 个 classes.dex（总 3,588,092 字节），无 SO/HTML 资源，packer_hits 为空。
- manifest 实测仅 7 项权限，含 REQUEST_INSTALL_PACKAGES 与 RECEIVE_BOOT_COMPLETED；a11y_and_perm_hits 仅命中 REQUEST_INSTALL_PACKAGES，无 BIND_ACCESSIBILITY_SERVICE/AccessibilityService、无 UI 密码框与 URL。

**自查纠偏记录（较旧版报告修正项）**：
- 标题与字段称「7DEX/7 项高危 DEX 原语」，实测 dex_count=1（仅 classes.dex）、无 a11y/URL/UI 密码框命中，属显著夸大。
- MD 称土耳其自签名证书，ground_truth 仅确认存在 META-INF/CERT.RSA，证书主体与签名者不可核。
<!-- CLAUDE_AUDIT_END -->
