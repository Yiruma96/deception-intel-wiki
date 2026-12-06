---
title: "[sample] Android_SpyMax_CoronaLive_PassiveEventAllZeroXML_8b48c125（SpyMax疫情主题corona live 1.1：零引导纯静默无障碍+缺失XML元数据全事件监听eventTypes=-1+内嵌二阶段APK）"
category: 高危权限诱导
platform: Android/APK
family: SpyMax
sha256: 8b48c12522aad0a2125e71a08403e1c6590295de30a12b97e9c2404caba03d69
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\SpyMax__8b48c12522.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\SpyMax__8b48c12522"
source_pool: Pool02_UTG_NoA11y
attack_surface:
  - android_accessibility_passive_keylogger
  - android_nested_apk_dropper
coercion_mechanisms:
  - covid_corona_live_tracker_lure
  - passive_zero_guidance_social_engineering
evasion_techniques:
  - missing_accessibility_metadata_xml_eventtypes_all
  - placeholder_pkg_name_suffix_and_random_classes
  - turkish_placeholder_cert_sahte
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] CraxsRAT（SpyMax）东南亚假外卖快递App 5分钟窃密木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-31
---

# [sample] Android_SpyMax_CoronaLive_PassiveEventAllZeroXML_8b48c125（SpyMax疫情主题corona live 1.1：零引导纯静默无障碍+缺失XML元数据全事件监听eventTypes=-1+内嵌二阶段APK）

> **一句话画像**：`SpyMax` 疫情主题纯静默间谍实样 `corona live 1.1`（占位包名 `package.name.suffix`，29 项权限，土耳其占位证书 `sahte@gmail.com / CN=Benim ismim`）：应用内**零弹窗、零引导、零设置跳转**，且刻意省略 `accessibility-service` 元数据 XML 与 `label/description`，仅静默注册一个以 `eventTypes=-1` 全量监听并记录所有窗口文本的无障碍类 `package.name.xixwfcyemxe41912`，同时内嵌二阶段 APK 与动态加载能力。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `8b48c12522aad0a2125e71a08403e1c6590295de30a12b97e9c2404caba03d69` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android/APK` / `SpyMax` |
| 样本来源池 / 年份 / 静态可见性 | `Pool02_UTG_NoA11y` / `2020` / `clear` |
| 包名 / 显示名 / TargetSDK | `package.name.suffix` / `corona live 1.1` / `SDK 22` |
| 权限数 / 无障碍 / 设备管理 / VPN | `29` 项 / `a11y=1` / `admin=0` / `vpn=0` |
| 签名证书 Subject | `Email Address: sahte@gmail.com, Common Name: Benim ismim, Organizational Unit: Benim Firmam, Organization: Benim Firmam, Locality: Antan, State/Province: SANANE, Country: rb` |
| DEX 高危原语命中 | `dynamic_dex_loader` |
| 本地 APK 实体路径 | [SpyMax__8b48c12522.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/SpyMax__8b48c12522.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\SpyMax__8b48c12522.apk`) |
| 本地 UTG/静态审计目录 | [SpyMax__8b48c12522](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/SpyMax__8b48c12522) · [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/SpyMax__8b48c12522/静态审计报告.md) |
| 挂载主事件档案 | [[[事件] CraxsRAT（SpyMax）东南亚假外卖快递App 5分钟窃密木马]] |

## 2. 实际攻击手法与静态逆向实证

- **缺失元数据 XML + `eventTypes=-1` 静默采集模型**：验证了并非所有无障碍恶意软件都具备主动诱导跳转链——针对线下社工/客服指导用户手动开启的场景，木马仅需静态声明裸服务即可在获权后全量记录屏幕文本与包名。
- **未修改构建器占位指纹**：包名直接保留 SpyMax 构建器默认值 `package.name.suffix`，证书填写土耳其语戏谑占位符（`sahte`=假、`Benim ismim`=我的名字、`SANANE`=关你什么事）。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_accessibility_passive_keylogger, android_nested_apk_dropper`
  - 诱导/胁迫机制：`covid_corona_live_tracker_lure, passive_zero_guidance_social_engineering`
  - 规避与对抗特征：`missing_accessibility_metadata_xml_eventtypes_all, placeholder_pkg_name_suffix_and_random_classes, turkish_placeholder_cert_sahte`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接命中 `package.name.suffix` SpyMax 构建器默认包名 + 无障碍服务缺失 `meta-data` XML/描述 + 内嵌二次 APK + `DexClassLoader`。
  - **HSDR（高敏行为识别）**：在无障碍服务开启后拦截其对全量应用文本（`eventTypes=-1`）的无差别采集落盘。
