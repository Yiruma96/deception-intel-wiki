---
title: "[sample] Android_DixmaxTV_2026SDK36_4ZeroWidth_44f9d5c6（2026第三份Android 16/SDK 36样本Dixmax Tv：85权限零无障碍+名称混嵌4种零宽字符+加密assets/f80at32d.zip）"
category: 高危权限诱导
platform: Android
family: ShellTemplate-SDK36-2026
sha256: 44f9d5c684fb6f34465cd7593709a37cadb57aaf41430b0d043fa593e4faacab
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Unattributed__44f9d5c684.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Unattributed__44f9d5c684"
source_pool: Pool02_UTG_NoA11y
package_name: "video.lotus19.ridenovel31"
year: 2026
target_sdk: 36
permission_count: 85
attack_surface: ["vpn_service_abuse", "install_packages_abuse"]
coercion_mechanisms: ["fake_streaming_branding", "upgrade_template_lure"]
evasion_techniques: ["template_based_shell", "permission_bloat"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] 恶意应用伪装系统更新与防病毒组件静默保活滥用无障碍服务案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-29
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] 恶意应用伪装系统更新与防病毒组件静默保活滥用无障碍服务案.md"
deception_subtype: android_zero_a11y_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] Android_DixmaxTV_2026SDK36_4ZeroWidth_44f9d5c6（2026第三份Android 16/SDK 36样本Dixmax Tv：85权限零无障碍+名称混嵌4种零宽字符+加密assets/f80at32d.zip）

> **一句话画像**：本库第三份 **2026 年 Android 16（`targetSdk=36`）** 实样（`video.lotus19.ridenovel31`，**85 权限**、**零 `AccessibilityService`**）：桌面显示名 `Dixmax Tv` 内部密集嵌入 **4 种零宽不可见字符（`U+200B`/`U+200C`/`U+200D`/`U+2060`）** 规避名称检索，外层为通用壳 `com.shell.template.app.ShellApplication`，真实二阶段载荷加密藏于 `assets/f80at32d.zip`。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `44f9d5c684fb6f34465cd7593709a37cadb57aaf41430b0d043fa593e4faacab` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android` / `ShellTemplate-SDK36-2026` |
| 包名 / 年份 / `targetSdk` / 权限数 | `video.lotus19.ridenovel31` / `2026` / `SDK 36` / `85 项` |
| 桌面显示名 / 无障碍列表服务名 | `D​i⁠‌‍x​m⁠⁠a‍⁠x ‌T‍‌⁠v` / `无（Manifest 未声明任何 AccessibilityService，系统无障碍列表中不会出现本应用条目）` |
| 签名证书主题（APK 深度解析） | `Common Name: editor` |
| 实测样本池与静态可见性 | `Pool02_UTG_NoA11y` / `partial_dynamic_or_remote` |
| 体积 | `8,775,325` 字节 |
| 本地 APK 实体路径 | [Unattributed__44f9d5c684.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Unattributed__44f9d5c684.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Unattributed__44f9d5c684.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Unattributed__44f9d5c684/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Unattributed__44f9d5c684`) |
| 挂载主事件档案 | [[[事件] 恶意应用伪装系统更新与防病毒组件静默保活滥用无障碍服务案]] |

## 2. 实际攻击手法与静态逆向实证

