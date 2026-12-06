---
title: "[sample] Android_SpyNote_2026ZeroMetaEmbeddedAPK_f3fe3470（2026 SpyNote零元数据无障碍远控：透明入口onResume死循环直跳+获权静默投放内嵌二阶段APK）"
category: 高危权限诱导
platform: Android
family: SpyNote
sha256: f3fe34702fefe9dfb8bf50f2d2ca475a8a3150f3dee3c07b09994947d540b3a1
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\SpyNote__f3fe34702f.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\SpyNote__f3fe34702f"
source_pool: Pool02_UTG_NoA11y
package_name: "cmf0.c3b5bm90zq.patch"
year: 2026
target_sdk: 22
permission_count: 51
attack_surface:
  - android_l0_transparent_onresume_a11y_loop
  - android_post_grant_embedded_apk_dropper
coercion_mechanisms:
  - zero_text_onresume_a11y_refusal_loop
evasion_techniques:
  - zero_a11y_metadata_and_description_service_player
  - base64_pkg_name_and_turkish_sahte_cert_51_perms
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-27
---

# [sample] Android_SpyNote_2026ZeroMetaEmbeddedAPK_f3fe3470（2026 SpyNote零元数据无障碍远控：透明入口onResume死循环直跳+获权静默投放内嵌二阶段APK）

> **一句话画像**：2026 年捕获的 51 权限 `SpyNote` 实样（`cmf0.c3b5bm90zq.patch` / `media player`，土耳其语戏谑自签证书 `sahte@gmail.com, CN=Benim ismim, ST=SANANE`）：无障碍服务 `service player` 彻底省略 `android:description` 与 XML 元数据，透明启动器在 `onResume` 死循环强跳设置页，获权即藏图标并静默安装内嵌二阶段 APK。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `f3fe34702fefe9dfb8bf50f2d2ca475a8a3150f3dee3c07b09994947d540b3a1` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android` / `SpyNote` |
| 包名 / 年份 / `targetSdk` / 权限数 | `cmf0.c3b5bm90zq.patch` / `2026` / `SDK 22` / `51 项` |
| 桌面显示名 / 无障碍列表服务名 | `media player` / `service player` |
| 签名证书主题（APK 深度解析） | `Email Address: sahte@gmail.com, Common Name: Benim ismim, Organizational Unit: Benim Firmam, Organization: Benim Firmam, Locality: Antan, State/Province: SANANE` |
| 实测样本池与静态可见性 | `Pool02_UTG_NoA11y` / `clear` |
| 体积 | `778,719` 字节 |
| 本地 APK 实体路径 | [SpyNote__f3fe34702f.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/SpyNote__f3fe34702f.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\SpyNote__f3fe34702f.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/SpyNote__f3fe34702f/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\SpyNote__f3fe34702f`) |
| 挂载主事件档案 | [[[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马]] |

## 2. 实际攻击手法与静态逆向实证

- **零 XML 元数据 + 戏谑土耳其证书**：包名 Base64 解码即暴露 `rat.synote`，`SG + HSDR` 轻松识别。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍服务未声明 android:description 也未提供 accessibilityservice 元数据，系统列表无任何说明文字；服务名 service player 与桌面名 media player 均为泛化占位名；包名 cmf0.c3b5bm90zq.patch 为类 Base64 随机串；Launcher Activity 使用 Theme.Transl
- **核心申请链摘要**：以透明无界面 Launcher Activity 冷启动后静默直跳系统无障碍设置页，无任何文字说明与取消入口，靠 onResume 循环重跳逼用户授权，获权后禁用自身图标并投放内嵌二阶段 APK。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, COERCE_NO_SKIP_NON_CANCELABLE, COERCE_REFUSAL_LOOP_RELAUNCH, ID_SYSTEM_OR_BRAND_IMPERSONATION, DROPPER_STAGE1_INSTALL_OR_EMBEDDED`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_l0_transparent_onresume_a11y_loop, android_post_grant_embedded_apk_dropper`
  - 诱导/胁迫机制：`zero_text_onresume_a11y_refusal_loop`
  - 规避与对抗特征：`zero_a11y_metadata_and_description_service_player, base64_pkg_name_and_turkish_sahte_cert_51_perms`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验官方包名-真证书强绑定（识别冒充 `com.sec.android.app.sysupdate`/`org.thoughtcrime.securesms`/`googie.` 及伪 `Brian Acton`/`Microsoft Devoloper`/`Google Inc.` 证书）、`isAccessibilityTool=true` 伪造、Manifest 属性污染、`LEANBACK_LAUNCHER` 无图标入口、字面量 `null` / `U+FFF8` 别名与全链路同形字归一化。
  - **HSDR（高敏行为识别）**：拦截全屏黑屏遮罩 + `performAction(CLICK)` 自授权、5 秒自消/100ms 延迟设置页叠窗、3–35 秒循环跳转及爱加密/DPT/原生 SO 运行期解密加载。
  - **page-tagger / 3B-Agent（语义研判）**：覆盖假已开启 `Switch`、暗黑“假取消按钮”、中文委婉替代词（“开启辅助权限”）、从众劝诱（“80% 用户已开启”）与银行令牌动态换标页面，严守良性工具误报率 `< 1%`。
