---
title: "[sample] Android_Gafgyt_2026FiveSystemSpoof_e4a91ea4（2026 Android 14 Gafgyt僵尸样本：五重System系统组件伪装+无障碍事件唤醒libbot.so）"
category: 高危权限诱导
platform: Android
family: Gafgyt
sha256: e4a91ea474b3e1f751bd4467feca7d28b20e08819f9f05c4b95151397584b073
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Gafgyt__e4a91ea474.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Gafgyt__e4a91ea474"
source_pool: Pool03_StaticOnly
package_name: "com.chingusapk.juan"
year: 2026
target_sdk: 34
permission_count: 26
attack_surface:
  - android_five_system_component_spoof
  - android_a11y_botnet_keepalive
coercion_mechanisms:
  - zero_ui_five_system_component_masquerade
evasion_techniques:
  - targetsdk_34_android_debug_cert
  - five_fake_system_labels_ime_dream_trust_a11y
  - embedded_native_libbot_so_botnet
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] 恶意应用伪装系统更新与防病毒组件静默保活滥用无障碍服务案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-22
---

# [sample] Android_Gafgyt_2026FiveSystemSpoof_e4a91ea4（2026 Android 14 Gafgyt僵尸样本：五重System系统组件伪装+无障碍事件唤醒libbot.so）

> **一句话画像**：**2026 年 Android 14（`targetSdk=34`）** 实测 `Gafgyt` 僵尸网络样本（`com.chingusapk.juan`，26 权限，`CN=Android Debug` 签名）：同时在五大系统入口伪装自身——应用名 `System`、无障碍 `System accessibility services`、输入法 `System Keyboard`、屏保 `System Screensaver`、信任代理 `System Security`；主界面秒退零 UI，借无障碍回调事件反复拉起内置原生二进制 `libbot.so` 保活。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `e4a91ea474b3e1f751bd4467feca7d28b20e08819f9f05c4b95151397584b073` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android` / `Gafgyt` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.chingusapk.juan` / `2026` / `SDK 34` / `26 项` |
| 桌面显示名 / 无障碍列表服务名 | `System` / `System` |
| 签名证书主题（APK 深度解析） | `Common Name: Android Debug, Organization: Android, Country: US` |
| 实测样本池与静态可见性 | `Pool03_StaticOnly` / `clear` |
| 体积 | `282,717` 字节 |
| 本地 APK 实体路径 | [Gafgyt__e4a91ea474.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Gafgyt__e4a91ea474.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Gafgyt__e4a91ea474.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/Gafgyt__e4a91ea474/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Gafgyt__e4a91ea474`) |
| 挂载主事件档案 | [[[事件] 恶意应用伪装系统更新与防病毒组件静默保活滥用无障碍服务案]] |

## 2. 实际攻击手法与静态逆向实证

- **2026 年无障碍保活型物联网/移动端僵尸实证**：突破传统银行木马范畴，证明 DDoS 僵尸网络亦开始借多系统组件伪装 + 无障碍事件循环复活原生 SO 载荷。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：以系统组件命名冒充：app_name=System、accessibility_description=System accessibility services、ime_name=System Keyboard、dream_name=System Screensaver、trust_agent_name=System Security、qs_tile_name=Syste
- **核心申请链摘要**：完全不引导——应用以 "System" 名义把自己伪装成系统组件注册无障碍服务（声明可读全窗口内容与截获按键），服务本身无任何无障碍功能，仅在启用、收到事件、被关闭时反复拉起前台服务执行内置 libbot.so 僵尸网络二进制；主界面秒退无任何 UI。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, TRIG_BACKGROUND_OR_NOTIF_RELAUNCH, CARRIER_SYSTEM_A11Y_DESCRIPTION, ID_SYSTEM_OR_BRAND_IMPERSONATION, DROPPER_STAGE1_INSTALL_OR_EMBEDDED`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_five_system_component_spoof, android_a11y_botnet_keepalive`
  - 诱导/胁迫机制：`zero_ui_five_system_component_masquerade`
  - 规避与对抗特征：`targetsdk_34_android_debug_cert, five_fake_system_labels_ime_dream_trust_a11y, embedded_native_libbot_so_botnet`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验包名-品牌-签名证书三方一致性（识别伪 `Google Inc.` / 泄露 AOSP 测试密钥 / 白牌 ODM 证书 / 随机自签证书）、Unicode 同形字与空行/换行异常、`sharedUserId` / 多别名伪装与最小权限无障碍壳特征。
  - **HSDR（高敏行为识别）**：捕获冷启动秒禁桌面图标、短周期循环跳转 `ACCESSIBILITY_SETTINGS`、毫秒级延迟在设置页叠加透明引导窗、运行期 `BaseDexClassLoader` 动态解密 DEX 与获权后 `GLOBAL_ACTION_BACK/HOME` 反卸载拦截。
  - **page-tagger / 3B-Agent（语义研判）**：识别高仿系统无障碍列表 HTML、手势动画遮罩、“忽略系统隐私警告”/“Google 侵犯隐私”反安全教唆及“工具/疫情外壳 vs 银行/GPay 表单”语义背离，严守良性工具误报率 `< 1%`。
