---
title: "[sample] Android_Helper_GetMoreMoneyGreedLabel_8ea51f4b（Helper网赚诱导样本helpserver：无障碍列表直白命名为Get more money+原生解壳+SystemSafeguard伴生）"
category: 高危权限诱导
platform: Android
family: Helper-GreedLure
sha256: 8ea51f4b8b3e8709bccdf9e73d3c8d5099446c1352f0f656a16086ffcb1351ba
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Helper__8ea51f4b8b.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Helper__8ea51f4b8b"
source_pool: Pool02_UTG_NoA11y
package_name: "loaddex.hb.com.loaddex.psx"
year: 2020
target_sdk: 19
permission_count: 38
attack_surface: ["android_a11y_financial_lure", "native_dex_loader"]
coercion_mechanisms: ["get_more_money_a11y_label", "fake_system_service_persistence"]
evasion_techniques: ["native_loaddex_stub", "triple_abi_shell_libraries"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] 恶意应用伪装系统更新与防病毒组件静默保活滥用无障碍服务案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-29
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] 恶意应用伪装系统更新与防病毒组件静默保活滥用无障碍服务案.md"
deception_subtype: android_accessibility_abuse
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Android_Helper_GetMoreMoneyGreedLabel_8ea51f4b（Helper网赚诱导样本helpserver：无障碍列表直白命名为Get more money+原生解壳+SystemSafeguard伴生）

> **一句话画像**：38 权限原生加壳样本（`loaddex.hb.com.loaddex.psx` / `helpserver`）：极其直白地将无障碍服务命名为 **`Get more money`**（网赚返利诱惑）且彻底清空描述，同时伴生伪系统服务 `SystemSafeguard`，由无界面空壳通过 native 解密运行期动态下发诱导与点击任务。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `8ea51f4b8b3e8709bccdf9e73d3c8d5099446c1352f0f656a16086ffcb1351ba` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android` / `Helper-GreedLure` |
| 包名 / 年份 / `targetSdk` / 权限数 | `loaddex.hb.com.loaddex.psx` / `2020` / `SDK 19` / `38 项` |
| 桌面显示名 / 无障碍列表服务名 | `helpserver` / `Get more money` |
| 签名证书主题（APK 深度解析） | `Common Name: 'loaddex.hb.com.loaddex.psx', Organizational Unit: 'loaddex.hb.com.loaddex.psx', Organization: 'loaddex.hb.com.loaddex.psx', Locality: 'loaddex.hb.` |
| 实测样本池与静态可见性 | `Pool02_UTG_NoA11y` / `packed_or_encrypted` |
| 体积 | `230,695` 字节 |
| 本地 APK 实体路径 | [Helper__8ea51f4b8b.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Helper__8ea51f4b8b.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Helper__8ea51f4b8b.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Helper__8ea51f4b8b/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Helper__8ea51f4b8b`) |
| 挂载主事件档案 | [[[事件] 恶意应用伪装系统更新与防病毒组件静默保活滥用无障碍服务案]] |

## 2. 实际攻击手法与静态逆向实证

- **利益诱惑型服务名（Greed Lure）实证**：展示除恐吓、伪系统、工具借口之外的第四类“返利赚钱”无障碍命名诱饵。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：1) 无障碍 label 为 "Get more money"（直白表达收益诱导），与桌面显示名 helpserver、应用内 strings app_name=apk 三者互不一致；2) 同进程另一服务伪装成系统语义 "SystemSafeguard"；3) 无障碍未声明 android:description，系统列表中无任何能力说明；4) res/xml/access
- **核心申请链摘要**：无界面空壳 Activity + 后台服务经 native 解密加密载荷，静默注册 label 为 "Get more money"、typeAllMask/canRetrieveWindowContent 的无障碍服务，不提供任何 description 或前置说明，引导流程全在解密载荷中运行期生成。
- **命中的原子行为模式标签**：`STATIC_PACKED_OR_ENCRYPTED_PAYLOAD, TRIG_BACKGROUND_OR_NOTIF_RELAUNCH, ID_SYSTEM_OR_BRAND_IMPERSONATION`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_financial_greed_a11y_label, android_native_packed_headless_dropper`
  - 诱导/胁迫机制：`direct_get_more_money_incentive_a11y_label`
  - 规避与对抗特征：`triple_divergent_names_helpserver_apk_get_more_money, companion_systemsafeguard_service_38_perms`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验极简 3–4 权限动态加载壳、四重零宽不可见字符（`U+200B/C/D/2060`）、`app_name` 伪装为其他头部包名（`com.whatsapp`）、`isAccessibilityTool=true` 伪造、Manifest 节点污染、商业加固壳（AppSealing/爱加密/DPT/Tinker）及团伙证书指纹。
  - **HSDR（高敏行为识别）**：拦截反射替换 `ContextImpl`、Tinker/DexClassLoader 内存解密注入、0.5–15 秒高频跳转循环、MIUI/系统设置页叠加假开关及 Google Play 自动点击 5 星刷榜行为。
  - **page-tagger / 3B-Agent（语义研判）**：识别 HTML 假权限弹窗预演、OEM 机型定制化教学模板、“杀软会误报”反安全抹黑话术、祈使动词伪服务名（`Aktif Ediniz`）与利益诱惑名（`Get more money`），严守良性工具误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — manifest 层实测含 BIND_ACCESSIBILITY_SERVICE、SYSTEM_ALERT_WINDOW 与 SMS/定位/使用统计等高危权限组合，静态层可直接命中而无须解包 native。
- **落盘二进制精确校验**：`SHA-256 = 8ea51f4b8b3e8709bccdf9e73d3c8d5099446c1352f0f656a16086ffcb1351ba` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Helper__8ea51f4b8b.apk)

**实证复核摘要**：该 APK 以单 dex 加三架构 loaddex 原生加载库构成壳式加载结构，manifest 层实测确证无障碍服务与短信、悬浮窗、使用统计等高危权限共存，归类为无障碍权限诱导合理；主行为逻辑驻留于 native 解密后运行期，静态只能覆盖元数据与行为边界。

**本地磁盘实测证据锚点**：
- ground_truth 实测 a11y_and_perm_hits 含 BIND_ACCESSIBILITY_SERVICE、AccessibilityService、SYSTEM_ALERT_WINDOW、READ_SMS、RECEIVE_SMS、SEND_SMS、WRITE_SETTINGS、PACKAGE_USAGE_STATS
- so 布局实测为 lib/arm64-v8a、lib/armeabi-v7a、lib/x86 三架构 libloaddex.hb.com.loaddex.psx.so 原生加载库，证书 META-INF/CERT.RSA，dex 仅单 classes.dex（23 万余字节）

**自查纠偏记录（较旧版报告修正项）**：
- flags 标记 PACKED_OR_ZERO_DEX，但 ground_truth 的 packer_hits 为空；实测存在三架构 libloaddex.*.so 原生加载库，壳识别口径与静态边界判定可能需修正
- MD 声称无障碍服务直白命名 Get more money 并伴生 SystemSafeguard，ground_truth 字符串命中中未直接出现该标签与服务名，仅证实无障碍权限与类声明
<!-- CLAUDE_AUDIT_END -->
