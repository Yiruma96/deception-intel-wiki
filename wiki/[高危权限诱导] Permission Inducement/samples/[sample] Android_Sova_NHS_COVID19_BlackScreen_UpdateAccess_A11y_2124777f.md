---
title: "Android Sova 仿英国国家医疗服务 NHS COVID-19（黑屏调暗 + Update app accesses 无障碍诱导实样）"
type: sample_analysis
track: 高危权限诱导
platform: Android
family: "Sova"
sha256: 2124777f710199d4051c9d67185dc4dbb55252d65b57642222eee444c5c06d88
first_seen: "2021-11-09"
source_pool: live_malwarebazaar
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] 假冒新冠追踪应用CORONA TAKIP以应用激活批准伪装无障碍并四步教唆关闭Play Protect.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\2124777f710199d4\\2124777f710199d4051c9d67185dc4dbb55252d65b57642222eee444c5c06d88.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\2124777f710199d4051c9d67185dc4dbb55252d65b57642222eee444c5c06d88.zip"
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] 假冒新冠追踪应用CORONA TAKIP以应用激活批准伪装无障碍并四步教唆关闭Play Protect.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# Android Sova 仿英国国家医疗服务 NHS COVID-19（黑屏调暗 + Update app accesses 无障碍诱导实样）

> **实测定位**：Wave 39 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `2124777f710199d4051c9d67185dc4dbb55252d65b57642222eee444c5c06d88` |
| **原始交付文件名 / 归档** | `2124777F710199D4051C9D67185DC4DBB55252D65B57642222EEE444C5C06D88.apk` |
| **归属家族 / 赛道** | `Sova` / **高危权限诱导**（`Android`） |
| **首次捕获 / 归档日期** | `2021-11-09`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `5,511,659` 字节 |
| **本地落盘路径（永久留存）** | [2124777f710199d4051c9d67185dc4dbb55252d65b57642222eee444c5c06d88.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/2124777f710199d4/2124777f710199d4051c9d67185dc4dbb55252d65b57642222eee444c5c06d88.apk) |
| **本地归档路径** | [2124777f710199d4051c9d67185dc4dbb55252d65b57642222eee444c5c06d88.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/2124777f710199d4051c9d67185dc4dbb55252d65b57642222eee444c5c06d88.zip) |
| **父级事件档案** | [[[事件] 假冒新冠追踪应用CORONA TAKIP以应用激活批准伪装无障碍并四步教唆关闭Play Protect]] |

## 2. 核心发现摘要

银行与 Cookie 窃密木马 **`Sova`** 借英国公共卫生权威仿冒 **`NHS COVID-19`** 的典型实样（`pkg=com.cngegvutkpq.fixfsdf.hdn`，21 权限，`a11y=1 + notif=1`）。ARSC 完整提取出其温和且极具迷惑性的授权话术 `Update app accesses` / `Enable access for "NHS COVID-19"`，且 DEX 实测命中 **`screen_brightness_zero`**（将手机屏幕亮度拉低至全黑以掩护后台自动操作）、`keyguard_pin_check`、`webview_js_interface` 与 `dynamic_dex_loader`。

## 3. 逆向与静态结构实证

- 公共卫生权威强社工：ARSC `accessibility_service_label = NHS COVID-19`、`enable_accessibility_title = Update app accesses`、`enable_accessibility_message = Enable access for "NHS COVID-19"`，把高危无障碍开关包装为“更新健康码应用权限”。
- 黑屏静默掩护原语：DEX 命中 `screen_brightness_zero` + `webview_js_interface` + `keyguard_pin_check`，获权后可调暗屏幕伪装息屏状态，后台操作网银或借 WebView 注入抓取会话 Cookie。
- 泄露 AOSP 证书与随机三段包名 `com.cngegvutkpq.fixfsdf.hdn` 彻底暴露伪冒身份。

## 4. 完整诱导与攻击链还原

以英国 NHS 防疫通行证更新诱骗侧载 -> 借 `Update app accesses` 诱导开启名为 `NHS COVID-19` 的无障碍服务与通知权限 -> 后台调黑屏幕实施 Cookie/网银凭据与 2FA 码窃取。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Android-Accessibility-Abuse`, `Android-PublicHealth-Impersonation`, `Android-BlackScreen-Overlay`
- **诱导心理机制**：`uk-nhs-covid19-authority-lure`, `update-app-accesses-a11y-prompt`
- **对抗逃逸特征**：`screen-brightness-zero-stealth`, `leaked-aosp-testkey`, `dynamic-dex-loader`, `webview-js-interface`
- **分层落地判定**：`SG` 针对政府/公卫品牌词（`NHS COVID-19`）与随机包名 + 泄露 AOSP 证书 + 无障碍声明直接判黑；`HSDR` 在非系统电源管理应用调用 `screen_brightness_zero` 并同时激活无障碍操作时触发熔断；`page-tagger` 识别 `Update app accesses` 权限引导页。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 7,266,688 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 2124777f710199d4051c9d67185dc4dbb55252d65b57642222eee444c5c06d88` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/2124777f710199d4/2124777f710199d4051c9d67185dc4dbb55252d65b57642222eee444c5c06d88.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 7,266,688 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, READ_CONTACTS, READ_SMS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 7,266,688 字节），packer_hits 为空，AndroidManifest 声明 26 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, READ_CONTACTS, READ_SMS, RECEIVE_SMS, SEND_SMS, SYSTEM_ALERT_WINDOW；内嵌 HTML/JS 资产 8 份。
<!-- CLAUDE_AUDIT_END -->
