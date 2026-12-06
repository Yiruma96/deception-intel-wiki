---
title: "[sample] Android_Cerberus_FlashPlayer_10Perms_NoDisplayAOSP_728a6ea4（Cerberus仅10权限极简银行木马Flash Player：泄露AOSP密钥+多枚空标题NoDisplay隐身Activity+无描述无障碍与加密二阶段载荷）"
category: 密码框诱导
platform: Android/APK
family: Cerberus
sha256: 728a6ea44aab94a2d0ebbccbf0c1b4a93fbd9efa8813c19a88d368d6a46b4f4f
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Cerberus__728a6ea44a.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Cerberus__728a6ea44a"
source_pool: Pool02_UTG_NoA11y
attack_surface:
  - android_accessibility_overlay_phishing
  - android_device_admin_lock
  - android_encrypted_stage2_loader
coercion_mechanisms:
  - flash_player_update_lure
  - blank_description_a11y_service_stealth
evasion_techniques:
  - minimal_10_permissions_banker_profile
  - leaked_aosp_test_key_signing
  - multiple_empty_label_nodisplay_hidden_activities
  - encrypted_support_stage2_reflection_load
solvable_layers:
  - SG
  - HSDR
  - page-tagger
  - 3B-Agent
parent_event: "[事件] Marcher借虚假Flash更新页侧载并弹出高仿网银与支付覆盖层.md"
analyzed_at: 2026-12-07
wave: overnight-wave-31
---

# [sample] Android_Cerberus_FlashPlayer_10Perms_NoDisplayAOSP_728a6ea4（Cerberus仅10权限极简银行木马Flash Player：泄露AOSP密钥+多枚空标题NoDisplay隐身Activity+无描述无障碍与加密二阶段载荷）

> **一句话画像**：`Cerberus` 经典极简银行覆盖木马实样 `Flash Player`（`com.uxlgtsvfdc.zipvwntdy`，仅 **10 项权限**，`a11y=1` + `admin=1`，泄露 AOSP 公钥 `android@android.com`）：以假 Flash 播放器名义声明无描述的 `Flash Player Service` 无障碍服务，在清单中埋设多枚 `label=""`、`excludeFromRecents` 与 `Theme.NoDisplay` 的隐身 Activity 驱动运行期加密二阶段载荷，同期同证书变体 `ffa5ac34`（10 权限，反射加载 `support/rcboawvrn`）完全复现同一加密壳架构。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `728a6ea44aab94a2d0ebbccbf0c1b4a93fbd9efa8813c19a88d368d6a46b4f4f` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android/APK` / `Cerberus` |
| 样本来源池 / 年份 / 静态可见性 | `Pool02_UTG_NoA11y` / `2019` / `packed_or_encrypted` |
| 包名 / 显示名 / TargetSDK | `com.uxlgtsvfdc.zipvwntdy` / `Flash Player` / `SDK 27` |
| 权限数 / 无障碍 / 设备管理 / VPN | `10` 项 / `a11y=1` / `admin=1` / `vpn=0` |
| 签名证书 Subject | `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: California, Country: US` |
| DEX 高危原语命中 | `packed_or_minimal` |
| 本地 APK 实体路径 | [Cerberus__728a6ea44a.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Cerberus__728a6ea44a.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Cerberus__728a6ea44a.apk`) |
| 本地 UTG/静态审计目录 | [Cerberus__728a6ea44a](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Cerberus__728a6ea44a) · [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Cerberus__728a6ea44a/静态审计报告.md) |
| 挂载主事件档案 | [[[事件] Marcher借虚假Flash更新页侧载并弹出高仿网银与支付覆盖层]] |

## 2. 实际攻击手法与静态逆向实证

- **10 权限低噪声 + 全加密 DEX 规避静态特征**：主 DEX 不暴露任何网银覆盖 HTML 或引导弹窗文案（`dex_hits=[]`），全靠 `Application.onCreate` 运行期反射解密二阶段载荷，向评审委员会有力论证了为何静态特征扫描必须叠加端侧运行期 `HSDR`/`page-tagger`。
- **多枚 `Theme.NoDisplay` + 空标签隐身跳转组件**：用于在不留最近任务记录的前提下持续逼迫用户开启无障碍并切出高仿银行登录页。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_accessibility_overlay_phishing, android_device_admin_lock, android_encrypted_stage2_loader`
  - 诱导/胁迫机制：`flash_player_update_lure, blank_description_a11y_service_stealth`
  - 规避与对抗特征：`minimal_10_permissions_banker_profile, leaked_aosp_test_key_signing, multiple_empty_label_nodisplay_hidden_activities, encrypted_support_stage2_reflection_load`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接命中「泄露 AOSP 测试密钥 `android@android.com` + 过时高危诱饵名 `Flash Player` + 10 权限却配无障碍+设备管理+多枚 `Theme.NoDisplay` 隐身 Activity」。
  - **HSDR（高敏行为识别）**：拦截运行期反射解密外部/资源 DEX 并通过无障碍监听银行包名弹出覆盖页。
  - **page-tagger / 3B-Agent**：在二阶段解包后的 WebView 银行登录覆盖层实时触发拦截。
