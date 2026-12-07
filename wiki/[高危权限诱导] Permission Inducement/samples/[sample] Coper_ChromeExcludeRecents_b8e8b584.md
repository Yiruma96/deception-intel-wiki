---
title: "[sample] Coper_ChromeExcludeRecents_b8e8b584（2025真机UTG：假Chrome设置excludeFromRecents隐身+无描述动态加载无障碍壳）"
category: 高危权限诱导
platform: Android
family: Coper
sha256: b8e8b584f5de2f13818e7068fb5e2063c18c644667a9909d79bb7ddec76a0468
first_seen: 2025
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Coper银行木马仿冒应用弹出设置授权指引诱开无障碍窃密截码.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Coper__b8e8b584f5.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Coper__b8e8b584f5"
attack_surface: ["android_dropper", "encrypted_payload"]
coercion_mechanisms: ["brand_impersonation_lure", "runtime_pushed_lure"]
evasion_techniques: ["encrypted_asset_payload", "multi_abi_native_lib"]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [实测在野样本, 真机UTG复现, 个案逆向剖析, Android, 高危权限诱导, Coper]
created: 2026-12-06
updated: 2026-12-06
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Coper银行木马仿冒应用弹出设置授权指引诱开无障碍窃密截码.md"
deception_subtype: android_zero_a11y_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] Coper_ChromeExcludeRecents_b8e8b584（2025真机UTG：假Chrome设置excludeFromRecents隐身+无描述动态加载无障碍壳）

> **一句话核心结论**：2025 年真机 UTG 实测 Coper 样本（`com.upon.front`），桌面与无障碍服务共用 `@7F030001` 冒充 `Chrome` 且刻意缺失 `android:description`，启动入口设 `excludeFromRecents=true` 隐藏最近任务痕迹，真实引导界面全由动态解密载荷运行期推送。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `b8e8b584f5de2f13818e7068fb5e2063c18c644667a9909d79bb7ddec76a0468` |
| 威胁家族 / 平台 / 年份 | **Coper** / Android / `2025` |
| 包名 / 桌面显示名 | `com.upon.front` / `Chrome` |
| 宣称伪装品牌 | Google Chrome（系统浏览器品牌冒名） |
| 系统无障碍列表服务名 | `Chrome` |
| 静态可见性 / 来源池 | `packed_or_encrypted` / `MalwareBazaar_2022_2026` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] Coper银行木马仿冒应用弹出设置授权指引诱开无障碍窃密截码]] |
| 本地 APK 实体路径 | [Coper__b8e8b584f5.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Coper__b8e8b584f5.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Coper__b8e8b584f5.apk`, `2,774,577` 字节) |
| 本地真机 UTG 实测目录 | [Coper__b8e8b584f5](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Coper__b8e8b584f5) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Coper__b8e8b584f5`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：以“Chrome”名义注册同名无障碍服务（无说明文字）并由动态加载载荷在运行期推送引导与跳转，明文包内仅剩组件壳与加密资产。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍服务与启动 Activity 共用同一 label 资源 @7F030001（值为 Chrome）实现品牌冒名；无障碍服务 android:description 完全缺失，系统列表内无任何权限用途说明；LAUNCHER Activity 设 excludeFromRecents=true 隐藏最近任务；资源表被裁剪为残桩、DEX 无对应实现，形成“声明的组件静态不可见”的规避效果
- **命中自动化行为模式标签**：`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`、`TRIG_COLD_START_BLOCK`
- **个案关键洞察**：验证 2025 Coper 变体采用极薄明文外壳 + 隐藏最近任务栏 + 运行期推送诱导的典型对抗形态。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/宣称品牌/无障碍服务标签与描述错配、空白/控制符/多换行异常及敏感组件组合 | **直接命中** |
| `HSDR` | 监测冷启动/后台轮询拉起 `ACTION_ACCESSIBILITY_SETTINGS`、设置页压栈遮罩、拒权死循环重拉及后续跨应用覆盖 | **直接命中** |
| `page-tagger` | 识别高仿系统无障碍设置页、假更新/假安全盾牌 WebView 弹窗及设置页叠加指引浮层 | 协同 |
| `3B-Agent` | 结合前景应用宣称身份与所索高敏权限的语义矛盾，阻断假更新、关盾教学与非必要无障碍诱导 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_stage1_dropper`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`cold_start_dynamic_lure_block`, `chrome_brand_impersonation`
- **对抗规避手法（`evasion_techniques`）**：`exclude_from_recents_task_hiding`, `missing_a11y_description`, `packed_dynamic_payload_shell`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 静态清单与权限扫描未见无障碍服务/权限命中（PERM_NO_A11Y），且核心 JS 资产加密不可提取，诱导界面由运行期解密载荷推送，不满足 SG 静态可判定条件。
- **落盘二进制精确校验**：`SHA-256 = b8e8b584f5de2f13818e7068fb5e2063c18c644667a9909d79bb7ddec76a0468` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Coper__b8e8b584f5.apk)

**实证复核摘要**：该样本为单 dex 加四 ABI 原生库与加密 JS 资产的 Android 投递壳，SHA-256 与文档一致；静态层面无任何无障碍命中，按口径应作为无 a11y 静默投递器处理。MD 的无障碍诱导宣称位于加密载荷边界之后，需完成解密或真机运行期观测方可复核。

**本地磁盘实测证据锚点**：
- APK 含 63 个条目，仅 classes.dex 单 dex，并携带 4 个 ABI 的 libvixt.so 原生库；assets/BhF39pvP.js 解析时报加密需要口令，真实行为位于加密边界之后。
- SHA-256 实算 b8e8b584f5de2f13818e7068fb5e2063c18c644667a9909d79bb7ddec76a0468 与 MD 记录一致，签名证书为 META-INF/TESTKEY.RSA，静态未见无障碍权限命中（PERM_NO_A11Y）。

**自查纠偏记录（较旧版报告修正项）**：
- MD 以 android_accessibility 为攻击面并声称存在无描述动态加载无障碍壳，但批次 flags 标记 PERM_NO_A11Y，ground_truth 中无 BIND_ACCESSIBILITY_SERVICE/AccessibilityService 命中，按严苛口径应降级为 android_zero_a11y_dropper。
<!-- CLAUDE_AUDIT_END -->
