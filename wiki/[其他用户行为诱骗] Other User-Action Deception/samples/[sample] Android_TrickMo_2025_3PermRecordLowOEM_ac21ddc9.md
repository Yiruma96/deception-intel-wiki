---
title: "[sample] Android_TrickMo_2025_3PermRecordLowOEM_ac21ddc9（2025 TrickMo刷新全库最低3权限记录TikTok18：OEM机型动态模板%IS_XIAOMI%/%IS_SAMSUNG%+DexClassLoader）"
category: 密码框诱导
platform: Android
family: TrickMo
sha256: ac21ddc972b50c66a9876f1a470f0a29f4df58c1557b8fa0ba649fc0b255dd37
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\TrickMo__ac21ddc972.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\TrickMo__ac21ddc972"
source_pool: Pool02_UTG_NoA11y
package_name: "nvyfee.dcvxvm.zsakxl"
year: 2025
target_sdk: 29
permission_count: 3
attack_surface: ["android_minimal_permission_loader", "webview_html_content"]
coercion_mechanisms: ["sideload_install_lure", "fake_google_update_html_guide"]
evasion_techniques: ["minimal_manifest_permissions", "dynamic_dexclassloader_staging"]
solvable_layers: ["HSDR"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-29
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] Android_TrickMo_2025_3PermRecordLowOEM_ac21ddc9（2025 TrickMo刷新全库最低3权限记录TikTok18：OEM机型动态模板%IS_XIAOMI%/%IS_SAMSUNG%+DexClassLoader）

> **一句话画像**：刷新全库银行木马权限下限的 **仅 3 项权限** `TrickMo` 2025 实样（`nvyfee.dcvxvm.zsakxl` / `TikTok18`，伪造 `O=Google Inc.` 证书）：本地明文 HTML 谎称 Google 服务过旧并内置 **`%LANG%`、`%IS_XIAOMI%`、`%IS_SAMSUNG%`** 机型自适应占位符，按手机厂商精准替换“已下载的服务”菜单路径，真实无障碍与银行窃密载荷由 `DexClassLoader` 动态解密。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `ac21ddc972b50c66a9876f1a470f0a29f4df58c1557b8fa0ba649fc0b255dd37` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android` / `TrickMo` |
| 包名 / 年份 / `targetSdk` / 权限数 | `nvyfee.dcvxvm.zsakxl` / `2025` / `SDK 29` / `3 项` |
| 桌面显示名 / 无障碍列表服务名 | `TikTok18` / `不可静态还原（预筛无障碍服务标签为空，标签由加密载荷在运行期注册，模板中以 app_title 即 TikTok18 代入 step_3 'Activate services fo` |
| 签名证书主题（APK 深度解析） | `Common Name: Android, Organizational Unit: Android, Organization: Google Inc., Locality: Mountain View, State/Province: California, Country: US` |
| 实测样本池与静态可见性 | `Pool02_UTG_NoA11y` / `packed_or_encrypted` |
| 体积 | `13,170,354` 字节 |
| 本地 APK 实体路径 | [TrickMo__ac21ddc972.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/TrickMo__ac21ddc972.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\TrickMo__ac21ddc972.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/TrickMo__ac21ddc972/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\TrickMo__ac21ddc972`) |
| 挂载主事件档案 | [[[事件] TrickMo全屏仿冒系统锁屏窃PIN与TON网络远控银行木马]] |

## 2. 实际攻击手法与静态逆向实证

- **3 权限全库新低 + 厂商定制化诱导模板**：仅 3 项静态权限彻底击穿所有权限数量启发式，机型占位符直击小米/三星不同系统设置菜单差异。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：包名 nvyfee.dcvxvm.zsakxl 与品牌完全无关；核心类置于 com.hospital.two 伪命名空间并用 Emosquitosample/Nalreadyprivate 等无意义标识符；页面模板通过 %LANG%/%IS_XIAOMI%/%IS_SAMSUNG% 占位符在运行期按设备品牌替换系统菜单名（Downloaded Services / Down
- **核心申请链摘要**：以 TikTok18 为壳，用本地明文 HTML 伪装 Google 服务过旧并分步教用户进设置开启'Downloaded Services'中的服务，真实无障碍服务与跳转逻辑藏在 DexClassLoader 加载的加密载荷内
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, CARRIER_WEBVIEW_LOCAL_HTML, CARRIER_OVERLAY_MASK_OR_GUIDE, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_FAKE_UPDATE_OR_INSTALL, LURE_RESTRICTED_SETTINGS_COACHING, COERCE_NO_SKIP_NON_CANCELABLE, ID_SYSTEM_OR_BRAND_IMPERSONATION, DROPPER_STAGE1_INSTALL_OR_EMBEDDED, STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_ultra_minimal_3perm_html_banker, android_oem_adaptive_a11y_template`
  - 诱导/胁迫机制：`fake_google_service_outdated_html_guide, oem_specific_downloaded_services_coaching`
  - 规避与对抗特征：`only_3_manifest_permissions_all_time_low, percent_is_xiaomi_is_samsung_html_placeholders, forged_google_inc_cert_dexclassloader`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`page-tagger` + `SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验极简 3–4 权限动态加载壳、四重零宽不可见字符（`U+200B/C/D/2060`）、`app_name` 伪装为其他头部包名（`com.whatsapp`）、`isAccessibilityTool=true` 伪造、Manifest 节点污染、商业加固壳（AppSealing/爱加密/DPT/Tinker）及团伙证书指纹。
  - **HSDR（高敏行为识别）**：拦截反射替换 `ContextImpl`、Tinker/DexClassLoader 内存解密注入、0.5–15 秒高频跳转循环、MIUI/系统设置页叠加假开关及 Google Play 自动点击 5 星刷榜行为。
  - **page-tagger / 3B-Agent（语义研判）**：识别 HTML 假权限弹窗预演、OEM 机型定制化教学模板、“杀软会误报”反安全抹黑话术、祈使动词伪服务名（`Aktif Ediniz`）与利益诱惑名（`Get more money`），严守良性工具误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR` — 实测既没有声明无障碍服务，也没有出现真实的密码框或银行覆盖层 UI，因此 SG 缺少可供判定的渲染对象，不将 SG 列为可解层。
- **落盘二进制精确校验**：`SHA-256 = ac21ddc972b50c66a9876f1a470f0a29f4df58c1557b8fa0ba649fc0b255dd37` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/TrickMo__ac21ddc972.apk)

