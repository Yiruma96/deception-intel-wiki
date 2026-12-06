---
title: "[sample] Android_Svpeng_AESRussianToastPlayGoogle_3427862a（俄罗斯银行木马Svpeng假Avito：AES加密俄语完全安全Toast+倒序伪装Play Google无障碍循环）"
category: 密码框诱导
platform: Android
family: Svpeng
sha256: 3427862a88b3feb9a64bbfff087e519bcd9eca87f04fb4f70f715b12080c71b5
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Svpeng__3427862a88.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Svpeng__3427862a88"
source_pool: Pool03_StaticOnly
package_name: "com.ketchapp.sky"
year: 2019
target_sdk: 19
permission_count: 16
attack_surface:
  - android_aes_toast_a11y_loop
  - android_banking_overlay_and_card_stealer
coercion_mechanisms:
  - aes_decrypted_russian_safe_do_not_disconnect_toast
  - startactivityforresult_refusal_loop
evasion_techniques:
  - reversed_brand_name_play_google
  - hijacked_game_package_prefixes_edujoy_ketchapp
  - aes_encrypted_lure_strings
solvable_layers:
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[事件] Asacub借钓鱼短信诱装并覆盖俄罗斯网银登录界面窃取账密.md"
analyzed_at: 2026-12-07
wave: overnight-wave-27
---

# [sample] Android_Svpeng_AESRussianToastPlayGoogle_3427862a（俄罗斯银行木马Svpeng假Avito：AES加密俄语完全安全Toast+倒序伪装Play Google无障碍循环）

> **一句话画像**：经典俄语区银行与勒索木马 `Svpeng` 16 权限实样（包名冒用游戏商 `com.ketchapp.sky`、桌面名 `Avito`、无障碍服务名倒序伪装 **`Play Google`**）：将“完全安全、请勿断网”俄语诱导 Toast 文本经 **AES 加密存储**，运行期解密弹出并配合 `startActivityForResult` 死循环逼权。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `3427862a88b3feb9a64bbfff087e519bcd9eca87f04fb4f70f715b12080c71b5` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android` / `Svpeng` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.ketchapp.sky` / `2019` / `SDK 19` / `16 项` |
| 桌面显示名 / 无障碍列表服务名 | `Avito` / `Play Google` |
| 签名证书主题（APK 深度解析） | `Common Name: Sueann Selden, Organizational Unit: Sueann Selden, Organization: Sueann Selden, Locality: Ub, State/Province: Ub, Country: MD` |
| 实测样本池与静态可见性 | `Pool03_StaticOnly` / `clear` |
| 体积 | `272,652` 字节 |
| 本地 APK 实体路径 | [Svpeng__3427862a88.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Svpeng__3427862a88.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Svpeng__3427862a88.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/Svpeng__3427862a88/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Svpeng__3427862a88`) |
| 挂载主事件档案 | [[[事件] Asacub借钓鱼短信诱装并覆盖俄罗斯网银登录界面窃取账密]] |

## 2. 实际攻击手法与静态逆向实证

- **诱导话术 AES 加密 + 词序反转品牌伪装**：倒序 `Play Google` 绕过简单前缀匹配，AES 加密 Toast 规避静态关键词扫描。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍服务 label 设为 'Play Google' 与桌面名 'Avito' 错配；类名/方法名随机化（ft1oqa6yj5e、qufopikswv、nb58j73fo6q）并借用他人包名前缀（com.edujoy.Word_Search、com.hotheadgames.google.free.valor、com.IntellectPA.unstcek）；全部界面文
- **核心申请链摘要**：以'Avito'为桌面名、无障碍服务名伪装成'Play Google'，在无障碍未开启时用 AES 加密的俄语 Toast（含'完全安全''请勿断网'）说明并直接 startActivityForResult 跳转系统无障碍设置，用户返回未开启即再次跳转形成拒权循环。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, TRIG_BACKGROUND_OR_NOTIF_RELAUNCH, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_FAKE_SECURITY_ANTIFRAUD, COERCE_NO_SKIP_NON_CANCELABLE, COERCE_REFUSAL_LOOP_RELAUNCH, ID_SYSTEM_OR_BRAND_IMPERSONATION`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_aes_toast_a11y_loop, android_banking_overlay_and_card_stealer`
  - 诱导/胁迫机制：`aes_decrypted_russian_safe_do_not_disconnect_toast, startactivityforresult_refusal_loop`
  - 规避与对抗特征：`reversed_brand_name_play_google, hijacked_game_package_prefixes_edujoy_ketchapp, aes_encrypted_lure_strings`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验官方包名-真证书强绑定（识别冒充 `com.sec.android.app.sysupdate`/`org.thoughtcrime.securesms`/`googie.` 及伪 `Brian Acton`/`Microsoft Devoloper`/`Google Inc.` 证书）、`isAccessibilityTool=true` 伪造、Manifest 属性污染、`LEANBACK_LAUNCHER` 无图标入口、字面量 `null` / `U+FFF8` 别名与全链路同形字归一化。
  - **HSDR（高敏行为识别）**：拦截全屏黑屏遮罩 + `performAction(CLICK)` 自授权、5 秒自消/100ms 延迟设置页叠窗、3–35 秒循环跳转及爱加密/DPT/原生 SO 运行期解密加载。
  - **page-tagger / 3B-Agent（语义研判）**：覆盖假已开启 `Switch`、暗黑“假取消按钮”、中文委婉替代词（“开启辅助权限”）、从众劝诱（“80% 用户已开启”）与银行令牌动态换标页面，严守良性工具误报率 `< 1%`。
