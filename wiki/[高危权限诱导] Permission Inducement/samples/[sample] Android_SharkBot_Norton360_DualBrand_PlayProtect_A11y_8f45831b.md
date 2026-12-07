---
title: "Android SharkBot 仿冒 Norton 360 杀毒软件（桌面 Norton + 无障碍弹窗切标 Google Play Protect 双品牌欺骗实样）"
type: sample_analysis
track: 高危权限诱导
platform: Android
family: "SharkBot"
sha256: 8f45831b1df8fe44111e35b05271f6ec1796b03c104a67cd6481bf93f2affe86
first_seen: "2021-11-16"
source_pool: live_malwarebazaar
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] SharkBot 假杀软上架Play商店与本机ATS自动填单转账木马.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\8f45831b1df8fe44\\8f45831b1df8fe44111e35b05271f6ec1796b03c104a67cd6481bf93f2affe86.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\8f45831b1df8fe44111e35b05271f6ec1796b03c104a67cd6481bf93f2affe86.zip"
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] SharkBot 假杀软上架Play商店与本机ATS自动填单转账木马.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# Android SharkBot 仿冒 Norton 360 杀毒软件（桌面 Norton + 无障碍弹窗切标 Google Play Protect 双品牌欺骗实样）

> **实测定位**：Wave 39 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `8f45831b1df8fe44111e35b05271f6ec1796b03c104a67cd6481bf93f2affe86` |
| **原始交付文件名 / 归档** | `8F45831B1DF8FE44111E35B05271F6EC1796B03C104A67CD6481BF93F2AFFE86.apk` |
| **归属家族 / 赛道** | `SharkBot` / **高危权限诱导**（`Android`） |
| **首次捕获 / 归档日期** | `2021-11-16`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `4,419,860` 字节 |
| **本地落盘路径（永久留存）** | [8f45831b1df8fe44111e35b05271f6ec1796b03c104a67cd6481bf93f2affe86.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/8f45831b1df8fe44/8f45831b1df8fe44111e35b05271f6ec1796b03c104a67cd6481bf93f2affe86.apk) |
| **本地归档路径** | [8f45831b1df8fe44111e35b05271f6ec1796b03c104a67cd6481bf93f2affe86.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/8f45831b1df8fe44111e35b05271f6ec1796b03c104a67cd6481bf93f2affe86.zip) |
| **父级事件档案** | [[[事件] SharkBot 假杀软上架Play商店与本机ATS自动填单转账木马]] |

## 2. 核心发现摘要

早于 `4f182281` 两日捕获的 `SharkBot` **双安全品牌叠加欺骗**实样（`pkg=com.pjszefgcemwsqpcf.sugwoyqipjtlvqx1gceh2ozt`，15 权限，`targetSdk=30`，9 项 DEX 原语，C2 `hxxp://y2znlm93bmvysuq0m3b[.]xyz/`）。该样本的社工精妙之处在于**表里品牌故意解耦**：安装桌面名伪装为知名商业杀毒 **`Norton 360: Online Security`**，而 ARSC 无障碍授权引导框的标题、说明与按钮（`a11_title_text`/`a11_description`/`a11_button_text`）却切换为 **`Google Play Protect` / `Open Google Play`**，利用两大安全巨头信用叠加击穿受害者防线。

## 3. 逆向与静态结构实证

- 双安全品牌解耦铁证：ARSC 实测 `app_name = Norton 360: Online Security`，而无障碍引导字段为 `a11_title_text = Google Play Protect`、`a11_description = Google Play Protect`、`a11_button_text = Open Google Play`。
- 完整 9 项 ATS 原语：同样集齐无障碍 5 原语 + `type_accessibility_overlay` + `keyguard_pin_check` + `webview_js_interface` + `dynamic_dex_loader`，仅靠 15 项权限即可完成后台自动转账。
- 泄露 AOSP 证书 + 随机双段超长包名：明显区别于诺顿官方包名 `com.symantec.mobilesecurity` 与官方签名。

## 4. 完整诱导与攻击链还原

伪装 `Norton 360` 免费安全防护诱导安装 -> 启动后弹出 `Google Play Protect` 名义的无障碍引导框诱导点击 `Open Google Play` 实则跳转系统无障碍设置 -> 获权后实施银行覆盖层窃密与 ATS 自动转账。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Android-Accessibility-Abuse`, `Android-Antivirus-Impersonation`, `Android-ATS-AutoTransfer`
- **诱导心理机制**：`norton360-antivirus-impersonation`, `dual-brand-switch-to-play-protect-in-a11y-dialog`
- **对抗逃逸特征**：`dual-brand-arsc-decoupling`, `base64-dga-c2-domain`, `leaked-aosp-testkey`, `accessibility-overlay-type`
- **分层落地判定**：`SG` 校验杀毒软件品牌白名单（`Norton 360` 对应官方签名）且识别 `app_name` 与无障碍文案跨品牌拼凑（Norton + Google Play Protect）的强欺骗信号；`HSDR` 与 `page-tagger` 拦截冒充 Google Play Protect 的诱导授权框与手势代点。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 7,199,696 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 8f45831b1df8fe44111e35b05271f6ec1796b03c104a67cd6481bf93f2affe86` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8f45831b1df8fe44/8f45831b1df8fe44111e35b05271f6ec1796b03c104a67cd6481bf93f2affe86.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 7,199,696 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, QUERY_ALL_PACKAGES, READ_CONTACTS, READ_SMS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 7,199,696 字节），packer_hits 为空，AndroidManifest 声明 20 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, QUERY_ALL_PACKAGES, READ_CONTACTS, READ_SMS, RECEIVE_SMS, REQUEST_INSTALL_PACKAGES, SEND_SMS；内嵌 HTML/JS 资产 2 份。
<!-- CLAUDE_AUDIT_END -->
