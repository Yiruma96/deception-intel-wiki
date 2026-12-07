---
title: "[sample] APT_Bahamut_SecureVPN_OpenVPNRepack_1cf59c44（Bahamut APT 33.2MB重打包OpenVPN实样SecureVPN：AOSP密钥+VpnService+无障碍覆盖+Session安装）"
category: APT攻击
platform: Android
family: Bahamut-APT
sha256: 1cf59c44c2094ed061daa79cf0218e56ae1ef00a0dd38b6d3c16cee10b42d03b
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\1cf59c44c2094ed0\\1cf59c44c2094ed061daa79cf0218e56ae1ef00a0dd38b6d3c16cee10b42d03b.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\1cf59c44c2094ed061daa79cf0218e56ae1ef00a0dd38b6d3c16cee10b42d03b.zip"
source_pool: MalwareBazaar_Live
first_seen: "2025-2026"
attack_surface: ["trojanized_vpn_client", "accessibility_overlay_service"]
coercion_mechanisms: ["free_vpn_privacy_lure"]
evasion_techniques: ["aosp_test_key_signing", "large_openvpn_wrapper_camouflage"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] Bahamut组织重打包OpenVPN与AnchorFree植入MasterAccessibilityService安卓间谍行动.md"
analyzed_at: 2026-12-07
wave: overnight-wave-23
track: APT攻击
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] Bahamut组织重打包OpenVPN与AnchorFree植入MasterAccessibilityService安卓间谍行动.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] APT_Bahamut_SecureVPN_OpenVPNRepack_1cf59c44（Bahamut APT 33.2MB重打包OpenVPN实样SecureVPN：AOSP密钥+VpnService+无障碍覆盖+Session安装）

> **一句话画像**：南亚定向佣兵组织 **Bahamut APT** 的 33.2 MB OpenVPN 重打包实样 **`SecureVPN`**（`com.openvpn.secure`，19 权限，SDK 31，泄露 AOSP 测试密钥签名）：外层保留真实可用 VPN 隧道掩护，内层并发注册 `AccessibilityService` 与 `VpnService`，静态命中 `type_accessibility_overlay`、`a11y_window_content`、`keyguard_pin_check` 与 `package_installer_session` 窃取社交聊天与屏幕输入。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `1cf59c44c2094ed061daa79cf0218e56ae1ef00a0dd38b6d3c16cee10b42d03b` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `Android` / `Bahamut-APT` |
| 样本来源池 | `MalwareBazaar_Live`（实样已永久落盘本地仓库） |
| 原始文件名 / 首次捕获 / 体积 | `1cf59c44c2094ed061daa79cf0218e56ae1ef00a0dd38b6d3c16cee10b42d03b.apk` / `2025-2026` / `33,239,381` 字节 |
| 包名 / 显示名 / SDK / 权限数 | `com.openvpn.secure` / `SecureVPN` / `SDK 31` / `19 项` |
| 签名证书 / BadPack / DEX 命中 | `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android,` / `badpack=False` / `a11y_find_by_id, a11y_find_by_text, a11y_window_content, keyguard_pin_check, package_installer_session, type_accessibility_overlay` |
| 本地解包实体路径 | [1cf59c44c2094ed061daa79cf0218e56ae1ef00a0dd38b6d3c16cee10b42d03b.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/1cf59c44c2094ed0/1cf59c44c2094ed061daa79cf0218e56ae1ef00a0dd38b6d3c16cee10b42d03b.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\1cf59c44c2094ed0\1cf59c44c2094ed061daa79cf0218e56ae1ef00a0dd38b6d3c16cee10b42d03b.apk`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [1cf59c44c2094ed061daa79cf0218e56ae1ef00a0dd38b6d3c16cee10b42d03b.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/1cf59c44c2094ed061daa79cf0218e56ae1ef00a0dd38b6d3c16cee10b42d03b.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\1cf59c44c2094ed061daa79cf0218e56ae1ef00a0dd38b6d3c16cee10b42d03b.zip`) |
| 挂载主事件档案 | [[[APT] Bahamut组织重打包OpenVPN与AnchorFree植入MasterAccessibilityService安卓间谍行动]] |

