---
title: "[sample] Cerberus（2025-01 土耳其更新变体）借 AOSP 测试密钥与 65 份 PicsArt 动画诱饵资产伪装 Android Güncelleme 实测逆向（047e3ecd）"
type: sample-analysis
category: 密码框诱导
family: Cerberus
platform: Android
sha256: 047e3ecdb04d695b7e8a3c2789c29ec57da19f58bdcdb1d97fa926205ce718eb
package: com.cable.liar
app_name: "Android Güncelleme"
target_sdk: 30
date_analyzed: 2026-12-06
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Cerberus 无障碍覆盖与短信拦截Android银行木马.md"
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [sample-analysis, Cerberus, Android, 密码框诱导, A1无障碍诱导, A2设备管理器, AOSP测试密钥, PicsArt资产填充噪声, wipe-data, 土耳其语伪装, 2025样本]
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\047e3ecdb04d695b\\\\047e3ecdb04d695b7e8a3c2789c29ec57da19f58bdcdb1d97fa926205ce718eb.apk"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\047e3ecdb04d695b7e8a3c2789c29ec57da19f58bdcdb1d97fa926205ce718eb.zip"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\01_复现无障碍页面\\Cerberus__047e3ecdb0"
sample_on_disk: true
track: 高危权限诱导
source_pool: local_verified_archive
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Cerberus 无障碍覆盖与短信拦截Android银行木马.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# 实测样本逆向剖析：Cerberus 2025-01 变体（`com.cable.liar` / `Android Güncelleme` / `047e3ecd`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[047e3ecdb04d695b7e8a3c2789c29ec57da19f58bdcdb1d97fa926205ce718eb.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/047e3ecdb04d695b/047e3ecdb04d695b7e8a3c2789c29ec57da19f58bdcdb1d97fa926205ce718eb.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\047e3ecdb04d695b\047e3ecdb04d695b7e8a3c2789c29ec57da19f58bdcdb1d97fa926205ce718eb.apk`)
> - 加密归档包：[047e3ecdb04d695b7e8a3c2789c29ec57da19f58bdcdb1d97fa926205ce718eb.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/047e3ecdb04d695b7e8a3c2789c29ec57da19f58bdcdb1d97fa926205ce718eb.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\047e3ecdb04d695b7e8a3c2789c29ec57da19f58bdcdb1d97fa926205ce718eb.zip`，密码 `infected`)
> - 真机 UTG 与静态审计目录：[Cerberus__047e3ecdb0](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/01_%E5%A4%8D%E7%8E%B0%E6%97%A0%E9%9A%9C%E7%A2%8D%E9%A1%B5%E9%9D%A2/Cerberus__047e3ecdb0) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Cerberus__047e3ecdb0`)

> **核心归档结论**：本样本是 **2025 年 1 月 16 日捕获的 Cerberus 土耳其语「系统更新（`Android Güncelleme`）」银行覆盖层新变体**（`Android-Update.apk`）。样本展示了商业化反静态检测的典型「**良性大厂资产灌水 + 精准收敛无障碍事件掩码**」组合：**① 签名使用 AOSP 公开测试密钥（`android@android.com`）**；**② 向 `assets/` 批量塞入 65 个盗自正规修图大厂 PicsArt 的 Lottie 动画与配置文件（`subscription_free_vs_paid_defaults.json` 甚至原封不动保留 `picsart.com/privacy-policy` URL！）及 Prebid/AATKit 广告脚本**，借大厂良性 JSON 噪声大幅拉低传统静态机器学习检测分；**③ `res/xml/uuujc.xml` 不再使用显眼的 `typeAllMask (0xFFFFFFFF)`，而是精准收缩为 `0x00000820`（仅监听 `TYPE_WINDOW_STATE_CHANGED | TYPE_WINDOW_CONTENT_CHANGED`，同时关闭手势声明仅开 `canRetrieveWindowContent="true"`）**，配合 `res/xml/lno.xml` 的 `force-lock` + `wipe-data` 设备管理策略与 `dynamic_dex_loader` 动态释放银行登录密码覆盖层。

