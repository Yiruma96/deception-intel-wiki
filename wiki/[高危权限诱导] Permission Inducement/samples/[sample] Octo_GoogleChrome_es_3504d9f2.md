---
title: "[sample] Octo (com.travelabout8 / 3504d9f2) 冒充Google Chrome+西语完全保护设备恐吓与p021c WebView拒权重弹逆向剖析"
category: "[高危权限诱导] Permission Inducement"
date: "2026-12-06"
family: "Octo"
platform: Android
sha256: 3504d9f2a2fdf021a382be4e2603acbdb5550ac2ddf26f62da1c2227b1f7f400
package: "com.travelabout8"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Octo2借仿冒Chrome与NordVPN叠加Zombinder诱装plugin插件黑屏远控.md"
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\无障碍权限诱导攻击\\\\datasets\\\\android\\\\样本库\\\\恶意样本\\\\Octo__3504d9f2a2.apk"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\01_复现无障碍页面\\Octo__3504d9f2a2"
sample_on_disk: true
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Octo2借仿冒Chrome与NordVPN叠加Zombinder诱装plugin插件黑屏远控.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Octo (com.travelabout8 / 3504d9f2) 冒充Google Chrome+西语完全保护设备恐吓与p021c WebView拒权重弹逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 归属事件 | **Octo** (2023) → [Octo2 仿冒 Chrome 与 NordVPN 黑屏远控案](../%5B%E4%BA%8B%E4%BB%B6%5D%20Octo2%E5%80%9F%E4%BB%BF%E5%86%92Chrome%E4%B8%8ENordVPN%E5%8F%A0%E5%8A%A0Zombinder%E8%AF%B1%E8%A3%85plugin%E6%8F%92%E4%BB%B6%E9%BB%91%E5%B1%8F%E8%BF%9C%E6%8E%A7.md) |
| 完整 SHA-256 | `3504d9f2a2fdf021a382be4e2603acbdb5550ac2ddf26f62da1c2227b1f7f400` |
| 包名 / 年份 / 大小 | `com.travelabout8` / 2023 / `1,847,115` 字节 |
| 桌面名 / 无障碍服务 | 桌面：Google Chrome ｜ 无障碍：`com.travelabout8.p040l` |
| 静态能力位 | `canRetrieveWindowContent=False` · `canPerformGestures=False` · `isAccessibilityTool=False` · 监听范围：全局通配（未限定 packageNames） |
| 共现高危权限 | `CALL_PHONE, READ_SMS, RECEIVE_SMS, REQUEST_IGNORE_BATTERY_OPTIMIZATIONS, SEND_SMS, WRITE_SETTINGS` |
| 静态可见性 / 真机复现 | `packed_or_encrypted` ｜ 真机 UTG 已复现（`4` 节点 / `7` 边，拒权结果：`RELAUNCHED_LURE_DIALOG`） |
| 本地落盘样本路径 | [Octo__3504d9f2a2.apk](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/android/%E6%A0%B7%E6%9C%AC%E5%BA%93/%E6%81%B6%E6%84%8F%E6%A0%B7%E6%9C%AC/Octo__3504d9f2a2.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Octo__3504d9f2a2.apk`) |
| 真机 UTG 与静态审计目录 | [Octo__3504d9f2a2](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/01_%E5%A4%8D%E7%8E%B0%E6%97%A0%E9%9A%9C%E7%A2%8D%E9%A1%B5%E9%9D%A2/Octo__3504d9f2a2) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Octo__3504d9f2a2`) |

## 2. 完整 UI 诱导链与真机 UTG 实测剖析
1. **原生 `libgiyW.so` 装载 459 KB 密文 + 透明悬浮风格跳板**：静态仅见 `Google Chrome` 标签与西语恐吓说明 `"Habilite esta opción para proteger totalmente su dispositivo móvil"`（启用此选项以完全保护您的移动设备），完整业务载荷加密存于 `raw/sloaaugs`（`459,352` B）。
2. **真机 UTG 实证 WebView 引导与拒权重弹（4 节点 / 7 边）**：解密后的 `p021c` WebView 持续以西语通知 `"Habilite el servicio"` 施压并展示 `"Enable Accessibility Service / Find 'Google Chrome'"` 卡片；拒绝返回立即重弹同一引导框（`RELAUNCHED_LURE_DIALOG`）。

## 3. 代码锚点与逐字话术证据
- **代码锚点**：`libgiyW.so`（`Java_com_travelabout8_ULKkhHuxzPtRfGp_pRGFNbuT`）；`raw/sloaaugs`；`service com.travelabout8.p040l`；`res/xml/phpnse.xml`。
- **逐字原文**：`"Google Chrome"` ｜ `"Habilite esta opción para proteger totalmente su dispositivo móvil"` ｜ `"Habilite el servicio"`。

## 4. 面向检测体系的分层可解决性与评审边界
- **四层协同稳检（✅）**：非 Google 签名冒充 `Google Chrome` + 原生壳解密全熵 `raw` 密文 + 短信/写系统设置权限 + 西语安全恐吓与拒权弹窗重拉，SG 与端侧运行时形成闭环覆盖。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 1,724,916 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 3504d9f2a2fdf021a382be4e2603acbdb5550ac2ddf26f62da1c2227b1f7f400` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//无障碍权限诱导攻击//datasets//android//样本库//恶意样本//Octo__3504d9f2a2.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 1,724,916 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, READ_SMS, RECEIVE_SMS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 1,724,916 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, READ_SMS, RECEIVE_SMS, SEND_SMS, WRITE_SETTINGS；内嵌 HTML/JS 资产 15 份。
<!-- CLAUDE_AUDIT_END -->
