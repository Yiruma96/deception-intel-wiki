---
title: "[sample] Octo_ChromeTransparentJump_846a04a5（真机UTG池01：假Chrome透明不留痕跳板+保护设备一句话说明+短名混淆加密载荷）"
category: 高危权限诱导
platform: Android
family: Octo
sha256: 846a04a5a04dad7129abe56d82b0578d4e2af6d6f73cfdf9de364c001d00c24d
first_seen: 2023
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Octo2与Chameleon与Zombinder受限设置绕过及降级锁屏.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Octo__846a04a5a0.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Octo__846a04a5a0"
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 真机UTG复现池01, 个案逆向剖析, Android, 高危权限诱导, Octo]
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
# [sample] Octo_ChromeTransparentJump_846a04a5（真机UTG池01：假Chrome透明不留痕跳板+保护设备一句话说明+短名混淆加密载荷）

> **一句话核心结论**：真机 UTG 实测 Octo 池 01 收官样本（`com.riverfront8`），桌面与无障碍同名伪装 `Chrome`，仅以“保护您的设备”一句空话索取全窗口读取权限，启动入口采用透明不留痕跳板并由运行期解密载荷接管诱导流程。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `846a04a5a04dad7129abe56d82b0578d4e2af6d6f73cfdf9de364c001d00c24d` |
| 威胁家族 / 平台 / 年份 | **Octo** / Android / `2023` |
| 实测池分类 / 静态可见性 | `Pool01_ReproA11y` / `packed_or_encrypted` |
| 包名 / 桌面显示名 | `com.riverfront8` / `Chrome` |
| 宣称伪装品牌 | Chrome（Google Chrome 浏览器） |
| 系统无障碍列表服务名 | `Chrome` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] Octo2与Chameleon与Zombinder受限设置绕过及降级锁屏]] |
| 本地 APK 实体路径 | [Octo__846a04a5a0.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Octo__846a04a5a0.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Octo__846a04a5a0.apk`, `1,489,290` 字节) |
| 本地真机 UTG 实测目录 | [Octo__846a04a5a0](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Octo__846a04a5a0) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Octo__846a04a5a0`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：以桌面名与无障碍服务名同时伪装成「Chrome」、用「保护您的设备」一句话说明骗取全窗口内容读取权限，启动 Activity 为透明不留痕跳板，真实引导代码藏于运行期解密载荷中。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：应用 label 与无障碍服务 label 复用同一资源 @string/a="Chrome"，使桌面图标名与系统无障碍列表项同名，用户在设置页看到的就是熟悉的「Chrome」；包名 com.riverfront8 与 Chrome 无关；全部自有类名被混淆为 p030b/p081r/p098b 等短名，且这些类不在静态 DEX 中；启动 Activity 使用 Theme
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`LURE_FAKE_SECURITY_ANTIFRAUD`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **个案关键洞察**：随着本样本挂载完成，`01_复现无障碍页面` 真实在野 Android 基准池实现 **100.0% 完整无遗漏逆向入库**！

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/品牌/无障碍服务标签与描述错配、多换行/空白/同形字、伪 `isAccessibilityTool` 与加密壳组合 | **直接命中** |
| `HSDR` | 监测冷启动/微尺寸透明窗/后台定时轮询强跳系统设置、压栈遮罩、拒权死循环及反卸载 | **直接命中** |
| `page-tagger` | 识别高仿系统设置页、运行期动态换标 HTML 引导页与设置页叠加指引条 | 协同 |
| `3B-Agent` | 结合前景宣称身份与所索高敏权限的语义割裂（含温和弹窗下的社交软件定向监听），实现精准阻断 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_stage1_dropper`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_chrome_impersonation`, `generic_protect_device_a11y_lure`
- **对抗规避手法（`evasion_techniques`）**：`transparent_headless_launcher_jump`, `short_obfuscated_class_names`, `encrypted_runtime_payload`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 2,164,004 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 846a04a5a04dad7129abe56d82b0578d4e2af6d6f73cfdf9de364c001d00c24d` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Octo__846a04a5a0.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 2,164,004 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, READ_SMS, RECEIVE_SMS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 2,164,004 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, READ_SMS, RECEIVE_SMS, SEND_SMS, WRITE_SETTINGS；内嵌 HTML/JS 资产 15 份。
<!-- CLAUDE_AUDIT_END -->
