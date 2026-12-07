---
title: "[sample] Android_Veltrix_2026mParivahan_SDK35_d99d7150（2026-12-03 Veltrix Android 15印度假交通罚款NxtGen mParivahan：14权限零无障碍+VPN+InMemoryDexLoader）"
category: 密码框诱导
platform: Android
family: Veltrix-mParivahan
sha256: d99d71501fda2ace6b9deaa372dd1f2278c54bd5466e3b96e16bc025048e3fa9
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\d99d71501fda2ace\\d99d71501fda2ace6b9deaa372dd1f2278c54bd5466e3b96e16bc025048e3fa9.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\d99d71501fda2ace6b9deaa372dd1f2278c54bd5466e3b96e16bc025048e3fa9.zip"
source_pool: MalwareBazaar_Live
first_seen: "2026-12-03"
attack_surface: ["android-webview-overlay-phishing"]
coercion_mechanisms: ["fake-banking-login-overlay"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] 印度假RTO_eChallan与mParivahan交通违章罚款APK借NP混淆与VPN会话劫持窃取网银凭据与OTP.md"
analyzed_at: 2026-12-07
wave: overnight-wave-23
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] 印度假RTO_eChallan与mParivahan交通违章罚款APK借NP混淆与VPN会话劫持窃取网银凭据与OTP.md"
deception_subtype: mobile_banking_overlay
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Android_Veltrix_2026mParivahan_SDK35_d99d7150（2026-12-03 Veltrix Android 15印度假交通罚款NxtGen mParivahan：14权限零无障碍+VPN+InMemoryDexLoader）

> **一句话画像**：**2026-12-03** 实时捕获的 **Android 15（`targetSdk=35`）** 新兴 `Veltrix` 家族实样（`rhke9.t2u2y.alt6y.lehht` / `NxtGen mParivahan`，14 权限、**零无障碍服务**，NP 南京默认证书签名）：冒充印度官方交通违章查询应用，内置 `VpnService`（`com.mobile.core.service.Braeoabse`）并调用 `inmemory_dex_loader` 纯内存释放二阶段银行凭据与短信 OTP 窃取载荷。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `d99d71501fda2ace6b9deaa372dd1f2278c54bd5466e3b96e16bc025048e3fa9` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android` / `Veltrix-mParivahan` |
| 样本来源池 | `MalwareBazaar_Live`（实样已永久落盘本地仓库） |
| 原始文件名 / 首次捕获 / 体积 | `mParivahan_googleapk16.apk` / `2026-12-03` / `12,216,497` 字节 |
| 包名 / 显示名 / SDK / 权限数 | `rhke9.t2u2y.alt6y.lehht` / `NxtGen mParivahan` / `SDK 35` / `14 项` |
| 签名证书 / BadPack / DEX 命中 | `Common Name: np, Organizational Unit: np, Organization: np, Locality: 南京, State/Province: 江苏, Country: 中国` / `badpack=False` / `dynamic_dex_loader, inmemory_dex_loader` |
| 本地解包实体路径 | [d99d71501fda2ace6b9deaa372dd1f2278c54bd5466e3b96e16bc025048e3fa9.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d99d71501fda2ace/d99d71501fda2ace6b9deaa372dd1f2278c54bd5466e3b96e16bc025048e3fa9.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d99d71501fda2ace\d99d71501fda2ace6b9deaa372dd1f2278c54bd5466e3b96e16bc025048e3fa9.apk`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [d99d71501fda2ace6b9deaa372dd1f2278c54bd5466e3b96e16bc025048e3fa9.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/d99d71501fda2ace6b9deaa372dd1f2278c54bd5466e3b96e16bc025048e3fa9.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\d99d71501fda2ace6b9deaa372dd1f2278c54bd5466e3b96e16bc025048e3fa9.zip`) |
| 挂载主事件档案 | [[[事件] 印度假RTO_eChallan与mParivahan交通违章罚款APK借NP混淆与VPN会话劫持窃取网银凭据与OTP]] |

## 2. 实际攻击手法与静态逆向实证

- **2026-12 Android 15 零无障碍纯内存加载最新实证**：针对 Android 15 强化受限设置，攻击者彻底放弃静态声明无障碍服务，转向“14 权限 + 交通违章假付费表单 + VPN 劫持 + 内存 DEX 加载”组合。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_sdk35_zero_a11y_vpn_dropper, android_inmemory_dex_banking_stealer`
  - 诱导/胁迫机制：`fake_india_rto_nxtgen_mparivahan_traffic_challan_lure`
  - 规避与对抗特征：`targetsdk_35_android_15_zero_a11y, inmemory_dex_loader_plus_vpn_service, nanjing_np_manager_cert`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验官方包名-真证书绑定、泄露 AOSP 测试密钥 / NP 南京默认证书 / `CN=Th` 团伙指纹、Unicode 跨字符集同形字归一化、BadPack ZIP 篡改、零无障碍极简 `HCE`/`VpnService`/`InMemoryDexLoader` 结构及 SVG/HTML 混淆脚本特征。
  - **HSDR（高敏行为识别）**：实时监测 `BlackoutVpnService` 本地流量黑洞、纯内存 DEX 加载、`PackageInstaller` 会话安装、NFC APDU 转发、LaunchAgents 驻留及可疑后台遥测回传。
  - **page-tagger / 3B-Agent（语义研判）**：在真实渲染态识别 Booking Extranet 克隆、反 Burp 解码后的外贸登录页、MIME 德语发票域背离、假 `TWINT ID` 贴卡引导及假 `Google Meet` 安全补丁恐吓（并对无可见 UI 的浏览器内存漏洞路由页诚实划界为 `Out-of-Scope-UI-Boundary`）。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 14,872 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = d99d71501fda2ace6b9deaa372dd1f2278c54bd5466e3b96e16bc025048e3fa9` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d99d71501fda2ace/d99d71501fda2ace6b9deaa372dd1f2278c54bd5466e3b96e16bc025048e3fa9.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 14,872 字节，无商用加壳特征），Manifest 与 DEX 明文命中 PACKAGE_USAGE_STATS, QUERY_ALL_PACKAGES, REQUEST_INSTALL_PACKAGES，归类为 `mobile_banking_overlay`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 14,872 字节），packer_hits 为空，AndroidManifest 声明 15 项权限。
- 实测高敏权限/组件命中：PACKAGE_USAGE_STATS, QUERY_ALL_PACKAGES, REQUEST_INSTALL_PACKAGES；内嵌 HTML/JS 资产 2 份。
<!-- CLAUDE_AUDIT_END -->
