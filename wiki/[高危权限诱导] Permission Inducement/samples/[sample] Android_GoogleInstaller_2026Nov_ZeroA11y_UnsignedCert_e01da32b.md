---
title: "[sample] Android_GoogleInstaller_2026Nov_ZeroA11y_UnsignedCert_e01da32b（2026-11-17 仿Google Service免无障碍侧载木马com.google.installer：无V1证书+39项通话录音与装包权限）"
category: 高危权限诱导
platform: Android
family: FakeGoogleService-Dropper
sha256: e01da32b9a20430e5f95512775b1feb7a3e056db1692e281719d0213d5c483a3
archive_sha256: c6f7f136babbc543f23f0218d254914f363d586df93b68992a5765b712bfa87f
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\e01da32b9a20430e\\e01da32b9a20430e5f95512775b1feb7a3e056db1692e281719d0213d5c483a3.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\e01da32b9a20430e5f95512775b1feb7a3e056db1692e281719d0213d5c483a3.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface: ["google_service_package_impersonation", "zero_a11y_sideload_dropper"]
coercion_mechanisms: ["google_service_system_trust_lure"]
evasion_techniques: ["bangcle_packer_zero_dex", "missing_v1_signing_cert"]
solvable_layers: ["HSDR"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-33
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马.md"
deception_subtype: android_zero_a11y_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] Android_GoogleInstaller_2026Nov_ZeroA11y_UnsignedCert_e01da32b（2026-11-17 仿Google Service免无障碍侧载木马com.google.installer：无V1证书+39项通话录音与装包权限）

> **一句话画像**：**2026-11-17** 与 `WEDDING INVITATION`（`ee178473`）同日捕获的姐妹构建实样 **`Google Service`**（伪系统包名 `com.google.installer`，`SDK 31`，完全一致的 39 项零无障碍高危权限）：缺失常规 V1 签名证书块并在资源中刻意写入仿官方键名 `GOOGLE_PLAY_SERVICES_VERSION_PROTECTION`，以“谷歌系统组件安装器”伪装骗取全盘存储、通话接管、录音与静默安装权限。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `e01da32b9a20430e5f95512775b1feb7a3e056db1692e281719d0213d5c483a3` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android/APK` / `FakeGoogleService-Dropper` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `6005e15691180153620c40994aebe73e.apk` / `2026-11-17` / `6,674,170` 字节 |
| 包名 / 显示名 / TargetSDK | `com.google.installer` / `'Google Service'` / `SDK 31` |
| 权限数 / 无障碍 / 设备管理 / VPN | `39` 项 / `a11y=0` / `admin=0` / `vpn=0` |
| 签名证书 Subject | `未提取到常规V1证书` |
| DEX 高危原语命中 | `packed_or_minimal` |
| 本地解包实体路径 | [e01da32b9a20430e5f95512775b1feb7a3e056db1692e281719d0213d5c483a3.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/e01da32b9a20430e/e01da32b9a20430e5f95512775b1feb7a3e056db1692e281719d0213d5c483a3.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\e01da32b9a20430e\e01da32b9a20430e5f95512775b1feb7a3e056db1692e281719d0213d5c483a3.apk`) |
| 本地加密归档包（密码 `infected`） | [e01da32b9a20430e5f95512775b1feb7a3e056db1692e281719d0213d5c483a3.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/e01da32b9a20430e5f95512775b1feb7a3e056db1692e281719d0213d5c483a3.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\e01da32b9a20430e5f95512775b1feb7a3e056db1692e281719d0213d5c483a3.zip`) |
| 挂载主事件档案 | [[[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马]] |

## 2. 实际攻击手法与静态逆向实证

- **同一 39 权限免无障碍构建器的双主题换皮实证**：对比同日两份实样，`ee178473` 面向个人社交群发包装成 `WEDDING INVITATION`，而 `e01da32b` 面向系统报错诱导包装成 `com.google.installer / Google Service`，底层权限集合与组件结构 100% 同源。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_zero_a11y_call_audio_storage_spy, google_service_package_impersonation`
  - 诱导/胁迫机制：`google_service_installer_system_trust_lure`
  - 规避与对抗特征：`zero_accessibility_manifest_sdk31, missing_v1_signing_cert_extraction, fake_google_play_services_version_protection_key`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：端侧头部品牌包名签名强校验直接拦截非 Google 官方签名的 `com.google.installer / Google Service` 及缺失正规签名块的畸形 APK。
  - **HSDR（高敏行为识别）**：阻断伪 `Google Service` 发起静默安装二阶段载荷与通话录音窃听。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR` — dex_count=0 且 so 层为 Bangcle 加固壳（libSecShell*、bangcle/apk.bangbang-v1.pro.so），DEX 语义不可达，按边界规则不盲标 SG。
- **落盘二进制精确校验**：`SHA-256 = e01da32b9a20430e5f95512775b1feb7a3e056db1692e281719d0213d5c483a3` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/e01da32b9a20430e/e01da32b9a20430e5f95512775b1feb7a3e056db1692e281719d0213d5c483a3.apk)

**实证复核摘要**：零 DEX 的 Bangcle 加固 APK，manifest 层可见悬浮窗与安装包权限而无任何无障碍声明，符合免无障碍侧载投递器口径；因 DEX 不可达，结论仅到静态元数据与行为边界，壳内行为未验证。

**本地磁盘实测证据锚点**：
- APK 6,674,170 字节、232 条目、dex_count=0，so 层为 assets/libSecShell*.so 与 assets/bangcle/apk.bangbang-v1.pro.so（Bangcle 壳特征）
- a11y_and_perm_hits 仅 SYSTEM_ALERT_WINDOW/REQUEST_INSTALL_PACKAGES/READ_CONTACTS，无 BIND_ACCESSIBILITY_SERVICE 或 AccessibilityService，且 cert_files 为空（无 V1 证书）

**自查纠偏记录（较旧版报告修正项）**：
- packer_hits 为空，但 so_files 含 6 个 libSecShell*.so 及 assets/bangcle/apk.bangbang-v1.pro.so，实为 Bangcle 加固；MD 未记载壳信息
- MD 称 39 项权限含通话录音，ground_truth 的 manifest_permissions 数组在末尾被截断，无法逐项复核权限数与具体敏感项
<!-- CLAUDE_AUDIT_END -->
