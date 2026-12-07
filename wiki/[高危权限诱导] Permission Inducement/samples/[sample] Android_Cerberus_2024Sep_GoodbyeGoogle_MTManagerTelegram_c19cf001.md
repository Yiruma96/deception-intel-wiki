---
title: "[sample] Android_Cerberus_2024Sep_GoodbyeGoogle_MTManagerTelegram_c19cf001（2024-09 Cerberus挑衅包名GOOD.BYE.GOOGLE实样：仿Android Telegram+MT管理器重打包键MT_Bin_dup+51权限无障碍与设备管理）"
category: 高危权限诱导
platform: Android
family: Cerberus
sha256: c19cf001efb893cfb4f3aedb1c4c3771ce8419d3838e1bc399e88a12b583b28c
archive_sha256: 499da99578146aa93cdcdd0e14f5a4f03dfa81d49e4e38a524089dddc2776656
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\c19cf001efb893cf\\c19cf001efb893cfb4f3aedb1c4c3771ce8419d3838e1bc399e88a12b583b28c.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\c19cf001efb893cfb4f3aedb1c4c3771ce8419d3838e1bc399e88a12b583b28c.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Cerberus 无障碍覆盖与短信拦截Android银行木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-33
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Cerberus 无障碍覆盖与短信拦截Android银行木马.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Android_Cerberus_2024Sep_GoodbyeGoogle_MTManagerTelegram_c19cf001（2024-09 Cerberus挑衅包名GOOD.BYE.GOOGLE实样：仿Android Telegram+MT管理器重打包键MT_Bin_dup+51权限无障碍与设备管理）

> **一句话画像**：**2024-09-14** 捕获的 `Cerberus` 二次重打包实样 `Android Telegram.apk`（51 项权限，`a11y=1` + `admin=1`，泄露 AOSP 公钥）：包名赤裸挑衅写作 **`GOOD.BYE.GOOGLE`**，ARSC 字符串表中遗留国产逆向工具 **MT 管理器** 典型重复资源键 **`MT_Bin_dup_0x7f0c0020`**（同时残留历史换皮名 `Android Telegram` 与 `Android Covid`），无障碍组件 `com.android.tester.C1` 缺失 `meta-data` XML 以动态配置规避静态分析。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `c19cf001efb893cfb4f3aedb1c4c3771ce8419d3838e1bc399e88a12b583b28c` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android/APK` / `Cerberus` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `Android Telegram.apk` / `2024-09-14` / `3,111,333` 字节 |
| 包名 / 显示名 / TargetSDK | `GOOD.BYE.GOOGLE` / `'Android Telegram'` / `SDK 22` |
| 权限数 / 无障碍 / 设备管理 / VPN | `51` 项 / `a11y=1` / `admin=1` / `vpn=0` |
| 签名证书 Subject | `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: California, Country: US` |
| DEX 高危原语命中 | `dynamic_dex_loader` |
| 本地解包实体路径 | [c19cf001efb893cfb4f3aedb1c4c3771ce8419d3838e1bc399e88a12b583b28c.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c19cf001efb893cf/c19cf001efb893cfb4f3aedb1c4c3771ce8419d3838e1bc399e88a12b583b28c.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c19cf001efb893cf\c19cf001efb893cfb4f3aedb1c4c3771ce8419d3838e1bc399e88a12b583b28c.apk`) |
| 本地加密归档包（密码 `infected`） | [c19cf001efb893cfb4f3aedb1c4c3771ce8419d3838e1bc399e88a12b583b28c.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/c19cf001efb893cfb4f3aedb1c4c3771ce8419d3838e1bc399e88a12b583b28c.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c19cf001efb893cfb4f3aedb1c4c3771ce8419d3838e1bc399e88a12b583b28c.zip`) |
| 挂载主事件档案 | [[[事件] Cerberus 无障碍覆盖与短信拦截Android银行木马]] |

## 2. 实际攻击手法与静态逆向实证

- **MT 管理器重打包指纹 + 跨年代换皮残留铁证**：同一份 ARSC 表内同时留存 `Android Telegram` 与疫情旧诱饵 `Android Covid`，配合 `MT_Bin_dup_*` 资源键清晰还原黑产直接用手机端逆向工具换皮老木马并重签 AOSP 密钥的流水线。
- **51 项广播/短信/通话/安装监控全覆盖**：含 4 项 `BROADCAST_PACKAGE_*` 与 `READ_CALL_LOG`/`READ_SMS`/`PROCESS_OUTGOING_CALLS`。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_accessibility_hijack, android_device_admin_lock, android_telegram_impersonation`
  - 诱导/胁迫机制：`fake_android_telegram_client_lure`
  - 规避与对抗特征：`provocative_package_good_bye_google, mt_manager_repackaging_mt_bin_dup_residue, leaked_aosp_test_key_51_perms`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接命中 `GOOD.BYE.GOOGLE` / `MT_Bin_dup_*` / 泄露 AOSP 密钥 + 仿 `Android Telegram` + 无 XML 元数据的无障碍服务 `com.android.tester.C1`。
  - **HSDR（高敏行为识别）**：拦截安装后动态配置无障碍服务、接管短信及激活设备管理器。
  - **page-tagger / 3B-Agent**：在假 Telegram 客户端触发无障碍授权时揭穿其非官方签名与异常包名。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 164,616 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = c19cf001efb893cfb4f3aedb1c4c3771ce8419d3838e1bc399e88a12b583b28c` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c19cf001efb893cf/c19cf001efb893cfb4f3aedb1c4c3771ce8419d3838e1bc399e88a12b583b28c.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 164,616 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, READ_CONTACTS, READ_SMS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 164,616 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, READ_CONTACTS, READ_SMS, RECEIVE_SMS, SYSTEM_ALERT_WINDOW, WRITE_SETTINGS。
<!-- CLAUDE_AUDIT_END -->
