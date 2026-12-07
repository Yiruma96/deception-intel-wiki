---
title: "[sample] Android_Click_Qibla100msArrowScopeExpand_1358c8a7（Click宗教工具马甲Qibla：100ms箭头遮罩+换行拆分标签+获权后动态扩张全事件窗口读屏）"
category: 高危权限诱导
platform: Android
family: Click-OverlayTrojan
sha256: 1358c8a718d293b241c16d4367f85f30a8eb9ca988952968604da075a4bd1409
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Click__1358c8a718.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Click__1358c8a718"
source_pool: Pool02_UTG_NoA11y
package_name: "com.qiblafinder.prayertime.hijricalendar"
year: 2019
target_sdk: 28
permission_count: 21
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
# [sample] Android_Click_Qibla100msArrowScopeExpand_1358c8a7（Click宗教工具马甲Qibla：100ms箭头遮罩+换行拆分标签+获权后动态扩张全事件窗口读屏）

> **一句话画像**：伪装为宗教礼拜指南针 `Qibla`（`com.qiblafinder.prayertime.hijricalendar`，21 权限）的诱导点击样本：以“悬浮朝拜指南针”名义跳入无障碍设置，100ms 后叠压 `@style/Transparent` 箭头与“点这里”指引并借隐私政策背书，**获权后在运行期将无障碍监听范围扩张为全事件全窗口内容读取**。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `1358c8a718d293b241c16d4367f85f30a8eb9ca988952968604da075a4bd1409` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android` / `Click-OverlayTrojan` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.qiblafinder.prayertime.hijricalendar` / `2019` / `SDK 28` / `21 项` |
| 桌面显示名 / 无障碍列表服务名 | `Qibla` / `Floating Qibla Compass` |
| 签名证书主题（APK 深度解析） | `Common Name: qiblacompass` |
| 实测样本池与静态可见性 | `Pool02_UTG_NoA11y` / `clear` |
| 体积 | `16,234,102` 字节 |
| 本地 APK 实体路径 | [Click__1358c8a718.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Click__1358c8a718.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Click__1358c8a718.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Click__1358c8a718/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Click__1358c8a718`) |
| 挂载主事件档案 | [[[事件] 恶意应用伪装系统更新与防病毒组件静默保活滥用无障碍服务案]] |

## 2. 实际攻击手法与静态逆向实证

- **获权后动态权限扩张（Scope Expansion）实证**：静态描述与业务场景仅涉及指南针浮窗，运行期却切换为全局窗口内容采集，直击“温和工具借口索权 -> 获权后越界全局监控”核心痛点。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：遮罩文案用换行把 'Floating Qibla Compass' 与 'On/Off' 拆成两行（strings.xml 内含真实换行）；遮罩页以 @style/Transparent 主题+半透明底模拟系统设置界面叠加层；服务说明文案借'为全体用户提供服务'与'已阅读隐私政策'背书；核心逻辑位于 com.ticlock 混淆包与 DexGuard 运行时，未发现伪造 i
- **核心申请链摘要**：以'Floating Qibla Compass 悬浮指南针'为名义，冷启动或打开开关即直跳系统无障碍设置，100ms 后在全屏半透明 ActivityOverlay 上叠加箭头图片与'点这里'文案做设置页遮罩指引，未授权则回前台反复重跳，获权后服务扩张为全事件监听并读取窗口内容。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, TRIG_FEATURE_ON_DEMAND, CARRIER_OVERLAY_MASK_OR_GUIDE, CARRIER_NATIVE_DIALOG_OR_ACTIVITY, CARRIER_GIF_OR_IMAGE_GUIDE, CARRIER_SYSTEM_A11Y_DESCRIPTION, COERCE_REFUSAL_LOOP_RELAUNCH, COERCE_OVERLAY_STACK_ON_SETTINGS, ID_SYSTEM_OR_BRAND_IMPERSONATION, LURE_PRIVACY_GUARANTEE_CLAIM`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_100ms_arrow_overlay_guide, android_post_grant_scope_expansion`
  - 诱导/胁迫机制：`floating_qibla_compass_utility_lure, 100ms_tap_here_arrow_overlay_and_relaunch`
  - 规避与对抗特征：`newline_split_on_off_label, post_grant_dynamic_setserviceinfo_full_event_expansion`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`page-tagger` + `HSDR` + `SG` + `3B-Agent`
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
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（2 DEX, 18,116,840 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 1358c8a718d293b241c16d4367f85f30a8eb9ca988952968604da075a4bd1409` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Click__1358c8a718.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（2 个 DEX 共 18,116,840 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, SYSTEM_ALERT_WINDOW，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 2 个未加壳 DEX（总计 18,116,840 字节），packer_hits 为空，AndroidManifest 声明 18 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, SYSTEM_ALERT_WINDOW。
<!-- CLAUDE_AUDIT_END -->
