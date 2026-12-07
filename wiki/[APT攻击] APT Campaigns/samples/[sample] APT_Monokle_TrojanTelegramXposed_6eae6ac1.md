---
title: "[sample] APT_Monokle_TrojanTelegramXposed_6eae6ac1（俄罗斯STC APT Monokle木马化Telegram UzbekChat：Manifest零无障碍注册+Xposed钩子篡改系统返回值自授全键盘记录）"
category: APT攻击
platform: Android
family: Monokle-STC-APT
sha256: 6eae6ac151c5366b3d001382775192e98a4ed118050d8435b00cd35f01ad4b22
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Monokle__6eae6ac151.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Monokle__6eae6ac151"
source_pool: Pool02_UTG_NoA11y
package_name: "com.wUzbekChat1"
year: 2019
target_sdk: 23
permission_count: 49
attack_surface: ["android-apt-trojanized-app"]
coercion_mechanisms: ["targeted-brand-impersonation"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] Monokle俄罗斯STC定向安卓间谍框架：Root静默写入与Xposed钩子免注册劫持无障碍.md"
analyzed_at: 2026-12-07
wave: overnight-wave-22
track: APT攻击
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] Monokle俄罗斯STC定向安卓间谍框架：Root静默写入与Xposed钩子免注册劫持无障碍.md"
deception_subtype: apt_spearphish_chain
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] APT_Monokle_TrojanTelegramXposed_6eae6ac1（俄罗斯STC APT Monokle木马化Telegram UzbekChat：Manifest零无障碍注册+Xposed钩子篡改系统返回值自授全键盘记录）

> **一句话画像**：俄罗斯特种技术中心（STC）`Monokle` APT 间谍套件实样（`com.wUzbekChat1` / `UzbekChat`，49 权限，全 `en` 占位自签证书）：重打包合法 Telegram 客户端，**在 Manifest 中完全不声明任何 `AccessibilityService`**，改由伪装为 `com.system.security_update` 的模块通过 **Xposed 钩子篡改 `enabled_accessibility_services` 返回值**静默自授权 `AccessService` 实施全设备击键窃听。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `6eae6ac151c5366b3d001382775192e98a4ed118050d8435b00cd35f01ad4b22` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `Android` / `Monokle-STC-APT` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.wUzbekChat1` / `2019` / `SDK 23` / `49 项` |
| 桌面显示名 / 无障碍列表服务名 | `UzbekChat` / `无（服务未在 Manifest 声明，系统无障碍列表不显示任何条目）` |
| 签名证书主题（APK 深度解析） | `Email Address: en@en.en, Common Name: en, Organizational Unit: en, Organization: en, Locality: en, State/Province: en, Country: en` |
| 实测样本池与静态可见性 | `Pool02_UTG_NoA11y` / `clear` |
| 体积 | `24,454,974` 字节 |
| 本地 APK 实体路径 | [Monokle__6eae6ac151.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Monokle__6eae6ac151.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Monokle__6eae6ac151.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Monokle__6eae6ac151/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Monokle__6eae6ac151`) |
| 挂载主事件档案 | [[[APT] Monokle俄罗斯STC定向安卓间谍框架：Root静默写入与Xposed钩子免注册劫持无障碍]] |

## 2. 实际攻击手法与静态逆向实证

- **零 UI、零 Manifest 注册的高对抗 APT 边界实证**：系统无障碍设置列表中完全不可见本服务，与 Wave 19 纳管的木马化 Skype（`024beb65`）构成 Monokle 跨 IM 重打包 Xposed 免注册双实证，由 `SG` 签名真伪核验与 `HSDR` 完整性监控兜底。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：无空白/换行挤出警告、无同形字、无 activity-alias；主要手法是「隐藏」而非「伪装」：无障碍服务不写入 Manifest，改由 Xposed 钩子伪造系统设置读取结果，使设置页无条目可查；恶意模块使用 com.system.security_update（伪装成系统安全更新）与 com.smartagents.system_service 等系统化命名，并配套 
- **核心申请链摘要**：该应用不向用户做任何无障碍引导，而是用 Xposed 钩子篡改 enabled_accessibility_services 的读取返回值自授权 AccessService，静默获得全设备键盘记录能力。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, CARRIER_NATIVE_DIALOG_OR_ACTIVITY, COERCE_NO_SKIP_NON_CANCELABLE, ID_SYSTEM_OR_BRAND_IMPERSONATION, BENIGN_HONEST_IDENTITY_AND_SCOPE`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`apt_trojanized_telegram_client, android_xposed_zero_manifest_a11y_hook`
  - 诱导/胁迫机制：`trojanized_uzbekchat_telegram_distribution`
  - 规避与对抗特征：`zero_manifest_accessibility_service_declaration, xposed_hook_forging_enabled_accessibility_services, fake_com_system_security_update_module`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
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
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（3 DEX, 18,137,236 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 6eae6ac151c5366b3d001382775192e98a4ed118050d8435b00cd35f01ad4b22` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Monokle__6eae6ac151.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（3 个 DEX 共 18,137,236 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, PACKAGE_USAGE_STATS, READ_CONTACTS, READ_SMS，归类为 `apt_spearphish_chain`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 3 个未加壳 DEX（总计 18,137,236 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, PACKAGE_USAGE_STATS, READ_CONTACTS, READ_SMS, RECEIVE_SMS, SEND_SMS, SYSTEM_ALERT_WINDOW。
<!-- CLAUDE_AUDIT_END -->
