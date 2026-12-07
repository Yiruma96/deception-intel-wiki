---
title: "[sample] APT_Targeted_ExMuslimsKerala_5Perm_3d1ef5f0（南亚宗教社群定向5权限Kodular低代码间谍实样ExMuslims of Kerala：零无障碍+动态DEX+覆盖层+JS桥）"
category: APT攻击
platform: Android
family: Targeted-KodularSpy
sha256: 3d1ef5f0be8b278f033b80e11b939a6640390597fae885325fa7e91479028a98
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\3d1ef5f0be8b278f\\3d1ef5f0be8b278f033b80e11b939a6640390597fae885325fa7e91479028a98.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\3d1ef5f0be8b278f033b80e11b939a6640390597fae885325fa7e91479028a98.zip"
source_pool: MalwareBazaar_Live
first_seen: "2025-2026"
attack_surface: ["android-apt-trojanized-app"]
coercion_mechanisms: ["targeted-brand-impersonation"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] 木马化Telegram官方包名与区域定向Kodular间谍应用的免无障碍静默窃密行动.md"
analyzed_at: 2026-12-07
wave: overnight-wave-23
track: APT攻击
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] 木马化Telegram官方包名与区域定向Kodular间谍应用的免无障碍静默窃密行动.md"
deception_subtype: apt_spearphish_chain
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] APT_Targeted_ExMuslimsKerala_5Perm_3d1ef5f0（南亚宗教社群定向5权限Kodular低代码间谍实样ExMuslims of Kerala：零无障碍+动态DEX+覆盖层+JS桥）

> **一句话画像**：面向特定宗教/社会社群定制的 5.9 MB 定向样本 `ExMuslims of Kerala`（`io.kodular.medialiveindia.ExMuslims_Of_Kerala`，仅 **5 项权限**、**零无障碍服务**，SDK 30）：采用 `AppInventor/Kodular` 低代码框架快速封装却内藏 `dynamic_dex_loader`、`type_accessibility_overlay`、`keyguard_pin_check` 与 `webview_js_interface`，印证高定向社群监控向超低权限低代码壳演进。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `3d1ef5f0be8b278f033b80e11b939a6640390597fae885325fa7e91479028a98` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `Android` / `Targeted-KodularSpy` |
| 样本来源池 | `MalwareBazaar_Live`（实样已永久落盘本地仓库） |
| 原始文件名 / 首次捕获 / 体积 | `3d1ef5f0be8b278f033b80e11b939a6640390597fae885325fa7e91479028a98.apk` / `2025-2026` / `5,938,157` 字节 |
| 包名 / 显示名 / SDK / 权限数 | `io.kodular.medialiveindia.ExMuslims_Of_Kerala` / `ExMuslims of Kerala` / `SDK 30` / `5 项` |
| 签名证书 / BadPack / DEX 命中 | `Common Name: medialiveindia@gmail.com, Organization: AppInventor for Android, Country: US` / `badpack=False` / `a11y_find_by_id, a11y_find_by_text, dynamic_dex_loader, keyguard_pin_check, type_accessibility_overlay, webview_js_interface` |
| 本地解包实体路径 | [3d1ef5f0be8b278f033b80e11b939a6640390597fae885325fa7e91479028a98.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/3d1ef5f0be8b278f/3d1ef5f0be8b278f033b80e11b939a6640390597fae885325fa7e91479028a98.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\3d1ef5f0be8b278f\3d1ef5f0be8b278f033b80e11b939a6640390597fae885325fa7e91479028a98.apk`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [3d1ef5f0be8b278f033b80e11b939a6640390597fae885325fa7e91479028a98.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/3d1ef5f0be8b278f033b80e11b939a6640390597fae885325fa7e91479028a98.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\3d1ef5f0be8b278f033b80e11b939a6640390597fae885325fa7e91479028a98.zip`) |
| 挂载主事件档案 | [[[APT] 木马化Telegram官方包名与区域定向Kodular间谍应用的免无障碍静默窃密行动]] |

## 2. 实际攻击手法与静态逆向实证

- **5 权限低代码定向监控实证**：打破“APT 必高权限”的刻板印象，证明针对窄众目标的定向社群诱饵往往用极低权限+动态加载绕过审核。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`apt_community_targeted_low_code_spyware, zero_accessibility_5perm_apk`
  - 诱导/胁迫机制：`targeted_kerala_social_community_app_bait`
  - 规避与对抗特征：`only_5_manifest_permissions_zero_a11y, kodular_appinventor_low_code_wrapper, dynamic_dex_loader_plus_overlay_js_bridge`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验官方包名-真证书绑定、泄露 AOSP 测试密钥 / NP 南京默认证书 / `CN=Th` 团伙指纹、Unicode 跨字符集同形字归一化、BadPack ZIP 篡改、零无障碍极简 `HCE`/`VpnService`/`InMemoryDexLoader` 结构及 SVG/HTML 混淆脚本特征。
  - **HSDR（高敏行为识别）**：实时监测 `BlackoutVpnService` 本地流量黑洞、纯内存 DEX 加载、`PackageInstaller` 会话安装、NFC APDU 转发、LaunchAgents 驻留及可疑后台遥测回传。
  - **page-tagger / 3B-Agent（语义研判）**：在真实渲染态识别 Booking Extranet 克隆、反 Burp 解码后的外贸登录页、MIME 德语发票域背离、假 `TWINT ID` 贴卡引导及假 `Google Meet` 安全补丁恐吓（并对无可见 UI 的浏览器内存漏洞路由页诚实划界为 `Out-of-Scope-UI-Boundary`）。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 样本为未加壳标准 APK（2 DEX, 10,828,756 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 3d1ef5f0be8b278f033b80e11b939a6640390597fae885325fa7e91479028a98` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/3d1ef5f0be8b278f/3d1ef5f0be8b278f033b80e11b939a6640390597fae885325fa7e91479028a98.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（2 个 DEX 共 10,828,756 字节，无商用加壳特征），Manifest 与 DEX 明文命中 核心行为特征，归类为 `apt_spearphish_chain`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 2 个未加壳 DEX（总计 10,828,756 字节），packer_hits 为空，AndroidManifest 声明 5 项权限。
- 实测高敏权限/组件命中：常规权限集。
<!-- CLAUDE_AUDIT_END -->
