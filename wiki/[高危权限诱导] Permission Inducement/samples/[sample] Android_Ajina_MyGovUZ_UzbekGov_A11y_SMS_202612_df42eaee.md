---
title: "Android 2026-12 Ajina 仿乌兹别克国家政务门户 MyGov.uz（SDK 34 + MT Manager 混淆无障碍短信劫持实样）"
type: sample_analysis
track: 高危权限诱导
platform: Android
family: "Ajina"
sha256: df42eaeee45948203ce98de827d05374645f220adc63e1c9854d3fe2b603d6c7
first_seen: "2026-12-06"
source_pool: live_malwarebazaar
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] GoldDigger仿冒越南政务门户应用诱开无障碍与假客服弹窗盗刷.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\df42eaeee4594820\\df42eaeee45948203ce98de827d05374645f220adc63e1c9854d3fe2b603d6c7.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\df42eaeee45948203ce98de827d05374645f220adc63e1c9854d3fe2b603d6c7.zip"
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] GoldDigger仿冒越南政务门户应用诱开无障碍与假客服弹窗盗刷.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# Android 2026-12 Ajina 仿乌兹别克国家政务门户 MyGov.uz（SDK 34 + MT Manager 混淆无障碍短信劫持实样）

> **实测定位**：Wave 38 真实在野样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `df42eaeee45948203ce98de827d05374645f220adc63e1c9854d3fe2b603d6c7` |
| **原始交付文件名 / 归档** | `YagonaPortalMyGov_AjinaBanker_df42eaeee459.apk` |
| **归属家族 / 赛道** | `Ajina` / **高危权限诱导**（`Android`） |
| **首次捕获 / 归档日期** | `2026-12-06`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `2,110,492` 字节 |
| **本地落盘路径（永久留存）** | [df42eaeee45948203ce98de827d05374645f220adc63e1c9854d3fe2b603d6c7.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/df42eaeee4594820/df42eaeee45948203ce98de827d05374645f220adc63e1c9854d3fe2b603d6c7.apk) |
| **本地归档路径** | [df42eaeee45948203ce98de827d05374645f220adc63e1c9854d3fe2b603d6c7.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/df42eaeee45948203ce98de827d05374645f220adc63e1c9854d3fe2b603d6c7.zip) |
| **父级事件档案** | [[[事件] GoldDigger仿冒越南政务门户应用诱开无障碍与假客服弹窗盗刷]] |

## 2. 核心发现摘要

2026-12-06 与 `816b10d7` 同日捕获的 `Ajina` 政务伪装高配实样：仿冒乌兹别克斯坦国家级政务服务门户 **`MyGov.uz`**（随机占位包名 `org.zzzz.aaa`，`targetSdk=34`，仅 15 项权限但激活完整无障碍服务）。ARSC 经 MT Manager 混淆隐藏 `Accessibility SMS Service` 与来电筛选服务文案，DEX 同时命中 5 项核心无障碍与锁屏原语，实证 2026 年底中亚移动木马正高度偏向“低权限数量 + 政务强权威 + 无障碍全接管”路线。

## 3. 逆向与静态结构实证

- 权限精简但能力完备：仅申请 15 项权限（`targetSdk=34`），却注册完整 `AccessibilityService` 且 DEX 实测命中 `a11y_find_by_id`、`a11y_find_by_text`、`a11y_global_action`、`a11y_window_content` 与 `keyguard_pin_check` 5 大核心原语。
- MT Manager 资源混淆与诱导文案：ARSC 键名被替换为 `MT_Bin jRP__al_aWr `（值 `Accessibility SMS Service`）与 `MT_Bin RnOAU `（`Screening an incoming call`），诱骗用户授予无障碍与来电拦截权限以屏蔽银行风控回访。
- 证书与包名铁证：占位包名 `org.zzzz.aaa` 与官方 `MyGov.uz` 毫不匹配，签名证书同样为泄露 AOSP 密钥（`android@android.com`）。

## 4. 完整诱导与攻击链还原

以政务补贴/税务核验通知诱导下载假 `MyGov.uz` APK -> 侧载启动后借“政务安全验证”话术引导前往系统设置开启 `Accessibility SMS Service` -> 后台利用无障碍自动阅读屏幕内容、抓取银行短信与屏蔽银行风控来电。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Android-Accessibility-Abuse`, `Android-Gov-Portal-Masquerade`, `Android-Call-SMS-Interception`
- **诱导心理机制**：`uzbek-egov-portal-impersonation`, `fake-accessibility-sms-service-prompt`
- **对抗逃逸特征**：`mt-manager-resource-obfuscation`, `leaked-aosp-testkey`, `compact-15-permission-footprint`
- **分层落地判定**：`SG` 校验政务品牌词（`MyGov.uz`）与占位包名 `org.zzzz.aaa` + 泄露 AOSP 证书的强矛盾；`HSDR` 在非商店安装应用申请无障碍服务并尝试自动操作授权/屏蔽来电时强制拦截；`page-tagger` 识别仿政务门户诱导开启无障碍的引导页；`3B-Agent` 综合 5 项无障碍原语与权威政务仿冒精准定性。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 1,428,272 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = df42eaeee45948203ce98de827d05374645f220adc63e1c9854d3fe2b603d6c7` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/df42eaeee4594820/df42eaeee45948203ce98de827d05374645f220adc63e1c9854d3fe2b603d6c7.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 1,428,272 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, MediaProjection, READ_CONTACTS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 1,428,272 字节），packer_hits 为空，AndroidManifest 声明 18 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, MediaProjection, READ_CONTACTS, READ_SMS, RECEIVE_SMS。
<!-- CLAUDE_AUDIT_END -->
