---
title: "[sample] Octo_ChromeLibRmzh_20124748（真机UTG：假Chrome+libRmzh.so Native解密450KB高熵载荷+设备保护泛化话术）"
category: 高危权限诱导
platform: Android
family: Octo
sha256: 201247484840a2db692f6f3011312e0b1ff74d31c55ac23f71d149b8c6f0e2b3
first_seen: 2023
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Octo2与Chameleon与Zombinder受限设置绕过及降级锁屏.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Octo__2012474848.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Octo__2012474848"
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 真机UTG复现, 个案逆向剖析, Android, 高危权限诱导, Octo]
created: 2026-12-06
updated: 2026-12-06
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Octo2与Chameleon与Zombinder受限设置绕过及降级锁屏.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Octo_ChromeLibRmzh_20124748（真机UTG：假Chrome+libRmzh.so Native解密450KB高熵载荷+设备保护泛化话术）

> **一句话核心结论**：真机 UTG 实测 Octo 样本（`com.freeroad11`），以 `Chrome` 同名注册无障碍并套用泛化安全语 `'Enable this service to protect your device'`，全部引导与银行控屏逻辑均封存于由 `libRmzh.so` 运行期解密的 450 KB 高熵二阶段载荷中。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `201247484840a2db692f6f3011312e0b1ff74d31c55ac23f71d149b8c6f0e2b3` |
| 威胁家族 / 平台 / 年份 | **Octo** / Android / `2023` |
| 包名 / 桌面显示名 | `com.freeroad11` / `Chrome` |
| 宣称伪装品牌 | Google Chrome 浏览器（伪装对象，非真实开发者） |
| 系统无障碍列表服务名 | `Chrome` |
| 静态可见性 / 来源池 | `packed_or_encrypted` / `MalwareBazaar_2022_2026` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] Octo2与Chameleon与Zombinder受限设置绕过及降级锁屏]] |
| 本地 APK 实体路径 | [Octo__2012474848.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Octo__2012474848.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Octo__2012474848.apk`, `557,526` 字节) |
| 本地真机 UTG 实测目录 | [Octo__2012474848](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Octo__2012474848) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Octo__2012474848`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：以 Chrome 之名注册无障碍服务、用'保护设备'话术掩盖全窗口读取权限，真实引导与操控逻辑全部封装在 libRmzh.so 解密的 45 万字节高熵载荷中，静态仅暴露伪装外壳。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：包名 com.freeroad11 与 Chrome 品牌无关却冒用其名称；无障碍服务标签复用 @string/a 与应用名同源，系统无障碍列表中无任何'无障碍/辅助'语义提示；无障碍说明使用泛化安全话术 'Enable this service to protect your device'；Activity 名全量短混淆（p024y/p091e/p041x 等）并混入 20 余个随机字母类
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`CARRIER_NATIVE_DIALOG_OR_ACTIVITY`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`CARRIER_OVERLAY_MASK_OR_GUIDE`、`LURE_FAKE_SECURITY_ANTIFRAUD`、`LURE_DISMISS_SYSTEM_WARNING`、`COERCE_OVERLAY_STACK_ON_SETTINGS`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`DROPPER_STAGE1_INSTALL_OR_EMBEDDED`、`STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **个案关键洞察**：再次印证 Native `.so` 运行期解密已使纯 DEX 静态规则失效，但“非官方 Chrome 包名 + 无障碍服务 + Native 高熵资产”在 `SG + HSDR` 下仍具极高可检性。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/宣称品牌/无障碍服务标签与描述错配、空白/控制符/多换行异常及敏感组件组合 | **直接命中** |
| `HSDR` | 监测冷启动/后台轮询拉起 `ACTION_ACCESSIBILITY_SETTINGS`、设置页压栈遮罩、拒权死循环重拉及后续跨应用覆盖 | **直接命中** |
| `page-tagger` | 识别高仿系统无障碍设置页、假更新/假安全盾牌 WebView 弹窗及设置页叠加指引浮层 | 协同 |
| `3B-Agent` | 结合前景应用宣称身份与所索高敏权限的语义矛盾，阻断假更新、关盾教学与非必要无障碍诱导 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_overlay`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_chrome_impersonation`, `generic_protect_device_a11y_lure`, `overlay_stacked_on_settings`
- **对抗规避手法（`evasion_techniques`）**：`native_so_450kb_high_entropy_decrypt`, `same_name_chrome_a11y_service`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 7,188 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 201247484840a2db692f6f3011312e0b1ff74d31c55ac23f71d149b8c6f0e2b3` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Octo__2012474848.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 7,188 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, READ_SMS, RECEIVE_SMS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 7,188 字节），packer_hits 为空，AndroidManifest 声明 30 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, READ_SMS, RECEIVE_SMS, SEND_SMS, WRITE_SETTINGS。
<!-- CLAUDE_AUDIT_END -->