---

## 一、样本元数据与反静态填充核验

| 字段 | 实测值 |
| --- | --- |
| **SHA-256** | `047e3ecdb04d695b7e8a3c2789c29ec57da19f58bdcdb1d97fa926205ce718eb` |
| **家族 / 捕获时间** | Cerberus（MalwareBazaar `2025-01-16 11:13:31`，`Android-Update.apk`，1,914,989 字节） |
| **包名 / 显示名** | `com.cable.liar` / `Android Güncelleme`（土耳其语「Android 更新」，`minSdk=15 / targetSdk=30`） |
| **签名证书（AOSP 测试密钥）** | `Email: android@android.com, CN=Android, O=Android, L=Mountain View, C=US`（SHA-256: `A4:0D:A8:0A...`） |
| **收敛型无障碍配置（`res/xml/uuujc.xml`）** | `com.ujirteg.qlowvkvdwx.bxqppotueb.kuofsogpbnjo`：**`accessibilityEventTypes="0x00000820"`**（精准聚焦窗口切换与内容更新）、`flags="0x13"`、`canRetrieveWindowContent="true"`、**无 `android:description`** |
| **设备管理策略（`res/xml/lno.xml`）** | `ecoiaazxjradrd`：`<force-lock/>` + `<wipe-data/>` |
| **良性资产噪声填充（65 文件）** | 批量拷贝自 PicsArt 的 Lottie/JSON（`lottie_scavenger_gift_screen.json`、`notification_permission_card_animation.json`、`subscription_free_vs_paid_defaults.json` 含 `picsart.com` 链接）及 `vpaid_html_template.html`、`aatkit.com` 广告 SDK 噪声 |
| **高危权限（30 项）** | `SYSTEM_ALERT_WINDOW`、`ACTION_MANAGE_OVERLAY_PERMISSION`、`DISABLE_KEYGUARD`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`REQUEST_INSTALL_PACKAGES`、`REQUEST_DELETE_PACKAGES`、`READ_CONTACTS`、`CALL_PHONE`、`USE_FINGERPRINT` |

---

## 二、对端侧检测智能体的高价值判据（SG / HSDR / page-tagger / 3B Agent）

1. **SG 静态图谱（修正「只查 `typeAllMask`」与「大厂资源降权」两大陷阱）**：
   - **事件掩码收敛告警**：本样本证明黑产已开始把 `accessibilityEventTypes` 从 `0xFFFFFFFF` 收缩到精准覆盖银行切换所需的 **`0x00000820`（`WINDOW_STATE_CHANGED | WINDOW_CONTENT_CHANGED`）**；检测规则必须以 `0x820` + `canRetrieveWindowContent=true` + `SYSTEM_ALERT_WINDOW` + `RECEIVE_SMS` 作为等效银行覆盖层强特征！
   - **异源大厂噪声识别**：系统更新伪装包（`Android Güncelleme`）却携带 65 份 PicsArt 修图资源 + AOSP 公开测试密钥 + `wipe-data` 设备管理器，反而构成极高置信的打包器投毒铁证。
2. **HSDR 与 3B Agent**：针对 `Android Güncelleme` 假系统更新引导进入无障碍或设备管理（要求允许清除全部数据 `wipe-data`）直接强阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 2,011,944 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 047e3ecdb04d695b7e8a3c2789c29ec57da19f58bdcdb1d97fa926205ce718eb` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//047e3ecdb04d695b//047e3ecdb04d695b7e8a3c2789c29ec57da19f58bdcdb1d97fa926205ce718eb.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 2,011,944 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_CONTACTS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 2,011,944 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_CONTACTS, READ_SMS, RECEIVE_SMS, REQUEST_INSTALL_PACKAGES；内嵌 HTML/JS 资产 1 份。
<!-- CLAUDE_AUDIT_END -->
