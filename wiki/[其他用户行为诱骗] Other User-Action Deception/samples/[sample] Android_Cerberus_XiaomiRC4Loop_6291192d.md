---
title: "[sample] Android_Cerberus_XiaomiRC4Loop_6291192d（Cerberus面向小米设备RC4加密WebView样本Google/Update：导出服务1秒死循环重拉+防撤权）"
category: 密码框诱导
platform: Android
family: Cerberus
sha256: 6291192d0c2f6318f9a4f345203b35cfe140be53889f9fefdd8e057a4f02e898
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\cebruser__6291192d0c.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\cebruser__6291192d0c"
source_pool: Pool03_StaticOnly
package_name: "com.dfxsdgr.qvoor"
year: 2020
target_sdk: 29
permission_count: 16
attack_surface: ["android_a11y_service", "webview_sms_stealer"]
coercion_mechanisms: ["remote_webview_update_lure", "permission_retry_loop"]
evasion_techniques: ["rc4_encrypted_strings", "update_service_masquerade"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-29
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] Android_Cerberus_XiaomiRC4Loop_6291192d（Cerberus面向小米设备RC4加密WebView样本Google/Update：导出服务1秒死循环重拉+防撤权）

> **一句话画像**：16 权限 `Cerberus` 小米定向实样（`com.dfxsdgr.qvoor`，桌面名 `Google`、服务名 `Update`）：全部文案经 RC4 加密存放，在小米设备上冷启动即弹远端配置 WebView “更新”页，由导出服务每秒死循环重拉设置直至授权，获权后隐标并拦截撤权操作。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `6291192d0c2f6318f9a4f345203b35cfe140be53889f9fefdd8e057a4f02e898` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android` / `Cerberus` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.dfxsdgr.qvoor` / `2020` / `SDK 29` / `16 项` |
| 桌面显示名 / 无障碍列表服务名 | `Google` / `Update` |
| 签名证书主题（APK 深度解析） | `Common Name: otvkenbqyocml, Organization: pxcyetyqe, Country: US` |
| 实测样本池与静态可见性 | `Pool03_StaticOnly` / `partial_dynamic_or_remote` |
| 体积 | `354,922` 字节 |
| 本地 APK 实体路径 | [cebruser__6291192d0c.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/cebruser__6291192d0c.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\cebruser__6291192d0c.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/cebruser__6291192d0c/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\cebruser__6291192d0c`) |
| 挂载主事件档案 | [[[事件] BlackRock 覆盖337款社交约会与金融应用Android木马]] |

## 2. 实际攻击手法与静态逆向实证

- **全串 RC4 加密 + OEM 专项适配**：验证端侧运行期 `page-tagger` 与 `HSDR` 1 秒跳转频率监控对加密型 WebView 银行木马的决定性作用。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：桌面名冒用 Google，无障碍服务名伪装为系统更新 Update；android:description 完全缺失（系统无障碍列表无任何说明，用户无从判断用途）；包名 com.dfxsdgr.qvoor 与类名均为随机乱序字符串；所有文案字符串 RC4 加密存放；LAUNCHER 组件在获权后被 setComponentEnabledSetting 禁用，使桌面图标消失；
- **核心申请链摘要**：小米设备冷启动即弹出由远端配置生成的 WebView「更新」引导页，经 JS 桥一键跳转系统无障碍设置，并由导出服务每秒死循环重拉设置页直到用户开启名为 Update 的无障碍服务，获权后禁用桌面图标并监听/阻止撤权。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, CARRIER_WEBVIEW_LOCAL_HTML, LURE_FAKE_UPDATE_OR_INSTALL, COERCE_NO_SKIP_NON_CANCELABLE, COERCE_REFUSAL_LOOP_RELAUNCH, ID_SYSTEM_OR_BRAND_IMPERSONATION`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_oem_targeted_webview_a11y_loop, android_banking_overlay_stealer`
  - 诱导/胁迫机制：`xiaomi_remote_webview_update_guide, 1s_exported_service_refusal_loop`
  - 规避与对抗特征：`rc4_encrypted_all_strings_16_perms, google_app_vs_update_service_empty_desc`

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
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 样本全部文案经 RC4 加密存放、urls 与 html_assets 均为空，静态无稳定可提取的家族签名串，SG 层难以直接命中，故不列 SG。
- **落盘二进制精确校验**：`SHA-256 = 6291192d0c2f6318f9a4f345203b35cfe140be53889f9fefdd8e057a4f02e898` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/cebruser__6291192d0c.apk)

**实证复核摘要**：该 APK 为可读未加壳的 Cerberus 系样本：具备无障碍服务、设备管理员、短信收发与联系人读取等完整窃密权限组合，但静态字节中无覆盖层 HTML、无钓鱼 URL，ui_pwd_hits 仅有 cvv/webview 两个通用字符串，不能证明存在真实 UI 密码框。按严苛口径应归为无 UI 密码框的后台窃密/短信盗取分支，而非密码框诱导覆盖层；运行时远端 WebView 更新页与死循环重拉行为在本次静态字节边界内无法核验。

**本地磁盘实测证据锚点**：
- manifest 实测声明 BIND_ACCESSIBILITY_SERVICE、READ_SMS、RECEIVE_SMS、SEND_SMS、READ_CONTACTS 等 22 项权限，a11y_and_perm_hits 命中 AccessibilityService/BIND_ACCESSIBILITY_SERVICE/AccessibilityNodeInfo，具备无障碍滥用与短信窃取能力
- dex_count=1、total_dex_bytes=616484、packer_hits 为空，17 项 APK 条目中仅含 classes.dex，无 so 文件，html_assets 与 urls 均为空，未发现硬编码的假登录页或钓鱼域名

**自查纠偏记录（较旧版报告修正项）**：
- 批次标记 CRED_NO_OVERLAY 与 ui_pwd_hits 命中 cvv/webview 存在张力：字符串仅表明存在 WebView 与卡号相关文案，未证明静置的密码输入覆盖层
- MD 声称 permission_count: 16，而 ground_truth 的 manifest_permissions 实测为 22 项（含 BIND_ACCESSIBILITY_SERVICE/BIND_DEVICE_ADMIN 等绑定型声明），口径不一致
- MD 所述小米定向 1 秒死循环重拉、防撤权等运行时行为无法由静态 ground_truth 验证
<!-- CLAUDE_AUDIT_END -->
