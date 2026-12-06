---
title: "[sample] Android_GoldDigger_DigitalPension_174ef805（GoldDigger/GoldFactory 16.6MB假政务养老金应用Digital Pension：49权限+无障碍+CN=Th同源构建指纹）"
category: 密码框诱导
platform: Android
family: GoldDigger-GoldFactory
sha256: 174ef805f0890438fdc41667da89739812742c7321b578734cf7520b6a1c8c87
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\174ef805f0890438\174ef805f0890438fdc41667da89739812742c7321b578734cf7520b6a1c8c87.apk"
local_archive_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\174ef805f0890438fdc41667da89739812742c7321b578734cf7520b6a1c8c87.zip"
source_pool: MalwareBazaar_Live
first_seen: "2025-2026"
attack_surface:
  - android_egov_impersonation_banking_trojan
  - android_accessibility_ekyc_credential_theft
coercion_mechanisms:
  - fake_government_digital_pension_app_lure
evasion_techniques:
  - goldfactory_cn_th_md5_cert_fingerprint
  - 49_permissions_sdk32_a11y_service
solvable_layers:
  - SG
  - HSDR
  - page-tagger
  - 3B-Agent
parent_event: "[事件] GoldDigger与GoldFactory印尼税务CORETAX及M-Pajak木马滥用不可见Unicode别名窃密.md"
analyzed_at: 2026-12-07
wave: overnight-wave-23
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
