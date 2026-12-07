---
title: "[sample] Exobot (com.darklittler / 21a68223) 仿奥地利BAWAG PSK银行安全组件+先电池白名单后强弹无障碍与拒权循环逆向剖析"
category: "[高危权限诱导] Permission Inducement"
date: "2026-12-06"
family: "Exobot"
platform: Android
sha256: 21a682236b420a5c2a172add811c5fc9630e7e00b39b99482b79179bf121b7fb
package: "com.darklittler"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] ExobotCompact银行木马伪装系统更新与清理工具诱导激活设备管理器及通知拦截劫持欧洲网银案.md"
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\无障碍权限诱导攻击\\\\datasets\\\\android\\\\样本库\\\\恶意样本\\\\Exobot__21a682236b.apk"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\01_复现无障碍页面\\Exobot__21a682236b"
sample_on_disk: true
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] ExobotCompact银行木马伪装系统更新与清理工具诱导激活设备管理器及通知拦截劫持欧洲网银案.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Exobot (com.darklittler / 21a68223) 仿奥地利BAWAG PSK银行安全组件+先电池白名单后强弹无障碍与拒权循环逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 归属事件 | **Exobot** (2022) → [ExobotCompact 欧洲银行木马诱导授权窃密案](../%5B%E4%BA%8B%E4%BB%B6%5D%20ExobotCompact%E9%93%B6%E8%A1%8C%E6%9C%A8%E9%A9%AC%E4%BC%AA%E8%A3%85%E7%B3%BB%E7%BB%9F%E6%9B%B4%E6%96%B0%E4%B8%8E%E6%B8%85%E7%90%86%E5%B7%A5%E5%85%B7%E8%AF%B1%E5%AF%BC%E6%BF%80%E6%B4%BB%E8%AE%BE%E5%A4%87%E7%AE%A1%E7%90%86%E5%99%A8%E5%8F%8A%E9%80%9A%E7%9F%A5%E6%8B%A6%E6%88%AA%E5%8A%AB%E6%8C%81%E6%AC%A7%E6%B4%B2%E7%BD%91%E9%93%B6%E6%A1%88.md) |
| 完整 SHA-256 | `21a682236b420a5c2a172add811c5fc9630e7e00b39b99482b79179bf121b7fb` |
| 包名 / 年份 / 大小 | `com.darklittler` / 2022 / `1,500,481` 字节 |
| 桌面名 / 无障碍服务 | 桌面：BAWAG PSK Security ｜ 无障碍：`com.darklittler.p051j` |
| 静态能力位 | `canRetrieveWindowContent=True` · `canPerformGestures=False` · `isAccessibilityTool=False` · 监听范围：全局通配（未限定 packageNames） |
| 共现高危权限 | `CALL_PHONE, PACKAGE_USAGE_STATS, READ_SMS, RECEIVE_SMS, REQUEST_IGNORE_BATTERY_OPTIMIZATIONS, SEND_SMS, SYSTEM_ALERT_WINDOW, WRITE_SETTINGS` |
| 静态可见性 / 真机复现 | `packed_or_encrypted` ｜ 真机 UTG 已复现（`4` 节点 / `7` 边，拒权结果：`RELAUNCHED_LURE_DIALOG`） |
| 本地落盘样本路径 | [Exobot__21a682236b.apk](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/android/%E6%A0%B7%E6%9C%AC%E5%BA%93/%E6%81%B6%E6%84%8F%E6%A0%B7%E6%9C%AC/Exobot__21a682236b.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Exobot__21a682236b.apk`) |
| 真机 UTG 与静态审计目录 | [Exobot__21a682236b](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/01_%E5%A4%8D%E7%8E%B0%E6%97%A0%E9%9A%9C%E7%A2%8D%E9%A1%B5%E9%9D%A2/Exobot__21a682236b) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Exobot__21a682236b`) |

## 2. 完整 UI 诱导链与真机 UTG 实测剖析
1. **精准冒充奥地利大型银行安全令牌 `BAWAG PSK Security`**：通过原生壳 `libCNlIKsbF.so` 在 `attachBaseContext` 隐藏引导代码，外层 Manifest 声明 8 项高危权限及全局读屏服务 `p051j`，服务说明仅丢出一句毫无技术依据的强制口令 **`"Service must be enabled."`**。
2. **真机 UTG 还原“先保活后无障碍死缠”双阶诱导（4 节点 / 7 边）**：Step 1 先拉起系统电池优化白名单请求（`"Allowing BAWAG PSK Security to always run in the background"`），Step 2 随即弹出 `"Permission required / Enable permission for BAWAG PSK Security to continue"` 直跳无障碍设置，真机拒权后反复重弹同一弹窗（`RELAUNCHED_LURE_DIALOG`）。

## 3. 代码锚点与逐字话术证据
- **代码锚点**：`com.darklittler.hEPsIw.attachBaseContext / SVTouwvB`；`libCNlIKsbF.so`；`service com.darklittler.p051j`；`res/xml/ewyopqvfvlcbjlo.xml`。
- **逐字原文**：`"BAWAG PSK Security"` ｜ `"Service must be enabled."` ｜ 动态还原：`"Permission required / Enable permission for BAWAG PSK Security to continue"`。

## 4. 面向检测体系的分层可解决性与评审边界
- **四层高置信全覆盖（✅）**：非奥地利银行官方签名冒名 `BAWAG PSK Security` + 原生壳 + 8 项监控/悬浮窗/短信权限 + 拒权反复重弹无解释索权框，SG 与端侧运行时双保险检出。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 1,741,128 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 21a682236b420a5c2a172add811c5fc9630e7e00b39b99482b79179bf121b7fb` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//无障碍权限诱导攻击//datasets//android//样本库//恶意样本//Exobot__21a682236b.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 1,741,128 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, MediaProjection，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 1,741,128 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, MediaProjection, PACKAGE_USAGE_STATS, READ_SMS, RECEIVE_SMS。
<!-- CLAUDE_AUDIT_END -->
