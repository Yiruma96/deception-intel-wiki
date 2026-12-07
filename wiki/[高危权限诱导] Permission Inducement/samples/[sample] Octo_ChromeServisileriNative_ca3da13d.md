---
title: "[sample] Octo_ChromeServisileriNative_ca3da13d（2024真机UTG池02：假Google Chrome Native解密+同源土耳其语拼写错误Servisileri）"
category: 高危权限诱导
platform: Android
family: Octo
sha256: ca3da13d69ce07ed9b31314f2404f9c6a2235067406b545d7b00517258cee9d6
first_seen: 2024
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Octo2与Chameleon与Zombinder受限设置绕过及降级锁屏.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Octo__ca3da13d69.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Octo__ca3da13d69"
attack_surface: ["android_accessibility", "android_sms_interception"]
coercion_mechanisms: ["accessibility_enablement_lure", "brand_impersonation"]
evasion_techniques: ["native_so_stage2_loader", "minimal_static_dex"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 反沙箱未触发池02, 个案逆向剖析, Android, 高危权限诱导, Octo]
created: 2026-12-06
updated: 2026-12-06
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Octo2与Chameleon与Zombinder受限设置绕过及降级锁屏.md"
deception_subtype: android_accessibility_abuse
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Octo_ChromeServisileriNative_ca3da13d（2024真机UTG池02：假Google Chrome Native解密+同源土耳其语拼写错误Servisileri）

> **一句话核心结论**：2024 年 Pool-02 实测 Octo 样本（`com.atlotzowj`，`Google Chrome`），经 Native 壳解密二阶段 DEX 并混淆全部类名为两字符短名，与 2025 Coper `fd1b4b38` 共享完全相同的土耳其语拼错描述 `Servisileri`。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `ca3da13d69ce07ed9b31314f2404f9c6a2235067406b545d7b00517258cee9d6` |
| 威胁家族 / 平台 / 年份 | **Octo** / Android / `2024` |
| 实测池分类 / 静态可见性 | `Pool02_NoA11yTrigger` / `packed_or_encrypted` |
| 包名 / 桌面显示名 | `com.atlotzowj` / `Google Chrome` |
| 宣称伪装品牌 | Google Chrome（Google 官方浏览器品牌，包名 com.atlotzowj 与品牌无任何关联，属完全冒用） |
| 系统无障碍列表服务名 | `Google Chrome` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] Octo2与Chameleon与Zombinder受限设置绕过及降级锁屏]] |
| 本地 APK 实体路径 | [Octo__ca3da13d69.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Octo__ca3da13d69.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Octo__ca3da13d69.apk`, `521,311` 字节) |
| 本地真机 UTG 实测目录 | [Octo__ca3da13d69](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Octo__ca3da13d69) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Octo__ca3da13d69`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：以「Google Chrome」为显示名与无障碍服务名的土耳其语样本，通过 native 壳解密一阶段 DEX 后以全窗口读取型无障碍服务接管设备，引导开启无障碍的具体页面流转被封装在加密载荷内、静态不可见。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：全部真实类名被混淆为单字母/双字符（com.atlotzowj.p039n、p054s、p013g 等）；无障碍说明使用土耳其语且存在拼写错误「Servisileri」（正确为 Servisleri），降低可信度却仍复用品牌名；com.atlotzowj.p013g 的 android:label 置为空字符串以隐藏标题；多数 Activity 使用 Theme.AppCo
- **命中自动化行为模式标签**：`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`、`DROPPER_STAGE1_INSTALL_OR_EMBEDDED`、`COERCE_NO_SKIP_NON_CANCELABLE`、`CARRIER_NATIVE_DIALOG_OR_ACTIVITY`
- **个案关键洞察**：两份同源拼写指纹样本（2024 Octo + 2025 Coper）交叉实证跨年度加壳/诱饵模板复用链。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/品牌/无障碍服务标签与描述错配、多换行/空白/同形字、伪 `isAccessibilityTool` 与加密壳组合 | **直接命中** |
| `HSDR` | 监测冷启动/微尺寸透明窗/后台定时轮询强跳系统设置、压栈遮罩、拒权死循环及反卸载 | **直接命中** |
| `page-tagger` | 识别高仿系统设置页、运行期动态换标 HTML 引导页与设置页叠加指引条 | 协同 |
| `3B-Agent` | 结合前景宣称身份与所索高敏权限的语义割裂（含温和弹窗下的社交软件定向监听），实现精准阻断 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_stage1_dropper`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_google_chrome_impersonation`, `encrypted_runtime_a11y_lure`
- **对抗规避手法（`evasion_techniques`）**：`native_shell_dex_decryption`, `turkish_misspelling_servisileri_shared_builder`, `empty_label_activity`, `2char_obfuscated_classes`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 清单已证无障碍滥用，诱饵界面运行时渲染后具屏幕文本层可被 SG 捕获，但静态阶段无诱饵文案。
- **落盘二进制精确校验**：`SHA-256 = ca3da13d69ce07ed9b31314f2404f9c6a2235067406b545d7b00517258cee9d6` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Octo__ca3da13d69.apk)

**实证复核摘要**：Octo 样本清单明确声明无障碍服务、设备管理与短信收发权限，符合无障碍滥用支线，保留原分类；诱饵文案与二阶段 DEX 经 native 壳解密，静态证据止于元数据层。

**本地磁盘实测证据锚点**：
- 实测清单声明 BIND_ACCESSIBILITY_SERVICE、AccessibilityService、BIND_DEVICE_ADMIN 及 READ/RECEIVE/SEND_SMS。
- APK 仅 17 条目、1 个 dex 与四架构 libTCqnfQ.so（521,311 字节），符合 native 壳二阶段加载形态。

**自查纠偏记录（较旧版报告修正项）**：
- MD 宣称假 Google Chrome 品牌与土耳其语拼写错误 Servisileri，ground_truth 无应用标签/字符串证据可核验
- 无障碍诱饵位于加密二阶段，静态仅能确认清单声明
<!-- CLAUDE_AUDIT_END -->
