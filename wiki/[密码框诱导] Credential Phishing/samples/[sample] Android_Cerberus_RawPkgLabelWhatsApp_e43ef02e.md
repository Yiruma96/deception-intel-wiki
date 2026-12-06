---
title: "[sample] Android_Cerberus_RawPkgLabelWhatsApp_e43ef02e（Cerberus 18权限加壳样本：直接将包名字符串com.whatsapp设为可见桌面名与无障碍标签）"
category: 密码框诱导
platform: Android
family: Cerberus
sha256: e43ef02e91e34cc255d2d76b681e8b021532d00ad7fbbff7f8b2e3a1df843243
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Cerberus__e43ef02e91.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Cerberus__e43ef02e91"
source_pool: Pool03_StaticOnly
package_name: "xpmwjinzd.qzcwcqqkimadlxdk.hsomeub"
year: 2020
target_sdk: 29
permission_count: 18
attack_surface:
  - android_raw_pkg_name_label_spoof
  - android_packed_banking_a11y_trojan
coercion_mechanisms:
  - fake_com_whatsapp_system_entry_lure
evasion_techniques:
  - raw_package_string_com_whatsapp_as_visible_label
  - avast_vps_style_encrypted_dex_aosp_key
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] BlackRock 覆盖337款社交约会与金融应用Android木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-29
---

# [sample] Android_Cerberus_RawPkgLabelWhatsApp_e43ef02e（Cerberus 18权限加壳样本：直接将包名字符串com.whatsapp设为可见桌面名与无障碍标签）

> **一句话画像**：18 权限 `Cerberus` 加壳实样（真实随机包名 `xpmwjinzd.qzcwcqqkimadlxdk.hsomeub`，泄露 AOSP 密钥）：罕见地直接把合法头部应用包名字符串 **`com.whatsapp`** 当作可见桌面名与无障碍标签（且无 description）营造系统内部组件错觉，真实载荷在 Application 阶段动态解密注入。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `e43ef02e91e34cc255d2d76b681e8b021532d00ad7fbbff7f8b2e3a1df843243` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android` / `Cerberus` |
| 包名 / 年份 / `targetSdk` / 权限数 | `xpmwjinzd.qzcwcqqkimadlxdk.hsomeub` / `2020` / `SDK 29` / `18 项` |
| 桌面显示名 / 无障碍列表服务名 | `com.whatsapp` / `com.whatsapp` |
| 签名证书主题（APK 深度解析） | `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: Californ` |
| 实测样本池与静态可见性 | `Pool03_StaticOnly` / `packed_or_encrypted` |
| 体积 | `1,544,899` 字节 |
| 本地 APK 实体路径 | [Cerberus__e43ef02e91.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Cerberus__e43ef02e91.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Cerberus__e43ef02e91.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/Cerberus__e43ef02e91/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Cerberus__e43ef02e91`) |
| 挂载主事件档案 | [[[事件] BlackRock 覆盖337款社交约会与金融应用Android木马]] |

## 2. 实际攻击手法与静态逆向实证

- **真实包名 vs 显示为另一头部包名冲突**：`SG` 只要检测到 `app_name` 呈反域名包名格式且不等于自身 `packageName` 即可极低误报预警。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍配置 res/xml/logvhecjds.xml 仅含 canRetrieveWindowContent/事件类型/Flags，未声明 android:description 与 android:summary，使系统无障碍列表项描述为空、警告文本被挤空；应用 android:label 与无障碍 service android:label 同为 com.whats
- **核心申请链摘要**：以 com.whatsapp 为应用名与无障碍服务标签，将无障碍服务实现藏入 Avast VPS 加密载荷、由 Application 启动即解密注入，且无障碍配置刻意不写 description，属典型诱骗授权型（UTG）无障碍投递框架。
- **命中的原子行为模式标签**：`CARRIER_SYSTEM_A11Y_DESCRIPTION, ID_SYSTEM_OR_BRAND_IMPERSONATION, STATIC_PACKED_OR_ENCRYPTED_PAYLOAD, DROPPER_STAGE1_INSTALL_OR_EMBEDDED, CARRIER_NATIVE_DIALOG_OR_ACTIVITY`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_raw_pkg_name_label_spoof, android_packed_banking_a11y_trojan`
  - 诱导/胁迫机制：`fake_com_whatsapp_system_entry_lure`
  - 规避与对抗特征：`raw_package_string_com_whatsapp_as_visible_label, avast_vps_style_encrypted_dex_aosp_key`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验极简 3–4 权限动态加载壳、四重零宽不可见字符（`U+200B/C/D/2060`）、`app_name` 伪装为其他头部包名（`com.whatsapp`）、`isAccessibilityTool=true` 伪造、Manifest 节点污染、商业加固壳（AppSealing/爱加密/DPT/Tinker）及团伙证书指纹。
  - **HSDR（高敏行为识别）**：拦截反射替换 `ContextImpl`、Tinker/DexClassLoader 内存解密注入、0.5–15 秒高频跳转循环、MIUI/系统设置页叠加假开关及 Google Play 自动点击 5 星刷榜行为。
  - **page-tagger / 3B-Agent（语义研判）**：识别 HTML 假权限弹窗预演、OEM 机型定制化教学模板、“杀软会误报”反安全抹黑话术、祈使动词伪服务名（`Aktif Ediniz`）与利益诱惑名（`Get more money`），严守良性工具误报率 `< 1%`。
