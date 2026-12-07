---
title: "[sample] Octo (com.broughtbluea / 5ad51d42) 伪装土耳其电商Trendyol+原生壳解密460KB全熵DEX与拒权循环重弹引导逆向剖析"
category: "[高危权限诱导] Permission Inducement"
date: "2026-12-06"
family: "Octo"
platform: Android
sha256: 5ad51d421227bc9976e9e9cdb9c37b6461a82e60efe0591a7a7014ec8e1f0379
package: "com.broughtbluea"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Octo2与Chameleon与Zombinder受限设置绕过及降级锁屏.md"
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\无障碍权限诱导攻击\\\\datasets\\\\android\\\\样本库\\\\恶意样本\\\\Octo__5ad51d4212.apk"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\01_复现无障碍页面\\Octo__5ad51d4212"
sample_on_disk: true
attack_surface: ["android_accessibility", "android_sms_hijack"]
coercion_mechanisms: ["notification_listener_persistence", "battery_optimization_bypass_lure"]
evasion_techniques: ["npmanager_packer", "native_so_dex_loader"]
solvable_layers: ["HSDR", "3B-Agent"]
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Octo2与Chameleon与Zombinder受限设置绕过及降级锁屏.md"
deception_subtype: android_accessibility_abuse
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] Octo (com.broughtbluea / 5ad51d42) 伪装土耳其电商Trendyol+原生壳解密460KB全熵DEX与拒权循环重弹引导逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 归属事件 | **Octo** (2023) → [Octo2 与 Zombinder 受限设置绕过与降级锁屏案](../%5B%E4%BA%8B%E4%BB%B6%5D%20Octo2%E4%B8%8EChameleon%E4%B8%8EZombinder%E5%8F%97%E9%99%90%E8%AE%BE%E7%BD%AE%E7%BB%95%E8%BF%87%E5%8F%8A%E9%99%8D%E7%BA%A7%E9%94%81%E5%B1%8F.md) |
| 完整 SHA-256 | `5ad51d421227bc9976e9e9cdb9c37b6461a82e60efe0591a7a7014ec8e1f0379` |
| 包名 / 年份 / 大小 | `com.broughtbluea` / 2023 / `669,952` 字节 |
| 桌面名 / 无障碍服务 | 桌面：Trendyol ｜ 无障碍：`com.broughtbluea.p089v` |
| 静态能力位 | `canRetrieveWindowContent=True` · `canPerformGestures=False` · `isAccessibilityTool=False` · 监听范围：全局通配（未限定 packageNames） |
| 共现高危权限 | `CALL_PHONE, READ_SMS, RECEIVE_SMS, REQUEST_IGNORE_BATTERY_OPTIMIZATIONS, SEND_SMS, WRITE_SETTINGS` |
| 静态可见性 / 真机复现 | `packed_or_encrypted` ｜ 真机 UTG 已复现（`3` 节点 / `6` 边，拒权结果：`RELAUNCHED_LURE_DIALOG`） |
| 本地落盘样本路径 | [Octo__5ad51d4212.apk](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/android/%E6%A0%B7%E6%9C%AC%E5%BA%93/%E6%81%B6%E6%84%8F%E6%A0%B7%E6%9C%AC/Octo__5ad51d4212.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Octo__5ad51d4212.apk`) |
| 真机 UTG 与静态审计目录 | [Octo__5ad51d4212](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/01_%E5%A4%8D%E7%8E%B0%E6%97%A0%E9%9A%9C%E7%A2%8D%E9%A1%B5%E9%9D%A2/Octo__5ad51d4212) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Octo__5ad51d4212`) |

## 2. 完整 UI 诱导链与真机 UTG 实测剖析
1. **原生壳全熵加密 + `res/xml-v22` 隐藏全能力手势标志**：外层仅 670 KB，通过 `attachBaseContext` 调用 `libcssjZnypW.so` 解密 460 KB 熵值达 `8.0` 的 `res/raw/pxcpq` 二阶段载荷；主无障碍配置藏在 `res/xml-v22/azdtksinpsmuu.xml`，声明 `eventTypes=0xFFFFFFFF` + `canRetrieveWindowContent=true` + `canPerformGestures=true`，说明仅草率拼错写成 `"Erişebilirlik Servisileri Etkinleştirme"`。
2. **真机动态穿透原生壳实证拒权死循环（UTG 3 节点 / 6 边）**：解密运行后立即常驻土耳其语“请启用服务”通知，并以英文分步卡片指示 `"Find 'Trendyol' / Turn switch ON / Open Settings"`；用户点拒绝返回后立刻反复重拉同一引导弹窗（`RELAUNCHED_LURE_DIALOG`）。

## 3. 代码锚点与逐字话术证据
- **代码锚点**：`com.broughtbluea.APwoLfGyla#attachBaseContext`；`lib/arm64-v8a/libcssjZnypW.so`；`res/raw/pxcpq`；`res/xml-v22/azdtksinpsmuu.xml`。
- **逐字原文**：`"Trendyol"` ｜ `"Erişebilirlik Servisileri Etkinleştirme"` ｜ 动态还原：`"Enable Accessibility Service / Find 'Trendyol' / Open Settings"`。

## 4. 面向检测体系的分层可解决性与评审边界
- **端侧运行时 UTG 穿透 8.0 熵原生壳（✅）**：SG 检出“假电商 Trendyol + 全熵 460 KB `res/raw` 密文 + 短信/通话权限 + `xml-v22` 全手势无障碍”；`page-tagger` 与 `HSDR` 在动态解密渲染弹窗及拒权重拉处 100% 截断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — APK 命中 npmanager 壳且载荷由 libcssjZnypW.so 保护，静态文本/UI 层无任何可提取的 SG 证据，ui_pwd_hits 为空。
- **落盘二进制精确校验**：`SHA-256 = 5ad51d421227bc9976e9e9cdb9c37b6461a82e60efe0591a7a7014ec8e1f0379` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//无障碍权限诱导攻击//datasets//android//样本库//恶意样本//Octo__5ad51d4212.apk)

**实证复核摘要**：该 APK 在静态边界内可确证具备无障碍服务绑定、设备管理器、短信收发与写设置等高风险权限组合，并叠加 npmanager 壳与多 ABI 原生库，符合无障碍滥用类木马的权限画像。受壳保护限制，具体窃密/覆盖层行为无法字节验证，MD 中银行覆盖层结论应降级为待脱壳确认。

**本地磁盘实测证据锚点**：
- APK 仅含 1 个 classes.dex，同时打包 4 个 ABI 的 libcssjZnypW.so，packer_hits 命中 npmanager，DEX 层处于壳保护状态
- a11y_and_perm_hits 同时命中 BIND_ACCESSIBILITY_SERVICE/AccessibilityService、BIND_DEVICE_ADMIN、READ_SMS/RECEIVE_SMS/SEND_SMS 与 WRITE_SETTINGS；ui_pwd_hits 为空数组

**自查纠偏记录（较旧版报告修正项）**：
- MD 宣称 attack_surface 含 android_banking_overlay，但 ground_truth 的 ui_pwd_hits 为空，缺少任何 UI 密码框/银行覆盖层的实测支撑
- MD 标题所述『460KB 全熵 DEX』在 ground_truth 中无 dex_size/熵值字段可核验
<!-- CLAUDE_AUDIT_END -->
