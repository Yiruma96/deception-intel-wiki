---
sha256: 169756ed63e87525d19a5ee4821198af82b2dd6721494091b4f1fcbea0e5f68f
family: "Mamont"
package: "com.ambervault.krymora5839"
app_name: "Халва-Совкомбанк (零宽字符混淆)"
track: 密码框诱导
source: MalwareBazaar
first_seen: "2025"
analyzed_at: 2026-12-06
analysis_depth: deep_byte_verified
ui_self_check: "受害者安装应用名逐字符插入零宽空格（U+200B）高仿俄罗斯「Халва-Совкомбанк」银行的 Mamont APK 后，被诱导开启具备截屏与手势能力的无障碍服务及通知使用权，进而遭遇银行登录密码框覆盖与短信/通知验证码截获盗刷。"
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\169756ed63e87525\\\\169756ed63e87525d19a5ee4821198af82b2dd6721494091b4f1fcbea0e5f68f.apk"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\169756ed63e87525d19a5ee4821198af82b2dd6721494091b4f1fcbea0e5f68f.zip"
sample_on_disk: true
platform: Android
source_pool: local_verified_archive
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] BTMobRat与Mamont与Coper实测Unicode品牌混淆样本.md"
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] BTMobRat与Mamont与Coper实测Unicode品牌混淆样本.md"
deception_subtype: mobile_banking_overlay
attack_surface: ["android-overlay-phishing", "accessibility-credential-harvest"]
coercion_mechanisms: ["fake-banking-login-overlay"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [深度样本剖析] Mamont / `com.ambervault.krymora5839`（`169756ed63e8` · 零宽字符逐字插空品牌混淆 × 截屏手势无障碍与通知双监听实证）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[169756ed63e87525d19a5ee4821198af82b2dd6721494091b4f1fcbea0e5f68f.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/169756ed63e87525/169756ed63e87525d19a5ee4821198af82b2dd6721494091b4f1fcbea0e5f68f.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\169756ed63e87525\169756ed63e87525d19a5ee4821198af82b2dd6721494091b4f1fcbea0e5f68f.apk`)
> - 加密归档包：[169756ed63e87525d19a5ee4821198af82b2dd6721494091b4f1fcbea0e5f68f.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/169756ed63e87525d19a5ee4821198af82b2dd6721494091b4f1fcbea0e5f68f.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\169756ed63e87525d19a5ee4821198af82b2dd6721494091b4f1fcbea0e5f68f.zip`，密码 `infected`)

> **§4.4 界面诱骗一句话自检**：受害者从 Telegram 或钓鱼短信侧载安装了在俄罗斯知名银行名 **`Халва-Совкомбанк`** 的每个字母间都插入不可见零宽空格（`U+200B`）的 `Mamont` 银行木马（`com.ambervault.krymora5839`，`targetSdk=34`），在假银行安全校验流程中交出无障碍服务（含 `canTakeScreenshot="true"` 与 `canPerformGestures="true"`）及通知监听权，随后被窃取网银账密与短信 OTP。

## 一、基础身份与 Unicode 零宽字符对抗铁证

| 维度 | 实测逆向提取结果 | 对抗意图 |
| :--- | :--- | :--- |
| **SHA-256** | `169756ed63e87525d19a5ee4821198af82b2dd6721494091b4f1fcbea0e5f68f`（同包名加壳变体 `5c875925204c`，带 `badpack` 标记） | 俄语区最大规模在野移动银行木马家族实测 |
| **包名 / SDK** | `com.ambervault.krymora5839` / `targetSdk=34`（Android 14） | 随机包名 + 高版本 SDK 适配 |
| **零宽字符插空原码** | **`'\u200bХ\u200bа\u200bл\u200bва\u200b-\u200bСо\u200bв\u200bком\u200bб\u200bа\u200bн\u200bк'`**（共插入 **12 个 `U+200B` 零宽空格**！） | 手机桌面与无障碍列表视觉上与正版 `Халва-Совкомбанк` 完全一致，但直接击穿未剥离不可见 `Cf` 字符的品牌关键词黑名单 |
| **双监听特权服务** | ① `AccessibilityService`：`com.ambervault.krymora5839.Tedokudelo`；② `NotificationListenerService`：`com.ambervault.krymora5839.Maquhonofu` | 绕过 Android 13+ 短信权限收紧，双保险截获银行 OTP |
| **资源键全随机混淆** | `res/xml/r_vtrgjeybcowy.xml`；ARSC 字符串键全部重命名为 `r_kumtbzqzamlf` 等 12 位随机串 | 规避基于资源键名（如 `accessibility_service_description`）的静态规则 |

## 二、无障碍 XML 与 DEX 实测 9 项高危交互 API

```xml
<!-- res/xml/r_vtrgjeybcowy.xml -->
<accessibility-service
    android:settingsActivity="com.example.root.myapplication.MainActivity"
    android:accessibilityEventTypes="0x00000860"
    android:accessibilityFeedbackType="0x00000001"
    android:notificationTimeout="100"
    android:accessibilityFlags="0x00000053"
    android:canRetrieveWindowContent="true"
    android:canPerformGestures="true"
    android:canTakeScreenshot="true" />
```
- **亮点实证**：直接启用 Android 11+ 新增的高敏属性 **`android:canTakeScreenshot="true"`**（无障碍截图能力，无需弹 `MediaProjection` 系统录屏确认窗即可直接截取银行密码界面！），同时保留默认模板残留 `settingsActivity="com.example.root.myapplication.MainActivity"`。
- **DEX 实测 9 项 API**：`dispatchGesture`、`performGlobalAction`、`findAccessibilityNodeInfosByViewId`、`findAccessibilityNodeInfosByText`、`getRootInActiveWindow`、`KeyguardManager`、`createScreenCaptureIntent`、`createVirtualDisplay`、`WebView.addJavascriptInterface`。

## 三、端侧检测智能体落地判据

- **零宽字符清洗 + 异常计数强特征（SG + `page-tagger`）**：任何应用名或弹窗标题包含不可见格式控制符（Unicode `Cf` 类，如 `U+200B/200C/200D/FEFF`）且清洗后撞车金融机构品牌（如 `Халва-Совкомбанк`），**单凭此特征即可判定高置信仿冒（正常银行 App 绝不会在自身应用名每个字之间插 `U+200B`）**。
- **重点盯防 `canTakeScreenshot="true"`**：HSDR 应将三方非系统应用声明 `canTakeScreenshot="true"` 并进入金融/锁屏界面列为与 `MediaProjection` 同级的隐私截屏拦截点。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 1,677,900 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 169756ed63e87525d19a5ee4821198af82b2dd6721494091b4f1fcbea0e5f68f` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//169756ed63e87525//169756ed63e87525d19a5ee4821198af82b2dd6721494091b4f1fcbea0e5f68f.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 1,677,900 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, MediaProjection, PACKAGE_USAGE_STATS，归类为 `mobile_banking_overlay`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 1,677,900 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, MediaProjection, PACKAGE_USAGE_STATS, QUERY_ALL_PACKAGES, READ_CONTACTS, READ_SMS。
<!-- CLAUDE_AUDIT_END -->
