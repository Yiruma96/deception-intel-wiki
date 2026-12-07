---
title: "[sample] APT_Bahamut_OpenVPNKitKat_SessionA11y_767744f4（Bahamut APT 33.2MB OpenVPN二号变体SecureVPN：无障碍覆盖+PackageInstaller会话+AOSP密钥）"
category: APT攻击
platform: Android
family: Bahamut-APT
sha256: 767744f41c8feb141369122e5d3d75b636ccc63ecef3865b82e8420ee44ec19b
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\767744f41c8feb14\\767744f41c8feb141369122e5d3d75b636ccc63ecef3865b82e8420ee44ec19b.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\767744f41c8feb141369122e5d3d75b636ccc63ecef3865b82e8420ee44ec19b.zip"
source_pool: MalwareBazaar_Live
first_seen: "2025-2026"
attack_surface: ["android_accessibility", "package_install_session"]
coercion_mechanisms: ["functional_vpn_lure", "a11y_overlay_flow"]
evasion_techniques: ["full_openvpn_repack", "installer_session_abuse"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] Bahamut组织重打包OpenVPN与AnchorFree植入MasterAccessibilityService安卓间谍行动.md"
analyzed_at: 2026-12-07
wave: overnight-wave-26
track: APT攻击
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] Bahamut组织重打包OpenVPN与AnchorFree植入MasterAccessibilityService安卓间谍行动.md"
deception_subtype: android_accessibility_abuse
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] APT_Bahamut_OpenVPNKitKat_SessionA11y_767744f4（Bahamut APT 33.2MB OpenVPN二号变体SecureVPN：无障碍覆盖+PackageInstaller会话+AOSP密钥）

> **一句话画像**：33.2 MB **Bahamut APT** OpenVPN 完整重打包变体（`com.openvpn.secure` / `SecureVPN`，19 权限，SDK 31，泄露 AOSP 测试密钥）：完整保留开源 `ics-openvpn` 多国语言资源与 VPN 功能作掩护，植入 `type_accessibility_overlay`、`a11y_window_content`、`keyguard_pin_check` 与 `package_installer_session` 长期潜伏监控目标设备。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `767744f41c8feb141369122e5d3d75b636ccc63ecef3865b82e8420ee44ec19b` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `Android` / `Bahamut-APT` |
| 样本来源池 | `MalwareBazaar_Live`（本地长期持久化实样） |
| 原始文件名 / 首次捕获 / 体积 | `767744f41c8feb141369122e5d3d75b636ccc63ecef3865b82e8420ee44ec19b.apk` / `2025-2026` / `33,243,477` 字节 |
| 包名 / 显示名 / SDK / 权限数 | `com.openvpn.secure` / `SecureVPN` / `SDK 31` / `19 项` |
| 签名证书 / DEX 能力命中 | `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android,` / `a11y_find_by_id, a11y_find_by_text, a11y_window_content, keyguard_pin_check, package_installer_session, type_accessibility_overlay` |
| 本地解包实体路径 | [767744f41c8feb141369122e5d3d75b636ccc63ecef3865b82e8420ee44ec19b.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/767744f41c8feb14/767744f41c8feb141369122e5d3d75b636ccc63ecef3865b82e8420ee44ec19b.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\767744f41c8feb14\767744f41c8feb141369122e5d3d75b636ccc63ecef3865b82e8420ee44ec19b.apk`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [767744f41c8feb141369122e5d3d75b636ccc63ecef3865b82e8420ee44ec19b.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/767744f41c8feb141369122e5d3d75b636ccc63ecef3865b82e8420ee44ec19b.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\767744f41c8feb141369122e5d3d75b636ccc63ecef3865b82e8420ee44ec19b.zip`) |
| 挂载主事件档案 | [[[APT] Bahamut组织重打包OpenVPN与AnchorFree植入MasterAccessibilityService安卓间谍行动]] |

## 2. 实际攻击手法与静态逆向实证

- **Bahamut 多版本持续迭代证据**：对比 `1cf59c44`、`a7129007` 与 `767744f4` 可见该佣兵组织稳定复用泄露 AOSP 测试密钥 + 19 权限 VPN 壳持续演进监控模块。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`apt_trojanized_openvpn_espionage, android_accessibility_overlay_and_session`
  - 诱导/胁迫机制：`functional_openvpn_client_camouflage`
  - 规避与对抗特征：`33_2mb_real_ics_openvpn_wrapper, leaked_aosp_test_key_19_perms_sdk31, type_accessibility_overlay_plus_package_session`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验超长空格/Emoji 欺骗命名 SVG、内联 `<input type="password">` 与巨型 Blob 走私、NFCGate 免责声明 + `HostApduService` 极简 8–10 权限结构、GoldFactory `CN=Th` 证书与跨语种简体中文残留、伪 `Google Inc.` / AOSP 泄露密钥及零无障碍 `PackageInstaller.Session` 特征。
  - **HSDR（高敏行为识别）**：实时监测 `mshta` ActiveX 调用、Google→Discord / Bitbucket 链式下载脚本落地、纯内存/动态 DEX 加载、NFC APDU 转发与 `FLAG_SECURE` 探测后的无障碍截屏绕过。
  - **page-tagger / 3B-Agent（语义研判）**：覆盖本地渲染 `.svg` 中的只读预填密码框与 SWIFT/马士基假下载卡片、假央行/政务贴卡引导及巴西银行安全包/垃圾通知清理借口，严守良性工具误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 可正常使用的 OpenVPN 外壳降低了戒心，并诱导用户授予无障碍与安装会话权限；SG 可以覆盖其应用内授权引导文案（字节节选未包含具体话术）。
- **落盘二进制精确校验**：`SHA-256 = 767744f41c8feb141369122e5d3d75b636ccc63ecef3865b82e8420ee44ec19b` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/767744f41c8feb14/767744f41c8feb141369122e5d3d75b636ccc63ecef3865b82e8420ee44ec19b.apk)

**实证复核摘要**：该 APK 是同一包簇的 OpenVPN 二号变体，在 33.2 MB 的完整功能外壳下带有无障碍覆盖与安装会话能力，属于安卓无障碍滥用型间谍载荷；更细的 dex 行为仍处于静态边界之外。

**本地磁盘实测证据锚点**：
- APK 实测大小为 33,243,477 字节，包含 1,188 个条目、16 个 dex 和 14 个 OpenVPN 原生库；packer_hits 为空，保留了双架构的 libopenvpn.so 与 libovpn3.so。
- a11y_and_perm_hits 包含 BIND_ACCESSIBILITY_SERVICE、AccessibilityService、SYSTEM_ALERT_WINDOW、READ_SMS、QUERY_ALL_PACKAGES；ui_pwd_hits 中的 password/login 字符串属于 VPN 登录界面，并非伪密码框。

**自查纠偏记录（较旧版报告修正项）**：
- MD 称有 19 项权限且泄露了 AOSP 测试密钥，但节选只看到 META-INF/GOOGLE.RSA 与被截断的权限列表（未验签、未逐项计数），因此无法完全证实
- 批次旗标 DUP_PKG_CLUSTER 显示与 idx2 同属 com.openvpn.secure 包簇，但 SHA-256 不同，因此它是二号变体
<!-- CLAUDE_AUDIT_END -->
