---
title: "[sample] APT_DoNot_BrianActonWhatsAppCert_920f18c5（南亚DoNot APT-C-35实样：证书竟盗用WhatsApp创始人Brian Acton名义签发Google Play Services静默键录木马）"
category: APT攻击
platform: Android
family: DoNot-APT-C-35
sha256: 920f18c5ffb59856deccf2d984ab07793fefeea9a5a45d1e8a94a57da9d2347c
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\donot__920f18c5ff.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\donot__920f18c5ff"
source_pool: Pool03_StaticOnly
package_name: "com.system.android.updateleica"
year: 2018
target_sdk: 22
permission_count: 22
attack_surface: ["android-apt-trojanized-app"]
coercion_mechanisms: ["targeted-brand-impersonation"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] StealJob（DoNot APT-C-35）仿冒Google Update Service拼写混淆包名借单按钮弹窗诱开无障碍窃密案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-27
track: APT攻击
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] StealJob（DoNot APT-C-35）仿冒Google Update Service拼写混淆包名借单按钮弹窗诱开无障碍窃密案.md"
deception_subtype: apt_spearphish_chain
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] APT_DoNot_BrianActonWhatsAppCert_920f18c5（南亚DoNot APT-C-35实样：证书竟盗用WhatsApp创始人Brian Acton名义签发Google Play Services静默键录木马）

> **一句话画像**：南亚 **DoNot Team（APT-C-35）** 22 权限静默键录实样（`com.system.android.updateleica` / `Google Play Services`）：签名证书极其罕见地伪造为 **WhatsApp 联合创始人 `CN=Brian Acton, OU=WhatsApp Inc., O=Engineering, ST=California`**；冷启动无任何引导界面，仅在 `onPause/onBackPressed/onDestroy` 瞬间隐匿图标并被动等待被诱开记录全机输入。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `920f18c5ffb59856deccf2d984ab07793fefeea9a5a45d1e8a94a57da9d2347c` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `Android` / `DoNot-APT-C-35` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.system.android.updateleica` / `2018` / `SDK 22` / `22 项` |
| 桌面显示名 / 无障碍列表服务名 | `Google Play Services` / `Google Play Services` |
| 签名证书主题（APK 深度解析） | `Common Name: Brian Acton, Organizational Unit: WhatsApp Inc., Organization: Engineering, Locality: US, State/Province: California, Country: 95050` |
| 实测样本池与静态可见性 | `Pool03_StaticOnly` / `clear` |
| 体积 | `1,296,213` 字节 |
| 本地 APK 实体路径 | [donot__920f18c5ff.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/donot__920f18c5ff.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\donot__920f18c5ff.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/donot__920f18c5ff/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\donot__920f18c5ff`) |
| 挂载主事件档案 | [[[APT] StealJob（DoNot APT-C-35）仿冒Google Update Service拼写混淆包名借单按钮弹窗诱开无障碍窃密案]] |

## 2. 实际攻击手法与静态逆向实证

- **假 WhatsApp 创始人证书 + 零引导静默潜伏实证**：证明 DoNot 武器库同时包含“单按钮强弹窗型”与“零界面被动埋伏型”两套模式。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍服务的 android:label 与 android:description 均直接复用 @string/app_name（'Google Play Services'），不含任何真实功能说明，借系统级品牌名降低用户与审核警觉；另有隐藏图标手法：onPause/onBackPressed/onDestroy 调用 setComponentEnabledSetting
- **核心申请链摘要**：无任何应用内引导流程：冷启动 MainActivity 只静默拉起后台 Service 并立即隐藏桌面图标，无障碍服务伪装成『Google Play Services』被动等待被外部开启后静默记录用户输入文本。
- **命中的原子行为模式标签**：`CARRIER_SYSTEM_A11Y_DESCRIPTION, ID_SYSTEM_OR_BRAND_IMPERSONATION, TRIG_COLD_START_BLOCK`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`apt_zero_guide_passive_a11y_keylogger`
  - 诱导/胁迫机制：`passive_google_play_services_a11y_waiting_and_icon_hide`
  - 规避与对抗特征：`forged_whatsapp_cofounder_brian_acton_cert, onpause_ondestroy_launcher_icon_disable_22_perms`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验官方包名-真证书强绑定（识别冒充 `com.sec.android.app.sysupdate`/`org.thoughtcrime.securesms`/`googie.` 及伪 `Brian Acton`/`Microsoft Devoloper`/`Google Inc.` 证书）、`isAccessibilityTool=true` 伪造、Manifest 属性污染、`LEANBACK_LAUNCHER` 无图标入口、字面量 `null` / `U+FFF8` 别名与全链路同形字归一化。
  - **HSDR（高敏行为识别）**：拦截全屏黑屏遮罩 + `performAction(CLICK)` 自授权、5 秒自消/100ms 延迟设置页叠窗、3–35 秒循环跳转及爱加密/DPT/原生 SO 运行期解密加载。
  - **page-tagger / 3B-Agent（语义研判）**：覆盖假已开启 `Switch`、暗黑“假取消按钮”、中文委婉替代词（“开启辅助权限”）、从众劝诱（“80% 用户已开启”）与银行令牌动态换标页面，严守良性工具误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 2,175,744 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 920f18c5ffb59856deccf2d984ab07793fefeea9a5a45d1e8a94a57da9d2347c` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/donot__920f18c5ff.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 2,175,744 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, READ_CONTACTS, READ_SMS，归类为 `apt_spearphish_chain`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 2,175,744 字节），packer_hits 为空，AndroidManifest 声明 22 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, READ_CONTACTS, READ_SMS, RECEIVE_SMS, SEND_SMS, WRITE_SETTINGS。
<!-- CLAUDE_AUDIT_END -->
