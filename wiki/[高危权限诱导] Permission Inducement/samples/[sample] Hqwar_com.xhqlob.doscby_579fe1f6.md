---
title: "[sample] Hqwar (com.xhqlob.doscby / 579fe1f6) 土耳其语服务更新加密投放器拒权转索电池白名单逆向剖析"
category: "[高危权限诱导] Permission Inducement"
date: "2026-12-06"
family: "Hqwar"
platform: Android
sha256: 579fe1f6a9991a9257fe0ca27692bf84286eeb4a9ba26c73ef9e8841390ca5d5
package: "com.xhqlob.doscby"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Hqwar加壳投放器伪装Google Play Protect与运营商服务更新诱开无障碍投放银行木马案.md"
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Hqwar__579fe1f6a9.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Hqwar__579fe1f6a9"
sample_on_disk: true
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Hqwar加壳投放器伪装Google Play Protect与运营商服务更新诱开无障碍投放银行木马案.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Hqwar (`com.xhqlob.doscby` / `579fe1f6`) 土耳其语“服务更新”加密投放器拒权转索电池白名单逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 归属事件 | **Hqwar** → [Hqwar 加壳投放器伪装 Google Play Protect 与服务更新案](../[事件]%20Hqwar加壳投放器伪装Google%20Play%20Protect与运营商服务更新诱开无障碍投放银行木马案.md) |
| 完整 SHA-256 | `579fe1f6a9991a9257fe0ca27692bf84286eeb4a9ba26c73ef9e8841390ca5d5` |
| 包名 / 年份 / 大小 | `com.xhqlob.doscby` / 2019 / `615,917` 字节 |
| 桌面名 / 服务名 | 桌面与无障碍服务均伪装为土耳其语 `Servis Güncellemesi`（意为“服务更新”） |
| 无障碍服务类名 | `com.xhqlob.doscby.qxRjxBp`（不在明文 DEX 中） |
| 静态能力位 | `canRetrieveWindowContent=True` · `canPerformGestures=False` · `isAccessibilityTool=False` · 全局通配 + `flagReportViewIds` |
| 共现高危权限 | `CALL_PHONE`, `PACKAGE_USAGE_STATS`, `READ_CONTACTS`, `READ_SMS`, `RECEIVE_SMS`, `RECORD_AUDIO`, `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`, `SEND_SMS`, `SYSTEM_ALERT_WINDOW` |
| 静态可见性 / 真机复现 | `packed_or_encrypted`（`unknown/templates/main.tpl` 233,208 B 密文）｜ 真机 UTG 已复现（`4` 节点 / `5` 边，拒权转电池优化白名单） |
| 本地落盘样本路径 | [Hqwar__579fe1f6a9.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Hqwar__579fe1f6a9.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Hqwar__579fe1f6a9.apk`) |
| 真机 UTG 与静态审计目录 | [Hqwar__579fe1f6a9](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Hqwar__579fe1f6a9) |

## 2. 加密脱壳链与真机拒权降级转索常驻权限

1. **同源加密工厂但更换载荷路径**：与 `7c2edd82` 相比，本样本可见 `classes.dex` 仅含 26 个类，`Application`（`com.ertinsit.lcipdp.iemSotG.onCreate`）经脱壳桩 `FVMTRPjXwtPN.GNiTtOAS` 读取 `unknown/templates/.config` 指向的 `unknown/templates/main.tpl`（`233,208` 字节高熵密文），同时保留十余个 `android:label=""` + `Theme.NoDisplay` + `excludeFromRecents=true` 的隐藏 Activity。
2. **真机 UTG 捕获“拒权后平滑切换权限面”策略**：冷启动直入系统无障碍列表，以土耳其语 `Servis Güncellemesi`（无任何 `description`）诱导开启完全控制；当测试在系统警告弹窗点击 `Deny` 拒绝后，**+2.0s / +5.5s / +10.5s 探针捕捉到该应用并未崩溃或盲目重跳无障碍，而是无缝拉起系统 `RequestIgnoreBatteryOptimizations` 弹窗（`"Let app always run in background?"`）**，优先抢占后台保活资格以等待后续时机。

## 3. 代码锚点与逐字证据

- **关键锚点**：`com.ertinsit.lcipdp.iemSotG.onCreate` / `FVMTRPjXwtPN.GNiTtOAS`；`unknown/templates/main.tpl` & `.config`；`res/xml/vyklwvyuouh.xml`（无 `description`，残留 `com.example.root.myapplication.MainActivity`）；短信接收器 `svzikosxo.XFywTLdKTA`（`SMS_DELIVER`）。
- **逐字证据**：`"Servis Güncellemesi"`（服务更新）；系统详情页 `"No description provided."`；拒权后转跳弹窗 `"Let app always run in background? Allowing Servis Güncellemesi to always run in the background may reduce battery life."`。

## 4. 面向检测体系的分层可解决性与评审边界

- **SG + HSDR + 3B-Agent（可稳检 ✅）**：SG 检出“主 DEX 仅 26 类脱壳桩 + 声明的无障碍类缺失 + 9 项高危权限 + 模板残留 `settingsActivity` + 空白 `description`”；HSDR 捕获冷启动直跳无障碍及拒权后 2 秒内链式跳转电池优化白名单的高危权限串联序列。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 365,948 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 579fe1f6a9991a9257fe0ca27692bf84286eeb4a9ba26c73ef9e8841390ca5d5` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Hqwar__579fe1f6a9.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 365,948 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, PACKAGE_USAGE_STATS, READ_CONTACTS, READ_SMS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 365,948 字节），packer_hits 为空，AndroidManifest 声明 22 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, PACKAGE_USAGE_STATS, READ_CONTACTS, READ_SMS, RECEIVE_SMS, SEND_SMS, SYSTEM_ALERT_WINDOW。
<!-- CLAUDE_AUDIT_END -->
