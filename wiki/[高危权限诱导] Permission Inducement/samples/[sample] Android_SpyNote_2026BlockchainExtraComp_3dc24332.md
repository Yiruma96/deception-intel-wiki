---
title: "[sample] Android_SpyNote_2026BlockchainExtraComp_3dc24332（2026 SpyNote假Blockchain：反模拟器+EXTRA_COMPONENT_NAME直达开关+透明空格别名+省略号描述）"
category: 高危权限诱导
platform: Android
family: SpyNote
sha256: 3dc24332f897ef758c38e4959624606236a3c63a1ba2e0b3d268ed6ce40b5c1a
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\SpyNote__3dc24332f8.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\SpyNote__3dc24332f8"
source_pool: Pool02_UTG_NoA11y
package_name: "com.definitely.cell"
year: 2026
target_sdk: 29
permission_count: 31
attack_surface:
  - android_extra_component_name_direct_a11y
  - android_fullscreen_image_guide_rat
coercion_mechanisms:
  - fake_blockchain_wallet_fullscreen_clickable_image_guide
evasion_techniques:
  - cold_start_anti_emulator_gate
  - transparent_icon_single_space_launcher_alias
  - ellipsis_dot_dot_dot_a11y_description
solvable_layers:
  - SG
  - HSDR
  - page-tagger
  - 3B-Agent
parent_event: "[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-25
---

# [sample] Android_SpyNote_2026BlockchainExtraComp_3dc24332（2026 SpyNote假Blockchain：反模拟器+EXTRA_COMPONENT_NAME直达开关+透明空格别名+省略号描述）

> **一句话画像**：**2026 年** `SpyNote` 假加密钱包 `Blockchain` 实样（`com.definitely.cell`，31 权限）：冷启动先执行反模拟器校验，再用全屏图片引导页携带 **`EXTRA_COMPONENT_NAME`** 一步直达自身无障碍开关，同时将 `android:description` 缩为三个省略号 `"..."` 并预置空格名透明图标 `FirstLauncherAlias`（`label=" "`、`icon=@android:color/transparent`）实现隐匿。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `3dc24332f897ef758c38e4959624606236a3c63a1ba2e0b3d268ed6ce40b5c1a` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android` / `SpyNote` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.definitely.cell` / `2026` / `SDK 29` / `31 项` |
| 桌面显示名 / 无障碍列表服务名 | `Blockchain` / `Blockchain（service 与 application 均引用 @string/syracusedcentreso59，值为 Blockchain）` |
| 签名证书主题（APK 深度解析） | `Common Name: Android Debug, Organizational Unit: Android, Organization: US, Locality: US, State/Province: US, Country: US` |
| 实测样本池与静态可见性 | `Pool02_UTG_NoA11y` / `clear` |
| 体积 | `4,660,698` 字节 |
| 本地 APK 实体路径 | [SpyNote__3dc24332f8.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/SpyNote__3dc24332f8.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\SpyNote__3dc24332f8.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/SpyNote__3dc24332f8/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\SpyNote__3dc24332f8`) |
| 挂载主事件档案 | [[[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马]] |

## 2. 实际攻击手法与静态逆向实证

- **反模拟器 + 直达组件参数 + 透明空格别名三重隐匿实证**：图片式全屏引导文字无法靠常规 TextView 提取，体现端侧 `page-tagger` 视觉模型协同识别的价值。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：1) android:description 仅填 "..."，系统无障碍列表看不到真实用途；2) FirstLauncherAlias 使用 android:label=" " 与 android:icon=@android:color/transparent 且 enabled=false，SecondLauncherAlias 常驻，构成多 activity-alia
- **核心申请链摘要**：伪装成 Blockchain 的 SpyNote 远控样本，冷启动先反模拟器拦截，再用全屏图片式引导页（任意可点区域共用同一监听）一键跳转 android.settings.ACCESSIBILITY_SETTINGS 并带 EXTRA_COMPONENT_NAME 直达自身无障碍开关，服务名同为 Blockchain 且 description 仅填 "..."。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, TRIG_FEATURE_ON_DEMAND, CARRIER_NATIVE_DIALOG_OR_ACTIVITY, CARRIER_GIF_OR_IMAGE_GUIDE, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_DISMISS_SYSTEM_WARNING, LURE_RESTRICTED_SETTINGS_COACHING, COERCE_NO_SKIP_NON_CANCELABLE, COERCE_REFUSAL_LOOP_RELAUNCH, ID_SYSTEM_OR_BRAND_IMPERSONATION, ID_WHITESPACE_NEWLINE_OR_HOMOGLYPH, ID_MULTI_ALIAS_CAMOUFLAGE`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_extra_component_name_direct_a11y, android_fullscreen_image_guide_rat`
  - 诱导/胁迫机制：`fake_blockchain_wallet_fullscreen_clickable_image_guide`
  - 规避与对抗特征：`cold_start_anti_emulator_gate, transparent_icon_single_space_launcher_alias, ellipsis_dot_dot_dot_a11y_description`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验品牌-包名-官方签名强绑定、泄露 AOSP/Debug/全空字段/团伙模板证书（`CR1/CR2`、`CN=Th`、NP 南京）、伪造 `isAccessibilityTool=true`、Manifest 属性名污染、伪字体/伪 JSON 加密载荷、QS Tile 非标准入口及多系统图标别名异常。
  - **HSDR（高敏行为识别）**：拦截 700ms–15s 高频拒权循环跳转、越锁屏透明 Activity、运行期 `DexClassLoader`/`Application.attach` 反射解密、`EXTRA_COMPONENT_NAME` 直达无障碍开关及 Xposed 系统设置篡改。
  - **page-tagger / 3B-Agent（语义研判）**：识别动态换标 HTML、按语种变脸伪装、俄语故意错拼避检、“绕过受限设置”显式教唆按钮及“一词替换型”假系统保护名称，严守良性软件误报率 `< 1%`。
