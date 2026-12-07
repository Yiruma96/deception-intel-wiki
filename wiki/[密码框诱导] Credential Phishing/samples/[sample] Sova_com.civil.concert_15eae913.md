---
title: "[sample] Sova (com.civil.concert / 15eae913) 假Chrome更新三步图文教学+12张截图assets与APK Sig Block 42载荷隐藏逆向剖析"
category: "[密码框诱导] Credential Phishing"
date: "2026-12-06"
family: "Sova"
platform: Android
sha256: 15eae9134dac9268cbf005c23299c88dd5c5176a240201da751691a543375360
package: "com.civil.concert"
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] Sova_v5防卸载Cookie窃取与勒索加密Android银行木马.md"
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Sova__15eae9134d.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Sova__15eae9134d"
sample_on_disk: true
attack_surface: ["android-overlay-phishing", "accessibility-credential-harvest"]
coercion_mechanisms: ["fake-banking-login-overlay"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
track: 密码框诱导
source_pool: local_android_pool
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] Sova_v5防卸载Cookie窃取与勒索加密Android银行木马.md"
deception_subtype: mobile_banking_overlay
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Sova (`com.civil.concert` / `15eae913`) 假 Chrome 更新三步图文教学 + 12 张截图资产与 APK Sig Block 42 载荷隐藏逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 归属事件 | **Sova** → [Sova v5 防卸载 Cookie 窃取与银行木马案](../[事件]%20Sova_v5防卸载Cookie窃取与勒索加密Android银行木马.md) |
| 完整 SHA-256 | `15eae9134dac9268cbf005c23299c88dd5c5176a240201da751691a543375360` |
| 包名 / 年份 / 大小 | `com.civil.concert` / 2023 / `4,976,443` 字节 |
| 三重错配身份 | 包名：`com.civil.concert` ｜ Manifest 内部类命名：`com.tapston.burgerking.*`（汉堡王外壳）｜ 界面与系统列表宣称：`Chrome` / `Chrome services` |
| 无障碍服务类名 | `com.tapston.burgerking.service.AppAccessibilityService`（加密载荷释放） |
| 静态能力位 | `canRetrieveWindowContent=True` · `canPerformGestures=True` · `isAccessibilityTool=False` · `typeAllMask` 全局监听 |
| 共现高危权限 | `CALL_PHONE`, `QUERY_ALL_PACKAGES`, `READ_CONTACTS`, `READ_SMS`, `RECEIVE_SMS`, `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`, `REQUEST_INSTALL_PACKAGES`, `SEND_SMS`, `SYSTEM_ALERT_WINDOW` |
| 静态可见性 / 真机复现 | `partial_dynamic_or_remote`（`assets/unique.html` & `chrome.html` 明文，主逻辑藏于 APK Sig Block 42 解密装载）｜ 真机 UTG 已复现（`3` 节点 / `6` 边，`TRAPPED_ON_LURE_SCREEN`） |
| 本地落盘样本路径 | [Sova__15eae9134d.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Sova__15eae9134d.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Sova__15eae9134d.apk`) |
| 真机 UTG 与静态审计目录 | [Sova__15eae9134d](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Sova__15eae9134d) |

## 2. 离线三步图文教学 HTML + JS 桥接跳转与真机强阻断闭环

1. **APK Sig Block 42 载荷隐藏 + 本地 HTML 图文诱导双轨**：主逻辑 `com.tapston.burgerking.*` 在明文 DEX 缺失，由混淆 Application `PFuBnIfGmAcCqRcZmPfQcFdRjXxAnZdOeBfAfTtYhGoLoGi#attachBaseContext` 从签名块载荷解密装载；但本地 `assets/unique.html`、`assets/chrome.html` 与 `assets/qidao/img_0~img_11.png`（12 张分步设置截图）完整明文保留，内嵌 Google Translate 自动机翻（`pageLanguage:'ru'`）适配多语区。
2. **真机 UTG 实测完整仿 Chrome 引导与拒权死困（Step 1–3）**：
   - 真机运行解密后的 `AccessibilityGuideActivity` 呈现：`"Welcome to Chrome / Browser updated successfully / To use this application, click the 'Continue' button and then enable Chrome services. / 1 Open settings / 2 Select Accessibility / 3 Slide the switch to enable / CONTINUE"`，页面上方甚至残留一长串 Base64 密文文本块，并同步悬挂 `"Update app accesses / Enable access for Chrome"` 通知横幅；
   - `unique.html` 分支则走 `View training`（`ticker=7` 轮播 12 张截图）→ 单绿色按钮 `Give rights`（`onclick="Android.finishInject();"`）跳转系统无障碍设置；
   - 服务 `android:description` 故意弱化为良性检测口吻：`"Service allows Accessibility for Android to scan your device for accessibility issues."`；
   - 真机点拒绝后，+2.0s / +5.5s / +10.5s **始终退回并死困在 `AccessibilityGuideActivity` 引导页（`TRAPPED_ON_LURE_SCREEN`）**，毫无跳过或降级路径。

## 3. 代码锚点与逐字话术证据

- **关键代码锚点**：`PFuBnIfGmAcCqRcZmPfQcFdRjXxAnZdOeBfAfTtYhGoLoGi#attachBaseContext`；`assets/unique.html#L97-L101,L449`（`Android.finishInject()`）；`assets/chrome.html#L243`；`assets/qidao/img_0~11.png`；`res/xml/accessibilityservice.xml`；`OverlayService`。
- **逐字原文**：`"Welcome to Chrome / Browser updated successfully / To use this application, click the "Continue" button and then enable Chrome services."` ｜ `"To work correctly, your application requires Accessibility rights. See how to make them. / View training / Give rights"` ｜ `"Service allows Accessibility for Android to scan your device for accessibility issues."`。

## 4. 面向检测体系的分层可解决性与评审边界

- **四层高置信全覆盖（✅）**：SG 精准检出 `com.civil.concert` 包内伪装 `Chrome`、离线 `assets/unique.html`/`chrome.html` + `Android.finishInject()` JS 桥与 APK Sig Block 42 载荷；`page-tagger` + `3B-Agent` 在真机首屏即可捕获“非 Chrome 签名包冒充浏览器更新完成并分步教学开启无障碍 + 拒权困死单页”的强欺诈特征。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（2 DEX, 2,309,276 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 15eae9134dac9268cbf005c23299c88dd5c5176a240201da751691a543375360` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Sova__15eae9134d.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（2 个 DEX 共 2,309,276 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES，归类为 `mobile_banking_overlay`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 2 个未加壳 DEX（总计 2,309,276 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_CONTACTS, READ_SMS, RECEIVE_SMS；内嵌 HTML/JS 资产 4 份。
<!-- CLAUDE_AUDIT_END -->
