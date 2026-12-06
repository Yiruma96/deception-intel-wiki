---
title: "[sample] Android_Hawkshaw_AppleProtect7PermChain_4e0bcfc8（商业间谍软件Hawkshaw伪装AppleProtect：onActivityResult死循环逼开无障碍后七连索取全量监控权）"
category: 高危权限诱导
platform: Android
family: Hawkshaw
sha256: 4e0bcfc83f8a2714acbf1725262827ec17f61c5826cd5cf0837d1642fdc5b25e
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\hawkshaw__4e0bcfc83f.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\hawkshaw__4e0bcfc83f"
source_pool: Pool02_UTG_NoA11y
package_name: "se.spitfire.appleprotect.it"
year: 2021
target_sdk: 21
permission_count: 42
attack_surface:
  - android_commercial_spyware_a11y_chain
  - android_seven_permission_escalation
coercion_mechanisms:
  - fake_appleprotect_security_non_cancelable_dialog
  - onactivityresult_infinite_a11y_loop
evasion_techniques:
  - cross_brand_apple_name_on_android
  - seven_stage_permission_cascade_a11y_to_screen_capture
  - android_debug_cert
solvable_layers:
  - page-tagger
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[事件] BankBot潜伏Google Play手电筒应用抄袭谷歌服务条款诱开无障碍并用假加载屏掩护连环自授四大高危权限案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-22
---

# [sample] Android_Hawkshaw_AppleProtect7PermChain_4e0bcfc8（商业间谍软件Hawkshaw伪装AppleProtect：onActivityResult死循环逼开无障碍后七连索取全量监控权）

> **一句话画像**：商业间谍软件 `Hawkshaw` 实样（`se.spitfire.appleprotect.it` / `AppleProtect`，42 权限，`Android Debug` 签名）：冒用跨平台苹果安全品牌，在隐藏登录后弹出 `setCancelable(false)` 弹窗并经 `onActivityResult` 死循环强迫为 `me.hawkshaw.tasks.Accessibility` 开启读屏权，随即连环索取通知监听、电池白名单、录屏、设备管理器、悬浮窗与受限设置等 **7 项高危权限**。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `4e0bcfc83f8a2714acbf1725262827ec17f61c5826cd5cf0837d1642fdc5b25e` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android` / `Hawkshaw` |
| 包名 / 年份 / `targetSdk` / 权限数 | `se.spitfire.appleprotect.it` / `2021` / `SDK 21` / `42 项` |
| 桌面显示名 / 无障碍列表服务名 | `AppleProtect` / `AppleProtect` |
| 签名证书主题（APK 深度解析） | `Common Name: Android Debug, Organization: Android, Country: US` |
| 实测样本池与静态可见性 | `Pool02_UTG_NoA11y` / `clear` |
| 体积 | `6,181,995` 字节 |
| 本地 APK 实体路径 | [hawkshaw__4e0bcfc83f.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/hawkshaw__4e0bcfc83f.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\hawkshaw__4e0bcfc83f.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/hawkshaw__4e0bcfc83f/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\hawkshaw__4e0bcfc83f`) |
| 挂载主事件档案 | [[[事件] BankBot潜伏Google Play手电筒应用抄袭谷歌服务条款诱开无障碍并用假加载屏掩护连环自授四大高危权限案]] |

## 2. 实际攻击手法与静态逆向实证

- **单点突破 -> 七权级联实证**：无障碍说明包装为 `Accessibility helps us to secure your device`，实际一经开启便驱动全套监控权限级联授予，证明在首环无障碍入口截断可消除后续 6 项权限失守。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍服务 android:label 与 app_name 同为 AppleProtect、android:description 写作 'Accessibility helps us to secure your device'，将读屏权包装为安全防护；包内同时残留 se.joscarsson.privify（Privify 照片保险箱）与 me.hawkshaw（远控
- **核心申请链摘要**：伪装成 AppleProtect 安全工具的应用在隐藏登录成功后立刻弹出 setCancelable(false) 的原生弹窗，一键跳系统无障碍列表并靠 onActivityResult 死循环重弹逼迫用户为 me.hawkshaw.tasks.Accessibility 开启读屏权，随后连环索取通知监听/电池白名单/录屏/设备管理器/悬浮窗/受限设置。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, CARRIER_NATIVE_DIALOG_OR_ACTIVITY, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_FAKE_SECURITY_ANTIFRAUD, LURE_DISMISS_SYSTEM_WARNING, LURE_RESTRICTED_SETTINGS_COACHING, COERCE_NO_SKIP_NON_CANCELABLE, COERCE_REFUSAL_LOOP_RELAUNCH, ID_SYSTEM_OR_BRAND_IMPERSONATION`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_commercial_spyware_a11y_chain, android_seven_permission_escalation`
  - 诱导/胁迫机制：`fake_appleprotect_security_non_cancelable_dialog, onactivityresult_infinite_a11y_loop`
  - 规避与对抗特征：`cross_brand_apple_name_on_android, seven_stage_permission_cascade_a11y_to_screen_capture, android_debug_cert`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`page-tagger` + `SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验包名-品牌-签名证书三方一致性（识别伪 `Google Inc.` / 泄露 AOSP 测试密钥 / 白牌 ODM 证书 / 随机自签证书）、Unicode 同形字与空行/换行异常、`sharedUserId` / 多别名伪装与最小权限无障碍壳特征。
  - **HSDR（高敏行为识别）**：捕获冷启动秒禁桌面图标、短周期循环跳转 `ACCESSIBILITY_SETTINGS`、毫秒级延迟在设置页叠加透明引导窗、运行期 `BaseDexClassLoader` 动态解密 DEX 与获权后 `GLOBAL_ACTION_BACK/HOME` 反卸载拦截。
  - **page-tagger / 3B-Agent（语义研判）**：识别高仿系统无障碍列表 HTML、手势动画遮罩、“忽略系统隐私警告”/“Google 侵犯隐私”反安全教唆及“工具/疫情外壳 vs 银行/GPay 表单”语义背离，严守良性工具误报率 `< 1%`。
