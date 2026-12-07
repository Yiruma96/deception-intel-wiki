---
title: "[sample] APT_DoNot_StealJobGoogieTyposquat_b59675f6（南亚DoNot APT-C-35 StealJob包名拼写混淆实样：googie.comhm.carier以i替l冒充Google Play Services全量窃密）"
category: APT攻击
platform: Android
family: DoNot-StealJob-APT-C-35
sha256: b59675f67358606ffe1af42911aec3c7223e6b7ab7f024682a4ab48026d51ddc
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\StealJob__b59675f673.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\StealJob__b59675f673"
source_pool: Pool03_StaticOnly
package_name: "googie.comhm.carier"
year: 2019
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
# [sample] APT_DoNot_StealJobGoogieTyposquat_b59675f6（南亚DoNot APT-C-35 StealJob包名拼写混淆实样：googie.comhm.carier以i替l冒充Google Play Services全量窃密）

> **一句话画像**：南亚 **DoNot APT-C-35 `StealJob`** 22 权限实样：包名采用视觉混淆 **`googie.comhm.carier`**（小写 `i` 替 `l` 冒充 `google`）且内部服务包拼写为 `com.system.android.updaute.nine`，将应用名、服务标签与说明三处统一伪装为 **`Google Play Services`**，静置等待开启后全量窃取键盘输入、短信、通讯录与通话记录。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `b59675f67358606ffe1af42911aec3c7223e6b7ab7f024682a4ab48026d51ddc` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `Android` / `DoNot-StealJob-APT-C-35` |
| 包名 / 年份 / `targetSdk` / 权限数 | `googie.comhm.carier` / `2019` / `SDK 22` / `22 项` |
| 桌面显示名 / 无障碍列表服务名 | `Google Play Services` / `Google Play Services` |
| 签名证书主题（APK 深度解析） | `Common Name: Tiffany Hallum, Organizational Unit: dopm, Organization: Brian, Country: cu` |
| 实测样本池与静态可见性 | `Pool03_StaticOnly` / `clear` |
| 体积 | `1,296,290` 字节 |
| 本地 APK 实体路径 | [StealJob__b59675f673.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/StealJob__b59675f673.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\StealJob__b59675f673.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/StealJob__b59675f673/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\StealJob__b59675f673`) |
| 挂载主事件档案 | [[[APT] StealJob（DoNot APT-C-35）仿冒Google Update Service拼写混淆包名借单按钮弹窗诱开无障碍窃密案]] |

## 2. 实际攻击手法与静态逆向实证

- **包名层视觉形近欺骗（`googie` / `updaute`）实证**：与 macOS Lazarus `GMERA`（`com.appIe.` 大写 `I` 替 `l`）形成跨端 APT 包名视觉欺骗呼应。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：包名 googie.comhm.carier 与 Google 无关；无障碍服务标签与 android:description 复用同一 app_name 字符串，使系统无障碍列表中该条目与描述均显示为“Google Play Services”；服务类被拆分到 com.system.android.updaute.nine.ninere 且项目内类名以数字英文（ten/n
- **核心申请链摘要**：应用完全不引导也不跳转，而是把自身无障碍服务伪装成系统级“Google Play Services”静置在系统无障碍列表中，等用户误认后手动开启，随后静默记录全设备输入并连同短信、通讯录、通话记录外传至 C2。
- **命中的原子行为模式标签**：`CARRIER_SYSTEM_A11Y_DESCRIPTION, ID_SYSTEM_OR_BRAND_IMPERSONATION`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`apt_typosquat_pkg_passive_a11y_spyware`
  - 诱导/胁迫机制：`google_play_services_triple_label_impersonation`
  - 规避与对抗特征：`typosquat_pkg_googie_i_for_l_and_updaute, zero_in_app_guide_passive_keylogger_22_perms`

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
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 2,173,848 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = b59675f67358606ffe1af42911aec3c7223e6b7ab7f024682a4ab48026d51ddc` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/StealJob__b59675f673.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 2,173,848 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, READ_CONTACTS, READ_SMS，归类为 `apt_spearphish_chain`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 2,173,848 字节），packer_hits 为空，AndroidManifest 声明 22 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, READ_CONTACTS, READ_SMS, RECEIVE_SMS, SEND_SMS, WRITE_SETTINGS。
<!-- CLAUDE_AUDIT_END -->
