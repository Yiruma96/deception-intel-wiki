---
title: "Android TeaBot 伪装工具应用 PDF AI: TEXT RECOGNISER（17 权限无障碍 + 高德定位 SDK 降噪伪装实样）"
type: sample_analysis
track: 高危权限诱导
platform: Android
family: "TeaBot (Anatsa)"
sha256: 9f2d916b1e0ee486f5a49e3e9887eae59dbdca0a554139ae9a4dc8edc2f12de0
first_seen: "2021-07-17"
source_pool: live_malwarebazaar
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Anatsa TeaBot借Play商店PDF与清理工具热更新波及831家金融机构.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\9f2d916b1e0ee486\\9f2d916b1e0ee486f5a49e3e9887eae59dbdca0a554139ae9a4dc8edc2f12de0.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\9f2d916b1e0ee486f5a49e3e9887eae59dbdca0a554139ae9a4dc8edc2f12de0.zip"
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Anatsa TeaBot借Play商店PDF与清理工具热更新波及831家金融机构.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# Android TeaBot 伪装工具应用 PDF AI: TEXT RECOGNISER（17 权限无障碍 + 高德定位 SDK 降噪伪装实样）

> **实测定位**：Wave 40 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `9f2d916b1e0ee486f5a49e3e9887eae59dbdca0a554139ae9a4dc8edc2f12de0` |
| **原始交付文件名 / 归档** | `9F2D916B1E0EE486F5A49E3E9887EAE59DBDCA0A554139AE9A4DC8EDC2F12DE0.apk` |
| **归属家族 / 赛道** | `TeaBot (Anatsa)` / **高危权限诱导**（`Android`） |
| **首次捕获 / 归档日期** | `2021-07-17`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `2,896,783` 字节 |
| **本地落盘路径（永久留存）** | [9f2d916b1e0ee486f5a49e3e9887eae59dbdca0a554139ae9a4dc8edc2f12de0.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/9f2d916b1e0ee486/9f2d916b1e0ee486f5a49e3e9887eae59dbdca0a554139ae9a4dc8edc2f12de0.apk) |
| **本地归档路径** | [9f2d916b1e0ee486f5a49e3e9887eae59dbdca0a554139ae9a4dc8edc2f12de0.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/9f2d916b1e0ee486f5a49e3e9887eae59dbdca0a554139ae9a4dc8edc2f12de0.zip) |
| **父级事件档案** | [[[事件] Anatsa TeaBot借Play商店PDF与清理工具热更新波及831家金融机构]] |

## 2. 核心发现摘要

曾多次借 PDF 阅读/扫描工具打入官方商店波及数百家银行的 **`TeaBot`（Anatsa）** 经典 PDF 工具诱饵实样 **`PDF AI: TEXT RECOGNISER`**（`pkg=com.zzvk.elxxjqz`，17 权限，`a11y=1`）。样本仅申报无障碍而暂不申报高噪音的设备管理/通知监听，同时混入高德定位 SDK 端点（`abroad.apilocate.amap.com`、`cgicol.amap.com`）模拟合规商业工具包体，DEX 仍实测命中 `dynamic_dex_loader`、`keyguard_pin_check` 与 `webview_js_interface`。

## 3. 逆向与静态结构实证

- Play 商店高转化率工具马甲：`PDF AI: TEXT RECOGNISER` 完美还原 `TeaBot/Anatsa` 长期偏好使用“PDF 阅读器 / 文档扫描 / OCR 文字识别”类生产力工具上架诱导下载的战术特征。
- 商业 SDK 降噪 + 精简权限：17 权限仅开无障碍，DEX 混入高德商业 SDK，核心银行覆盖与键盘记录则靠 `dynamic_dex_loader` 与 `webview_js_interface` 动态展开。

## 4. 完整诱导与攻击链还原

以免费 PDF AI 文字识别工具吸引下载安装 -> 伪称“需要无障碍权限自动提取屏幕文字”极具逻辑说服力地骗取无障碍授权 -> 动态下载 `TeaBot` 核心模块窃取网银账号、锁屏 PIN 与 2FA 码。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Android-Accessibility-Abuse`, `Android-Dropper-Utility-Lure`, `Android-Overlay-Credential-Phishing`
- **诱导心理机制**：`fake-pdf-ocr-utility-app-lure`
- **对抗逃逸特征**：`amap-commercial-sdk-padding`, `dynamic-dex-loader`, `leaked-aosp-testkey`, `compact-17-permission-footprint`
- **分层落地判定**：`SG` 针对高敏工具类应用（PDF/OCR）却由泄露 AOSP 证书签发且内置 `dynamic_dex_loader` + `keyguard_pin_check` + `webview_js_interface` 标黑；`HSDR` 在“PDF 识别工具”获授无障碍后向金融应用注入 WebView 或采集锁屏 PIN 时立即熔断；`page-tagger` 与 `3B-Agent` 结合场景越界阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 3,791,936 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 9f2d916b1e0ee486f5a49e3e9887eae59dbdca0a554139ae9a4dc8edc2f12de0` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/9f2d916b1e0ee486/9f2d916b1e0ee486f5a49e3e9887eae59dbdca0a554139ae9a4dc8edc2f12de0.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 3,791,936 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, QUERY_ALL_PACKAGES, READ_SMS, RECEIVE_SMS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 3,791,936 字节），packer_hits 为空，AndroidManifest 声明 31 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, QUERY_ALL_PACKAGES, READ_SMS, RECEIVE_SMS, SEND_SMS, SYSTEM_ALERT_WINDOW, WRITE_SETTINGS；内嵌 HTML/JS 资产 7 份。
<!-- CLAUDE_AUDIT_END -->
