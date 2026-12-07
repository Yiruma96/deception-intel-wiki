---
title: "[sample] Android_Veltrix_2026GoogleMeetVPN_9Perm_185696bf（2026-12-03 Veltrix 9权限假Google Meet高危安全补丁投放器：零无障碍+VPN服务+泄露AOSP密钥）"
category: 高危权限诱导
platform: Android
family: Veltrix
sha256: 185696bf7ab9be689da3377cf43f749fa924228e81f08fcd7b3c534a87ffc5fa
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\185696bf7ab9be68\\185696bf7ab9be689da3377cf43f749fa924228e81f08fcd7b3c534a87ffc5fa.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\185696bf7ab9be689da3377cf43f749fa924228e81f08fcd7b3c534a87ffc5fa.zip"
source_pool: MalwareBazaar_Live
first_seen: "2026-12-03"
attack_surface: ["android_accessibility_service", "android_vpn_service_abuse"]
coercion_mechanisms: ["fake_critical_patch_scare", "fake_meeting_app_lure"]
evasion_techniques: ["minimal_permission_manifest", "leaked_aosp_test_key_signing"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] ToxicPanda新变种借伪装安装界面诱导开启本地VpnService流量黑洞阻断谷歌安全防护.md"
analyzed_at: 2026-12-07
wave: overnight-wave-23
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] ToxicPanda新变种借伪装安装界面诱导开启本地VpnService流量黑洞阻断谷歌安全防护.md"
deception_subtype: android_accessibility_abuse
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] Android_Veltrix_2026GoogleMeetVPN_9Perm_185696bf（2026-12-03 Veltrix 9权限假Google Meet高危安全补丁投放器：零无障碍+VPN服务+泄露AOSP密钥）

> **一句话画像**：**2026-12-03** 捕获的 `Veltrix` 极简 9 权限投放器（`dppwda.fgchtzv` / `Google meet`，SDK 34，零无障碍，泄露 AOSP 测试密钥签名）：以 **`Critical security vulnerability patch.`** 紧迫安全恐吓诱导点击 `UPDATE` 按钮，同时注册本地 `VpnService` 通道护航二阶段载荷落地。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `185696bf7ab9be689da3377cf43f749fa924228e81f08fcd7b3c534a87ffc5fa` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android` / `Veltrix` |
| 样本来源池 | `MalwareBazaar_Live`（实样已永久落盘本地仓库） |
| 原始文件名 / 首次捕获 / 体积 | `google_play_dropper_dppwda.apk` / `2026-12-03` / `10,473,317` 字节 |
| 包名 / 显示名 / SDK / 权限数 | `dppwda.fgchtzv` / `Google meet` / `SDK 34` / `9 项` |
| 签名证书 / BadPack / DEX 命中 | `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android,` / `badpack=False` / `` |
| 本地解包实体路径 | [185696bf7ab9be689da3377cf43f749fa924228e81f08fcd7b3c534a87ffc5fa.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/185696bf7ab9be68/185696bf7ab9be689da3377cf43f749fa924228e81f08fcd7b3c534a87ffc5fa.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\185696bf7ab9be68\185696bf7ab9be689da3377cf43f749fa924228e81f08fcd7b3c534a87ffc5fa.apk`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [185696bf7ab9be689da3377cf43f749fa924228e81f08fcd7b3c534a87ffc5fa.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/185696bf7ab9be689da3377cf43f749fa924228e81f08fcd7b3c534a87ffc5fa.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\185696bf7ab9be689da3377cf43f749fa924228e81f08fcd7b3c534a87ffc5fa.zip`) |
| 挂载主事件档案 | [[[事件] ToxicPanda新变种借伪装安装界面诱导开启本地VpnService流量黑洞阻断谷歌安全防护]] |

## 2. 实际攻击手法与静态逆向实证

- **极简权限假会议软件安全补丁诱导**：无需无障碍服务即可借“高危漏洞紧急补丁”恐吓驱动未知来源安装与 VPN 授权，`page-tagger` 结合“伪 Google Meet + 非官方 AOSP 测试密钥”可零误报拦截。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_fake_meeting_critical_patch_dropper, android_vpn_service_abuse`
  - 诱导/胁迫机制：`fake_google_meet_critical_security_vulnerability_patch_scare`
  - 规避与对抗特征：`only_9_manifest_permissions_zero_a11y, targetsdk_34_leaked_aosp_test_key`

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
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 含 SG：AccessibilityService 声明与权限组合可被静态规则命中，但 MD 的'零无障碍'表述与实测冲突，需重写证据后再入库。
- **落盘二进制精确校验**：`SHA-256 = 185696bf7ab9be689da3377cf43f749fa924228e81f08fcd7b3c534a87ffc5fa` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/185696bf7ab9be68/185696bf7ab9be689da3377cf43f749fa924228e81f08fcd7b3c534a87ffc5fa.apk)

**实证复核摘要**：该样本实为带 AccessibilityService 的极简权限投放器，而非 MD 所记零无障碍变体；dex 仅 24.6KB，核心投放与诱导文本逻辑存在于小体积 DEX 中，静态可覆盖清单层与声明层，运行时行为需动态补证。

**本地磁盘实测证据锚点**：
- a11y_and_perm_hits 实测含 AccessibilityService，同时声明 BIND_VPN_SERVICE、REQUEST_INSTALL_PACKAGES、QUERY_ALL_PACKAGES，与'零无障碍'表述直接冲突。
- manifest_permissions 实测 10 项，total_dex_bytes 仅 24,616，APK 内无 HTML 资产、urls 为空。

**自查纠偏记录（较旧版报告修正项）**：
- MD 标题与元数据均称'零无障碍'，但 ground_truth a11y_and_perm_hits 实测含 AccessibilityService，无障碍能力主张错误
- MD 称'9 权限'，manifest_permissions 实测为 10 项（含 USE_EXACT_ALARM）
- MD 将 page-tagger 列为可解层，但 html_assets 为空，无页面资产支撑该层结论
<!-- CLAUDE_AUDIT_END -->