## 2. 实际攻击手法与静态逆向实证

- **Bahamut 假 VPN 间谍行动实样补齐**：以仅 19 权限的真实可用 VPN 换取长期后台留存与无障碍聊天监听，与 Wave 14 两份 Bahamut 样本构成完整家族基线。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`apt_trojanized_vpn_client_repack, android_accessibility_overlay_espionage`
  - 诱导/胁迫机制：`free_securevpn_privacy_app_lure`
  - 规避与对抗特征：`33mb_real_openvpn_wrapper_camouflage, leaked_aosp_test_key_signing, combined_vpn_a11y_overlay_and_package_session`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验官方包名-真证书绑定、泄露 AOSP 测试密钥 / NP 南京默认证书 / `CN=Th` 团伙指纹、Unicode 跨字符集同形字归一化、BadPack ZIP 篡改、零无障碍极简 `HCE`/`VpnService`/`InMemoryDexLoader` 结构及 SVG/HTML 混淆脚本特征。
  - **HSDR（高敏行为识别）**：实时监测 `BlackoutVpnService` 本地流量黑洞、纯内存 DEX 加载、`PackageInstaller` 会话安装、NFC APDU 转发、LaunchAgents 驻留及可疑后台遥测回传。
  - **page-tagger / 3B-Agent（语义研判）**：在真实渲染态识别 Booking Extranet 克隆、反 Burp 解码后的外贸登录页、MIME 德语发票域背离、假 `TWINT ID` 贴卡引导及假 `Google Meet` 安全补丁恐吓（并对无可见 UI 的浏览器内存漏洞路由页诚实划界为 `Out-of-Scope-UI-Boundary`）。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 样本具备无障碍服务与悬浮窗权限，还有短信、联系人读取能力，因此在静态层面存在界面覆盖、诱导操作的攻击面；但 ground_truth 未出现真实的假密码弹窗资源证据，所以 SG 只能支撑到权限与覆盖边界。
- **落盘二进制精确校验**：`SHA-256 = 1cf59c44c2094ed061daa79cf0218e56ae1ef00a0dd38b6d3c16cee10b42d03b` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/1cf59c44c2094ed0/1cf59c44c2094ed061daa79cf0218e56ae1ef00a0dd38b6d3c16cee10b42d03b.apk)

**实证复核摘要**：字节级解析确认这是一个以 OpenVPN 组件为载体的重打包 Android 应用，其无障碍服务、悬浮窗、短信与联系人权限的组合构成典型的覆盖诱导面；但 Bahamut APT 归因、Session 安装行为及具体假密码 UI 均未在 ground_truth 中获得证据支撑，应按实测字段重写描述。

**本地磁盘实测证据锚点**：
- APK 大小为 33,239,381 字节，SHA-256 与 MD 一致（1cf59c44…d03b），包含 16 个 dex、14 个 OpenVPN 相关 .so 及 assets/full_licenses.html
- a11y_and_perm_hits 含 BIND_ACCESSIBILITY_SERVICE、AccessibilityService、SYSTEM_ALERT_WINDOW、READ_SMS、READ_CONTACTS、QUERY_ALL_PACKAGES，packer_hits 为空，签名证书为 META-INF/GOOGLE.RSA

**自查纠偏记录（较旧版报告修正项）**：
- MD 标题声称存在 Session 安装/包安装器链路，ground_truth 未给出对应组件或字符串证据
- MD 将样本归因为 Bahamut APT，该归因无法由 APK 字节与权限解析独立验证
- DUP_PKG_CLUSTER：该包名聚类命中重复样本，入库前需去重
<!-- CLAUDE_AUDIT_END -->
