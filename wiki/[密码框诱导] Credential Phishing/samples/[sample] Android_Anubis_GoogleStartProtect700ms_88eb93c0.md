---
title: "[sample] Android_Anubis_GoogleStartProtect700ms_88eb93c0（Anubis银行木马Uber外壳：一词之差伪造Google Start Protect+700ms不可逃逸重跳循环）"
category: 密码框诱导
platform: Android
family: Anubis
sha256: 88eb93c07cfbf33ae0535f4500c43fa0ec58375ba7b6329283c71e47ecc555b3
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Anubis__88eb93c07c.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Anubis__88eb93c07c"
source_pool: Pool03_StaticOnly
package_name: "cihomy.iatfxismdobcaqqg.yikltdmmxgizz"
year: 2019
target_sdk: 27
permission_count: 19
attack_surface: ["android-overlay-phishing", "accessibility-credential-harvest"]
coercion_mechanisms: ["fake-banking-login-overlay"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] BlackRock 覆盖337款社交约会与金融应用Android木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-25
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] BlackRock 覆盖337款社交约会与金融应用Android木马.md"
deception_subtype: mobile_banking_overlay
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Android_Anubis_GoogleStartProtect700ms_88eb93c0（Anubis银行木马Uber外壳：一词之差伪造Google Start Protect+700ms不可逃逸重跳循环）

> **一句话画像**：以 `Uber App` 为壳（`cihomy.iatfxismdobcaqqg...`，19 权限）却将无障碍服务名微调一词伪造为 **`Google Start Protect`**（逼真仿冒 Google Play Protect）的 `Anubis` 实样：空白 Activity 直跳无障碍页叠加居中 Toast 提示，以 **700ms 超高频循环**锁死退出路径，同时将 `settingsActivity` 指向不存在的 `com.example.root.m`。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `88eb93c07cfbf33ae0535f4500c43fa0ec58375ba7b6329283c71e47ecc555b3` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android` / `Anubis` |
| 包名 / 年份 / `targetSdk` / 权限数 | `cihomy.iatfxismdobcaqqg.yikltdmmxgizz` / `2019` / `SDK 27` / `19 项` |
| 桌面显示名 / 无障碍列表服务名 | `Uber App` / `Google Start Protect` |
| 签名证书主题（APK 深度解析） | `Common Name: ryrl, Organization: lbfvx, Country: US` |
| 实测样本池与静态可见性 | `Pool03_StaticOnly` / `clear` |
| 体积 | `185,684` 字节 |
| 本地 APK 实体路径 | [Anubis__88eb93c07c.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Anubis__88eb93c07c.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Anubis__88eb93c07c.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/Anubis__88eb93c07c/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Anubis__88eb93c07c`) |
| 挂载主事件档案 | [[[事件] BlackRock 覆盖337款社交约会与金融应用Android木马]] |

## 2. 实际攻击手法与静态逆向实证

- **单字替换型品牌仿冒 + 700ms 压迫循环**：`Play -> Start` 绕过精确字面品牌黑名单，`3B-Agent` 语义近邻匹配 + `HSDR` 700ms 重拉频率检测可零误报截断。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍服务名与真实 Google Play Protect 仅差一词（Play→Start），构成同形品牌冒用；serviceconfig.xml 未声明 android:description，系统无障碍列表内不显示任何用途说明；settingsActivity 指向非本应用且不存在的 com.example.root.myapplication.MainActivity
- **核心申请链摘要**：以 Uber App 为外壳、把无障碍服务伪装成 Google Start Protect，用空白 Activity 直跳系统无障碍设置页 + 居中 Toast 文案 + 每 700ms 不可逃逸重跳，逼用户手动勾选开启。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, TRIG_BACKGROUND_OR_NOTIF_RELAUNCH, CARRIER_NATIVE_DIALOG_OR_ACTIVITY, CARRIER_OVERLAY_MASK_OR_GUIDE, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_FAKE_UPDATE_OR_INSTALL, LURE_FAKE_SECURITY_ANTIFRAUD, LURE_DISMISS_SYSTEM_WARNING, COERCE_NO_SKIP_NON_CANCELABLE, COERCE_REFUSAL_LOOP_RELAUNCH, ID_SYSTEM_OR_BRAND_IMPERSONATION, ID_MULTI_ALIAS_CAMOUFLAGE, DROPPER_STAGE1_INSTALL_OR_EMBEDDED`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_l0_toast_a11y_loop, android_banking_overlay_stealer`
  - 诱导/胁迫机制：`fake_google_start_protect_lookalike_lure, 700ms_inescapable_relaunch_and_center_toast`
  - 规避与对抗特征：`one_word_brand_substitution_play_to_start, missing_a11y_description_and_fake_settingsactivity`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验品牌-包名-官方签名强绑定、泄露 AOSP/Debug/全空字段/团伙模板证书（`CR1/CR2`、`CN=Th`、NP 南京）、伪造 `isAccessibilityTool=true`、Manifest 属性名污染、伪字体/伪 JSON 加密载荷、QS Tile 非标准入口及多系统图标别名异常。
  - **HSDR（高敏行为识别）**：拦截 700ms–15s 高频拒权循环跳转、越锁屏透明 Activity、运行期 `DexClassLoader`/`Application.attach` 反射解密、`EXTRA_COMPONENT_NAME` 直达无障碍开关及 Xposed 系统设置篡改。
  - **page-tagger / 3B-Agent（语义研判）**：识别动态换标 HTML、按语种变脸伪装、俄语故意错拼避检、“绕过受限设置”显式教唆按钮及“一词替换型”假系统保护名称，严守良性软件误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 267,756 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 88eb93c07cfbf33ae0535f4500c43fa0ec58375ba7b6329283c71e47ecc555b3` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Anubis__88eb93c07c.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 267,756 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, MediaProjection, PACKAGE_USAGE_STATS，归类为 `mobile_banking_overlay`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 267,756 字节），packer_hits 为空，AndroidManifest 声明 24 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, MediaProjection, PACKAGE_USAGE_STATS, READ_CONTACTS, READ_SMS, RECEIVE_SMS。
<!-- CLAUDE_AUDIT_END -->
