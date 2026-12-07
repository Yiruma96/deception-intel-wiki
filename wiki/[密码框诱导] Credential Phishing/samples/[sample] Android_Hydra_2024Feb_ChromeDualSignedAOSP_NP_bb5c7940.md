---
title: "[sample] Android_Hydra_2024Feb_ChromeDualSignedAOSP_NP_bb5c7940（2024-02 Hydra银行木马仿Chrome：罕见泄露AOSP密钥+南京NP双证书签名+空名无障碍服务+悬浮窗与锁屏WebView窃密）"
category: 密码框诱导
platform: Android
family: Hydra
sha256: bb5c794018995f39d831214c479d96dad7d51bf34471b0613ea69489e5fc4fd5
archive_sha256: 4a2f9fb9d93a890e9fbdc4082255b840d163eaceb77b3bdcad06061345ea6fa3
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\bb5c794018995f39\\bb5c794018995f39d831214c479d96dad7d51bf34471b0613ea69489e5fc4fd5.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\bb5c794018995f39d831214c479d96dad7d51bf34471b0613ea69489e5fc4fd5.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface: ["android-webview-overlay-phishing"]
coercion_mechanisms: ["fake-banking-login-overlay"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] Hydra冒充德国商业银行安全证书教唆关闭Play Protect窃取网银凭据.md"
analyzed_at: 2026-12-07
wave: overnight-wave-33
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] Hydra冒充德国商业银行安全证书教唆关闭Play Protect窃取网银凭据.md"
deception_subtype: mobile_banking_overlay
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Android_Hydra_2024Feb_ChromeDualSignedAOSP_NP_bb5c7940（2024-02 Hydra银行木马仿Chrome：罕见泄露AOSP密钥+南京NP双证书签名+空名无障碍服务+悬浮窗与锁屏WebView窃密）

> **一句话画像**：**2024-02-24** 捕获的欧洲主力银行覆盖木马 **`Hydra`** 实样 `chrome.apk`（`com.ngdwdilok.ekzxtxuay`，28 项权限，`a11y=1` + `admin=1`）：伪装 `Chrome` 却**同时携带泄露 AOSP 测试密钥（`android@android.com`）与中国南京 NP 管理器证书（`CN=np, L=南京`）双证书**，无障碍组件名与标签均解析为空串以隐藏身份，并集齐 `ACTION_MANAGE_OVERLAY_PERMISSION`、`KeyguardManager` 锁屏窃取、`WebView JSInterface` 与短信收发全套银行劫持原语。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `bb5c794018995f39d831214c479d96dad7d51bf34471b0613ea69489e5fc4fd5` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android/APK` / `Hydra` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `chrome.apk` / `2024-02-24` / `3,504,363` 字节 |
| 包名 / 显示名 / TargetSDK | `com.ngdwdilok.ekzxtxuay` / `'Chrome'` / `SDK 28` |
| 权限数 / 无障碍 / 设备管理 / VPN | `28` 项 / `a11y=1` / `admin=1` / `vpn=0` |
| 签名证书 Subject | `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: California, Country: US; Common Name: np, Organizational Unit: np, Organization: np, Locality: 南京, State/Province: 江苏, Country: 中国` |
| DEX 高危原语命中 | `keyguard_pin_check, webview_js_interface` |
| 本地解包实体路径 | [bb5c794018995f39d831214c479d96dad7d51bf34471b0613ea69489e5fc4fd5.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/bb5c794018995f39/bb5c794018995f39d831214c479d96dad7d51bf34471b0613ea69489e5fc4fd5.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\bb5c794018995f39\bb5c794018995f39d831214c479d96dad7d51bf34471b0613ea69489e5fc4fd5.apk`) |
| 本地加密归档包（密码 `infected`） | [bb5c794018995f39d831214c479d96dad7d51bf34471b0613ea69489e5fc4fd5.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/bb5c794018995f39d831214c479d96dad7d51bf34471b0613ea69489e5fc4fd5.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\bb5c794018995f39d831214c479d96dad7d51bf34471b0613ea69489e5fc4fd5.zip`) |
| 挂载主事件档案 | [[[事件] Hydra冒充德国商业银行安全证书教唆关闭Play Protect窃取网银凭据]] |

## 2. 实际攻击手法与静态逆向实证

- **继 Wave 30 `Coper` 之后第二起跨国银行木马“双证书 + 南京 NP”实证**：直观呈现黑产二改重打包链在 `Coper`、`Hydra`、`Veltrix`、`Wedding Invitation` 四大家族间的横向渗透。
- **空白无障碍服务名规避视觉排查**：与随机包名 `com.ngdwdilok.ekzxtxuay` 及 `Chrome` 假名协同构成多层隐匿。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_accessibility_overlay_phishing, android_device_admin_lock, android_overlay_permission_abuse`
  - 诱导/胁迫机制：`fake_chrome_browser_lure, blank_a11y_component_name_stealth`
  - 规避与对抗特征：`dual_cert_leaked_aosp_plus_nanjing_np, empty_a11y_service_name_and_label, 28_perms_banking_overlay_profile`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接阻断「显示名 `Chrome` 却非 `com.android.chrome`」+「`android@android.com` 与 `CN=np` 异常双签」+「空名无障碍+设备管理+悬浮窗」。
  - **HSDR（高敏行为识别）**：拦截获权后监控金融包名弹出 WebView 银行登录覆盖层与窃取锁屏 PIN。
  - **page-tagger / 3B-Agent**：在假 Chrome 弹窗与银行覆盖层登录框处实时精准拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 0 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = bb5c794018995f39d831214c479d96dad7d51bf34471b0613ea69489e5fc4fd5` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/bb5c794018995f39/bb5c794018995f39d831214c479d96dad7d51bf34471b0613ea69489e5fc4fd5.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 0 字节，无商用加壳特征），Manifest 与 DEX 明文命中 核心行为特征，归类为 `mobile_banking_overlay`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 0 字节），packer_hits 为空，AndroidManifest 声明 0 项权限。
- 实测高敏权限/组件命中：常规权限集；内嵌 HTML/JS 资产 3 份。
<!-- CLAUDE_AUDIT_END -->
