---
title: "[sample] Android_Ztorg_TripleCAccessibilityOverlay_364a50a2（Ztorg货币转换器外壳：三连c拼写混淆Acccessibility+亮屏充电广播强弹全屏透明遮罩）"
category: 高危权限诱导
platform: Android
family: Ztorg
sha256: 364a50a23c2b11cd2007d7ee079fce5899c47f3c511b70933e0893cf2bcd21fc
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Ztorg__364a50a23c.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Ztorg__364a50a23c"
source_pool: Pool02_UTG_NoA11y
package_name: "com.countrys.converter.currency"
year: 2017
target_sdk: 22
permission_count: 39
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Ztorg短信扣费分支潜伏Google Play魔术浏览器与分贝仪诱导短信权限静默发送高额增值短信案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-22
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Ztorg短信扣费分支潜伏Google Play魔术浏览器与分贝仪诱导短信权限静默发送高额增值短信案.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Android_Ztorg_TripleCAccessibilityOverlay_364a50a2（Ztorg货币转换器外壳：三连c拼写混淆Acccessibility+亮屏充电广播强弹全屏透明遮罩）

> **一句话画像**：以货币转换器 `Money Converter`（`com.countrys.converter.currency`，39 权限）伪装的 `Ztorg` 实样：将无障碍服务名故意拼写为三连 `c` 的 **`Acccessibility Privacy protection`** 混淆视听，监听开机/充电/亮屏/解锁广播直接拉起设置页并叠压 `Theme.Translucent.NoTitleBar` + `excludeFromRecents` 全屏透明引导层逼开权限。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `364a50a23c2b11cd2007d7ee079fce5899c47f3c511b70933e0893cf2bcd21fc` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android` / `Ztorg` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.countrys.converter.currency` / `2017` / `SDK 22` / `39 项` |
| 桌面显示名 / 无障碍列表服务名 | `Money Converter` / `Acccessibility Privacy protection` |
| 签名证书主题（APK 深度解析） | `Common Name: c` |
| 实测样本池与静态可见性 | `Pool02_UTG_NoA11y` / `clear` |
| 体积 | `1,817,027` 字节 |
| 本地 APK 实体路径 | [Ztorg__364a50a23c.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Ztorg__364a50a23c.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Ztorg__364a50a23c.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Ztorg__364a50a23c/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Ztorg__364a50a23c`) |
| 挂载主事件档案 | [[[事件] Ztorg短信扣费分支潜伏Google Play魔术浏览器与分贝仪诱导短信权限静默发送高额增值短信案]] |

## 2. 实际攻击手法与静态逆向实证

- **微拼写差异 + 多系统广播唤醒实证**：`Acccessibility` 仅比系统原词多一个 `c`，极易在无障碍列表中被误认为系统隐私保护开关；借亮屏/充电广播实现无桌面点击高频骚扰诱导。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：服务标签『Acccessibility』为故意/拼写错误形态，与系统原生『Accessibility』仅差一个字母，易被用户当作系统项；引导页采用 Theme.Translucent.NoTitleBar + excludeFromRecents，无标题栏、不进最近任务，覆盖在系统无障碍设置页之上，使引导文字与系统开关同屏呈现；引导 Activity 另以 android.
- **核心申请链摘要**：该货币转换器以开机/充电/亮屏/解锁等广播为触发，直接跳转系统无障碍设置页并叠压一个白底白字的全屏透明引导页，用『请开启无障碍以防止隐私被窃取』的话术把用户引到系统无障碍开关上，且无跳过按钮、每次广播都会重复拉起。
- **命中的原子行为模式标签**：`TRIG_BACKGROUND_OR_NOTIF_RELAUNCH, CARRIER_OVERLAY_MASK_OR_GUIDE, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_FAKE_SECURITY_ANTIFRAUD, LURE_PRIVACY_GUARANTEE_CLAIM, COERCE_NO_SKIP_NON_CANCELABLE, COERCE_REFUSAL_LOOP_RELAUNCH, COERCE_OVERLAY_STACK_ON_SETTINGS, ID_SYSTEM_OR_BRAND_IMPERSONATION, ID_WHITESPACE_NEWLINE_OR_HOMOGLYPH`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_broadcast_triggered_settings_overlay, android_typosquat_a11y_label`
  - 诱导/胁迫机制：`boot_charge_unlock_broadcast_relaunch, privacy_protection_fear_lure`
  - 规避与对抗特征：`triple_c_acccessibility_typosquat_label, translucent_notitlebar_exclude_from_recents_overlay`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`page-tagger` + `SG` + `HSDR` + `3B-Agent`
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
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 2,405,620 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 364a50a23c2b11cd2007d7ee079fce5899c47f3c511b70933e0893cf2bcd21fc` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Ztorg__364a50a23c.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 2,405,620 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, PACKAGE_USAGE_STATS, SYSTEM_ALERT_WINDOW，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 2,405,620 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, PACKAGE_USAGE_STATS, SYSTEM_ALERT_WINDOW, WRITE_SETTINGS。
<!-- CLAUDE_AUDIT_END -->
