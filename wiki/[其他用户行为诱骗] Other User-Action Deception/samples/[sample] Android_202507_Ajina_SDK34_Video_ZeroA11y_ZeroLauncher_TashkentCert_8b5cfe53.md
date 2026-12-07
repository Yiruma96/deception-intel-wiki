---
title: "Android 2025-07 Ajina 银行木马 Video（SDK 34 零无障碍零图标却含 6 项 DEX 原语 + 塔什干随机证书实样）"
type: sample-analysis
track: 其他用户行为诱骗
platform: Android
family: "Ajina-Banker"
sha256: 8b5cfe53c6b30897bed06d794d73c0bb499620ca1e0128f18b1ae91a197d8548
first_seen: "2025-07-01"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\8b5cfe53c6b30897\\8b5cfe53c6b30897bed06d794d73c0bb499620ca1e0128f18b1ae91a197d8548.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\8b5cfe53c6b30897bed06d794d73c0bb499620ca1e0128f18b1ae91a197d8548.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["android_apk", "single_dex_payload"]
coercion_mechanisms: ["none_observed"]
evasion_techniques: ["encrypted_androidmanifest"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Android 2025-07 Ajina 银行木马 Video（SDK 34 零无障碍零图标却含 6 项 DEX 原语 + 塔什干随机证书实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `8b5cfe53c6b30897bed06d794d73c0bb499620ca1e0128f18b1ae91a197d8548` |
| **归档 SHA-256（MalwareBazaar）** | `8b5cfe53c6b30897bed06d794d73c0bb499620ca1e0128f18b1ae91a197d8548` |
| **原始文件名 / 类型** | `VIDEO_27_03_2025.MP4.apk` / `apk`（`2,574,289` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `Android` / `Ajina-Banker` |
| **首次捕获日期 / 情报标签** | `2025-07-01` / `Ajina, apk, signed` |
| **本地解包实样路径** | [8b5cfe53c6b30897bed06d794d73c0bb499620ca1e0128f18b1ae91a197d8548.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/8b5cfe53c6b30897/8b5cfe53c6b30897bed06d794d73c0bb499620ca1e0128f18b1ae91a197d8548.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\8b5cfe53c6b30897\8b5cfe53c6b30897bed06d794d73c0bb499620ca1e0128f18b1ae91a197d8548.apk`) |
| **本地原始加密归档路径** | [8b5cfe53c6b30897bed06d794d73c0bb499620ca1e0128f18b1ae91a197d8548.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/8b5cfe53c6b30897bed06d794d73c0bb499620ca1e0128f18b1ae91a197d8548.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\8b5cfe53c6b30897bed06d794d73c0bb499620ca1e0128f18b1ae91a197d8548.zip`) |
| **挂载父页面** | [[[事件] Ajina.Banker伪装中亚政务税务与金融应用界面套取银行卡与短信]] |

## 2. 实样深度逆向摘要

2025-07-01 捕获的中亚定向 **`Ajina.Banker`** 实样 `Video`（`pkg=cheli.ia_tochno.ne_negr`，`targetSdk=34`，仅 15 项权限，`launchers=0`）。该样本呈现极强的隐匿特征：Manifest 未直接声明 `AccessibilityService`（`a11y=0`），但 DEX 仍完整包含 **`a11y_dispatch_gesture`、`a11y_find_by_id`、`a11y_find_by_text`、`a11y_global_action`、`a11y_window_content`、`keyguard_pin_check` 全部 6 项核心无障碍与锁屏原语**，ARSC 保留 `accessibility_service_label`/`permission_allow`/`permission_message`，证书主体清晰暴露中亚本地化痕迹 **`CN=Tashkent syvoqubpirb, C=NUZ`**。

## 3. 二进制 / 静态结构硬证据

- **包名 / 应用名**：`cheli.ia_tochno.ne_negr` / `Video`（`targetSdk=34`, `minSdk=21`）
- **权限与关键组件**：总计 **15 项权限**；`Accessibility=0`、`DeviceAdmin=0`、`NotificationListener=0`、`VpnService=0`、`HCE_NFC=0`、`Launchers=0`
- **DEX 高敏行为命中**：`a11y_dispatch_gesture, a11y_find_by_id, a11y_find_by_text, a11y_global_action, a11y_window_content, keyguard_pin_check`
- **签名证书主体**：`Common Name: Tashkent syvoqubpirb, Organizational Unit: zoyvwpi 3pj r, Organization: z8yqv0u3bpur , Locality: kOuvpuawb2pib, State/Province: xo ia19uv39y, Country: NUZ`（SHA-256: `E5 37 1C 59 F3 80 05 97 89 1F F9 2E 97 E8 0D 42 C5 3F 12 C8 39 37 46 10 9C 15 BD 66 87 B2 8D 83`）
- **提取网络/特征 URL（已去活）**：`hxxps://google[.]com, hxxps://google[.]com/`
- 清单隐匿与 DEX 原语背离：仅 15 权限、`a11y=0`、`launchers=0`，却在 DEX 完整携带 5 项无障碍操控原语与 `keyguard_pin_check`。
- 乌兹别克斯坦塔什干地域证书指纹：`CN=Tashkent syvoqubpirb`、`C=NUZ`，直接印证 `Ajina` 主攻中亚银行与金融用户。

## 4. 真实诱导与攻击链还原

以“私密视频 `Video`”通过 Telegram 发送诱骗安装 -> 零桌面图标潜伏 -> 弹出 `permission_message` 诱导授权并切入中亚银行凭据与短信 OTP 窃取。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + page-tagger + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对 `launchers=0` + `a11y=0` 却内置全部 5 项无障碍操控 DEX 原语与 `permission_allow` ARSC 静态判黑；`page-tagger` 识别虚假权限诱导页与中亚银行钓鱼框。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 含部分 SG，但仅限文件级：清单加密使权限、无障碍与组件声明均不可读，SG 只能依托 ZIP 结构、单 DEX 存在性与证书名等元数据；page-tagger 因无 HTML/页面资产不适用。
- **落盘二进制精确校验**：`SHA-256 = 8b5cfe53c6b30897bed06d794d73c0bb499620ca1e0128f18b1ae91a197d8548` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8b5cfe53c6b30897/8b5cfe53c6b30897bed06d794d73c0bb499620ca1e0128f18b1ae91a197d8548.apk)