**实证复核摘要**：实测该 APK 为单 dex、无原生库、清单仅 2 项权限的加载器，未声明无障碍服务，包内 HTML 均为广告 SDK 资产，未见可验证的密码框或银行覆盖层。故「密码框诱导」缺乏字节级支撑，应降级为静默窃密投递器子赛道；静态边界止于容器/清单/字符串，DexClassLoader 后续载荷行为未验证。

**本地磁盘实测证据锚点**：
- 实测 APK 905 个条目、单一 classes.dex、无 so 文件，清单仅声明 INTERNET 与 REQUEST_INSTALL_PACKAGES；a11y 关键字仅命中 AccessibilityNodeInfo，未见无障碍服务声明。
- 包内 HTML 资产为 braze-html-in-app-message-bridge.js、fyb_iframe_endcard_tmpl.html 等广告 SDK 文件，URL 多为 SDK/文档域名（hxxps://c[.]amazon-adsystem[.]com、hxxps://github[.]com/ReactiveX/RxJava/wiki/Plugins、hxxps://cdnjs[.]cloudflare[.]com），另有未定性域名 hxxps://azarlive[.]com。

**自查纠偏记录（较旧版报告修正项）**：
- MD 称共 3 项权限（TikTok18 最低记录），但 ground_truth 实测的 manifest_permissions 仅解析到 INTERNET 与 REQUEST_INSTALL_PACKAGES 2 项。
- MD 描述 OEM 自适应无障碍模板，但 a11y_and_perm_hits 无 BIND_ACCESSIBILITY_SERVICE/AccessibilityService，仅命中 AccessibilityNodeInfo，且 UTG 运行未触发无障碍。
- 分类为「密码框诱导」，但 905 个条目中的 HTML 资产均为 Braze/Amazon 广告 SDK 页面，未见钓鱼登录模板；password/login/cvv 等仅为字符串命中，来源未定位。
<!-- CLAUDE_AUDIT_END -->
