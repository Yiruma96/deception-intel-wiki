---
title: "[sample] Android_Brata_4PermRemoteExpiredUpdate_4cdbd105（BRATA 4权限远端下发弹窗样本Out Protect：假应用已过期诱导更新实跳无障碍+int数组位运算藏串）"
category: 密码框诱导
platform: Android
family: Brata
sha256: 4cdbd105ab8117620731630f8f89eb2e6110dbf6341df43712a0ec9837c5a9be
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Brata__4cdbd105ab.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Brata__4cdbd105ab"
source_pool: Pool03_StaticOnly
package_name: "com.outprotect.android"
year: 2021
target_sdk: 29
permission_count: 4
attack_surface:
  - android_ultra_minimal_4perm_remote_popup_banker
coercion_mechanisms:
  - remote_pushed_app_expired_update_now_popup
  - settings_overlay_tap_button_guide
evasion_techniques:
  - only_4_manifest_permissions
  - int_array_bitwise_base64_xor_string_obfuscation
  - forged_google_inc_cert_reflection_icon_hide
solvable_layers:
  - SG
  - HSDR
  - page-tagger
  - 3B-Agent
parent_event: "[事件] BanBra巴西银行木马伪装Defensor Digital数字防护借Firebase实时操控无障碍覆盖窃密案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-29
---

# [sample] Android_Brata_4PermRemoteExpiredUpdate_4cdbd105（BRATA 4权限远端下发弹窗样本Out Protect：假应用已过期诱导更新实跳无障碍+int数组位运算藏串）

> **一句话画像**：第二份仅 **4 项权限**的 `BRATA` 极简银行远控（`com.outprotect.android` / `Out Protect`，伪造 `O=Google Inc.` 证书）：用 `int[]` 位运算 + Base64/XOR 隐藏关键字符串，由云端下发“应用已过期/立即更新”假弹窗，点击后不更新而是直跳无障碍设置叠加引导开启 `Serviço de Atualização`，获权即远端加载 DEX 并隐身。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `4cdbd105ab8117620731630f8f89eb2e6110dbf6341df43712a0ec9837c5a9be` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android` / `Brata` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.outprotect.android` / `2021` / `SDK 29` / `4 项` |
| 桌面显示名 / 无障碍列表服务名 | `Out Protect` / `Serviço de Atualização（更新服务）` |
| 签名证书主题（APK 深度解析） | `Common Name: Android, Organizational Unit: Android, Organization: Google Inc., Locality: Mountain View, State/Province: California, Country: US` |
| 实测样本池与静态可见性 | `Pool03_StaticOnly` / `partial_dynamic_or_remote` |
| 体积 | `1,220,589` 字节 |
| 本地 APK 实体路径 | [Brata__4cdbd105ab.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Brata__4cdbd105ab.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Brata__4cdbd105ab.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/Brata__4cdbd105ab/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Brata__4cdbd105ab`) |
| 挂载主事件档案 | [[[事件] BanBra巴西银行木马伪装Defensor Digital数字防护借Firebase实时操控无障碍覆盖窃密案]] |

## 2. 实际攻击手法与静态逆向实证

- **云控过期更新弹窗 + 4 权限极简轮廓**：进一步固化 BRATA 家族 4–6 权限超薄无障碍远控比例数据。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍服务 android:description 为空数组，系统列表不展示任何用途说明，用户仅能凭“更新服务”标签判断；服务 label 与包名/应用名 Out Protect 无语义关联；关键字符串以 int[] 位运算与 Base64+异或混淆存储，运行时才还原出 URL 与类名；获权后反射调用 setComponentEnabledSetting 将 MainAct
- **核心申请链摘要**：以远端下发的“应用已过期/立即更新”虚假弹窗为唯一入口，点击后不更新而是跳转系统无障碍设置并叠加自家“点击按钮以启用”引导页，获权后即远程加载 DEX、禁用自身启动组件并从启动器消失。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, CARRIER_NATIVE_DIALOG_OR_ACTIVITY, CARRIER_OVERLAY_MASK_OR_GUIDE, LURE_FAKE_UPDATE_OR_INSTALL, LURE_UTILITY_CLEANER_DISGUISE, COERCE_NO_SKIP_NON_CANCELABLE, COERCE_OVERLAY_STACK_ON_SETTINGS, ID_SYSTEM_OR_BRAND_IMPERSONATION`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_ultra_minimal_4perm_remote_popup_banker`
  - 诱导/胁迫机制：`remote_pushed_app_expired_update_now_popup, settings_overlay_tap_button_guide`
  - 规避与对抗特征：`only_4_manifest_permissions, int_array_bitwise_base64_xor_string_obfuscation, forged_google_inc_cert_reflection_icon_hide`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验极简 3–4 权限动态加载壳、四重零宽不可见字符（`U+200B/C/D/2060`）、`app_name` 伪装为其他头部包名（`com.whatsapp`）、`isAccessibilityTool=true` 伪造、Manifest 节点污染、商业加固壳（AppSealing/爱加密/DPT/Tinker）及团伙证书指纹。
  - **HSDR（高敏行为识别）**：拦截反射替换 `ContextImpl`、Tinker/DexClassLoader 内存解密注入、0.5–15 秒高频跳转循环、MIUI/系统设置页叠加假开关及 Google Play 自动点击 5 星刷榜行为。
  - **page-tagger / 3B-Agent（语义研判）**：识别 HTML 假权限弹窗预演、OEM 机型定制化教学模板、“杀软会误报”反安全抹黑话术、祈使动词伪服务名（`Aktif Ediniz`）与利益诱惑名（`Get more money`），严守良性工具误报率 `< 1%`。
