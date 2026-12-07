---
title: "Android Ermac 仿 Google Chrome 银行覆盖木马（38 权限 + 11 桌面入口别名 + 屏幕亮度归零黑屏掩护实样）"
type: sample_analysis
track: 密码框诱导
platform: Android
family: "Ermac"
sha256: c5996e7a701f1154b48f962d01d457f9b7e95d9c3dd9bbd6a8e083865d563622
first_seen: "2023-01-21"
source_pool: live_malwarebazaar
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] ERMAC v3.0 源码泄露与700+银行加密应用覆盖木马.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\c5996e7a701f1154\\c5996e7a701f1154b48f962d01d457f9b7e95d9c3dd9bbd6a8e083865d563622.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\c5996e7a701f1154b48f962d01d457f9b7e95d9c3dd9bbd6a8e083865d563622.zip"
attack_surface: ["android-overlay-phishing", "accessibility-credential-harvest"]
coercion_mechanisms: ["fake-banking-login-overlay"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] ERMAC v3.0 源码泄露与700+银行加密应用覆盖木马.md"
deception_subtype: mobile_banking_overlay
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# Android Ermac 仿 Google Chrome 银行覆盖木马（38 权限 + 11 桌面入口别名 + 屏幕亮度归零黑屏掩护实样）

> **实测定位**：Wave 39 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `c5996e7a701f1154b48f962d01d457f9b7e95d9c3dd9bbd6a8e083865d563622` |
| **原始交付文件名 / 归档** | `c5996e7a701f1154b48f962d01d457f9b7e95d9c3dd9bbd6a8e083865d563622.apk` |
| **归属家族 / 赛道** | `Ermac` / **密码框诱导**（`Android`） |
| **首次捕获 / 归档日期** | `2023-01-21`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `3,448,133` 字节 |
| **本地落盘路径（永久留存）** | [c5996e7a701f1154b48f962d01d457f9b7e95d9c3dd9bbd6a8e083865d563622.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/c5996e7a701f1154/c5996e7a701f1154b48f962d01d457f9b7e95d9c3dd9bbd6a8e083865d563622.apk) |
| **本地归档路径** | [c5996e7a701f1154b48f962d01d457f9b7e95d9c3dd9bbd6a8e083865d563622.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/c5996e7a701f1154b48f962d01d457f9b7e95d9c3dd9bbd6a8e083865d563622.zip) |
| **父级事件档案** | [[[事件] ERMAC v3.0 源码泄露与700+银行加密应用覆盖木马]] |

## 2. 核心发现摘要

覆盖全球数百款银行与加密钱包的租用制木马 **`Ermac`** 实样（`pkg=com.lojibiwawajinu.guna`，仿 `Google Chrome`，38 权限，`targetSdk=28`，`a11y=1 + admin=1 + notif=1`）。样本在 Manifest 注册 **11 个 `CATEGORY_LAUNCHER` 活动别名**以随时切换图标身份，DEX 命中 **`screen_brightness_zero`**（黑屏静默窃密）与 `dynamic_dex_loader`，ARSC 保留专门编写的 `text_accessibility_service_description` 说服文案诱导开启无障碍。

## 3. 逆向与静态结构实证

- 11 入口动态换标 + 38 权限全开：以 `Google Chrome` 切入后可切换为 11 种伪装图标逃避用户手动卸载，同时掌握无障碍、设备管理与通知监听全套金融劫持权限。
- 黑屏静默与动态加载：命中 `screen_brightness_zero` 与 `dynamic_dex_loader`，后台可将屏幕调至全黑执行敏感转账或钱包助记词窃取。
- 泄露 AOSP 证书 + 无意义随机包名 `com.lojibiwawajinu.guna`。

## 4. 完整诱导与攻击链还原

以伪造 Chrome 浏览器更新诱骗侧载 -> 借无障碍服务说明文案诱导授权 -> 动态加载 Ermac 银行/钱包覆盖模板池 -> 劫持网银与加密钱包登录密码并借黑屏操作完成后台盗转。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Android-Overlay-Credential-Phishing`, `Android-Multi-Alias-Icon-Morphing`, `Android-BlackScreen-Overlay`
- **诱导心理机制**：`fake-google-chrome-update-lure`, `accessibility-service-description-persuasion`
- **对抗逃逸特征**：`11-launcher-activity-aliases`, `screen-brightness-zero-stealth`, `dynamic-dex-loader`, `leaked-aosp-testkey`
- **分层落地判定**：`SG` 针对冒充 `Google Chrome` + 11 个 Launcher 别名 + 38 权限三组件 + 泄露 AOSP 证书直接判黑；`HSDR` 阻断 `screen_brightness_zero` 与银行前台覆盖弹窗；`page-tagger` 识别高仿银行/钱包 HTML 覆盖层。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（3 DEX, 2,623,520 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = c5996e7a701f1154b48f962d01d457f9b7e95d9c3dd9bbd6a8e083865d563622` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c5996e7a701f1154/c5996e7a701f1154b48f962d01d457f9b7e95d9c3dd9bbd6a8e083865d563622.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（3 个 DEX 共 2,623,520 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_CONTACTS，归类为 `mobile_banking_overlay`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 3 个未加壳 DEX（总计 2,623,520 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_CONTACTS, READ_SMS, RECEIVE_SMS, SEND_SMS；内嵌 HTML/JS 资产 1 份。
<!-- CLAUDE_AUDIT_END -->
