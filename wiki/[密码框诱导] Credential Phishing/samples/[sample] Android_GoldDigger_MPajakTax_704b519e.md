---
title: "[sample] Android_GoldDigger_MPajakTax_704b519e（GoldDigger/GoldFactory 18.4MB印尼税务M-Pajak木马：同源CN=Th随机MD5证书与49权限无障碍窃密）"
category: 密码框诱导
platform: Android
family: GoldDigger-GoldFactory
sha256: 704b519e1ec950e5f2145c49ac1e1f4d63b7fbd58600a352069193f871a16dbb
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\704b519e1ec950e5\704b519e1ec950e5f2145c49ac1e1f4d63b7fbd58600a352069193f871a16dbb.apk"
local_archive_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\704b519e1ec950e5f2145c49ac1e1f4d63b7fbd58600a352069193f871a16dbb.zip"
source_pool: MalwareBazaar_Live
first_seen: "2025-2026"
attack_surface:
  - android_egov_tax_banking_trojan
  - android_accessibility_credential_theft
coercion_mechanisms:
  - fake_indonesia_djp_m_pajak_tax_app_lure
evasion_techniques:
  - goldfactory_cn_th_md5_cert_fingerprint
  - randomized_4_segment_pkg_49_perms
solvable_layers:
  - SG
  - HSDR
  - page-tagger
  - 3B-Agent
parent_event: "[事件] GoldDigger与GoldFactory印尼税务CORETAX及M-Pajak木马滥用不可见Unicode别名窃密.md"
analyzed_at: 2026-12-07
wave: overnight-wave-23
---

# [sample] Android_GoldDigger_MPajakTax_704b519e（GoldDigger/GoldFactory 18.4MB印尼税务M-Pajak木马：同源CN=Th随机MD5证书与49权限无障碍窃密）

> **一句话画像**：18.4 MB 仿冒印尼税务总局 **`M-Pajak`** 实样（`com.rzfjbz.vbo.xide.plua`，49 权限，SDK 32，`a11y=1`）：证书与 `Digital Pension`（`174ef805`）共享完全一致的 `CN=Th` + 32 位哈希字段 + `C=50` 生成器结构，以报税核验名义诱导开启无障碍窃取网银账号与人脸/短信验证码。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `704b519e1ec950e5f2145c49ac1e1f4d63b7fbd58600a352069193f871a16dbb` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android` / `GoldDigger-GoldFactory` |
| 样本来源池 | `MalwareBazaar_Live`（实样已永久落盘本地仓库） |
| 原始文件名 / 首次捕获 / 体积 | `704b519e1ec950e5f2145c49ac1e1f4d63b7fbd58600a352069193f871a16dbb.apk` / `2025-2026` / `18,396,133` 字节 |
| 包名 / 显示名 / SDK / 权限数 | `com.rzfjbz.vbo.xide.plua` / `M-Pajak` / `SDK 32` / `49 项` |
| 签名证书 / BadPack / DEX 命中 | `Common Name: Th, Organizational Unit: 22e4891f1b554fbc9ae1a180ffb72933, Organization: 22e4891f1b554fbc9ae1a180` / `badpack=False` / `` |
| 本地解包实体路径 | [704b519e1ec950e5f2145c49ac1e1f4d63b7fbd58600a352069193f871a16dbb.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/704b519e1ec950e5/704b519e1ec950e5f2145c49ac1e1f4d63b7fbd58600a352069193f871a16dbb.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\704b519e1ec950e5\704b519e1ec950e5f2145c49ac1e1f4d63b7fbd58600a352069193f871a16dbb.apk`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [704b519e1ec950e5f2145c49ac1e1f4d63b7fbd58600a352069193f871a16dbb.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/704b519e1ec950e5f2145c49ac1e1f4d63b7fbd58600a352069193f871a16dbb.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\704b519e1ec950e5f2145c49ac1e1f4d63b7fbd58600a352069193f871a16dbb.zip`) |
| 挂载主事件档案 | [[[事件] GoldDigger与GoldFactory印尼税务CORETAX及M-Pajak木马滥用不可见Unicode别名窃密]] |

## 2. 实际攻击手法与静态逆向实证

- **跨国政务诱饵自动化构建实证**：与 Wave 14 `CORETAX` 及 Wave 15 拉美 `LATAM Airlines` 同属 `GoldFactory` 产线，印证证书结构特征可实现跨地域、跨诱饵品牌的一网打尽。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_egov_tax_banking_trojan, android_accessibility_credential_theft`
  - 诱导/胁迫机制：`fake_indonesia_djp_m_pajak_tax_app_lure`
  - 规避与对抗特征：`goldfactory_cn_th_md5_cert_fingerprint, randomized_4_segment_pkg_49_perms`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验官方包名-真证书绑定、泄露 AOSP 测试密钥 / NP 南京默认证书 / `CN=Th` 团伙指纹、Unicode 跨字符集同形字归一化、BadPack ZIP 篡改、零无障碍极简 `HCE`/`VpnService`/`InMemoryDexLoader` 结构及 SVG/HTML 混淆脚本特征。
  - **HSDR（高敏行为识别）**：实时监测 `BlackoutVpnService` 本地流量黑洞、纯内存 DEX 加载、`PackageInstaller` 会话安装、NFC APDU 转发、LaunchAgents 驻留及可疑后台遥测回传。
  - **page-tagger / 3B-Agent（语义研判）**：在真实渲染态识别 Booking Extranet 克隆、反 Burp 解码后的外贸登录页、MIME 德语发票域背离、假 `TWINT ID` 贴卡引导及假 `Google Meet` 安全补丁恐吓（并对无可见 UI 的浏览器内存漏洞路由页诚实划界为 `Out-of-Scope-UI-Boundary`）。
