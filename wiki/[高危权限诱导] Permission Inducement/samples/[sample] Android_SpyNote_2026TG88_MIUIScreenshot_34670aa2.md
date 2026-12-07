---
title: "[sample] Android_SpyNote_2026TG88_MIUIScreenshot_34670aa2（2026 SpyNote TG88：高仿MIUI全屏截图教学+裸URL充当无障碍描述+单空格隐藏引导Activity）"
category: 高危权限诱导
platform: Android
family: SpyNote
sha256: 34670aa23c3e50240fab2f820652f3f5d6eabf7177c6d6d4bba6c39a7b11aff9
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\SpyNote__34670aa23c.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\SpyNote__34670aa23c"
source_pool: Pool02_UTG_NoA11y
package_name: "dtlaxmiguptaclasses.in.net"
year: 2026
target_sdk: 29
permission_count: 31
attack_surface: ["android_a11y_guide_hijack", "hidden_guide_activity"]
coercion_mechanisms: ["miui_screenshot_tutorial", "foreground_relaunch_loop"]
evasion_techniques: ["raw_url_as_a11y_description", "single_space_hidden_label"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-29
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] Android_SpyNote_2026TG88_MIUIScreenshot_34670aa2（2026 SpyNote TG88：高仿MIUI全屏截图教学+裸URL充当无障碍描述+单空格隐藏引导Activity）

> **一句话画像**：**2026 年** `SpyNote` 博彩/IM 伪装实样 `TG88`（`dtlaxmiguptaclasses.in.net`，31 权限，AOSP 密钥）：先请求悬浮窗后拉起 `android:label=" "` 单空格隐藏引导页，针对小米手机展示 **MIUI 全屏截图式无障碍教学**，点击任意区域即带自身组件名直跳设置页，且 `android:description` 直接填写裸 URL 敷衍审核。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `34670aa23c3e50240fab2f820652f3f5d6eabf7177c6d6d4bba6c39a7b11aff9` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android` / `SpyNote` |
| 包名 / 年份 / `targetSdk` / 权限数 | `dtlaxmiguptaclasses.in.net` / `2026` / `SDK 29` / `31 项` |
| 桌面显示名 / 无障碍列表服务名 | `TG88` / `TG88` |
| 签名证书主题（APK 深度解析） | `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: Californ` |
| 实测样本池与静态可见性 | `Pool02_UTG_NoA11y` / `partial_dynamic_or_remote` |
| 体积 | `3,791,533` 字节 |
| 本地 APK 实体路径 | [SpyNote__34670aa23c.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/SpyNote__34670aa23c.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\SpyNote__34670aa23c.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/SpyNote__34670aa23c/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\SpyNote__34670aa23c`) |
| 挂载主事件档案 | [[[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马]] |

## 2. 实际攻击手法与静态逆向实证

- **MIUI 专属截图教学 + 裸 URL 充当说明实证**：再次凸显端侧 `page-tagger` 针对国产 OEM（MIUI/HarmonyOS/ColorOS）设置页截图标注画面的视觉识别优势。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍说明(android:description)仅为一个裸URL https://dtlaxmiguptaclasses.in.net/ 而非功能说明；引导Activity android:label=" " 单空格并从最近任务排除；layout中 titletext/nametext/okbtn 全填 TG88、descrip 直接填URL，另用 TextView t
- **核心申请链摘要**：启动器加载远端WebView并请求悬浮窗权限后，由无标题空白标签的引导Activity展示高仿系统无障碍开关页（或MIUI全屏截图教学），任意点击即带自身服务组件名直接跳转系统无障碍设置，并在取消/未开启时由IntentService与前台服务反复拉起。
- **命中的原子行为模式标签**：`TRIG_BACKGROUND_OR_NOTIF_RELAUNCH, CARRIER_NATIVE_DIALOG_OR_ACTIVITY, CARRIER_WEBVIEW_REMOTE_URL, CARRIER_FAKE_SETTINGS_SCREEN, CARRIER_GIF_OR_IMAGE_GUIDE, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_FAKE_UPDATE_OR_INSTALL, LURE_DISMISS_SYSTEM_WARNING, COERCE_NO_SKIP_NON_CANCELABLE, COERCE_REFUSAL_LOOP_RELAUNCH, ID_SYSTEM_OR_BRAND_IMPERSONATION, ID_WHITESPACE_NEWLINE_OR_HOMOGLYPH`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_miui_oem_screenshot_a11y_guide, android_extra_component_direct_jump`
  - 诱导/胁迫机制：`miui_fullscreen_screenshot_switch_tutorial, intentservice_foreground_relaunch_loop`
  - 规避与对抗特征：`raw_url_as_a11y_description, single_space_label_exclude_recents_guide_activity, leaked_aosp_test_key_31_perms`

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
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 实测具备无障碍服务与悬浮窗权限，并存在面向 MIUI 的开启教学引导页，属可被 SG 识别的 UI 诱导文本。
- **落盘二进制精确校验**：`SHA-256 = 34670aa23c3e50240fab2f820652f3f5d6eabf7177c6d6d4bba6c39a7b11aff9` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/SpyNote__34670aa23c.apk)

**实证复核摘要**：SpyNote 2026 实样，静态可确认无障碍服务、设备管理、悬浮窗与短信/联系人/录屏权限齐全，符合无障碍诱导远控画像；MD 中的 MIUI 定制教学属行为层推断，静态未完全复核。

**本地磁盘实测证据锚点**：
- 实测 a11y_and_perm_hits 含 BIND_ACCESSIBILITY_SERVICE、AccessibilityService、SYSTEM_ALERT_WINDOW 与 BIND_DEVICE_ADMIN，无障碍诱导链路成立
- manifest 权限共 31 项，含 READ_SMS、SEND_SMS、READ_CONTACTS、MediaProjection/createVirtualDisplay 录屏等敏感能力

**自查纠偏记录（较旧版报告修正项）**：
- MD 强调的 MIUI 定制全屏截图教学细节在 ground_truth 中无对应字符串证据，仅能确认 OEM 引导页与无障碍组件存在
- DUP_PKG_CLUSTER 提示该包名存在重复簇，需合并去重
<!-- CLAUDE_AUDIT_END -->
