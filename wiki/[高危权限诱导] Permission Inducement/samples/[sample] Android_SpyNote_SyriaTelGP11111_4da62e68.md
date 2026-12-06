---
title: "[sample] Android_SpyNote_SyriaTelGP11111_4da62e68（SpyNote中东电信马甲com.syria.tel/Android：无证书+gp=11111全开位掩码+零说明死循环直跳无障碍）"
category: 高危权限诱导
platform: Android
family: SpyNote
sha256: 4da62e68027d73abc9734b46b9dedd72fac2a529c7ad9cee5cc79e34979975ba
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\SpyNote__4da62e6802.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\SpyNote__4da62e6802"
source_pool: Pool03_StaticOnly
package_name: "com.syria.tel"
year: 2020
target_sdk: 22
permission_count: 51
attack_surface:
  - android_l0_bitmask_a11y_loop
  - android_telecom_brand_rat
coercion_mechanisms:
  - zero_ui_gp_11111_unconditional_a11y_loop
evasion_techniques:
  - string_gp_11111_all_features_bitmask
  - app_and_service_label_android_empty_desc_51_perms
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-29
---

# [sample] Android_SpyNote_SyriaTelGP11111_4da62e68（SpyNote中东电信马甲com.syria.tel/Android：无证书+gp=11111全开位掩码+零说明死循环直跳无障碍）

> **一句话画像**：51 权限中东电信主题 `SpyNote` 实样（包名 `com.syria.tel`，桌面与服务名统称 **`Android`**）：在 `strings.xml` 中设置全开位掩码 **`gp="11111"`**，冷启动零引导无条件跳转无障碍设置并在返回时无限重跳，获权瞬间禁用桌面图标阻止撤权。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `4da62e68027d73abc9734b46b9dedd72fac2a529c7ad9cee5cc79e34979975ba` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android` / `SpyNote` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.syria.tel` / `2020` / `SDK 22` / `51 项` |
| 桌面显示名 / 无障碍列表服务名 | `Android` / `Android` |
| 签名证书主题（APK 深度解析） | `无/未解析 V1 证书` |
| 实测样本池与静态可见性 | `Pool03_StaticOnly` / `clear` |
| 体积 | `776,283` 字节 |
| 本地 APK 实体路径 | [SpyNote__4da62e6802.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/SpyNote__4da62e6802.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\SpyNote__4da62e6802.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/SpyNote__4da62e6802/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\SpyNote__4da62e6802`) |
| 挂载主事件档案 | [[[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马]] |

## 2. 实际攻击手法与静态逆向实证

- **与 `0b16d4a6`（`gp=10010`）对照还原 SpyNote 位掩码开关体系**：证明地下构建器通过 5 位开关码批量控制无障碍/管理员/隐藏图标/反卸载组合。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍服务 label 与 app_name 同为 "Android" 冒充系统组件；android:description 完全缺失，系统无障碍列表中无任何用途说明；服务与 Activity 名均为 cctuN 混淆；开关位藏在 strings.xml 名为 gp 的 "11111" 字符串中按字符位解析，而非正常配置项
- **核心申请链摘要**：应用无任何引导说明页，冷启动即在 onCreate/onResume 中依据字符串开关位无条件跳转系统无障碍设置页，返回未开启则反复重跳，获权后立刻禁用自身启动器图标以阻止撤权。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, CARRIER_SYSTEM_A11Y_DESCRIPTION, COERCE_NO_SKIP_NON_CANCELABLE, COERCE_REFUSAL_LOOP_RELAUNCH, ID_SYSTEM_OR_BRAND_IMPERSONATION, DROPPER_STAGE1_INSTALL_OR_EMBEDDED`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_l0_bitmask_a11y_loop, android_telecom_brand_rat`
  - 诱导/胁迫机制：`zero_ui_gp_11111_unconditional_a11y_loop`
  - 规避与对抗特征：`string_gp_11111_all_features_bitmask, app_and_service_label_android_empty_desc_51_perms`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验极简 3–4 权限动态加载壳、四重零宽不可见字符（`U+200B/C/D/2060`）、`app_name` 伪装为其他头部包名（`com.whatsapp`）、`isAccessibilityTool=true` 伪造、Manifest 节点污染、商业加固壳（AppSealing/爱加密/DPT/Tinker）及团伙证书指纹。
  - **HSDR（高敏行为识别）**：拦截反射替换 `ContextImpl`、Tinker/DexClassLoader 内存解密注入、0.5–15 秒高频跳转循环、MIUI/系统设置页叠加假开关及 Google Play 自动点击 5 星刷榜行为。
  - **page-tagger / 3B-Agent（语义研判）**：识别 HTML 假权限弹窗预演、OEM 机型定制化教学模板、“杀软会误报”反安全抹黑话术、祈使动词伪服务名（`Aktif Ediniz`）与利益诱惑名（`Get more money`），严守良性工具误报率 `< 1%`。
