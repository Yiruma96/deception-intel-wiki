---
title: "[sample] SegurancaProtecao 2026 (com.arlosoft.macrodroid / 5be608a5) 劫持MacroDroid包名+五步向导+Android 14受限设置三点菜单教学与伪造isAccessibilityTool逆向剖析"
category: "[高危权限诱导] Permission Inducement"
date: "2026-12-06"
family: "SegurancaProtecao_2026"
platform: Android
sha256: 5be608a563a02c94dbf3b1812b3aa0685a6f8228b5dc74c773cc3c912adef7ba
package: "com.arlosoft.macrodroid"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] 2026五步强制系统保护向导借假TalkBack无障碍列表与Android14受限设置高亮教学诱权案.md"
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\无障碍权限诱导攻击\\\\datasets\\\\android\\\\样本库\\\\恶意样本\\\\Unattributed__5be608a563.apk"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\01_复现无障碍页面\\Unattributed__5be608a563"
sample_on_disk: true
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] 2026五步强制系统保护向导借假TalkBack无障碍列表与Android14受限设置高亮教学诱权案.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] SegurancaProtecao 2026 (com.arlosoft.macrodroid / 5be608a5) 劫持MacroDroid包名+五步向导+Android 14受限设置三点菜单教学与伪造isAccessibilityTool逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 归属事件 | **SegurancaProtecao_2026** (2026) → [2026 五步强制系统保护向导诱权案](../%5B%E4%BA%8B%E4%BB%B6%5D%202026%E4%BA%94%E6%AD%A5%E5%BC%BA%E5%88%B6%E7%B3%BB%E7%BB%9F%E4%BF%9D%E6%8A%A4%E5%90%91%E5%AF%BC%E5%80%9F%E5%81%87TalkBack%E6%97%A0%E9%9A%9C%E7%A2%8D%E5%88%97%E8%A1%A8%E4%B8%8EAndroid14%E5%8F%97%E9%99%90%E8%AE%BE%E7%BD%AE%E9%AB%98%E4%BA%AE%E6%95%99%E5%AD%A6%E8%AF%B1%E6%9D%83%E6%A1%88.md) |
| 完整 SHA-256 | `5be608a563a02c94dbf3b1812b3aa0685a6f8228b5dc74c773cc3c912adef7ba` |
| 包名 / 年份 / 大小 | `com.arlosoft.macrodroid` / 2026 / `3,392,558` 字节 |
| 桌面名 / 无障碍服务 | 桌面：Rei dos Canais ｜ 无障碍：`com.seguranca.protecao.UiAssistBridge` |
| 静态能力位 | `canRetrieveWindowContent=True` · `canPerformGestures=True` · `isAccessibilityTool=True` · 监听范围：全局通配（未限定 packageNames） |
| 共现高危权限 | `CALL_PHONE, CAMERA, QUERY_ALL_PACKAGES, READ_CONTACTS, READ_SMS, RECEIVE_SMS, RECORD_AUDIO, REQUEST_IGNORE_BATTERY_OPTIMIZATIONS, SEND_SMS, SYSTEM_ALERT_WINDOW, WRITE_SETTINGS` |
| 静态可见性 / 真机复现 | `clear` ｜ 真机 UTG 已复现（`7` 节点 / `8` 边，拒权结果：`TRAPPED_ON_LURE_SCREEN`） |
| 本地落盘样本路径 | [Unattributed__5be608a563.apk](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/android/%E6%A0%B7%E6%9C%AC%E5%BA%93/%E6%81%B6%E6%84%8F%E6%A0%B7%E6%9C%AC/Unattributed__5be608a563.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Unattributed__5be608a563.apk`) |
| 真机 UTG 与静态审计目录 | [Unattributed__5be608a563](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/01_%E5%A4%8D%E7%8E%B0%E6%97%A0%E9%9A%9C%E7%A2%8D%E9%A1%B5%E9%9D%A2/Unattributed__5be608a563) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Unattributed__5be608a563`) |

## 2. 完整 UI 诱导链与真机 UTG 实测剖析
1. **劫持合法自动化大厂包名 + 伪造 `isAccessibilityTool="true"`**：直接盗用知名合法工具包名 `com.arlosoft.macrodroid`（桌面名为葡语流媒体诱饵 `Rei dos Canais`），并在无障碍服务 `com.seguranca.protecao.UiAssistBridge` 中同时拉满 `canRetrieveWindowContent=True`、`canPerformGestures=True` 且伪造 `isAccessibilityTool=True`，描述包装为“企业界面渲染与无障碍优化服务”。
2. **五步强制安全向导 + 逐字 Android 14 受限设置教学（真机 UTG 7 节点 / 8 边）**：冷启动先索电池优化白名单，随即锁入不可跳过的 5 步 `SetupWizardActivity` 防毒向导（声称可检测恶意应用、自动拦截威胁）；内嵌 `RestrictedSettingsActivity#h` 明确给出 Android 14 解封三点菜单（⋮）步骤，并由 `GuidedOverlayService#d` 在系统设置页顶部叠加半透明点击指引遮罩与 1 秒轮询重拉；真机拒权后卡死在“正在配置”诱导页（`TRAPPED_ON_LURE_SCREEN`）。

## 3. 代码锚点与逐字话术证据
- **代码锚点**：`com.seguranca.protecao.SetupWizardActivity#D / #w / $b#run`；`RestrictedSettingsActivity#h`；`GuidedOverlayService#d`；`UiAssistBridge`。
- **逐字原文**：`"Bem-vindo ao Sistema de Proteção"` ｜ `"Para ativar o Assistente de Proteção você precisa liberar as configurações restritas do Android 14. Passos: 1. Clique em 'Abrir Configurações'; 2. Toque no menu (⋮)..."` ｜ `"Serviço de otimização de renderização e acessibilidade de interface corporativa."`。

## 4. 面向检测体系的分层可解决性与评审边界
- **四层高置信全覆盖（✅）**：SG 检出“非 MacroDroid 官方签名却劫持 `com.arlosoft.macrodroid` 包名 + 11 项高危权限 + 伪造 `isAccessibilityTool=true`”；`page-tagger` + `3B-Agent` 对逐字指导点击右上角三点菜单解封 Android 14 受限设置的文本与顶部指引遮罩 100% 精准识别。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 3,463,796 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 5be608a563a02c94dbf3b1812b3aa0685a6f8228b5dc74c773cc3c912adef7ba` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//无障碍权限诱导攻击//datasets//android//样本库//恶意样本//Unattributed__5be608a563.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 3,463,796 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 3,463,796 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_CONTACTS, READ_SMS, RECEIVE_SMS；内嵌 HTML/JS 资产 9 份。
<!-- CLAUDE_AUDIT_END -->
