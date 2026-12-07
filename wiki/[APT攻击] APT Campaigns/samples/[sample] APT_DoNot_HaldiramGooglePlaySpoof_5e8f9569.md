---
title: "[sample] APT_DoNot_HaldiramGooglePlaySpoof_5e8f9569（南亚DoNot APT-C-35实样：印度零食品牌Haldiram证书签发Google Play Service伪装体+获权自删快捷方式）"
category: APT攻击
platform: Android
family: DoNot-APT-C-35
sha256: 5e8f956911ea2980afc7d95afcedd19e7828ee861c5df8c857cf3a7141e81f84
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\donot__5e8f956911.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\donot__5e8f956911"
source_pool: Pool03_StaticOnly
package_name: "sops.system.android.gservicejm"
year: 2018
target_sdk: 22
permission_count: 22
attack_surface: ["android-apt-trojanized-app"]
coercion_mechanisms: ["targeted-brand-impersonation"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] StealJob（DoNot APT-C-35）仿冒Google Update Service拼写混淆包名借单按钮弹窗诱开无障碍窃密案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-22
track: APT攻击
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] StealJob（DoNot APT-C-35）仿冒Google Update Service拼写混淆包名借单按钮弹窗诱开无障碍窃密案.md"
deception_subtype: apt_spearphish_chain
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] APT_DoNot_HaldiramGooglePlaySpoof_5e8f9569（南亚DoNot APT-C-35实样：印度零食品牌Haldiram证书签发Google Play Service伪装体+获权自删快捷方式）

> **一句话画像**：南亚定向间谍组织 **DoNot Team（APT-C-35）** 实样（`sops.system.android.gservicejm`，22 权限）：将应用名、无障碍标签与说明三处统一盗用为 **`Google Play Service`**，签名证书却意外暴露南亚运营特征（`CN=Haldiram, OU=Namkeen, O=Haldiram's`）；冷启动不可取消弹窗直跳设置页，获权后记录击键与窗口内容并自动禁用图标、删除桌面快捷方式清痕。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `5e8f956911ea2980afc7d95afcedd19e7828ee861c5df8c857cf3a7141e81f84` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `Android` / `DoNot-APT-C-35` |
| 包名 / 年份 / `targetSdk` / 权限数 | `sops.system.android.gservicejm` / `2018` / `SDK 22` / `22 项` |
| 桌面显示名 / 无障碍列表服务名 | `Google Play Service` / `Google Play Service` |
| 签名证书主题（APK 深度解析） | `Common Name: Haldiram, Organizational Unit: Namkeen, Organization: Haldiram's, Locality: no, State/Province: Spain, Country: null` |
| 实测样本池与静态可见性 | `Pool03_StaticOnly` / `clear` |
| 体积 | `1,201,902` 字节 |
| 本地 APK 实体路径 | [donot__5e8f956911.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/donot__5e8f956911.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\donot__5e8f956911.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/donot__5e8f956911/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\donot__5e8f956911`) |
| 挂载主事件档案 | [[[APT] StealJob（DoNot APT-C-35）仿冒Google Update Service拼写混淆包名借单按钮弹窗诱开无障碍窃密案]] |

## 2. 实际攻击手法与静态逆向实证

- **签名归因指纹 + 全位盗用 Google Play Service 实证**：非官方包名 `sops.system.android.gservicejm` 与印度知名零食厂商 `Haldiram's` 伪造证书形成强烈反差，`SG` 证书-品牌一致性校验可直接锁定。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：无空白/换行/同形字/多 activity-alias/伪造 isAccessibilityTool；手法为直接盗用品牌名（app_name、服务 label、无障碍 android:description 三处统一指向 @string/app_name="Google Play Service"），而实际包名为 sops.system.android.gservicejm
- **核心申请链摘要**：冷启动即弹不可取消的'Google Play Service'无障碍授权对话框，一键跳转系统无障碍设置，获权后无障碍服务做键盘记录与窗口内容抓取，并在退出时禁用自身 Launcher 组件与删除快捷方式隐藏痕迹。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, CARRIER_NATIVE_DIALOG_OR_ACTIVITY, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_FAKE_UPDATE_OR_INSTALL, LURE_SYSTEM_ERROR_OR_OPTIMIZE, COERCE_NO_SKIP_NON_CANCELABLE, ID_SYSTEM_OR_BRAND_IMPERSONATION`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`apt_google_play_service_impersonation, android_accessibility_keylogger_stealer`
  - 诱导/胁迫机制：`cold_start_non_cancelable_google_play_service_dialog`
  - 规避与对抗特征：`south_asia_haldiram_namkeen_signing_cert, triple_unified_google_play_service_label_spoof, post_grant_launcher_disable_and_shortcut_delete`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验包名-品牌-签名证书三方一致性（识别伪 `Google Inc.` / 泄露 AOSP 测试密钥 / 白牌 ODM 证书 / 随机自签证书）、Unicode 同形字与空行/换行异常、`sharedUserId` / 多别名伪装与最小权限无障碍壳特征。
  - **HSDR（高敏行为识别）**：捕获冷启动秒禁桌面图标、短周期循环跳转 `ACCESSIBILITY_SETTINGS`、毫秒级延迟在设置页叠加透明引导窗、运行期 `BaseDexClassLoader` 动态解密 DEX 与获权后 `GLOBAL_ACTION_BACK/HOME` 反卸载拦截。
  - **page-tagger / 3B-Agent（语义研判）**：识别高仿系统无障碍列表 HTML、手势动画遮罩、“忽略系统隐私警告”/“Google 侵犯隐私”反安全教唆及“工具/疫情外壳 vs 银行/GPay 表单”语义背离，严守良性工具误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 2,192,676 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 5e8f956911ea2980afc7d95afcedd19e7828ee861c5df8c857cf3a7141e81f84` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/donot__5e8f956911.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 2,192,676 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, READ_CONTACTS, READ_SMS，归类为 `apt_spearphish_chain`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 2,192,676 字节），packer_hits 为空，AndroidManifest 声明 22 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, READ_CONTACTS, READ_SMS, RECEIVE_SMS, SEND_SMS, WRITE_SETTINGS。
<!-- CLAUDE_AUDIT_END -->
