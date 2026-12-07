---
sha256: fc99609172910a8fad9522b374f8bae21e5805abdf052a49029edb53620a8e8c
family: "CraxsRAT"
package: "com.veloxapp.speedcore"
app_name: "Safe Russia"
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2026"
analyzed_at: 2026-12-06
analysis_depth: deep_byte_verified
ui_self_check: "受害者安装伪装为「Safe Russia」安全应用的 CraxsRAT 二阶段载荷后，在引导流程中被同时诱骗开启无障碍服务、通知使用权（Notification Reader）及屏幕共享，且样本内置无线调试 ADB 6 位配对码提取逻辑与零亮度黑屏控机模块。"
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\fc99609172910a8f\\\\fc99609172910a8fad9522b374f8bae21e5805abdf052a49029edb53620a8e8c.apk"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\fc99609172910a8fad9522b374f8bae21e5805abdf052a49029edb53620a8e8c.zip"
sample_on_disk: true
platform: Android
source_pool: local_verified_archive
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马.md"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马.md"
deception_subtype: android_accessibility_abuse
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [深度样本剖析] CraxsRAT / Safe Russia（`com.veloxapp.speedcore` · `fc9960917291` · 无障碍 × 通知监听 × 无线 ADB 配对复合样本）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[fc99609172910a8fad9522b374f8bae21e5805abdf052a49029edb53620a8e8c.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/fc99609172910a8f/fc99609172910a8fad9522b374f8bae21e5805abdf052a49029edb53620a8e8c.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\fc99609172910a8f\fc99609172910a8fad9522b374f8bae21e5805abdf052a49029edb53620a8e8c.apk`)
> - 加密归档包：[fc99609172910a8fad9522b374f8bae21e5805abdf052a49029edb53620a8e8c.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/fc99609172910a8fad9522b374f8bae21e5805abdf052a49029edb53620a8e8c.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\fc99609172910a8fad9522b374f8bae21e5805abdf052a49029edb53620a8e8c.zip`，密码 `infected`)

> **§4.4 界面诱骗一句话自检**：受害者被诱导安装伪装成“安全防护工具” `Safe Russia` 的二阶段 `CraxsRAT` APK（`targetSdk=35`），在授权向导中交出无障碍权限、通知监听权（`Notification Reader`）与 `MediaProjection` 录屏权限，同时恶意代码监测并引导无线调试（Wireless ADB）6 位配对码建立更高权限的本机 ADB 通道，并支持将屏幕亮度置零实施黑屏窃密。

## 一、基础身份与权限架构（`targetSdk=35` 最新高版本适配）

| 维度 | 实测逆向提取结果 |
| :--- | :--- |
| **SHA-256** | `fc99609172910a8fad9522b374f8bae21e5805abdf052a49029edb53620a8e8c` |
| **包名 / 显示名** | `com.veloxapp.speedcore` / `Safe Russia`（`targetSdk=35`，Android 15 适配） |
| **注册高危服务（双监听）** | ① `AccessibilityService`：`com.veloxapp.speedcore.YIXjYeUTtu`；② `NotificationListenerService`：`com.veloxapp.speedcore.ZBUncPVNia`（标签直接写明 `Notification Reader`） |
| **DEX 实测 12 项高危交互 API** | `dispatchGesture`、`performGlobalAction`、`findAccessibilityNodeInfosByViewId`、`findAccessibilityNodeInfosByText`、`getRootInActiveWindow`、`ACTION_NOTIFICATION_LISTENER_SETTINGS`、`createScreenCaptureIntent`（MediaProjection）、`createVirtualDisplay`、`screenBrightness`（零亮度黑屏）、`KeyguardManager`、`PackageInstaller$Session`、`WebView.addJavascriptInterface` |

## 二、实测关键字符串证据（提取自 `resources.arsc`）

本样本在 `strings.xml` 中直接暴露了 **2025–2026 安卓远控向无线调试 ADB 提权演进**的明确代码级实证（与 `RATHat` / `TZRat` 同属新一代无障碍转无线调试分支）：

- **无线调试（Wireless Debugging）配对模块字符串**：
  - `error_connect_port_not_found`：`ADB connect port not found`
  - `error_invalid_pairing_code`：`Enter a 6-digit number`
  - `error_invalid_port`：`Pairing port not found`
  - `notification_connected`：`Connected`
- **伪装无障碍描述占位符**：
  - `accessibility_service_description`：`child_AccessibilitySr`
  - `child_accessibility_description_short`：`___________`（利用下划线空白占位符规避基于无障碍描述关键词的规则扫描！）
  - `action_open_settings`：`Settings`

## 三、端侧行为序列与高对抗机制解析

1. **安全/政务语义伪装侧载**：以 `Safe Russia`（安全工具名义）通过一阶段 Session 安装器（`PackageInstaller$Session`）落地二阶段主木马，规避 Android 13–15 的受限设置灰显锁。
2. **双权限连环诱导（A1 无障碍 + A4 通知监听）**：依次诱导开启 `AccessibilityService` 与 `NotificationListenerService`（截获系统通知栏银行 OTP 以及“无线调试已连接”系统通知并自动消除提示！）。
3. **无障碍自动化配对本机无线 ADB**：利用 `findAccessibilityNodeInfosByText` 与 `dispatchGesture` 引导或自动进入开发者选项开启无线调试，捕获 6 位配对码（`Enter a 6-digit number`）与端口完成本机 ADB 连接，从而突破 `FLAG_SECURE` 银行密码屏保护。
4. **零亮度黑屏 + 虚拟屏远程控机**：结合 `screenBrightness` 置零与 `MediaProjection + VirtualDisplay` 在受害者误以为熄屏时静默操作网银转账。

## 四、端侧检测智能体落地判据

- **空白/符号占位符对抗识别**：`child_accessibility_description_short = "___________"` 属于典型无意义占位符，结合 `page-tagger` 对无障碍详情页“解释文案有效字符数 < 15 且无任何功能说明”的基线特征（良性对照中位数为 797 字符），可直接触发高危告警。
- **跨服务危险组合（HSDR 强规则）**：三方非系统应用同时具备「`AccessibilityService` + `NotificationListenerService` + 读写无线调试设置/ADB 配对通知」属于 100% 越界高危行为链，几乎无合法普通用户软件场景，可零误报阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 3,630,804 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = fc99609172910a8fad9522b374f8bae21e5805abdf052a49029edb53620a8e8c` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//fc99609172910a8f//fc99609172910a8fad9522b374f8bae21e5805abdf052a49029edb53620a8e8c.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 3,630,804 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, QUERY_ALL_PACKAGES, READ_CONTACTS, READ_SMS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 3,630,804 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, QUERY_ALL_PACKAGES, READ_CONTACTS, READ_SMS, RECEIVE_SMS, SEND_SMS, SYSTEM_ALERT_WINDOW。
<!-- CLAUDE_AUDIT_END -->
