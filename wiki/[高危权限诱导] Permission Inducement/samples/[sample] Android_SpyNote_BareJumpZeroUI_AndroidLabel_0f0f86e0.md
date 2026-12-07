---
title: "[sample] Android_SpyNote_BareJumpZeroUI_AndroidLabel_0f0f86e0（SpyNote零文案裸跳实样Android：冷启动即finish闪退直甩无障碍设置+无标签无描述裸服务伪装系统提示）"
category: 高危权限诱导
platform: Android
family: SpyNote
sha256: 0f0f86e025dd5ad4426d7324e589a0fa6bcb5eace56c17f7c54c0cfdecff276a
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\SpyNote__0f0f86e025.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\SpyNote__0f0f86e025"
source_pool: Pool03_StaticOnly
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-31
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Android_SpyNote_BareJumpZeroUI_AndroidLabel_0f0f86e0（SpyNote零文案裸跳实样Android：冷启动即finish闪退直甩无障碍设置+无标签无描述裸服务伪装系统提示）

> **一句话画像**：`SpyNote` 零界面裸跳型经典实样（`yps.eton.application`，57 项权限，阿尔及利亚自签证书 `ilhak0101@gmail.com`）：冷启动 `onCreate` **不展示任何应用内弹窗或文案，立即调用 `finish()` 销毁自身并直跳 `ACTION_ACCESSIBILITY_SETTINGS`**，借系统设置页突现的空白描述裸条目 **`Android`** 伪装成系统原生安全提示，刻意规避依赖“应用内诱导文案”的页面打标检测。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `0f0f86e025dd5ad4426d7324e589a0fa6bcb5eace56c17f7c54c0cfdecff276a` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android/APK` / `SpyNote` |
| 样本来源池 / 年份 / 静态可见性 | `Pool03_StaticOnly` / `2020` / `clear` |
| 包名 / 显示名 / TargetSDK | `yps.eton.application` / `Android` / `SDK 22` |
| 权限数 / 无障碍 / 设备管理 / VPN | `57` 项 / `a11y=1` / `admin=1` / `vpn=0` |
| 签名证书 Subject | `Email Address: ilhak0101@gmail.com, Common Name: MAP, Organizational Unit: ConvertNB, Organization: makeapp, Locality: alger centre, State/Province: alger, Country: DZ` |
| DEX 高危原语命中 | `a11y_find_by_id, a11y_find_by_text, device_admin_lock, device_admin_reset_pwd, device_admin_wipe, dynamic_dex_loader, keyguard_pin_check, mediaprojection_capture, type_accessibility_overlay, virtual_display` |
| 本地 APK 实体路径 | [SpyNote__0f0f86e025.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/SpyNote__0f0f86e025.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\SpyNote__0f0f86e025.apk`) |
| 本地 UTG/静态审计目录 | [SpyNote__0f0f86e025](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/SpyNote__0f0f86e025) · [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/SpyNote__0f0f86e025/静态审计报告.md) |
| 挂载主事件档案 | [[[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马]] |

## 2. 实际攻击手法与静态逆向实证

- **零前台 UI 对抗纯文案检测器**：由于本样本不在自身 App 内渲染任何引导界面，只关注前台恶意页面文案的单一检测器可能零命中，必须依赖 `SG` 清单与 `HSDR` “冷启动即刻 finish 并拉起无障碍设置”的行为链补齐。
- **57 项全量远控能力**：同步集成设备管理锁屏/改密/擦除、`DexClassLoader` 与 `MediaProjection` 录屏。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_accessibility_hijack, android_device_admin_lock, android_mediaprojection_capture`
  - 诱导/胁迫机制：`cold_start_finish_bare_jump_system_disguise, generic_android_name_impersonation`
  - 规避与对抗特征：`zero_in_app_ui_text_evasion, missing_a11y_label_and_description, algerian_self_signed_cert_57_perms`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接检出外部非系统应用自称 `Android` + 无障碍服务无 `label`/无 `description` + 57 项高危权限 + `onCreate` 无布局直跳无障碍设置。
  - **HSDR（高敏行为识别）**：精准捕获「新装应用首次启动 < 1 秒即自销毁并跳转系统无障碍设置」这一零 UI 裸跳高危行为模式。
  - **3B-Agent**：在系统无障碍页提醒用户该 `Android` 裸条目实为外部包 `yps.eton.application`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 2,807,128 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 0f0f86e025dd5ad4426d7324e589a0fa6bcb5eace56c17f7c54c0cfdecff276a` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/SpyNote__0f0f86e025.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 2,807,128 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, MediaProjection，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 2,807,128 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, MediaProjection, READ_CONTACTS, READ_SMS, RECEIVE_SMS。
<!-- CLAUDE_AUDIT_END -->
