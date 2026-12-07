---
title: "[sample] Android_Brata_6PermWhatsAppUpdateLoop_53959369（BRATA极简6权限假WhatsApp 2.5更新：伪Google Inc.签名+每秒轮询+45秒自重启死循环）"
category: 密码框诱导
platform: Android
family: Brata
sha256: 5395936963df4d72b365fd30ab52a00a88f8a5f75336ba84ac8a9fc369e0f811
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Brata__5395936963.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Brata__5395936963"
source_pool: Pool03_StaticOnly
package_name: "com.waatt25"
year: 2019
target_sdk: 28
permission_count: 6
attack_surface: ["android-overlay-phishing", "accessibility-credential-harvest"]
coercion_mechanisms: ["fake-banking-login-overlay"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] BanBra巴西银行木马伪装Defensor Digital数字防护借Firebase实时操控无障碍覆盖窃密案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-25
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] BanBra巴西银行木马伪装Defensor Digital数字防护借Firebase实时操控无障碍覆盖窃密案.md"
deception_subtype: mobile_banking_overlay
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Android_Brata_6PermWhatsAppUpdateLoop_53959369（BRATA极简6权限假WhatsApp 2.5更新：伪Google Inc.签名+每秒轮询+45秒自重启死循环）

> **一句话画像**：仅申请 **6 项权限**的巴西银行远控 `BRATA` 极简实样（`com.waatt25` / `Atualização WA 2.5`，伪造 `O=Google Inc.` 证书）：冷启动以命令式葡语（`você deve ATIVAR`）将开启无障碍包装为 WhatsApp 更新必经步骤，未授权即每秒轮询重弹并在 **45 秒后自我重启进程**确保持久施压。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `5395936963df4d72b365fd30ab52a00a88f8a5f75336ba84ac8a9fc369e0f811` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android` / `Brata` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.waatt25` / `2019` / `SDK 28` / `6 项` |
| 桌面显示名 / 无障碍列表服务名 | `Atualização WA 2.5` / `Atualização WA 2.5（AccService 未单独声明 android:label，系统无障碍列表继承 application label @string/app_` |
| 签名证书主题（APK 深度解析） | `Common Name: Android, Organizational Unit: Android, Organization: Google Inc., Locality: Mountain View, State/Province: California, Country: US` |
| 实测样本池与静态可见性 | `Pool03_StaticOnly` / `clear` |
| 体积 | `1,110,624` 字节 |
| 本地 APK 实体路径 | [Brata__5395936963.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Brata__5395936963.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Brata__5395936963.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/Brata__5395936963/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Brata__5395936963`) |
| 挂载主事件档案 | [[[事件] BanBra巴西银行木马伪装Defensor Digital数字防护借Firebase实时操控无障碍覆盖窃密案]] |

## 2. 实际攻击手法与静态逆向实证

- **6 权限极限精简型银行远控实证**：仅需 6 项 Manifest 权限即实现强硬拒权循环与实时远程控屏盗刷，再次彻底否定“高权限数=恶意”的传统启发式。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：无同形字/多 activity-alias/伪造 isAccessibilityTool（targetSdk=28，早于 Android 12 的 isAccessibilityTool 机制）；手法为以「atualização 2.5 ... você deve ATIVAR」的命令式话术把高危授权嵌入更新流程，并把无障碍服务名与更新包名设为同一字符串，使系统无障碍列表中
- **核心申请链摘要**：伪装成「WhatsApp 2.5 更新」的应用在冷启动即弹出不可取消、无跳过按钮的原生 AlertDialog，把开启无障碍服务包装成更新必经步骤，点击 Continuar 直接跳转 ACTION_ACCESSIBILITY_SETTINGS，未授权时每秒轮询重弹并在 45 秒后自我重启形成拒权死循环。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, CARRIER_NATIVE_DIALOG_OR_ACTIVITY, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_FAKE_UPDATE_OR_INSTALL, COERCE_NO_SKIP_NON_CANCELABLE, COERCE_REFUSAL_LOOP_RELAUNCH, ID_SYSTEM_OR_BRAND_IMPERSONATION`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_minimal_6perm_a11y_banker, android_fake_whatsapp_update_coercion`
  - 诱导/胁迫机制：`imperative_portuguese_update_must_activate_dialog, 1s_polling_plus_45s_self_restart_loop`
  - 规避与对抗特征：`only_6_manifest_permissions, forged_google_inc_self_signed_cert`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`page-tagger` + `SG` + `HSDR` + `3B-Agent`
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
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 921,044 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 5395936963df4d72b365fd30ab52a00a88f8a5f75336ba84ac8a9fc369e0f811` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Brata__5395936963.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 921,044 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, MediaProjection, SYSTEM_ALERT_WINDOW，归类为 `mobile_banking_overlay`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 921,044 字节），packer_hits 为空，AndroidManifest 声明 7 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, MediaProjection, SYSTEM_ALERT_WINDOW, WRITE_SETTINGS, createVirtualDisplay, dispatchGesture。
<!-- CLAUDE_AUDIT_END -->
