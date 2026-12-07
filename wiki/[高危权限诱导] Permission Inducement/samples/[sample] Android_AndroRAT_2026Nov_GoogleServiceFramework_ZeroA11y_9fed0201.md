---
title: "[sample] Android_AndroRAT_2026Nov_GoogleServiceFramework_ZeroA11y_9fed0201（2026-11-18 AndroRAT伪Google Service Framework实样：免无障碍清单却内置录屏/虚拟屏/锁屏全套DEX原语）"
category: 高危权限诱导
platform: Android
family: AndroRAT
sha256: 9fed0201321ea4925bdf029b60fb937482da6e15b9d60712f58563eeb56e4031
archive_sha256: 74a3ea19d0d160d7e06c6ea2ab3a084305d26a978024cfdc32987c35b5422008
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\9fed0201321ea492\\9fed0201321ea4925bdf029b60fb937482da6e15b9d60712f58563eeb56e4031.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\9fed0201321ea4925bdf029b60fb937482da6e15b9d60712f58563eeb56e4031.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface: ["Android-Screen-Capture", "Android-System-Service-Masquerade"]
coercion_mechanisms: ["google-service-framework-masquerade"]
evasion_techniques: ["zero-manifest-a11y-declaration"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-36
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Android_AndroRAT_2026Nov_GoogleServiceFramework_ZeroA11y_9fed0201（2026-11-18 AndroRAT伪Google Service Framework实样：免无障碍清单却内置录屏/虚拟屏/锁屏全套DEX原语）

> **一句话画像**：**2026-11-18** 最新捕获的 **`AndroRAT`** 实样（开源默认包名 `com.example.reverseshell2`，对外标签冒充 **`Google Service Framework`**，16 项权限，`Android Debug` 证书）：Manifest 未声明无障碍或设备管理，却申请了 `CAMERA`、`RECORD_AUDIO`、`READ_CALL_LOG`、`READ_SMS` 并在 DEX 中保留 `mediaprojection_capture`、`virtual_display`、`keyguard_pin_check` 与 `type_accessibility_overlay` 能力。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `9fed0201321ea4925bdf029b60fb937482da6e15b9d60712f58563eeb56e4031` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android/APK` / `AndroRAT` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `test2.apk` / `2026-11-18` / `2,332,330` 字节 |
| 包名 / 显示名 / TargetSDK | `com.example.reverseshell2` / `'Google Service Framework'` / `SDK 22` |
| 权限数 / 无障碍 / 设备管理 / VPN | `16` 项 / `a11y=0` / `admin=0` / `vpn=0` |
| 签名证书 Subject | `Common Name: Android Debug, Organizational Unit: Android, Organization: US, Locality: US, State/Province: US, Country: US` |
| DEX 高危原语命中 | `a11y_find_by_id, a11y_find_by_text, keyguard_pin_check, mediaprojection_capture, type_accessibility_overlay, virtual_display` |
| 本地解包实体路径 | [9fed0201321ea4925bdf029b60fb937482da6e15b9d60712f58563eeb56e4031.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/9fed0201321ea492/9fed0201321ea4925bdf029b60fb937482da6e15b9d60712f58563eeb56e4031.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\9fed0201321ea492\9fed0201321ea4925bdf029b60fb937482da6e15b9d60712f58563eeb56e4031.apk`) |
| 本地加密归档包（密码 `infected`） | [9fed0201321ea4925bdf029b60fb937482da6e15b9d60712f58563eeb56e4031.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/9fed0201321ea4925bdf029b60fb937482da6e15b9d60712f58563eeb56e4031.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\9fed0201321ea4925bdf029b60fb937482da6e15b9d60712f58563eeb56e4031.zip`) |
| 挂载主事件档案 | [[[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马]] |

## 2. 实际攻击手法与静态逆向实证

- **开源远控低门槛武器化实证**：直接套用 GitHub 开源 `com.example.reverseshell2` 并将显示名改为 `Google Service Framework` 即可绕过纯无障碍检测，证明头部系统组件名称强校验与开源 RAT 家族签名库缺一不可。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_mediaprojection_capture, android_virtual_display_hijack, google_service_framework_impersonation`
  - 诱导/胁迫机制：`google_service_framework_system_label_spoof`
  - 规避与对抗特征：`example_reverseshell2_debug_cert_pkg, zero_a11y_manifest_with_full_capture_dex_apis`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接秒杀 `com.example.reverseshell2` 开源远控包名 + `Android Debug` 证书却自称 `Google Service Framework`。
  - **HSDR（高敏行为识别）**：阻断非系统应用后台静默录音、拍照、读取短信通话记录及反向 Shell 回连。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 含 SG：清单零无障碍声明但 DEX 捕获原语与高危权限齐全，静态规则可命中。
- **落盘二进制精确校验**：`SHA-256 = 9fed0201321ea4925bdf029b60fb937482da6e15b9d60712f58563eeb56e4031` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/9fed0201321ea492/9fed0201321ea4925bdf029b60fb937482da6e15b9d60712f58563eeb56e4031.apk)

**实证复核摘要**：与 e5d144f8 同簇的 AndroRAT 仿系统服务样本；标题“免无障碍清单却内置录屏/虚拟屏原语”与实测吻合（17 权限、无障碍/捕获原语、cvv/bank 字符串），按 a11y 原语口径归入 android_accessibility_abuse 并保留。静态边界：无运行时覆盖层或窃密流程验证。

**本地磁盘实测证据锚点**：
- SHA-256 实测与 MD 一致（9fed0201…4031）；710 条目、单 classes.dex 共 4,039,744 字节，META-INF/ANDROIDD.RSA，packer_hits 为空。
- manifest 17 项权限无 BIND_ACCESSIBILITY_SERVICE、含 SYSTEM_ALERT_WINDOW/READ_SMS/READ_CALL_LOG；dex 命中 AccessibilityService、MediaProjection、createVirtualDisplay 及 cvv/bank/webview。

**自查纠偏记录（较旧版报告修正项）**：
- 与样本 e5d144f8… 为同簇重复：2,332,330 字节、710 条目、DEX 总量 4,039,744 与权限集一致，仅封包时间戳与 SHA-256 不同，建议取证去重但证据本身成立。
<!-- CLAUDE_AUDIT_END -->
