---
title: "[sample] Android_WeddingInvitation_2026Nov_ZeroA11y_NanjingNPCert_ee178473（2026-11-17 印度婚礼请柬侧载木马WEDDING INVITATION：免无障碍39权限通话录音全盘存储+南京NP证书）"
category: 高危权限诱导
platform: Android
family: WeddingInvitation-SpyNote
sha256: ee178473931833066ce4116b6f284b6693c10644201a9553d0430d612c48d682
archive_sha256: 5a2a577f991e286da6426fe755ae24a72ede4053b8833bd0c058acb18e4eebfa
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\ee17847393183306\\ee178473931833066ce4116b6f284b6693c10644201a9553d0430d612c48d682.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\ee178473931833066ce4116b6f284b6693c10644201a9553d0430d612c48d682.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface: ["android_overlay_and_contacts_spy", "android_sideload_dropper"]
coercion_mechanisms: ["whatsapp_wedding_invite_lure"]
evasion_techniques: ["ijiami_native_packer", "zero_accessibility_manifest"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] 印度MR_ROBOT与GhostBat交通罚单及婚礼请柬侧载木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-33
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] 印度MR_ROBOT与GhostBat交通罚单及婚礼请柬侧载木马.md"
deception_subtype: android_zero_a11y_dropper
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] Android_WeddingInvitation_2026Nov_ZeroA11y_NanjingNPCert_ee178473（2026-11-17 印度婚礼请柬侧载木马WEDDING INVITATION：免无障碍39权限通话录音全盘存储+南京NP证书）

> **一句话画像**：**2026-11-17** 最新捕获的 WhatsApp 社交侧载高发主题实样 **`WEDDING INVITATION`**（`Gelo.fyu.helli`，`SDK 31`，39 项权限，南京 NP 管理器证书 `CN=np, L=南京`）：**Manifest 零无障碍声明（`a11y=0`）**却通过“电子婚礼请柬”社交诱骗直接索取 `MANAGE_EXTERNAL_STORAGE`、`RECORD_AUDIO`、`CAMERA`、`FOREGROUND_SERVICE_PHONE_CALL`、`MANAGE_OWN_CALLS` 与 `REQUEST_INSTALL_PACKAGES`，借免无障碍路线绕开 Android 13+ 受限设置拦截并可随时静默拉起二阶段木马。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `ee178473931833066ce4116b6f284b6693c10644201a9553d0430d612c48d682` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android/APK` / `WeddingInvitation-SpyNote` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `737e2bd3c35a5b3af618b27c50505590.apk` / `2026-11-17` / `7,250,425` 字节 |
| 包名 / 显示名 / TargetSDK | `Gelo.fyu.helli` / `'WEDDING INVITATION'` / `SDK 31` |
| 权限数 / 无障碍 / 设备管理 / VPN | `39` 项 / `a11y=0` / `admin=0` / `vpn=0` |
| 签名证书 Subject | `Common Name: np, Organizational Unit: np, Organization: np, Locality: 南京, State/Province: 江苏, Country: 中国` |
| DEX 高危原语命中 | `packed_or_minimal` |
| 本地解包实体路径 | [ee178473931833066ce4116b6f284b6693c10644201a9553d0430d612c48d682.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ee17847393183306/ee178473931833066ce4116b6f284b6693c10644201a9553d0430d612c48d682.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ee17847393183306\ee178473931833066ce4116b6f284b6693c10644201a9553d0430d612c48d682.apk`) |
| 本地加密归档包（密码 `infected`） | [ee178473931833066ce4116b6f284b6693c10644201a9553d0430d612c48d682.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/ee178473931833066ce4116b6f284b6693c10644201a9553d0430d612c48d682.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\ee178473931833066ce4116b6f284b6693c10644201a9553d0430d612c48d682.zip`) |
| 挂载主事件档案 | [[[事件] 印度MR_ROBOT与GhostBat交通罚单及婚礼请柬侧载木马]] |

## 2. 实际攻击手法与静态逆向实证

- **“电子请柬”却索要全盘存储、通话前台服务与未知来源安装**：与真实请柬（应为 PDF/图片）的合理权限边界存在极端反差，印证 `SG` 对“高发社工主题名 + 越权权限集”的极低误报率拦截价值。
- **跨国黑产复用南京 NP 重打包工具**：同日另一起 `com.google.installer`（`e01da32b`）拥有完全相同的 39 项权限列表与零无障碍架构。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_zero_a11y_call_audio_storage_spy, android_sideload_install_packages_dropper`
  - 诱导/胁迫机制：`whatsapp_wedding_invitation_apk_social_lure`
  - 规避与对抗特征：`zero_accessibility_manifest_sdk31, nanjing_np_manager_repack_cert, foreground_service_phone_call_persistence`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接阻断应用名为 `WEDDING INVITATION` 却携带 `CN=np` 重打包证书及通话/录音/全盘存储/装包 39 项高危权限的侧载 APK。
  - **HSDR（高敏行为识别）**：拦截“婚礼请柬”应用后台拉起 `FOREGROUND_SERVICE_PHONE_CALL` 监听录音或发起 `REQUEST_INSTALL_PACKAGES`。
  - **3B-Agent**：在 WhatsApp 侧载安装阶段向用户明确警示“电子请柬不应以可执行 APK 形式索要通话与存储权限”。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 不含 SG：dex_count=0 且存在 ijiami 加固壳 .so，DEX 主体缺失，静态规则仅能凭权限清单做弱信号判断，禁止盲标 SG。
- **落盘二进制精确校验**：`SHA-256 = ee178473931833066ce4116b6f284b6693c10644201a9553d0430d612c48d682` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ee17847393183306/ee178473931833066ce4116b6f284b6693c10644201a9553d0430d612c48d682.apk)

**实证复核摘要**：该 APK 为 ijiami 加固的零无障碍侧载间谍样本，权限面覆盖悬浮窗、联系人、录音与全盘存储，但 DEX 主体缺失使静态判定止于加固边界，通话录音与窃取逻辑均为不可验证主张。

**本地磁盘实测证据锚点**：
- dex_files 为空、dex_count=0，仅存在 assets/ijiami/apk.ijiami-v1.pro.so 加固壳，classes.dex 缺失，DEX 层静态不可读。
- 清单含 SYSTEM_ALERT_WINDOW、READ_CONTACTS、RECORD_AUDIO、MANAGE_EXTERNAL_STORAGE 等高危权限，a11y_and_perm_hits 无 AccessibilityService 项。

**自查纠偏记录（较旧版报告修正项）**：
- dex_count=0 且 assets 内含 ijiami 加固 .so，但 ground_truth packer_hits 为空，加固检出链路存在漏报
- MD 所述 39 权限无法从截断的 manifest_permissions 全量核验，音量/通话类能力主张仅部分可证
<!-- CLAUDE_AUDIT_END -->
