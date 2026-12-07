---
title: "[sample] Android_BoostClicker_BlankLinePush_d240e980（BoostClicker 10权限加密反射样本：SystemSecurityServices空行挤出警告+悬浮图文引导）"
category: 高危权限诱导
platform: Android
family: BoostClicker
sha256: d240e9809bfe98ed6af4b8853b7556a9207e6e3c325f200e9df0fdc63582fddc
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\BoostClicker__d240e9809b.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\BoostClicker__d240e9809b"
source_pool: Pool02_UTG_NoA11y
package_name: "com.services.ndtdq.swsloflgfkcj"
year: 2020
target_sdk: 21
permission_count: 10
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] 恶意应用伪装系统更新与防病毒组件静默保活滥用无障碍服务案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-22
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] 恶意应用伪装系统更新与防病毒组件静默保活滥用无障碍服务案.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Android_BoostClicker_BlankLinePush_d240e980（BoostClicker 10权限加密反射样本：SystemSecurityServices空行挤出警告+悬浮图文引导）

> **一句话画像**：仅 **10 项权限**的 `BoostClicker` 实样（`com.services.ndtdq.swsloflgfkcj` / `SystemSecurityServices`）：主入口 Activity 无任何静态布局，冷启动直接反射解密类名拉起“点右上角开启无障碍防病毒”悬浮引导图，并在 `access_desc` 注入连续 `\n\n` 空行将 Android 系统无障碍高危确认警告挤出首屏。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `d240e9809bfe98ed6af4b8853b7556a9207e6e3c325f200e9df0fdc63582fddc` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android` / `BoostClicker` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.services.ndtdq.swsloflgfkcj` / `2020` / `SDK 21` / `10 项` |
| 桌面显示名 / 无障碍列表服务名 | `SystemSecurityServices` / `SystemSecurityServices` |
| 签名证书主题（APK 深度解析） | `Common Name: com.services.ndtdq.swsloflgfkcj` |
| 实测样本池与静态可见性 | `Pool02_UTG_NoA11y` / `partial_dynamic_or_remote` |
| 体积 | `307,928` 字节 |
| 本地 APK 实体路径 | [BoostClicker__d240e9809b.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/BoostClicker__d240e9809b.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\BoostClicker__d240e9809b.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/BoostClicker__d240e9809b/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\BoostClicker__d240e9809b`) |
| 挂载主事件档案 | [[[事件] 恶意应用伪装系统更新与防病毒组件静默保活滥用无障碍服务案]] |

## 2. 实际攻击手法与静态逆向实证

- **无布局反射启动 + 空行盲化警告**：与 Wave 13/16 实测的 `Lucy`（35–57 换行）属同一 UI 盲化手法，印证空行/换行异常长度检测是 `SG` 极低误报的强特征。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：1) 应用 label 与无障碍服务 label 复用同一字符串 @string/access_name，桌面名与无障碍列表项完全一致，制造系统组件错觉；2) access_desc 使用 \n\n 空行把系统无障碍确认页的高风险提示挤出可视区；3) 主入口 Activity 无布局、无界面，直接反射装载由加密串决定的类；4) 申请 INSTALL_SHORTCUT/UNI
- **核心申请链摘要**：伪装成 SystemSecurityServices 的样本冷启动即无界面反射装载加密类，用「点右上角开启无障碍防病毒」的图片/悬浮引导把用户推向系统无障碍开关，真实引导 UI 藏在字符串与类名加密层后。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, CARRIER_OVERLAY_MASK_OR_GUIDE, CARRIER_GIF_OR_IMAGE_GUIDE, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_FAKE_SECURITY_ANTIFRAUD, LURE_PRIVACY_GUARANTEE_CLAIM, COERCE_NO_SKIP_NON_CANCELABLE, COERCE_OVERLAY_STACK_ON_SETTINGS, ID_SYSTEM_OR_BRAND_IMPERSONATION, ID_WHITESPACE_NEWLINE_OR_HOMOGLYPH, STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_overlay_image_settings_guide, android_encrypted_reflective_cold_start`
  - 诱导/胁迫机制：`fake_system_security_antivirus_lure, tap_top_right_switch_image_coaching`
  - 规避与对抗特征：`only_10_manifest_permissions, newline_blank_lines_pushing_system_warning, no_layout_reflective_encrypted_activity`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验包名-品牌-签名证书三方一致性（识别伪 `Google Inc.` / 泄露 AOSP 测试密钥 / 白牌 ODM 证书 / 随机自签证书）、Unicode 同形字与空行/换行异常、`sharedUserId` / 多别名伪装与最小权限无障碍壳特征。
  - **HSDR（高敏行为识别）**：捕获冷启动秒禁桌面图标、短周期循环跳转 `ACCESSIBILITY_SETTINGS`、毫秒级延迟在设置页叠加透明引导窗、运行期 `BaseDexClassLoader` 动态解密 DEX 与获权后 `GLOBAL_ACTION_BACK/HOME` 反卸载拦截。
  - **page-tagger / 3B-Agent（语义研判）**：识别高仿系统无障碍列表 HTML、手势动画遮罩、“忽略系统隐私警告”/“Google 侵犯隐私”反安全教唆及“工具/疫情外壳 vs 银行/GPay 表单”语义背离，严守良性工具误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 11,444 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = d240e9809bfe98ed6af4b8853b7556a9207e6e3c325f200e9df0fdc63582fddc` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/BoostClicker__d240e9809b.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 11,444 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, SYSTEM_ALERT_WINDOW，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 11,444 字节），packer_hits 为空，AndroidManifest 声明 9 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, SYSTEM_ALERT_WINDOW。
<!-- CLAUDE_AUDIT_END -->
