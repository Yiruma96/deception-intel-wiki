---
title: "[sample] Ermac_HookAPP_d5ca7ba7（真机UTG复现：伪造isAccessibilityTool+10品牌动态变脸+2秒死循环重拉）"
category: 高危权限诱导
platform: Android
family: Ermac
sha256: d5ca7ba75cfb8fd76929c1b8f6547780d8305a6654b6423124d380ff59b0d1c9
first_seen: 2024-05-01
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] ERMAC安卓银行木马伪装快递与浏览器更新借首屏阻塞弹窗骗取无障碍权限批量自授权案.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\d5ca7ba75cfb8fd7\\d5ca7ba75cfb8fd76929c1b8f6547780d8305a6654b6423124d380ff59b0d1c9.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\d5ca7ba75cfb8fd76929c1b8f6547780d8305a6654b6423124d380ff59b0d1c9.zip"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Ermac__d5ca7ba75c"
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, 高危权限诱导, Ermac]
created: 2026-12-06
updated: 2026-12-06
track: 高危权限诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] ERMAC安卓银行木马伪装快递与浏览器更新借首屏阻塞弹窗骗取无障碍权限批量自授权案.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Ermac_HookAPP_d5ca7ba7（真机UTG复现：伪造isAccessibilityTool+10品牌动态变脸+2秒死循环重拉）

> **一句话核心结论**：经本地真机 UTG 完整复现的 Ermac 样本（`HookAPP`，2024-05），冷启动即弹全屏 Base64 解密 WebView 冒充 `Chrome Update Service`，伪造 `isAccessibilityTool=true` 并以 2s/3s 死循环重拉无障碍设置页叠加底部遮罩引导，同时内建 10 个大厂图标动态变脸别名。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256 | `d5ca7ba75cfb8fd76929c1b8f6547780d8305a6654b6423124d380ff59b0d1c9` |
| 威胁家族 / 平台 | **Ermac** / Android |
| 捕获日期（MalwareBazaar） | `2024-05-01` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] ERMAC安卓银行木马伪装快递与浏览器更新借首屏阻塞弹窗骗取无障碍权限批量自授权案]] |
| 包名 / 应用名 | `com.camavoyaxiwokocu.huvusuwi` / `HookAPP` |
| SDK 范围 / 权限数 | `minSdk=27 -> targetSdk=29` / 共 `35` 项 |
| 签名证书 | `Common Name: mogo, Organization: zegu, Country: US` |
| 本地样本实体路径 | [d5ca7ba75cfb8fd76929c1b8f6547780d8305a6654b6423124d380ff59b0d1c9.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d5ca7ba75cfb8fd7/d5ca7ba75cfb8fd76929c1b8f6547780d8305a6654b6423124d380ff59b0d1c9.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d5ca7ba75cfb8fd7\d5ca7ba75cfb8fd76929c1b8f6547780d8305a6654b6423124d380ff59b0d1c9.apk`) |
| 本地加密归档包（密码 `infected`） | [d5ca7ba75cfb8fd76929c1b8f6547780d8305a6654b6423124d380ff59b0d1c9.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/d5ca7ba75cfb8fd76929c1b8f6547780d8305a6654b6423124d380ff59b0d1c9.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\d5ca7ba75cfb8fd76929c1b8f6547780d8305a6654b6423124d380ff59b0d1c9.zip`) |
| 本地真机 UTG 实测目录 | [Ermac__d5ca7ba75c](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Ermac__d5ca7ba75c) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Ermac__d5ca7ba75c`) |

## 2. 实测逆向证据与攻击手法剖析

- **真机 UTG + 静态双重实证**：本地实测目录 `Ermac__d5ca7ba75c` 完整记录冷启动 0 步强阻断流程——以 `WindowManager` 全屏 WebView 渲染运行期 Base64 解密（`zebajima.G` / `mitivucobiza`）的“Chrome Update Service”引导页，跳转 `ACCESSIBILITY_SETTINGS` 后压栈底部悬浮指引层，拒权后由 2s/3s Handler 死循环反复重拉设置页直至授权。
- **伪造无障碍工具白名单标记与异常话术**：无障碍配置显式伪造 `android:isAccessibilityTool="true"` 试图冒充视障辅助工具；`android:description` 嵌入典型异常引导文案 `"If accessibility permission has been on, please turn off then turn on."`（诱导反复开关触发重新绑定）。
- **11 入口动态变脸与 15 项全能 DEX 载荷**：注册 11 个 Launcher 入口（含 10 个可动态切换的 Facebook、Google Play、Gmail、Contacts、WhatsApp、YouTube、Chrome、Instagram、TikTok、Telegram 伪装别名）；DEX 明文检出 15 类高敏 API，涵盖手势派发、USSD 呼叫转移、默认短信抢占（`role_sms_default`）、设备锁屏、录屏（`mediaprojection_capture`）、VPN 准备与 `WebView` JS 桥接注入。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 11 品牌别名 + 15 类全能敏感 DEX API + 伪造 `isAccessibilityTool=true` + 异常开关引导描述 | **直接命中** |
| `HSDR` | 捕获冷启动即跳无障碍设置、设置页叠加底部悬浮指引窗及 2s/3s 拒权死循环重拉 | **直接命中** |
| `page-tagger` / `3B-Agent` | 识别运行期解密呈现的假 Chrome Update WebView 与强胁迫无跳过交互 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_overlay`, `android_device_admin`, `android_notification_listener`, `android_default_sms`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`cold_start_fullscreen_block`, `fake_chrome_update_lure`, `refusal_2s_loop_relaunch`, `overlay_guide_stacked_on_settings`, `turn_off_then_on_a11y_prompt`
- **对抗规避手法（`evasion_techniques`）**：`forged_is_accessibility_tool_true`, `ten_brand_activity_aliases`, `base64_encrypted_local_webview_html`, `ussd_call_forwarding`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 1,997,880 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = d5ca7ba75cfb8fd76929c1b8f6547780d8305a6654b6423124d380ff59b0d1c9` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d5ca7ba75cfb8fd7/d5ca7ba75cfb8fd76929c1b8f6547780d8305a6654b6423124d380ff59b0d1c9.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 1,997,880 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, MediaProjection，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 1,997,880 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, MediaProjection, PACKAGE_USAGE_STATS, QUERY_ALL_PACKAGES, READ_CONTACTS。
<!-- CLAUDE_AUDIT_END -->
