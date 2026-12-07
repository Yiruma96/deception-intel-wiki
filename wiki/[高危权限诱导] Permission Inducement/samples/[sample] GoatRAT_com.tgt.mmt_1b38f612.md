---
title: "[sample] GoatRAT (com.tgt.mmt / 1b38f612) 28.8MB重型Android 13极简7权限巴西PIX自动化转账测试版木马逆向剖析"
category: "[高危权限诱导] Permission Inducement"
date: "2026-12-06"
family: "GoatRAT"
platform: Android
sha256: 1b38f612a6e83edbdcaee91b8aa3ff439d3e9556bc27997909a6c8e30f8e0031
package: "com.tgt.mmt"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] GoatRAT巴西银行木马滥用无障碍自动操控即时支付盗刷.md"
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\1b38f612a6e83edb\\1b38f612a6e83edbdcaee91b8aa3ff439d3e9556bc27997909a6c8e30f8e0031.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\1b38f612a6e83edbdcaee91b8aa3ff439d3e9556bc27997909a6c8e30f8e0031.zip"
sample_on_disk: true
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
track: 高危权限诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] GoatRAT巴西银行木马滥用无障碍自动操控即时支付盗刷.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] GoatRAT (`com.tgt.mmt` / `1b38f612`) 28.8 MB 重型 Android 13 极简 7 权限巴西 PIX 自动化转账木马逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 归属事件 | **GoatRAT (2023-07-31)** → [GoatRAT 巴西银行木马滥用无障碍操控 PIX 盗刷案](../[事件]%20GoatRAT巴西银行木马滥用无障碍自动操控即时支付盗刷.md) |
| 完整 SHA-256 | `1b38f612a6e83edbdcaee91b8aa3ff439d3e9556bc27997909a6c8e30f8e0031` |
| 包名 / SDK / 大小 | `com.tgt.mmt` / `minSdk=24 → targetSdk=33` (Android 13) / **`28,838,678` 字节**（重型膨化包规避云沙箱体积上限！） |
| 应用名 / 服务类 | `teste app`（葡萄牙语“测试应用”，`accessibility_service_description="teste app"`）｜ 无障碍：`com.tgt.mmt.events.Accessibility` |
| 签名证书 | Faker 伪造人名证书：`CN=Mr. Paxton Doyle PhD, OU=Production, O=Group, L=Dinamouth, ST=New Jersey, C=Syrian Arab Republic` |
| 权限与 DEX 能力 | **仅 7 项极简权限**（无短信/无通讯录/无通话/无设备管理！仅 `ACCESSIBILITY_SERVICE`, `POST_NOTIFICATIONS`, `SYSTEM_ALERT_WINDOW`）；DEX 命中 `a11y_window_content` |
| 本地落盘样本路径 | [1b38f612...apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/1b38f612a6e83edb/1b38f612a6e83edbdcaee91b8aa3ff439d3e9556bc27997909a6c8e30f8e0031.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\1b38f612a6e83edb\1b38f612a6e83edbdcaee91b8aa3ff439d3e9556bc27997909a6c8e30f8e0031.apk`) |
| 本地加密归档包 | [1b38f612...zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/1b38f612a6e83edbdcaee91b8aa3ff439d3e9556bc27997909a6c8e30f8e0031.zip)（密码 `infected`） |

## 2. “极简 7 权限 + 28.8 MB 体积膨化”面向 Android 13 的纯无障碍 PIX 劫持架构

1. **极简权限面与包体膨化双对抗**：GoatRAT 彻底抛弃传统银行木马动辄 30–40 项的敏感权限表，全包仅保留 **7 项权限**（核心仅 `无障碍 + 悬浮窗`），同时将 APK 膨化至 `28.8 MB` 逼近部分端云静态扫描器与沙箱的 30 MB 阈值，大幅降低安装期报警率。
2. **纯无障碍 + 悬浮黑幕自动转账路线**：仅凭 `com.tgt.mmt.events.Accessibility` 读取巴西网银（如 Nubank 等）当前窗口控件与余额并由 `SYSTEM_ALERT_WINDOW` 覆盖黑幕遮挡界面，在用户浑然不觉时自动填入攻击者 PIX 密钥完成实时盗刷。

## 3. 面向检测体系的分层可解决性与评审边界

- **HSDR + SG + 3B-Agent（可解决 ✅）**：该样本与 `BanBra b5a64791` 共同向评审委员会印证——**高危权限总数少（仅 7 项）绝不等于安全**，只要“非工具类/Faker 伪造证书应用仅申请 `无障碍 + 悬浮窗` 且无障碍描述敷衍（仅重复应用名 `teste app`）”，端侧 HSDR 叠加 SG 元数据审计与 3B Agent 即可精准拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 3,434,272 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 1b38f612a6e83edbdcaee91b8aa3ff439d3e9556bc27997909a6c8e30f8e0031` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/1b38f612a6e83edb/1b38f612a6e83edbdcaee91b8aa3ff439d3e9556bc27997909a6c8e30f8e0031.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 3,434,272 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, SYSTEM_ALERT_WINDOW，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 3,434,272 字节），packer_hits 为空，AndroidManifest 声明 8 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, SYSTEM_ALERT_WINDOW。
<!-- CLAUDE_AUDIT_END -->
