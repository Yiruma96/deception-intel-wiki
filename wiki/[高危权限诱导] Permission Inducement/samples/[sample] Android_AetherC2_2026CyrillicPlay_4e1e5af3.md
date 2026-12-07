---
title: "[sample] Android_AetherC2_2026CyrillicPlay_4e1e5af3（2026-12-05 AetherC2混合西里尔/拉丁同形字Gооgle Рlау Sеrviсе：BadPack+禁用桌面入口+44权限SDK 33）"
category: 高危权限诱导
platform: Android
family: AetherC2
sha256: 4e1e5af3170e1d47435d6f6352169e885e7401e9fb42f601fda5ffec36c05be5
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\4e1e5af3170e1d47\\4e1e5af3170e1d47435d6f6352169e885e7401e9fb42f601fda5ffec36c05be5.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\4e1e5af3170e1d47435d6f6352169e885e7401e9fb42f601fda5ffec36c05be5.zip"
source_pool: MalwareBazaar_Live
first_seen: "2026-12-05"
attack_surface: ["badpack_tampered_apk", "unverified_remote_access_payload"]
coercion_mechanisms: ["claimed_google_play_homoglyph_lure"]
evasion_techniques: ["badpack_zip_header_tampering"]
solvable_layers: ["HSDR"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] 恶意应用伪装系统更新与防病毒组件静默保活滥用无障碍服务案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-23
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] 恶意应用伪装系统更新与防病毒组件静默保活滥用无障碍服务案.md"
deception_subtype: android_zero_a11y_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] Android_AetherC2_2026CyrillicPlay_4e1e5af3（2026-12-05 AetherC2混合西里尔/拉丁同形字Gооgle Рlау Sеrviсе：BadPack+禁用桌面入口+44权限SDK 33）

> **一句话画像**：**2026-12-05** 最新在野捕获的 `AetherC2` 远控主体（44 权限，SDK 33，伪造 `O=j4velin development` 证书）：应用名与无障碍标签全面采用 **西里尔+拉丁混排同形字 `'Gооgle Рlау Sеrviсе'`**（肉眼完全等同 Google Play Service），叠加 **`BadPack` ZIP 结构篡改**对抗常规解包器，且主入口 `A1` 默认设 `enabled="false"` 隐藏桌面图标。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `4e1e5af3170e1d47435d6f6352169e885e7401e9fb42f601fda5ffec36c05be5` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android` / `AetherC2` |
| 样本来源池 | `MalwareBazaar_Live`（实样已永久落盘本地仓库） |
| 原始文件名 / 首次捕获 / 体积 | `base.apk` / `2026-12-05` / `4,535,489` 字节 |
| 包名 / 显示名 / SDK / 权限数 | `x3qq3.owkr7ptj.osn0ng3.gyy40jsb.x770566ef2142` / `Gооgle Рlау Sеrviсе` / `SDK 33` / `44 项` |
| 签名证书 / BadPack / DEX 命中 | `Organization: j4velin development` / `badpack=True` / `keyguard_pin_check, webview_js_interface` |
| 本地解包实体路径 | [4e1e5af3170e1d47435d6f6352169e885e7401e9fb42f601fda5ffec36c05be5.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/4e1e5af3170e1d47/4e1e5af3170e1d47435d6f6352169e885e7401e9fb42f601fda5ffec36c05be5.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\4e1e5af3170e1d47\4e1e5af3170e1d47435d6f6352169e885e7401e9fb42f601fda5ffec36c05be5.apk`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [4e1e5af3170e1d47435d6f6352169e885e7401e9fb42f601fda5ffec36c05be5.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/4e1e5af3170e1d47435d6f6352169e885e7401e9fb42f601fda5ffec36c05be5.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\4e1e5af3170e1d47435d6f6352169e885e7401e9fb42f601fda5ffec36c05be5.zip`) |
| 挂载主事件档案 | [[[事件] 恶意应用伪装系统更新与防病毒组件静默保活滥用无障碍服务案]] |

## 2. 实际攻击手法与静态逆向实证

- **2026-12 最新多重对抗叠加实证**：同时集成混合字符集同形字（`mixed_confusable_scripts=True`）、ZIP BadPack 篡改、禁用启动图标与 `keyguard_pin_check` + `webview_js_interface`，是 2026 年底 Android 远控高对抗范本。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_homoglyph_google_play_spoof, android_badpack_a11y_rat`
  - 诱导/胁迫机制：`cyrillic_homoglyph_google_play_service_helper_lure`
  - 规避与对抗特征：`mixed_cyrillic_latin_homoglyph_app_and_a11y_label, badpack_zip_header_tampering, disabled_launcher_activity_a1`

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
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR` — 不含 SG：BadPack 式 ZIP 头部篡改导致 APK 解析失败，无可读 dex、权限清单或 UI 文本，静态门控无法定论。
- **落盘二进制精确校验**：`SHA-256 = 4e1e5af3170e1d47435d6f6352169e885e7401e9fb42f601fda5ffec36c05be5` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/4e1e5af3170e1d47/4e1e5af3170e1d47435d6f6352169e885e7401e9fb42f601fda5ffec36c05be5.apk)

**实证复核摘要**：样本是经 ZIP 头部篡改、无法解析的 Android APK；字节级哈希虽与 MD 相符，但权限、组件与 UI 均超出 ground_truth 可核验边界，按严苛口径仅能以零无障碍投递器处理并保留中等置信度。

**本地磁盘实测证据锚点**：
- 文件为 4,535,489 字节的 PK 头 APK，SHA-256 与 MD 一致，ZIP 结构存在 extra field 损坏（BadPack 式篡改）。
- APK 解析报错 'Corrupt extra field 472e (size=11822)'，dex 数量、权限与组件均无法实测。

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称含无障碍 RAT、44 项权限与同形字 a11y 标签，但 ground_truth 因 'Corrupt extra field 472e (size=11822)' 解析失败，未提取到任何 dex/权限/a11y 命中，相关声明无法核验。
- MD 列 solvable_layers 含 SG/page-tagger/3B-Agent，但样本不可解析，静态层依据不足。
<!-- CLAUDE_AUDIT_END -->
