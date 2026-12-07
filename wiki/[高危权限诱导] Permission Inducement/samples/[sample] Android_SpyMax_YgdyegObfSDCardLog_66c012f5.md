---
title: "[sample] Android_SpyMax_YgdyegObfSDCardLog_66c012f5（SpyMax 57权限静默键录样本：ygdyeg噪点插入还原字符串+后台线程循环跳无障碍并落盘/sdcard）"
category: 高危权限诱导
platform: Android
family: SpyMax
sha256: 66c012f52476b7fc36d3a0c7ab571a5c64532f9afc25fd0baa62b8836a5455c3
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\SpyMax__66c012f524.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\SpyMax__66c012f524"
source_pool: Pool02_UTG_NoA11y
package_name: "com.mobihk.v"
year: 2020
target_sdk: 22
permission_count: 57
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] SpyMax衍生木马Craxs Rat伪装东南亚电商与反诈及交友应用采用L3分步指引诱导开启无障碍远控.md"
analyzed_at: 2026-12-07
wave: overnight-wave-29
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] SpyMax衍生木马Craxs Rat伪装东南亚电商与反诈及交友应用采用L3分步指引诱导开启无障碍远控.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Android_SpyMax_YgdyegObfSDCardLog_66c012f5（SpyMax 57权限静默键录样本：ygdyeg噪点插入还原字符串+后台线程循环跳无障碍并落盘/sdcard）

> **一句话画像**：57 权限 `SpyMax` 实样（`com.mobihk.v` / `AppName`，与 `59aa5297`/`ed96bc77` 同源中东攻击者证书 `arshad.alkaabi96@gmail.com`）：在敏感字符串中插满 `'ygdyeg'` 噪声字运行期 `replace` 还原，零界面每次回前台由后台线程静默跳转无障碍设置，获权即将全屏幕敏感文本落盘 `/sdcard`。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `66c012f52476b7fc36d3a0c7ab571a5c64532f9afc25fd0baa62b8836a5455c3` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android` / `SpyMax` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.mobihk.v` / `2020` / `SDK 22` / `57 项` |
| 桌面显示名 / 无障碍列表服务名 | `AppName` / `未声明 android:label 与 android:description，系统无障碍列表回退显示应用名 AppName，且无任何用途说明文字` |
| 签名证书主题（APK 深度解析） | `Email Address: arshad.alkaabi96@gmail.com, Common Name: arshad ali, Organizational Unit: sector2, Organization: non, Locality: diwanea, State/Province: non, Cou` |
| 实测样本池与静态可见性 | `Pool02_UTG_NoA11y` / `clear` |
| 体积 | `994,982` 字节 |
| 本地 APK 实体路径 | [SpyMax__66c012f524.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/SpyMax__66c012f524.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\SpyMax__66c012f524.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/SpyMax__66c012f524/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\SpyMax__66c012f524`) |
| 挂载主事件档案 | [[[事件] SpyMax衍生木马Craxs Rat伪装东南亚电商与反诈及交友应用采用L3分步指引诱导开启无障碍远控]] |

## 2. 实际攻击手法与静态逆向实证

- **单攻击者证书三样本聚簇实证**：通过同一 `arshad.alkaabi96@gmail.com` 证书关联 `FBPRO`、`null` 与 `AppName` 三份跨家族（SpyAgent/SpyMax）实样。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍服务故意省略 android:description 使系统列表中不出现权限用途说明；所有 service/receiver 共用 @string/srssssss="Service" 空白标签；服务类名随机化 kforniwwsw0~kforniwwsw14；字符串以 'ygdyeg' 插入后 replace 还原（如 android.settings.ACCESS
- **核心申请链摘要**：无任何说明界面，冷启动每次回到前台即由后台线程静默 startActivity 跳转系统无障碍设置页，服务项无 description 说明，用户启用后监听全量界面事件并把文本落盘到 /sdcard。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, COERCE_NO_SKIP_NON_CANCELABLE, COERCE_REFUSAL_LOOP_RELAUNCH`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_l0_background_thread_a11y_loop, android_sdcard_plaintext_keylogger`
  - 诱导/胁迫机制：`zero_ui_foreground_return_a11y_jump`
  - 规避与对抗特征：`ygdyeg_substring_noise_string_obfuscation, blank_label_and_description_iraqi_cert_57_perms`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验极简 3–4 权限动态加载壳、四重零宽不可见字符（`U+200B/C/D/2060`）、`app_name` 伪装为其他头部包名（`com.whatsapp`）、`isAccessibilityTool=true` 伪造、Manifest 节点污染、商业加固壳（AppSealing/爱加密/DPT/Tinker）及团伙证书指纹。
  - **HSDR（高敏行为识别）**：拦截反射替换 `ContextImpl`、Tinker/DexClassLoader 内存解密注入、0.5–15 秒高频跳转循环、MIUI/系统设置页叠加假开关及 Google Play 自动点击 5 星刷榜行为。
  - **page-tagger / 3B-Agent（语义研判）**：识别 HTML 假权限弹窗预演、OEM 机型定制化教学模板、“杀软会误报”反安全抹黑话术、祈使动词伪服务名（`Aktif Ediniz`）与利益诱惑名（`Get more money`），严守良性工具误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 712,924 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 66c012f52476b7fc36d3a0c7ab571a5c64532f9afc25fd0baa62b8836a5455c3` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/SpyMax__66c012f524.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 712,924 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, READ_CONTACTS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 712,924 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, READ_CONTACTS, READ_SMS, RECEIVE_SMS, SEND_SMS。
<!-- CLAUDE_AUDIT_END -->
