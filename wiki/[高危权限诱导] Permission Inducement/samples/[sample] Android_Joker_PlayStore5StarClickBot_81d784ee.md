---
title: "[sample] Android_Joker_PlayStore5StarClickBot_81d784ee（Joker/Reward Clean刷榜点击木马：藏身Solitaire纸牌游戏壳+获权自动在Google Play点5星提交与安装）"
category: 高危权限诱导
platform: Android
family: Joker-ClickFraud
sha256: 81d784ee65a8dc113683cd7cc271a36da275a500621cefa187095951af3a5114
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Joker__81d784ee65.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Joker__81d784ee65"
source_pool: Pool02_UTG_NoA11y
package_name: "com.building.castle.bster"
year: 2019
target_sdk: 28
permission_count: 23
attack_surface:
  - android_play_store_auto_5star_click_fraud
  - android_game_cleaner_multi_alias_disguise
coercion_mechanisms:
  - cleanup_boost_100pct_safe_dialog_lure
evasion_techniques:
  - dual_persona_solitaire_gdx_game_and_reward_clean
  - automated_play_store_5star_submit_install_clicks
solvable_layers:
  - page-tagger
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[事件] Joker计费木马伪装壁纸与扫描应用首屏诱导开启通知使用权静默窃取订阅验证码案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-29
---

# [sample] Android_Joker_PlayStore5StarClickBot_81d784ee（Joker/Reward Clean刷榜点击木马：藏身Solitaire纸牌游戏壳+获权自动在Google Play点5星提交与安装）

> **一句话画像**：23 权限 `Reward Clean` 刷榜点击木马（`com.building.castle.bster`，并存 `Solitaire` Gdx 纸牌游戏入口与 `Promotion` 隐藏入口）：以“清理加速绝对安全”裸跳无障碍并用服务描述教点右上角开关，获权后自动在 Google Play 商店页面执行**点击 5 星好评、点 `SUBMIT` / `ACCEPT` / `INSTALL`** 完成黑产刷量。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `81d784ee65a8dc113683cd7cc271a36da275a500621cefa187095951af3a5114` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android` / `Joker-ClickFraud` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.building.castle.bster` / `2019` / `SDK 28` / `23 项` |
| 桌面显示名 / 无障碍列表服务名 | `Reward Clean` / `Reward Clean` |
| 签名证书主题（APK 深度解析） | `Common Name: Unknown, Organizational Unit: Unknown, Organization: Unknown, Locality: Unknown, State/Province: Unknown, Country: Unknown` |
| 实测样本池与静态可见性 | `Pool02_UTG_NoA11y` / `clear` |
| 体积 | `26,390,415` 字节 |
| 本地 APK 实体路径 | [Joker__81d784ee65.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Joker__81d784ee65.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Joker__81d784ee65.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Joker__81d784ee65/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Joker__81d784ee65`) |
| 挂载主事件档案 | [[[事件] Joker计费木马伪装壁纸与扫描应用首屏诱导开启通知使用权静默窃取订阅验证码案]] |

## 2. 实际攻击手法与静态逆向实证

- **非盗刷类无障碍黑产（商店刷榜/静默安装）实证**：补齐除网银窃密之外的无障碍灰色产业滥用场景与比例。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：包名为 com.building.castle.bster，与清理工具品牌无关联；Manifest 内并行存在多别名入口 GameLauncher（android:label="Solitaire"，Gdx 游戏壳）与 StarActivity（android:label="Promotion"，excludeFromRecents 广告页），构成多 activity-al
- **核心申请链摘要**：以『清理加速需要权限』为名，在清理/加速功能被点击时弹出原生对话框宣称『绝对安全』，点 Enable 后裸跳系统无障碍设置页，并用无障碍服务描述文字教用户打开右上角开关，获权后实际只在 Play 商店页自动点星打 5 分、点 SUBMIT/ACCEPT/INSTALL。
- **命中的原子行为模式标签**：`TRIG_FEATURE_ON_DEMAND, TRIG_BACKGROUND_OR_NOTIF_RELAUNCH, CARRIER_NATIVE_DIALOG_OR_ACTIVITY, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_UTILITY_CLEANER_DISGUISE, LURE_PRIVACY_GUARANTEE_CLAIM, LURE_DISMISS_SYSTEM_WARNING, ID_MULTI_ALIAS_CAMOUFLAGE`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_play_store_auto_5star_click_fraud, android_game_cleaner_multi_alias_disguise`
  - 诱导/胁迫机制：`cleanup_boost_100pct_safe_dialog_lure`
  - 规避与对抗特征：`dual_persona_solitaire_gdx_game_and_reward_clean, automated_play_store_5star_submit_install_clicks`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`page-tagger` + `SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验极简 3–4 权限动态加载壳、四重零宽不可见字符（`U+200B/C/D/2060`）、`app_name` 伪装为其他头部包名（`com.whatsapp`）、`isAccessibilityTool=true` 伪造、Manifest 节点污染、商业加固壳（AppSealing/爱加密/DPT/Tinker）及团伙证书指纹。
  - **HSDR（高敏行为识别）**：拦截反射替换 `ContextImpl`、Tinker/DexClassLoader 内存解密注入、0.5–15 秒高频跳转循环、MIUI/系统设置页叠加假开关及 Google Play 自动点击 5 星刷榜行为。
  - **page-tagger / 3B-Agent（语义研判）**：识别 HTML 假权限弹窗预演、OEM 机型定制化教学模板、“杀软会误报”反安全抹黑话术、祈使动词伪服务名（`Aktif Ediniz`）与利益诱惑名（`Get more money`），严守良性工具误报率 `< 1%`。
