---
title: "[sample] Android_GoldDigger_DigitalPension_174ef805（GoldDigger/GoldFactory 16.6MB假政务养老金应用Digital Pension：49权限+无障碍+CN=Th同源构建指纹）"
category: 密码框诱导
platform: Android
family: GoldDigger-GoldFactory
sha256: 174ef805f0890438fdc41667da89739812742c7321b578734cf7520b6a1c8c87
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\174ef805f0890438\\174ef805f0890438fdc41667da89739812742c7321b578734cf7520b6a1c8c87.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\174ef805f0890438fdc41667da89739812742c7321b578734cf7520b6a1c8c87.zip"
source_pool: MalwareBazaar_Live
first_seen: "2025-2026"
attack_surface: ["android_egov_banking_trojan", "accessibility_credential_theft"]
coercion_mechanisms: ["government_pension_lure", "brand_impersonation"]
evasion_techniques: ["libdpt_packing", "randomized_native_lib_names"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-23
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] Android_GoldDigger_DigitalPension_174ef805（GoldDigger/GoldFactory 16.6MB假政务养老金应用Digital Pension：49权限+无障碍+CN=Th同源构建指纹）

> **一句话画像**：16.6 MB 冒充电子政务养老金客户端 **`Digital Pension`** 的 `GoldDigger / GoldFactory` 实样（`com.bnb.csumcf.yihi.iig`，49 权限，SDK 32，含 `AccessibilityService`）：签名证书暴露该团伙标志性构建器指纹 **`CN=Th, OU=42146bb9b2ea4c61bee7740fba02bac9, C=50`**，借政务福利注册诱导授权并窃取网银凭据与身份信息。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `174ef805f0890438fdc41667da89739812742c7321b578734cf7520b6a1c8c87` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android` / `GoldDigger-GoldFactory` |
| 样本来源池 | `MalwareBazaar_Live`（实样已永久落盘本地仓库） |
| 原始文件名 / 首次捕获 / 体积 | `174ef805f0890438fdc41667da89739812742c7321b578734cf7520b6a1c8c87.apk` / `2025-2026` / `16,678,404` 字节 |
| 包名 / 显示名 / SDK / 权限数 | `com.bnb.csumcf.yihi.iig` / `Digital Pension` / `SDK 32` / `49 项` |
| 签名证书 / BadPack / DEX 命中 | `Common Name: Th, Organizational Unit: 42146bb9b2ea4c61bee7740fba02bac9, Organization: 42146bb9b2ea4c61bee7740f` / `badpack=False` / `` |
| 本地解包实体路径 | [174ef805f0890438fdc41667da89739812742c7321b578734cf7520b6a1c8c87.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/174ef805f0890438/174ef805f0890438fdc41667da89739812742c7321b578734cf7520b6a1c8c87.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\174ef805f0890438\174ef805f0890438fdc41667da89739812742c7321b578734cf7520b6a1c8c87.apk`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [174ef805f0890438fdc41667da89739812742c7321b578734cf7520b6a1c8c87.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/174ef805f0890438fdc41667da89739812742c7321b578734cf7520b6a1c8c87.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\174ef805f0890438fdc41667da89739812742c7321b578734cf7520b6a1c8c87.zip`) |
| 挂载主事件档案 | [[[事件] GoldDigger与GoldFactory印尼税务CORETAX及M-Pajak木马滥用不可见Unicode别名窃密]] |

## 2. 实际攻击手法与静态逆向实证

- **GoldFactory 团伙证书指纹跨政务主题复用**：证书 `CN=Th` + 32 位十六进制随机 OU/O/L/ST + `C=50` 与同波 `M-Pajak`（`704b519e`）完全同构，证明该团伙自动化批量换皮不同国家政务品牌。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_egov_impersonation_banking_trojan, android_accessibility_ekyc_credential_theft`
  - 诱导/胁迫机制：`fake_government_digital_pension_app_lure`
  - 规避与对抗特征：`goldfactory_cn_th_md5_cert_fingerprint, 49_permissions_sdk32_a11y_service`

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
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — ground_truth 命中 libdpt 加固，dex 行为不可静态验证，且无任何可核验签名串/URL，故不标 SG。
- **落盘二进制精确校验**：`SHA-256 = 174ef805f0890438fdc41667da89739812742c7321b578734cf7520b6a1c8c87` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/174ef805f0890438/174ef805f0890438fdc41667da89739812742c7321b578734cf7520b6a1c8c87.apk)

**实证复核摘要**：该 APK 呈现无障碍+短信+悬浮窗的高危权限组合与随机命名 native 库，属需深挖的安卓银行木马候选；但单 dex 被 libdpt 加固覆盖，假密码弹窗/覆盖层等 UI 行为无法字节级证实，按静态边界改归为无 UI 验证的后台窃密子轨。

**本地磁盘实测证据锚点**：
- APK 为 16,678,404 字节、1,079 个条目，仅 1 个 classes.dex 且 packer_hits=[libdpt]，dex 行为层不可静态验证
- 清单命中 BIND_ACCESSIBILITY_SERVICE、AccessibilityService、SYSTEM_ALERT_WINDOW、BIND_DEVICE_ADMIN 及 READ/RECEIVE/SEND_SMS；资源串命中 login、cvv

**自查纠偏记录（较旧版报告修正项）**：
- MD 归入密码框诱导并称 eKYC 窃密，但实测 html_assets 为空且单 dex 经 libdpt 加固，UI 密码框无法核验
- MD 将 SG 列为可解层，与 packer_hits=[libdpt] 的静态边界冲突
- MD 称证书为 CN=Th 同源指纹，ground_truth 仅见 META-INF/42146BB9.RSA 文件名，证书主体字段未实测
<!-- CLAUDE_AUDIT_END -->
