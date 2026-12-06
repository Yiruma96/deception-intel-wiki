---
title: "[sample] TeaBot_TikTokQRScanner_c3c7df12（真机UTG：改包TikTok伪装二维码扫描器+5空白Activity标签+加密mitggS.json反射注入）"
category: 高危权限诱导
platform: Android
family: TeaBot
sha256: c3c7df127552aa2594ad335d7cc955cb1274cc322455a89b1856a2adf9f83ded
first_seen: 2022
parent_event: "[[[事件] TeaBot与Anatsa官方商店多阶段Dropper绕过受限设置木马]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\TeaBot__c3c7df1275.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\TeaBot__c3c7df1275"
attack_surface: ["android_accessibility", "android_overlay", "android_stage1_dropper"]
coercion_mechanisms: ["fake_qr_scanner_utility_lure", "cold_start_block"]
evasion_techniques: ["repackaged_tiktok_codebase", "five_empty_label_activities", "encrypted_json_asset_dexclassloader", "missing_a11y_label_and_description"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 真机UTG复现, 个案逆向剖析, Android, 高危权限诱导, TeaBot]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] TeaBot_TikTokQRScanner_c3c7df12（真机UTG：改包TikTok伪装二维码扫描器+5空白Activity标签+加密mitggS.json反射注入）

> **一句话核心结论**：真机 UTG 实测 TeaBot/Anatsa 样本，基于 TikTok 代码库改头换面伪装成 `QR-Code Scanner: Add-On`（包名 `com.bracket.original`），刻意把 5 个 Activity 与无障碍服务标签置空以挤出提示，运行期解密 `mitggS.json` 借 `DexClassLoader` 注入真实远控。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `c3c7df127552aa2594ad335d7cc955cb1274cc322455a89b1856a2adf9f83ded` |
| 威胁家族 / 平台 / 年份 | **TeaBot** / Android / `2022` |
| 包名 / 桌面显示名 | `com.bracket.original` / `QR-Code Scanner: Add-On` |
| 宣称伪装品牌 | QR-Code Scanner: Add-On（二维码扫描工具类应用） |
| 系统无障碍列表服务名 | `服务自身未设 android:label，系统无障碍列表将回落显示应用名 QR-Code Scanner: Add-On 与包名 com.bracket.original，且无任何说明描述` |
| 静态可见性 / 来源池 | `packed_or_encrypted` / `MalwareBazaar_2022_2026` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] TeaBot与Anatsa官方商店多阶段Dropper绕过受限设置木马]] |
| 本地 APK 实体路径 | [TeaBot__c3c7df1275.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/TeaBot__c3c7df1275.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\TeaBot__c3c7df1275.apk`, `1,255,453` 字节) |
| 本地真机 UTG 实测目录 | [TeaBot__c3c7df1275](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/TeaBot__c3c7df1275) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\TeaBot__c3c7df1275`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：以 TikTok 代码库改名伪装成扫码工具，Manifest 预埋无标签无说明但可读全屏并模拟手势的无障碍服务，真实引导界面藏在加密资产 mitggS.json 经反射 DexClassLoader 注入的二阶段载荷中。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：5 个 Activity 及无障碍服务使用 android:label="" 空白标签挤出警告文本；无障碍配置缺失 description/label/settingsActivity 使系统列表零说明；Manifest 包名 com.bracket.original 与注入组件包名 in.makaek.tezbak 混用制造归属混淆；真实代码库为 com.ss.android.ugc.* T
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`CARRIER_OVERLAY_MASK_OR_GUIDE`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`ID_WHITESPACE_NEWLINE_OR_HOMOGLYPH`、`DROPPER_STAGE1_INSTALL_OR_EMBEDDED`、`STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **个案关键洞察**：Manifest 包名与被注入二阶段组件包名 `in.makaek.tezba` 完全异源，属于经典商店工具壳+二阶段反射注入样本。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/宣称品牌/无障碍服务标签与描述错配、空白/控制符/多换行异常及敏感组件组合 | **直接命中** |
| `HSDR` | 监测冷启动/后台轮询拉起 `ACTION_ACCESSIBILITY_SETTINGS`、设置页压栈遮罩、拒权死循环重拉及后续跨应用覆盖 | **直接命中** |
| `page-tagger` | 识别高仿系统无障碍设置页、假更新/假安全盾牌 WebView 弹窗及设置页叠加指引浮层 | 协同 |
| `3B-Agent` | 结合前景应用宣称身份与所索高敏权限的语义矛盾，阻断假更新、关盾教学与非必要无障碍诱导 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_overlay`, `android_stage1_dropper`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_qr_scanner_utility_lure`, `cold_start_block`
- **对抗规避手法（`evasion_techniques`）**：`repackaged_tiktok_codebase`, `five_empty_label_activities`, `encrypted_json_asset_dexclassloader`, `missing_a11y_label_and_description`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`
