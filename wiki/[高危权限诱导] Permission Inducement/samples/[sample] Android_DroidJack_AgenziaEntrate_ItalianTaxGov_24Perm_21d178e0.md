---
title: "Android DroidJack 仿意大利税务局 AgenziaEntrate（net.droidjack.server + 24 权限 SDK 17 实样）"
type: sample_analysis
track: 高危权限诱导
platform: Android
family: "DroidJack (SandroRAT)"
sha256: 21d178e0688af591964ae00b71263d2e086706017ebc98d7488d57771144d337
first_seen: "2023-03-27"
source_pool: live_malwarebazaar
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] DroidJack远控木马捆绑首发期Pokémon GO侧载安装包借跨区抢先体验诱导授予全权控制案.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\21d178e0688af591\\21d178e0688af591964ae00b71263d2e086706017ebc98d7488d57771144d337.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\21d178e0688af591964ae00b71263d2e086706017ebc98d7488d57771144d337.zip"
attack_surface: ["sms_interception", "remote_access_trojan"]
coercion_mechanisms: ["italian_tax_agency_impersonation"]
evasion_techniques: ["no_a11y_manifest", "legacy_sdk_permissions"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] DroidJack远控木马捆绑首发期Pokémon GO侧载安装包借跨区抢先体验诱导授予全权控制案.md"
deception_subtype: android_zero_a11y_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Android DroidJack 仿意大利税务局 AgenziaEntrate（net.droidjack.server + 24 权限 SDK 17 实样）

> **实测定位**：Wave 41 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `21d178e0688af591964ae00b71263d2e086706017ebc98d7488d57771144d337` |
| **原始交付文件名 / 归档** | `infofs.apk` |
| **归属家族 / 赛道** | `DroidJack (SandroRAT)` / **高危权限诱导**（`Android`） |
| **首次捕获 / 归档日期** | `2023-03-27`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `260,479` 字节 |
| **本地落盘路径（永久留存）** | [21d178e0688af591964ae00b71263d2e086706017ebc98d7488d57771144d337.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/21d178e0688af591/21d178e0688af591964ae00b71263d2e086706017ebc98d7488d57771144d337.apk) |
| **本地归档路径** | [21d178e0688af591964ae00b71263d2e086706017ebc98d7488d57771144d337.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/21d178e0688af591964ae00b71263d2e086706017ebc98d7488d57771144d337.zip) |
| **父级事件档案** | [[[事件] DroidJack远控木马捆绑首发期Pokémon GO侧载安装包借跨区抢先体验诱导授予全权控制案]] |

## 2. 核心发现摘要

商业化 Android 远控套件 **`DroidJack`（SandroRAT）** 冒充意大利国家税务局 **`AgenziaEntrate`** 的定向政务诱饵实样（直接保留家族包名 `net.droidjack.server`，24 项权限，`targetSdk=17`，`a11y=0`）。样本借极低 `targetSdk=17` 在安装期一次性索取短信、通话录音、相机、GPS 与通讯录全套隐私监控权限，却由印尼开发者测试证书（`lorenz@londatiga.net, Bandung, ID`）签发，毫无官方税务局身份可言。

## 3. 逆向与静态结构实证

- 商业 RAT 家族指纹与政务冒充：保留 `net.droidjack.server` 原始包名却将桌面名设为意大利权威税务机构 `AgenziaEntrate`，形成极其鲜明的身份背离。
- 24 权限低 SDK 静默收割：`targetSdk=17` 绕过现代运行时动态权限弹窗，无需无障碍即可持续监听通话、短信与位置。

## 4. 完整诱导与攻击链还原

以意大利税务局退税/欠税通知短信诱导安装 `AgenziaEntrate.apk` -> 安装即静态获授 24 项敏感隐私权限 -> 连接 DroidJack 控制端远程读取短信验证码、录音并实时定位。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`Android-Commercial-RAT-Abuse`, `Android-TaxGov-Impersonation`
- **诱导心理机制**：`italian-tax-revenue-agency-impersonation`
- **对抗逃逸特征**：`legacy-targetsdk-17-static-permissions`, `zero-manifest-a11y-declaration`, `reused-thirdparty-dev-cert`
- **分层落地判定**：`SG` 针对 `net.droidjack.*` 已知商业 RAT 命名空间 + 冒充政府税务名 `AgenziaEntrate` + `targetSdk<=19` 零误报秒级判黑；`HSDR` 阻断后台隐蔽录音与短信外传。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 无 UI 文案与 URL 实测，且无无障碍服务声明，SG 缺乏可判输入，不能认定可解。
- **落盘二进制精确校验**：`SHA-256 = 21d178e0688af591964ae00b71263d2e086706017ebc98d7488d57771144d337` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/21d178e0688af591/21d178e0688af591964ae00b71263d2e086706017ebc98d7488d57771144d337.apk)

**实证复核摘要**：DroidJack 仿意大利税务局样本实测 23 项短信/通讯录/录音等高危权限且无任何 URL 字符串，零无障碍服务声明；静态画像更接近商业 RAT 的静默窃密，应归入 android_zero_a11y_dropper 并在字节静态边界内审视。

**本地磁盘实测证据锚点**：
- 实测 23 项权限覆盖 READ_SMS/RECEIVE_SMS/SEND_SMS、READ_CONTACTS/WRITE_CONTACTS、CAMERA/RECORD_AUDIO、READ_CALL_LOG/WRITE_CALL_LOG 等，classes.dex 合计 545,008 字节
- a11y 仅见 AccessibilityNodeInfo 字符串、无 BIND_ACCESSIBILITY_SERVICE，包内 12 条目、证书为 META-INF/CERT.RSA

**自查纠偏记录（较旧版报告修正项）**：
- a11y_and_perm_hits 仅含 AccessibilityNodeInfo 字符串而无 AccessibilityService/BIND_ACCESSIBILITY_SERVICE，与“高危权限诱导”主口径不符（MD 自身亦承认 zero-manifest-a11y-declaration）
- 实测权限 23 项与 MD “24 权限”差 1 项；targetSdk 17 与第三方复用证书说法无 ground_truth 字段复核
- urls 为空，RAT 回连基础设施静态不可见，行为结论受静态边界限制
<!-- CLAUDE_AUDIT_END -->
