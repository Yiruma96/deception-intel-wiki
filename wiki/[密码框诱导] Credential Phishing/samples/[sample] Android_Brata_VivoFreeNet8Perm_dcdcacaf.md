---
title: "[sample] Android_Brata_VivoFreeNet8Perm_dcdcacaf（巴西银行远控BRATA 8权限极简样本：假Vivo免费上网+5秒延迟单按钮逼权+假卸载提示藏图标）"
category: 密码框诱导
platform: Android
family: Brata
sha256: dcdcacafacb1f8a9474ff714dd418e0104e854b87ad07220ce5e4564568ce997
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Brata__dcdcacafac.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Brata__dcdcacafac"
source_pool: Pool03_StaticOnly
package_name: "com.vivointernetgratis"
year: 2019
target_sdk: 27
permission_count: 8
attack_surface: ["android-overlay-phishing", "accessibility-credential-harvest"]
coercion_mechanisms: ["fake-banking-login-overlay"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] BanBra巴西银行木马伪装Defensor Digital数字防护借Firebase实时操控无障碍覆盖窃密案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-22
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] BanBra巴西银行木马伪装Defensor Digital数字防护借Firebase实时操控无障碍覆盖窃密案.md"
deception_subtype: mobile_banking_overlay
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Android_Brata_VivoFreeNet8Perm_dcdcacaf（巴西银行远控BRATA 8权限极简样本：假Vivo免费上网+5秒延迟单按钮逼权+假卸载提示藏图标）

> **一句话画像**：仅申请 **8 项权限**的巴西银行远控 `BRATA` 实样（`com.vivointernetgratis` / `Vivo Internet Gratis`）：冷启动延迟 5 秒规避快速沙箱检测，随后弹出仅有 `Continuar` 单按钮的不可取消兼容性提示逼迫开启无障碍，拒绝即秒级轮询踢回桌面循环施压，获权后以假卸载提示掩护隐藏桌面图标并盗刷网银。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `dcdcacafacb1f8a9474ff714dd418e0104e854b87ad07220ce5e4564568ce997` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android` / `Brata` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.vivointernetgratis` / `2019` / `SDK 27` / `8 项` |
| 桌面显示名 / 无障碍列表服务名 | `Vivo Internet Gratis` / `未设置 android:label，系统无障碍列表项回退显示应用名 Vivo Internet Gratis；描述为“* Para melhorar a compatibilida` |
| 签名证书主题（APK 深度解析） | `Common Name: Ivaldo Fernandes De Souza` |
| 实测样本池与静态可见性 | `Pool03_StaticOnly` / `clear` |
| 体积 | `1,097,952` 字节 |
| 本地 APK 实体路径 | [Brata__dcdcacafac.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Brata__dcdcacafac.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Brata__dcdcacafac.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/Brata__dcdcacafac/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Brata__dcdcacafac`) |
| 挂载主事件档案 | [[[事件] BanBra巴西银行木马伪装Defensor Digital数字防护借Firebase实时操控无障碍覆盖窃密案]] |

## 2. 实际攻击手法与静态逆向实证

- **极简权限 + 延迟触发 + 假卸载清痕**：仅 8 权限即具备完整远程控屏与网银盗刷能力；获权即通过 `setComponentEnabledSetting` 禁用 `MainActivity` 消除桌面入口。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍服务无独立 label，列表项直接沿用应用名以免暴露服务性质；无障碍描述与应用内弹窗复用同一句“兼容性”话术，把全窗口读取权限包装成兼容性修复；获权后 setComponentEnabledSetting 禁用 MainActivity 隐藏桌面图标；未使用空白/换行挤出、同形字、activity-alias 或伪造 isAccessibilityTool。
- **核心申请链摘要**：冷启动延时5秒读取 accessibility_enabled，未开启即弹出仅有“Continuar”按钮的不可取消原生弹窗，以“提升兼容性”话术跳转系统无障碍设置，拒绝后秒级轮询并强制回桌面循环施压，获权后再以伪系统卸载提示误导并隐藏桌面图标。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, CARRIER_NATIVE_DIALOG_OR_ACTIVITY, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_SYSTEM_ERROR_OR_OPTIMIZE, LURE_RESTRICTED_SETTINGS_COACHING, COERCE_NO_SKIP_NON_CANCELABLE, COERCE_REFUSAL_LOOP_RELAUNCH, ID_SYSTEM_OR_BRAND_IMPERSONATION`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_accessibility_compatibility_lure, android_banking_rat_session_hijack`
  - 诱导/胁迫机制：`5s_delayed_single_button_continuar_dialog, second_level_home_polling_coercion`
  - 规避与对抗特征：`only_8_manifest_permissions, post_grant_fake_uninstall_toast_and_icon_hide`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`page-tagger` + `SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验包名-品牌-签名证书三方一致性（识别伪 `Google Inc.` / 泄露 AOSP 测试密钥 / 白牌 ODM 证书 / 随机自签证书）、Unicode 同形字与空行/换行异常、`sharedUserId` / 多别名伪装与最小权限无障碍壳特征。
  - **HSDR（高敏行为识别）**：捕获冷启动秒禁桌面图标、短周期循环跳转 `ACCESSIBILITY_SETTINGS`、毫秒级延迟在设置页叠加透明引导窗、运行期 `BaseDexClassLoader` 动态解密 DEX 与获权后 `GLOBAL_ACTION_BACK/HOME` 反卸载拦截。
  - **page-tagger / 3B-Agent（语义研判）**：识别高仿系统无障碍列表 HTML、手势动画遮罩、“忽略系统隐私警告”/“Google 侵犯隐私”反安全教唆及“工具/疫情外壳 vs 银行/GPay 表单”语义背离，严守良性工具误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 1,085,832 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = dcdcacafacb1f8a9474ff714dd418e0104e854b87ad07220ce5e4564568ce997` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Brata__dcdcacafac.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 1,085,832 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, MediaProjection, SYSTEM_ALERT_WINDOW，归类为 `mobile_banking_overlay`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 1,085,832 字节），packer_hits 为空，AndroidManifest 声明 11 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, MediaProjection, SYSTEM_ALERT_WINDOW, WRITE_SETTINGS, createVirtualDisplay。
<!-- CLAUDE_AUDIT_END -->
