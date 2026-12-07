---
title: "[sample] SegurancaProtecao 2026 (com.estrongs.android.pop / 9ed7b9dc) 劫持ES文件管理器包名+高仿TalkBack假无障碍列表与Android 14高亮深链逆向剖析"
category: "[高危权限诱导] Permission Inducement"
date: "2026-12-06"
family: "SegurancaProtecao_2026"
platform: Android
sha256: 9ed7b9dc2436e88370cb8cdcd9a6bd33c0bf6f5271e4805e1c44ee97ab7bd3a3
package: "com.estrongs.android.pop"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] 2026五步强制系统保护向导借假TalkBack无障碍列表与Android14受限设置高亮教学诱权案.md"
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\无障碍权限诱导攻击\\\\datasets\\\\android\\\\样本库\\\\恶意样本\\\\Unattributed__9ed7b9dc24.apk"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\01_复现无障碍页面\\Unattributed__9ed7b9dc24"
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
# [sample] SegurancaProtecao 2026 (com.estrongs.android.pop / 9ed7b9dc) 劫持ES文件管理器包名+高仿TalkBack假无障碍列表与Android 14高亮深链逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 归属事件 | **SegurancaProtecao_2026** (2026) → [2026 五步强制系统保护向导诱权案](../%5B%E4%BA%8B%E4%BB%B6%5D%202026%E4%BA%94%E6%AD%A5%E5%BC%BA%E5%88%B6%E7%B3%BB%E7%BB%9F%E4%BF%9D%E6%8A%A4%E5%90%91%E5%AF%BC%E5%80%9F%E5%81%87TalkBack%E6%97%A0%E9%9A%9C%E7%A2%8D%E5%88%97%E8%A1%A8%E4%B8%8EAndroid14%E5%8F%97%E9%99%90%E8%AE%BE%E7%BD%AE%E9%AB%98%E4%BA%AE%E6%95%99%E5%AD%A6%E8%AF%B1%E6%9D%83%E6%A1%88.md) |
| 完整 SHA-256 | `9ed7b9dc2436e88370cb8cdcd9a6bd33c0bf6f5271e4805e1c44ee97ab7bd3a3` |
| 包名 / 年份 / 大小 | `com.estrongs.android.pop` / 2026 / `2,719,756` 字节 |
| 桌面名 / 无障碍服务 | 桌面：Privacy ｜ 无障碍：`com.seguranca.protecao.UiAssistBridge` |
| 静态能力位 | `canRetrieveWindowContent=True` · `canPerformGestures=True` · `isAccessibilityTool=True` · 监听范围：全局通配（未限定 packageNames） |
| 共现高危权限 | `CAMERA, QUERY_ALL_PACKAGES, READ_CONTACTS, READ_SMS, RECEIVE_SMS, RECORD_AUDIO, REQUEST_IGNORE_BATTERY_OPTIMIZATIONS, SEND_SMS, SYSTEM_ALERT_WINDOW, WRITE_SETTINGS` |
| 静态可见性 / 真机复现 | `clear` ｜ 真机 UTG 已复现（`7` 节点 / `8` 边，拒权结果：`TRAPPED_ON_LURE_SCREEN`） |
| 本地落盘样本路径 | [Unattributed__9ed7b9dc24.apk](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/android/%E6%A0%B7%E6%9C%AC%E5%BA%93/%E6%81%B6%E6%84%8F%E6%A0%B7%E6%9C%AC/Unattributed__9ed7b9dc24.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Unattributed__9ed7b9dc24.apk`) |
| 真机 UTG 与静态审计目录 | [Unattributed__9ed7b9dc24](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/01_%E5%A4%8D%E7%8E%B0%E6%97%A0%E9%9A%9C%E7%A2%8D%E9%A1%B5%E9%9D%A2/Unattributed__9ed7b9dc24) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Unattributed__9ed7b9dc24`) |

## 2. 完整 UI 诱导链与真机 UTG 实测剖析
1. **同源 2026 框架换壳劫持 ES 文件管理器包名**：与 `5be608a5` 共用完全一致的 `com.seguranca.protecao.UiAssistBridge` 引擎（同样伪造 `isAccessibilityTool=True`），但换壳劫持经典工具包名 `com.estrongs.android.pop`，桌面名伪装为中性隐私工具 `Privacy`。
2. **高仿 TalkBack 系统无障碍列表 + 电池优化器双话术夹击（UTG 7 节点 / 8 边）**：首屏以“电池优化器 / 保护系统”五步向导连环施压，并自绘包含 `TalkBack` 等系统条目的高仿无障碍设置页教学，随后借 Android 14 高亮深链直达系统设置中的 `Privacy` 条目；`SetupWizardActivity.onResume` 持续复查，真机点拒绝后仍被困死在“正在配置保护服务”向导页。

## 3. 代码锚点与逐字话术证据
- **代码锚点**：`com.seguranca.protecao.MainActivity.onCreate`；`SetupWizardActivity.onCreate / onResume / w / A`；`UiAssistBridge`。
- **逐字原文**：`"Bem-vindo ao Otimizador de Bateria / Seu dispositivo está otimizado para economizar energia / Ativar Otimização"` ｜ `"Serviço de otimização de renderização e acessibilidade de interface corporativa."`。

## 4. 面向检测体系的分层可解决性与评审边界
- **四层高置信全覆盖（✅）**：SG 精准识别非官方签名劫持 `com.estrongs.android.pop` + 伪造 `isAccessibilityTool=true` + 10 项全量隐私权限；`page-tagger` + `3B-Agent` 对高仿 TalkBack 系统列表页与电池优化假安全向导零漏检拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 2,836,420 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 9ed7b9dc2436e88370cb8cdcd9a6bd33c0bf6f5271e4805e1c44ee97ab7bd3a3` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//无障碍权限诱导攻击//datasets//android//样本库//恶意样本//Unattributed__9ed7b9dc24.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 2,836,420 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_CONTACTS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 2,836,420 字节），packer_hits 为空，AndroidManifest 声明 28 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_CONTACTS, READ_SMS, RECEIVE_SMS, SEND_SMS。
<!-- CLAUDE_AUDIT_END -->
