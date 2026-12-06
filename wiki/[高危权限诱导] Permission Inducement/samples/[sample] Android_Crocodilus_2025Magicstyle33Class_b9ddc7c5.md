---
title: "[sample] Android_Crocodilus_2025Magicstyle33Class_b9ddc7c5（2025 Android 15 Crocodilus 33类极简投放壳Magicstyle：AES解密encroc*.enc+十余随机别名）"
category: 高危权限诱导
platform: Android
family: Crocodilus
sha256: b9ddc7c5f9adbf012494ab258acd80ab35311b52e3b28f2a78a1d8dad75ab259
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Crocodilus__b9ddc7c5f9.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Crocodilus__b9ddc7c5f9"
source_pool: Pool02_UTG_NoA11y
package_name: "baggage.stream.gonad"
year: 2025
target_sdk: 35
permission_count: 26
attack_surface:
  - android_sdk35_33class_encrypted_dropper
coercion_mechanisms:
  - encrypted_stage2_magicstyle_service_lure
evasion_techniques:
  - only_33_classes_aes_encroc_loader_sdk35
  - ten_plus_randomized_activity_aliases
  - builder_cert_ou_cr1_o_cr2_gb
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] Crocodilus安卓银行木马借无障碍与黑屏遮罩诱导备份助记词.md"
analyzed_at: 2026-12-07
wave: overnight-wave-25
---

# [sample] Android_Crocodilus_2025Magicstyle33Class_b9ddc7c5（2025 Android 15 Crocodilus 33类极简投放壳Magicstyle：AES解密encroc*.enc+十余随机别名）

> **一句话画像**：**2025 年 Android 15（`targetSdk=35`）** 仅含 **33 个类**的极简 `Crocodilus` 壳实样（`baggage.stream.gonad` / `Magicstyle Service`）：明文 DEX 零跳转代码与零提示文案，启动即 AES 解密 `assets/encroc*.enc` 载入二阶段诱导与黑屏助记词窃密模块，Manifest 同步注册十余个随机大小写词组别名混淆静态图谱。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `b9ddc7c5f9adbf012494ab258acd80ab35311b52e3b28f2a78a1d8dad75ab259` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android` / `Crocodilus` |
| 包名 / 年份 / `targetSdk` / 权限数 | `baggage.stream.gonad` / `2025` / `SDK 35` / `26 项` |
| 桌面显示名 / 无障碍列表服务名 | `Magicstyle` / `Magicstyle Service` |
| 签名证书主题（APK 深度解析） | `Common Name: App1748349182, Organizational Unit: CR1, Organization: CR2, Locality: None, State/Province: None, Country: GB` |
| 实测样本池与静态可见性 | `Pool02_UTG_NoA11y` / `packed_or_encrypted` |
| 体积 | `1,883,155` 字节 |
| 本地 APK 实体路径 | [Crocodilus__b9ddc7c5f9.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Crocodilus__b9ddc7c5f9.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Crocodilus__b9ddc7c5f9.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Crocodilus__b9ddc7c5f9/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Crocodilus__b9ddc7c5f9`) |
| 挂载主事件档案 | [[[事件] Crocodilus安卓银行木马借无障碍与黑屏遮罩诱导备份助记词]] |

## 2. 实际攻击手法与静态逆向实证

- **33 类极限瘦身壳 + 同源 `CR1/CR2` 构建指纹**：与 `01787821` 构成 Android 15 时代极简加密壳双实证。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：包名 baggage.stream.gonad 与显示名 Magicstyle 无语义关联；Manifest 注册十余个随机词组的 activity/activity-alias（如 baggage.stream.gonad.bLKJUcuMiLMbuN.EgRjNorhkhvLN、baggage.stream.gonad.HoyoVHrILE.HyGChkfdoIVnT、
- **核心申请链摘要**：仅 33 个类的极简 dropper 外壳，冷启动即用 AES 解密 assets/encroc*.enc 二阶段载荷，无障碍服务 Magicstyle Service 的申请引导页与文案全部藏于该加密载荷，明文层无任何 ACTION_ACCESSIBILITY_SETTINGS 跳转与提示文本。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, DROPPER_STAGE1_INSTALL_OR_EMBEDDED, STATIC_PACKED_OR_ENCRYPTED_PAYLOAD, ID_MULTI_ALIAS_CAMOUFLAGE`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_sdk35_33class_encrypted_dropper`
  - 诱导/胁迫机制：`encrypted_stage2_magicstyle_service_lure`
  - 规避与对抗特征：`only_33_classes_aes_encroc_loader_sdk35, ten_plus_randomized_activity_aliases, builder_cert_ou_cr1_o_cr2_gb`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验品牌-包名-官方签名强绑定、泄露 AOSP/Debug/全空字段/团伙模板证书（`CR1/CR2`、`CN=Th`、NP 南京）、伪造 `isAccessibilityTool=true`、Manifest 属性名污染、伪字体/伪 JSON 加密载荷、QS Tile 非标准入口及多系统图标别名异常。
  - **HSDR（高敏行为识别）**：拦截 700ms–15s 高频拒权循环跳转、越锁屏透明 Activity、运行期 `DexClassLoader`/`Application.attach` 反射解密、`EXTRA_COMPONENT_NAME` 直达无障碍开关及 Xposed 系统设置篡改。
  - **page-tagger / 3B-Agent（语义研判）**：识别动态换标 HTML、按语种变脸伪装、俄语故意错拼避检、“绕过受限设置”显式教唆按钮及“一词替换型”假系统保护名称，严守良性软件误报率 `< 1%`。
