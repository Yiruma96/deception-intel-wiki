---
title: "[sample] APT_Boogr_SikhNet_ForgedBrianActonWhatsAppCert_SamsungDecoy_9ef7031c（定向间谍实样Sikh Net：复用伪造WhatsApp联合创始人Brian Acton证书与Wave 27 DoNot APT同私钥+内嵌16类三星更新诱饵包+静默全局键录）"
category: APT攻击
platform: Android/APK
family: Boogr-DoNot-Cluster
sha256: 9ef7031c21675175d39c99e0afa32d9e1a99b53572ae014126bd8374ead4f708
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\boogr__9ef7031c21.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\boogr__9ef7031c21"
source_pool: Pool02_UTG_NoA11y
attack_surface:
  - android_accessibility_passive_keylogger
  - android_targeted_ethnic_religious_spyware
coercion_mechanisms:
  - sikh_religious_community_app_lure
  - system_and_samsung_updater_package_camouflage
evasion_techniques:
  - forged_brian_acton_whatsapp_cofounder_cert_reuse
  - embedded_16_class_com_samsung_android_updater_decoy
  - zero_in_app_guidance_passive_keylogger
solvable_layers:
  - SG
  - HSDR
parent_event: "[APT] StealJob（DoNot APT-C-35）仿冒Google Update Service拼写混淆包名借单按钮弹窗诱开无障碍窃密案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-31
---

# [sample] APT_Boogr_SikhNet_ForgedBrianActonWhatsAppCert_SamsungDecoy_9ef7031c（定向间谍实样Sikh Net：复用伪造WhatsApp联合创始人Brian Acton证书与Wave 27 DoNot APT同私钥+内嵌16类三星更新诱饵包+静默全局键录）

> **一句话画像**：**跨家族证书同源重磅定向间谍实样 `Sikh Net`**（`com.system.android.sikhnet`，22 项权限）：签名证书赫然伪造 WhatsApp 联合创始人 **`CN=Brian Acton, OU=WhatsApp Inc., O=Engineering, ST=California, C=95050`**——与本库 Wave 27 逆向的南亚 **DoNot APT（APT-C-35）** 样本（`920f18c5`）共享完全一致的伪造名人签名模板！同时在 DEX 内嵌完整 16 类 `com.samsung.android.updater` 诱饵包掩护身份，零应用内引导专职后台加密窃取全应用键盘输入。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `9ef7031c21675175d39c99e0afa32d9e1a99b53572ae014126bd8374ead4f708` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `Android/APK` / `Boogr-DoNot-Cluster` |
| 样本来源池 / 年份 / 静态可见性 | `Pool02_UTG_NoA11y` / `2018` / `partial_dynamic_or_remote` |
| 包名 / 显示名 / TargetSDK | `com.system.android.sikhnet` / `Sikh Net` / `SDK 22` |
| 权限数 / 无障碍 / 设备管理 / VPN | `22` 项 / `a11y=1` / `admin=0` / `vpn=0` |
| 签名证书 Subject | `Common Name: Brian Acton, Organizational Unit: WhatsApp Inc., Organization: Engineering, Locality: US, State/Province: California, Country: 95050` |
| DEX 高危原语命中 | `a11y_find_by_text` |
| 本地 APK 实体路径 | [boogr__9ef7031c21.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/boogr__9ef7031c21.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\boogr__9ef7031c21.apk`) |
| 本地 UTG/静态审计目录 | [boogr__9ef7031c21](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/boogr__9ef7031c21) · [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/boogr__9ef7031c21/静态审计报告.md) |
| 挂载主事件档案 | [[[APT] StealJob（DoNot APT-C-35）仿冒Google Update Service拼写混淆包名借单按钮弹窗诱开无障碍窃密案]] |

## 2. 实际攻击手法与静态逆向实证

- **南亚定向情报行动跨样本证书铁证**：针对锡克教群体（`Sikh Net`）定向投放，结合 `Brian Acton / WhatsApp Inc.` 伪造证书在 `DoNot` 与 `boogr` 两批样本中的精确复现，直接支撑基于证书图谱的 APT 关联归因。
- **DEX 级假系统包掩护**：除包名含 `com.system.android.*` 外，刻意打包 16 个 `com.samsung.android.updater` 骨架类混淆自动化静态归类。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_accessibility_passive_keylogger, android_targeted_ethnic_religious_spyware`
  - 诱导/胁迫机制：`sikh_religious_community_app_lure, system_and_samsung_updater_package_camouflage`
  - 规避与对抗特征：`forged_brian_acton_whatsapp_cofounder_cert_reuse, embedded_16_class_com_samsung_android_updater_decoy, zero_in_app_guidance_passive_keylogger`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接将伪造 `Brian Acton / WhatsApp Inc.`（`C=95050`）列为 APT 关联高危签名指纹，叠加 `com.system.android.*` 包名仿冒与 `com.samsung.android.updater` 夹带包秒级拦截。
  - **HSDR（高敏行为识别）**：拦截无前景交互的无障碍键录服务加密外发全应用文本。
