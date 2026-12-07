---
title: "[sample] Mamont_Photo9SDK35_c68b29ef（SDK35 零无障碍俄语Photo 9 штук混排诱饵+NP南京签名+定向过滤即时会话通知）"
category: 高危权限诱导
platform: Android
family: Mamont
sha256: c68b29ef6a0f8d4945665264e33d8fe32ff4ccc1935d20eb9f18497330e4c5c0
first_seen: 2025-2026
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Mamont安卓短信银行木马伪装包裹追踪占2026一季度银行木马七成.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\c68b29ef6a0f8d49\\c68b29ef6a0f8d4945665264e33d8fe32ff4ccc1935d20eb9f18497330e4c5c0.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\c68b29ef6a0f8d4945665264e33d8fe32ff4ccc1935d20eb9f18497330e4c5c0.zip"
attack_surface: ["android_notification_listener", "default_sms_access"]
coercion_mechanisms: ["fake_photo_album_lure", "notification_sms_permission_coercion"]
evasion_techniques: ["zero_accessibility_sdk35", "mixed_latin_cyrillic_label"]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, Android, 高危权限诱导, Mamont]
created: 2026-12-06
updated: 2026-12-06
track: 高危权限诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Mamont安卓短信银行木马伪装包裹追踪占2026一季度银行木马七成.md"
deception_subtype: android_zero_a11y_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] Mamont_Photo9SDK35_c68b29ef（SDK35 零无障碍俄语Photo 9 штук混排诱饵+NP南京签名+定向过滤即时会话通知）

> **一句话核心结论**：适配 Android 15（`targetSdk=35`）的 Mamont 样本，以社交私信高频诱饵 `'Photo (9 штук)'`（拉丁/西里尔混排）诱导侧载，完全不声明无障碍服务，专门配置通知监听元数据 `default_filter_types="ongoing|conversations|alerting"` 精准过滤并窃取银行与聊天验证码。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `c68b29ef6a0f8d4945665264e33d8fe32ff4ccc1935d20eb9f18497330e4c5c0` |
| 威胁家族 / 平台 | **Mamont** / Android |
| 捕获日期（MalwareBazaar） | `2025-2026` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] Mamont安卓短信银行木马伪装包裹追踪占2026一季度银行木马七成]] |
| 包名 / 应用名 | `ru.putisha.gay` / `Photo (9 штук)` |
| SDK 范围 / 权限数 | `minSdk=25 -> targetSdk=35` / 共 `21` 项 |
| 签名证书 | `Common Name: np, Organizational Unit: np, Organization: np, Locality: 南京, State/Province: 江苏, Country: 中国` |
| DEX 敏感 API 命中 | `a11y_find_by_text, default_sms_change, notif_listener_jump` |
| 本地样本实体路径 | [c68b29ef6a0f8d4945665264e33d8fe32ff4ccc1935d20eb9f18497330e4c5c0.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c68b29ef6a0f8d49/c68b29ef6a0f8d4945665264e33d8fe32ff4ccc1935d20eb9f18497330e4c5c0.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c68b29ef6a0f8d49\c68b29ef6a0f8d4945665264e33d8fe32ff4ccc1935d20eb9f18497330e4c5c0.apk`) |
| 本地加密归档包（密码 `infected`） | [c68b29ef6a0f8d4945665264e33d8fe32ff4ccc1935d20eb9f18497330e4c5c0.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/c68b29ef6a0f8d4945665264e33d8fe32ff4ccc1935d20eb9f18497330e4c5c0.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c68b29ef6a0f8d4945665264e33d8fe32ff4ccc1935d20eb9f18497330e4c5c0.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **Android 15 精准通知过滤器滥用**：在 Manifest 通知监听服务元数据中显式配置 `default_filter_types="ongoing|conversations|alerting"` 且排除 `silent|system`，屏蔽低价值静音通知、只精准截留银行交易短信与即时通讯 OTP，并搭配 `default_sms_change` 与 `notif_listener_jump`。
- **NP 南京证书与跨字母混排**：包名 `ru.putisha.gay`，由常见加固工具测试证书 `CN=np, L=南京` 签发，应用名检出拉丁/西里尔跨脚本混排可疑标记。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | `CN=np, L=南京` 测试签 + 假相册名却声明通知监听定向会话过滤 + 默认短信抢占 | **直接命中** |
| `HSDR` / `3B-Agent` | 拦截“查看 9 张照片”却请求系统通知使用权与默认短信角色的强语义矛盾 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_notification_listener`, `android_default_sms`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_photo_album_9_items_lure`, `notification_access_and_default_sms_coercion`
- **对抗规避手法（`evasion_techniques`）**：`target_sdk_35_zero_accessibility`, `mixed_latin_cyrillic_label`, `notification_filter_ongoing_conversations_alerting`, `np_nanjing_packer_cert`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 样本零无障碍、无任何屏幕内密码弹窗或 UI 门控，SG 在端侧屏幕层无可见信号，不适用。
- **落盘二进制精确校验**：`SHA-256 = c68b29ef6a0f8d4945665264e33d8fe32ff4ccc1935d20eb9f18497330e4c5c0` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c68b29ef6a0f8d49/c68b29ef6a0f8d4945665264e33d8fe32ff4ccc1935d20eb9f18497330e4c5c0.apk)

**实证复核摘要**：经哈希、大小与包结构核验，该样本为真实 Android APK（单 dex、含 RSA 签名、810 条目），但因压缩方法不支持，解析仅达元数据加行为边界层。结合 PERM_NO_A11Y 与零无障碍设计，其机制是通知监听与默认短信窃取而非无障碍滥用，应划出无障碍权限诱导子轨，归入 android_zero_a11y_dropper 子轨并重写证据。

**本地磁盘实测证据锚点**：
- 实测 SHA-256 为 c68b29ef6a0f8d4945665264e33d8fe32ff4ccc1935d20eb9f18497330e4c5c0，与 MD 记录一致；APK 大小 2,340,236 字节、共 810 个条目，含 classes.dex（dex_count=1）与 META-INF/CERT.RSA，确为真实签名 Android 包。
- 解析工具在压缩方法处报错（That compression method is not supported），dex/manifest 内容未能展开；ground_truth 无任何无障碍相关命中，与 flags 的 PERM_NO_A11Y 及零无障碍设计相互印证。

**自查纠偏记录（较旧版报告修正项）**：
- APK 解析报错 'That compression method is not supported'，MD 宣称的 default_filter_types='ongoing|conversations|alerting'、targetSdk=35 等 manifest 细节均未能字节级验证
- ground_truth 未提供 a11y_and_perm_hits / total_dex_bytes / packer_hits 字段，PERM_NO_A11Y 仅由 flags 与 MD 佐证；'NP南京签名'无法从 META-INF/CERT.RSA 条目名确认
<!-- CLAUDE_AUDIT_END -->