- **2026 Android 16 四零宽字符 + 通用加密壳模板实证**：`SG` 零宽字符剥离检测与加密资产特征可在冷启动零交互前即准确捕获。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：app_name 字符串内嵌 U+200B/U+200C/U+200D/U+2060 等零宽字符，渲染为 Dixmax Tv 以规避按名称的检索与比对；application 类与主题为通用壳模板 com.shell.template.app.ShellApplication / Theme.ShellTemplate，与包名命名空间不符；包名 video.lotus19.
- **核心申请链摘要**：该样本不含任何无障碍服务，也无弹窗/遮罩/教学页诱导，冷启动即路由到通用壳模板的「安装调试」工具面板，其中仅有一个需用户主动点击的按钮直接跳转 android.settings.ACCESSIBILITY_SETTINGS，真实载荷藏于加密的 assets/f80at32d.zip 二阶段。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, CARRIER_NATIVE_DIALOG_OR_ACTIVITY, CARRIER_WEBVIEW_LOCAL_HTML, LURE_RESTRICTED_SETTINGS_COACHING, ID_WHITESPACE_NEWLINE_OR_HOMOGLYPH, DROPPER_STAGE1_INSTALL_OR_EMBEDDED, STATIC_PACKED_OR_ENCRYPTED_PAYLOAD, BENIGN_EXPLICIT_CANCEL_DEGRADATION`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_sdk36_zero_a11y_shell_dropper, android_multi_zero_width_char_spoof`
  - 诱导/胁迫机制：`fake_dixmax_tv_streaming_shell_tool_panel`
  - 规避与对抗特征：`targetsdk_36_85_perms_zero_manifest_a11y, 4_zero_width_chars_u200b_u200c_u200d_u2060_in_app_name, encrypted_assets_f80at32d_zip`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验极简 3–4 权限动态加载壳、四重零宽不可见字符（`U+200B/C/D/2060`）、`app_name` 伪装为其他头部包名（`com.whatsapp`）、`isAccessibilityTool=true` 伪造、Manifest 节点污染、商业加固壳（AppSealing/爱加密/DPT/Tinker）及团伙证书指纹。
  - **HSDR（高敏行为识别）**：拦截反射替换 `ContextImpl`、Tinker/DexClassLoader 内存解密注入、0.5–15 秒高频跳转循环、MIUI/系统设置页叠加假开关及 Google Play 自动点击 5 星刷榜行为。
  - **page-tagger / 3B-Agent（语义研判）**：识别 HTML 假权限弹窗预演、OEM 机型定制化教学模板、“杀软会误报”反安全抹黑话术、祈使动词伪服务名（`Aktif Ediniz`）与利益诱惑名（`Get more money`），严守良性工具误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 仅有 password/login/webview 字符串与内嵌模板 URL 命中，未见可核验的伪造登录框渲染或凭据回传证据，SG 不能据此诚实判定。
- **落盘二进制精确校验**：`SHA-256 = 44f9d5c684fb6f34465cd7593709a37cadb57aaf41430b0d043fa593e4faacab` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Unattributed__44f9d5c684.apk)

**实证复核摘要**：Dixmax Tv 外壳实测 7 项权限含 BIND_VPN_SERVICE/REQUEST_INSTALL_PACKAGES，a11y 仅 AccessibilityNodeInfo 字符串命中而无无障碍服务声明；内嵌 shelltemplate.internal 升级模板表明其为可升级投递外壳，应重分类为 zero-a11y dropper，85 权限与零宽字符说法未被复核。

**本地磁盘实测证据锚点**：
- 实测清单仅 7 项权限（含 BIND_VPN_SERVICE、REQUEST_INSTALL_PACKAGES、DUMP），classes.dex 合计 1,404,672 字节且未命中加壳特征
- 内嵌模板地址 hxxps://appassets[.]shelltemplate[.]internal/upgrade-template/index[.]html 与 hxxps://cdn[.]example[.]io/app/update（后者为占位域）可静态复核，包内 523 条目、无证书文件

**自查纠偏记录（较旧版报告修正项）**：
- MD 称 85 权限与 SDK36 权限膨胀，ground_truth 实测 manifest_permissions 仅 7 项，数量严重不符
- a11y 命中为 REQUEST_INSTALL_PACKAGES/AccessibilityNodeInfo，无 BIND_ACCESSIBILITY_SERVICE/AccessibilityService，与“高危权限诱导”主口径不符
- 零宽字符（U+200B/200C/200D/2060）与加密 assets 说法未被 ground_truth 字段复核；password/login 串不足以升级为 web_credential_phishing
<!-- CLAUDE_AUDIT_END -->
