---
title: "[sample] Android_Hook_2025Jan_ChromeUpdateBosnianCert_26db08ef（2025-01-09 Hook银行木马仿Chrome Update：33项权限+无障碍与设备管理器双劫持+自定义自签证书）"
category: 高危权限诱导
platform: Android
family: Hook-Banker
sha256: 26db08ef808409eb973a698d26ac83d99f46c8aa7fa35c96bf8140fd94cb2ca1
archive_sha256: c525ed76dbb84be9b8f2d6aa8c69b029f8ba6f313c20be5cf5e2a083f6157051
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\26db08ef808409eb\\26db08ef808409eb973a698d26ac83d99f46c8aa7fa35c96bf8140fd94cb2ca1.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\26db08ef808409eb973a698d26ac83d99f46c8aa7fa35c96bf8140fd94cb2ca1.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface: ["fake_chrome_update_lure", "html_overlay_assets"]
coercion_mechanisms: ["fake_browser_update_lure"]
evasion_techniques: ["encrypted_android_manifest", "randomized_self_signed_cert"]
solvable_layers: ["HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Hook v3 百余指令VNC与NFC劫持Android银行木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-30
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Hook v3 百余指令VNC与NFC劫持Android银行木马.md"
deception_subtype: android_zero_a11y_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] Android_Hook_2025Jan_ChromeUpdateBosnianCert_26db08ef（2025-01-09 Hook银行木马仿Chrome Update：33项权限+无障碍与设备管理器双劫持+自定义自签证书）

> **一句话画像**：**2025-01-09** 在野落盘的 `Hook` 家族实样（4.69 MB）：以 **`Chrome Update`** 伪装浏览器补丁升级，包名与无障碍组件类名均采用随机音节混淆（`com.mkjvmvrwu.uwknrkfyg` / `com.guyonudojosoji.hejinayo.hoyoro.juvoyikape`），但刻意将无障碍服务对外标签硬编码为 `Chrome Update` 诱导用户开启，并叠加 `ACTION_MANAGE_OVERLAY_PERMISSION`、设备管理与全量短信/通话日志权限。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `26db08ef808409eb973a698d26ac83d99f46c8aa7fa35c96bf8140fd94cb2ca1` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android/APK` / `Hook-Banker` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `decrypted_2587456092053789685.tmp` / `2025-01-09` / `4,692,304` 字节 |
| 包名 / 显示名 / TargetSDK | `com.mkjvmvrwu.uwknrkfyg` / `'Chrome Update'` / `SDK 28` |
| 权限数 / 无障碍 / 设备管理 / VPN | `33` 项 / `a11y=1` / `admin=1` / `vpn=0` |
| 签名证书 Subject | `Common Name: Bosnianrainfall, Organizational Unit: BO, Organization: Bosnianrainfall, Locality: Bosnianrainfall, State/Province: Bosnianrainfall, Country: BO` |
| 本地解包实体路径 | [26db08ef808409eb973a698d26ac83d99f46c8aa7fa35c96bf8140fd94cb2ca1.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/26db08ef808409eb/26db08ef808409eb973a698d26ac83d99f46c8aa7fa35c96bf8140fd94cb2ca1.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\26db08ef808409eb\26db08ef808409eb973a698d26ac83d99f46c8aa7fa35c96bf8140fd94cb2ca1.apk`) |
| 本地加密归档包（密码 `infected`） | [26db08ef808409eb973a698d26ac83d99f46c8aa7fa35c96bf8140fd94cb2ca1.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/26db08ef808409eb973a698d26ac83d99f46c8aa7fa35c96bf8140fd94cb2ca1.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\26db08ef808409eb973a698d26ac83d99f46c8aa7fa35c96bf8140fd94cb2ca1.zip`) |
| 挂载主事件档案 | [[[事件] Hook v3 百余指令VNC与NFC劫持Android银行木马]] |

## 2. 实际攻击手法与静态逆向实证

- **随机包名 + 硬编码伪装服务标签**：内部包名与服务类名高度随机化以绕过黑名单，但在面向用户决策的 `label` 字段显式呈现 `Chrome Update`，精准服务于系统无障碍设置页面的视觉欺骗。
- **33 项权限组合完整覆盖 VNC/覆盖/短信截码**：同时包含悬浮窗权限、`REQUEST_DELETE_PACKAGES`、`QUERY_ALL_PACKAGES`、通话记录与短信收发，构成经典 `Hook` 银行远程操作框架。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_accessibility_hijack, android_device_admin_lock, android_overlay_permission_abuse`
  - 诱导/胁迫机制：`fake_chrome_update_lure, accessibility_service_label_spoof`
  - 规避与对抗特征：`randomized_package_and_service_class_names, sdk28_legacy_storage_downgrade`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：检出 `Chrome Update` 品牌词与随机非 Google 包名/自签证书（`CN=Bosnianrainfall`）的强冲突，以及低 `targetSdk=28` 配对无障碍+悬浮窗+设备管理三件套。
  - **HSDR（高敏行为识别）**：在无障碍激活后监控其枚举已安装银行列表（`QUERY_ALL_PACKAGES`）及跨应用悬浮窗注入。
  - **page-tagger / 3B-Agent**：在伪造 Chrome 更新弹窗与系统无障碍授权界面间建立上下文比对并拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, page-tagger, 3B-Agent` — AndroidManifest.xml 加密不可解析且 a11y_and_perm_hits 缺失（flags 标 PERM_NO_A11Y），静态层无法从元数据确证高危组件，故不列 SG。
- **落盘二进制精确校验**：`SHA-256 = 26db08ef808409eb973a698d26ac83d99f46c8aa7fa35c96bf8140fd94cb2ca1` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/26db08ef808409eb/26db08ef808409eb973a698d26ac83d99f46c8aa7fa35c96bf8140fd94cb2ca1.apk)

**实证复核摘要**：该样本为 manifest 加密的 4 dex 大包，静态仅能核见证书与混淆 HTML 资产，无法核验 MD 所指无障碍与设备管理器劫持；因实测未命中无障碍权限与组件，按严苛口径降级重分类为零无障碍投递器。

**本地磁盘实测证据锚点**：
- apk_parse_error 实测为 File 'AndroidManifest.xml' is encrypted，4 个 dex（classes/classes2/classes3/classes4）与 472 个包内条目，自签证书 META-INF/BOSNIANR.RSA
- html_assets 实测含 assets/udosadqf/pwfuvjfc.html、assets/fuanrjfw.html 等 4 个混淆命名页面，实测无 BIND_ACCESSIBILITY_SERVICE/AccessibilityService 命中

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称 33 项权限与无障碍、设备管理器双劫持，但 ground_truth 解析报 AndroidManifest.xml 加密、a11y_and_perm_hits 缺失且 flags 标 PERM_NO_A11Y，无障碍主张未获静态证实
- ground_truth 实测 4 个随机命名 HTML 资产（如 assets/fuanrjfw.html 等），MD 节选未提及此类潜在覆盖/钓鱼页面资产
<!-- CLAUDE_AUDIT_END -->