**实证复核摘要**：仅据静态元数据可确认这是清单加密、单 DEX、无原生库与 HTML 资产的 APK；静态可解空间内不存在任何 UI 密码框字节，按密码框诱导严苛口径降级为无 UI 的窃密/投递器子轨，且清单加密使权限与组件层判定完全不可达。

**本地磁盘实测证据锚点**：
- 实测 SHA-256 与 MD 记录一致（8b5cfe53c6b30897bed06d794d73c0bb499620ca1e0128f18b1ae91a197d8548），APK 为 2,574,289 字节、661 个条目，仅 1 个 classes.dex，无 .so、无 HTML 资产，证书仅 META-INF/LULU.RSA 一支。
- APK 解析在 AndroidManifest.xml 处报 encrypted, password required for extraction，清单加密使 targetSdk、无障碍服务与 launcher 声明全部不可静态读取，构成明确的静态规避信号。

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称 targetSdk 34、零无障碍、零图标/无 launcher，但 ground_truth 的 apk_parse_error 显示 AndroidManifest.xml 加密不可解析，以上清单级结论均无实测字节支撑。
- MD 标题与 evasion 字段的 6 项 DEX 原语/6dex-mismatch 表述与实测 dex_count=1（仅 classes.dex）存在字面冲突，且 ground_truth 未提供 DEX 内部原语清单、total_dex_bytes 与 packer_hits，无法核验亦无法执行铁律 2 阈值判定。
- MD 将攻击面标注为 Android-Bank-Overlay-Phishing，但 html_assets 为空，无任何 UI 覆盖层/网页登录框的实测字节，银行覆盖层不可证实。
<!-- CLAUDE_AUDIT_END -->
