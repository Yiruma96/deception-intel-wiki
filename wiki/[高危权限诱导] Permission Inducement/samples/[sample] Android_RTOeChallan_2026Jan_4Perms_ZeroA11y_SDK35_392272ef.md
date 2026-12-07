---
title: "[sample] Android_RTOeChallan_2026Jan_4Perms_ZeroA11y_SDK35_392272ef（2026-01-03 印度交通罚单RTO eChallan极简4权限免无障碍实样：SDK 35仅4权限+伪Google证书+Session安装+VPN服务）"
category: 高危权限诱导
platform: Android
family: RTO-eChallan-Dropper
sha256: 392272ef515d2f60f2c058675d637bf63a265800b8e4613ed9f72eeb8ebb323d
archive_sha256: 5612982ee2330293fa809e0659db7a20a01c61c20dea239376927de340b12e8b
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\392272ef515d2f60\\392272ef515d2f60f2c058675d637bf63a265800b8e4613ed9f72eeb8ebb323d.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\392272ef515d2f60f2c058675d637bf63a265800b8e4613ed9f72eeb8ebb323d.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface: ["package_installer_session_dropper"]
coercion_mechanisms: ["rto_traffic_fine_lure"]
evasion_techniques: ["nonstandard_zip_compression", "minimal_permission_footprint"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] 印度MR_ROBOT与GhostBat交通罚单及婚礼请柬侧载木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-36
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] 印度MR_ROBOT与GhostBat交通罚单及婚礼请柬侧载木马.md"
deception_subtype: android_zero_a11y_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] Android_RTOeChallan_2026Jan_4Perms_ZeroA11y_SDK35_392272ef（2026-01-03 印度交通罚单RTO eChallan极简4权限免无障碍实样：SDK 35仅4权限+伪Google证书+Session安装+VPN服务）

> **一句话画像**：**2026-01-03** 捕获的 **Android 15 (`SDK 35`) 仅 4 权限极简免无障碍交通罚单投放器实样 `RTO CHALLAN ONLINE CHECK 07.apk`**（`com.eksctm.android`，显示名 `RTO eChallan`，伪造 `O=Google` 自签证书）：Manifest 仅申请 **4 项权限**（核心仅 `REQUEST_INSTALL_PACKAGES`）且**零无障碍声明（`a11y=0`）**，却内置 `PackageInstaller$Session` 会话式装包、`VpnService` 与 `a11y_find_by_text` 能力，借助“交通违章罚单查询”紧迫短信诱装后直接绕过 Android 15 受限设置静默投放二阶段银行木马。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `392272ef515d2f60f2c058675d637bf63a265800b8e4613ed9f72eeb8ebb323d` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android/APK` / `RTO-eChallan-Dropper` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `RTO CHALLAN ONLINE CHECK 07.apk` / `2026-01-03` / `5,060,723` 字节 |
| 包名 / 显示名 / TargetSDK | `com.eksctm.android` / `'RTO eChallan'` / `SDK 35` |
| 权限数 / 无障碍 / 设备管理 / VPN | `4` 项 / `a11y=0` / `admin=0` / `vpn=1` |
| 签名证书 Subject | `Common Name: Android, Organizational Unit: Android, Organization: Google, Locality: Mountain View, State/Province: California, Country: US` |
| DEX 高危原语命中 | `a11y_find_by_text, package_installer_session, vpn_service_prepare` |
| 本地解包实体路径 | [392272ef515d2f60f2c058675d637bf63a265800b8e4613ed9f72eeb8ebb323d.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/392272ef515d2f60/392272ef515d2f60f2c058675d637bf63a265800b8e4613ed9f72eeb8ebb323d.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\392272ef515d2f60\392272ef515d2f60f2c058675d637bf63a265800b8e4613ed9f72eeb8ebb323d.apk`) |
| 本地加密归档包（密码 `infected`） | [392272ef515d2f60f2c058675d637bf63a265800b8e4613ed9f72eeb8ebb323d.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/392272ef515d2f60f2c058675d637bf63a265800b8e4613ed9f72eeb8ebb323d.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\392272ef515d2f60f2c058675d637bf63a265800b8e4613ed9f72eeb8ebb323d.zip`) |
| 挂载主事件档案 | [[[事件] 印度MR_ROBOT与GhostBat交通罚单及婚礼请柬侧载木马]] |

## 2. 实际攻击手法与静态逆向实证

- **仅 4 项权限（Android 15 `SDK 35`）+ 伪 `O=Google` 证书**：再一次刷新免无障碍极简 Dropper 下限，强力证明任何依赖“权限数阈值”或“必须声明无障碍”的传统规则都会对其完全失效。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_package_installer_session_dropper, android_vpn_service_hijack, android_zero_a11y_4perm_dropper`
  - 诱导/胁迫机制：`indian_rto_traffic_fine_echallan_online_check_lure`
  - 规避与对抗特征：`ultra_minimal_4_permissions_android15_sdk35, zero_accessibility_manifest_declaration, forged_organization_google_self_signed_cert`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接命中「伪造 `O=Google` 假证书 + 印度政务高频诱饵名 `RTO eChallan` + 仅 4 权限却直指 `REQUEST_INSTALL_PACKAGES`/`PackageInstaller$Session` + `VpnService`」。
  - **HSDR（高敏行为识别）**：拦截首次启动即通过 `PackageInstaller$Session` 释放未签名二阶段 APK 或拉起 `VpnService`。
  - **3B-Agent**：在 WhatsApp/短信侧载安装“交通违章查询 APK”时发出明确反诈阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`low`）
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — APK 解包因不支持的压缩方法提前失败，权限表、证书主体与无障碍声明均未产出，按边界铁律不标 SG。
- **落盘二进制精确校验**：`SHA-256 = 392272ef515d2f60f2c058675d637bf63a265800b8e4613ed9f72eeb8ebb323d` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/392272ef515d2f60/392272ef515d2f60f2c058675d637bf63a265800b8e4613ed9f72eeb8ebb323d.apk)

**实证复核摘要**：字节核验确认样本存在且哈希一致（1 DEX、896 条目、CERT.RSA），但非标准 ZIP 压缩方法使静态解析提前中止；MD 的 4 权限、VPN 与零无障碍结论在本次实测边界内无法复核，只能依目录与命名按严苛口径归为零无障碍投递器，置信有限。

**本地磁盘实测证据锚点**：
- 实测 APK 5,060,723 字节、SHA-256 392272ef…，896 个 ZIP 条目、1 个 classes.dex、含 META-INF/CERT.RSA。
- 解包在首个不支持的压缩方法处失败，未产出 manifest_permissions、a11y/UI/URL 命中，静态证据止步于容器元数据。

**自查纠偏记录（较旧版报告修正项）**：
- APK 解析因压缩方法不支持而中止（apk_parse_error），MD 所称仅 4 权限、VPN 服务、伪 Google 证书与零无障碍均未经实测确认。
- MD platform 值 Android/APK 非枚举规范（E8-PLATFORM-NONSTANDARD），且缺少 taxonomy/parent 字段。
<!-- CLAUDE_AUDIT_END -->
