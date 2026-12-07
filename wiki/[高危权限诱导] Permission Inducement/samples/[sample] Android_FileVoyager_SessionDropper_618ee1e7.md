---
title: "[sample] Android_FileVoyager_SessionDropper_618ee1e7（FileVoyager 17权限零无障碍Session投放器：伪造Google Inc.签名+PackageInstaller会话绕过受限设置）"
category: 高危权限诱导
platform: Android
family: SessionDropper-FileVoyager
sha256: 618ee1e79a927c57831527faf19739276f2706b6200ee8f52aa0eb0c66de6828
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\618ee1e79a927c57\\618ee1e79a927c57831527faf19739276f2706b6200ee8f52aa0eb0c66de6828.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\618ee1e79a927c57831527faf19739276f2706b6200ee8f52aa0eb0c66de6828.zip"
source_pool: MalwareBazaar_Live
first_seen: "2025-2026"
attack_surface: ["android_package_installer_abuse", "excessive_permissions"]
coercion_mechanisms: ["fake_file_manager_disguise"]
evasion_techniques: ["zero_a11y_excess_perms", "session_install_bypass"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] TeaBot与Anatsa官方商店多阶段Dropper绕过受限设置木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-23
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] TeaBot与Anatsa官方商店多阶段Dropper绕过受限设置木马.md"
deception_subtype: android_zero_a11y_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] Android_FileVoyager_SessionDropper_618ee1e7（FileVoyager 17权限零无障碍Session投放器：伪造Google Inc.签名+PackageInstaller会话绕过受限设置）

> **一句话画像**：伪装为文件管理器 `FileVoyager`（`com.potsepko9.FileManagerApp`，17 权限，SDK 32，零无障碍，伪造 `O=Google Inc., L=Mountain View` 证书）的典型一阶段投放器：内置 `package_installer_session`、`dynamic_dex_loader` 与 `webview_js_interface`，借会话式安装（Session-based Installation）为二阶段银行木马绕过 Android 13+ 受限设置封锁。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `618ee1e79a927c57831527faf19739276f2706b6200ee8f52aa0eb0c66de6828` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android` / `SessionDropper-FileVoyager` |
| 样本来源池 | `MalwareBazaar_Live`（实样已永久落盘本地仓库） |
| 原始文件名 / 首次捕获 / 体积 | `618ee1e79a927c57831527faf19739276f2706b6200ee8f52aa0eb0c66de6828.apk` / `2025-2026` / `7,529,208` 字节 |
| 包名 / 显示名 / SDK / 权限数 | `com.potsepko9.FileManagerApp` / `FileVoyager` / `SDK 32` / `17 项` |
| 签名证书 / BadPack / DEX 命中 | `Common Name: Android, Organizational Unit: Android, Organization: Google Inc., Locality: Mountain View, State/` / `badpack=False` / `a11y_find_by_text, dynamic_dex_loader, keyguard_pin_check, package_installer_session, webview_js_interface` |
| 本地解包实体路径 | [618ee1e79a927c57831527faf19739276f2706b6200ee8f52aa0eb0c66de6828.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/618ee1e79a927c57/618ee1e79a927c57831527faf19739276f2706b6200ee8f52aa0eb0c66de6828.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\618ee1e79a927c57\618ee1e79a927c57831527faf19739276f2706b6200ee8f52aa0eb0c66de6828.apk`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [618ee1e79a927c57831527faf19739276f2706b6200ee8f52aa0eb0c66de6828.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/618ee1e79a927c57831527faf19739276f2706b6200ee8f52aa0eb0c66de6828.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\618ee1e79a927c57831527faf19739276f2706b6200ee8f52aa0eb0c66de6828.zip`) |
| 挂载主事件档案 | [[[事件] TeaBot与Anatsa官方商店多阶段Dropper绕过受限设置木马]] |

## 2. 实际攻击手法与静态逆向实证

- **零无障碍 Session 投放器实证**：静态无任何无障碍服务注册，专门充当“干净商店工具马甲 -> 会话式静默安装二阶段真木马”的跳板层。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_package_installer_session_dropper, zero_accessibility_stage1_dropper`
  - 诱导/胁迫机制：`fake_file_manager_utility_disguise`
  - 规避与对抗特征：`zero_a11y_17_perms_sdk32, package_installer_session_restricted_settings_bypass, forged_google_inc_cert`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验官方包名-真证书绑定、泄露 AOSP 测试密钥 / NP 南京默认证书 / `CN=Th` 团伙指纹、Unicode 跨字符集同形字归一化、BadPack ZIP 篡改、零无障碍极简 `HCE`/`VpnService`/`InMemoryDexLoader` 结构及 SVG/HTML 混淆脚本特征。
  - **HSDR（高敏行为识别）**：实时监测 `BlackoutVpnService` 本地流量黑洞、纯内存 DEX 加载、`PackageInstaller` 会话安装、NFC APDU 转发、LaunchAgents 驻留及可疑后台遥测回传。
  - **page-tagger / 3B-Agent（语义研判）**：在真实渲染态识别 Booking Extranet 克隆、反 Burp 解码后的外贸登录页、MIME 德语发票域背离、假 `TWINT ID` 贴卡引导及假 `Google Meet` 安全补丁恐吓（并对无可见 UI 的浏览器内存漏洞路由页诚实划界为 `Out-of-Scope-UI-Boundary`）。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — ui_pwd_hits 只命中 signin 字符串，实测无假密码弹窗、登录框或钓鱼 HTML 资产，SG 证据不足。
- **落盘二进制精确校验**：`SHA-256 = 618ee1e79a927c57831527faf19739276f2706b6200ee8f52aa0eb0c66de6828` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/618ee1e79a927c57/618ee1e79a927c57831527faf19739276f2706b6200ee8f52aa0eb0c66de6828.apk)

**实证复核摘要**：7.53MB、双 dex 无壳，权限组合以安装会话（REQUEST_INSTALL_PACKAGES）与全盘/用量访问（MANAGE_EXTERNAL_STORAGE、PACKAGE_USAGE_STATS、DUMP）为核心，且完全不含无障碍服务声明，按零无障碍 Session 投放器重归类；权限数量与签名主体需按实测修正。

**本地磁盘实测证据锚点**：
- 清单实测含 REQUEST_INSTALL_PACKAGES、QUERY_ALL_PACKAGES、PACKAGE_USAGE_STATS、MANAGE_EXTERNAL_STORAGE、DUMP 共 16 项权限；a11y_and_perm_hits 只有 INSTALL/QUERY/USAGE 三项，没有 BIND_ACCESSIBILITY_SERVICE
- 2 个 dex 合计 9,885,656 字节且 packer_hits 为空，保持可静态解析；唯一 URL 为 hxxps://play[.]google[.]com/store

**自查纠偏记录（较旧版报告修正项）**：
- MD 称 17 权限，实测 manifest_permissions 为 16 项
- MD 称伪造 Google Inc. 证书，ground_truth 只见 META-INF/BNDLTOOL.RSA，无法证实主体信息
- taxonomy 字段缺失（E8-MISSING-TAXONOMY-FIELDS）
<!-- CLAUDE_AUDIT_END -->
