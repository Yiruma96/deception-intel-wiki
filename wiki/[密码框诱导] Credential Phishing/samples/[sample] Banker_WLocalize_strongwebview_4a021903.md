---
title: "[sample] Banker (service.webview.strongwebview / 4a021903) 假WhatsApp实时定位器冷启动Toast直跳无障碍+自点允许与双包联动逆向剖析"
category: "[密码框诱导] Credential Phishing"
date: "2026-12-06"
family: "Banker_WhatsLocal"
platform: Android
sha256: 4a0219032dc6e0b99fcbd61c3199a7c3ad6734b497fe8e262da0f8377c4ba807
package: "service.webview.strongwebview"
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] 巴西WhatsApp定位诱饵WebView银行木马借冷启动葡语Toast直跳无障碍自授权窃密案.md"
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\无障碍权限诱导攻击\\\\datasets\\\\android\\\\样本库\\\\恶意样本\\\\Banker__4a0219032d.apk"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\01_复现无障碍页面\\Banker__4a0219032d"
sample_on_disk: true
attack_surface: ["android-overlay-phishing", "accessibility-credential-harvest"]
coercion_mechanisms: ["fake-banking-login-overlay"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
track: 密码框诱导
source_pool: local_android_pool
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] 巴西WhatsApp定位诱饵WebView银行木马借冷启动葡语Toast直跳无障碍自授权窃密案.md"
deception_subtype: mobile_banking_overlay
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Banker (service.webview.strongwebview / 4a021903) 假WhatsApp实时定位器冷启动Toast直跳无障碍+自点允许与双包联动逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 归属事件 | **Banker_WhatsLocal** (2018) → [巴西 WhatsApp 定位诱饵 WebView 银行木马案](../%5B%E4%BA%8B%E4%BB%B6%5D%20%E5%B7%B4%E8%A5%BFWhatsApp%E5%AE%9A%E4%BD%8D%E8%AF%B1%E9%A5%B5WebView%E9%93%B6%E8%A1%8C%E6%9C%A8%E9%A9%AC%E5%80%9F%E5%86%B7%E5%90%AF%E5%8A%A8%E8%91%A1%E8%AF%ADToast%E7%9B%B4%E8%B7%B3%E6%97%A0%E9%9A%9C%E7%A2%8D%E8%87%AA%E6%8E%88%E6%9D%83%E7%AA%83%E5%AF%86%E6%A1%88.md) |
| 完整 SHA-256 | `4a0219032dc6e0b99fcbd61c3199a7c3ad6734b497fe8e262da0f8377c4ba807` |
| 包名 / 年份 / 大小 | `service.webview.strongwebview` / 2018 / `1,414,652` 字节 |
| 桌面名 / 无障碍服务 | 桌面：WLocalize - Ache Já! ｜ 无障碍：`desire.fenix.service.novoapp.packages.A11y` |
| 静态能力位 | `canRetrieveWindowContent=True` · `canPerformGestures=False` · `isAccessibilityTool=False` · 监听范围：全局通配（未限定 packageNames） |
| 共现高危权限 | `PACKAGE_USAGE_STATS, SYSTEM_ALERT_WINDOW` |
| 静态可见性 / 真机复现 | `clear` ｜ 真机 UTG 已复现（`4` 节点 / `5` 边，拒权结果：`GRACEFUL_STAY_OR_DEGRADE`） |
| 本地落盘样本路径 | [Banker__4a0219032d.apk](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/android/%E6%A0%B7%E6%9C%AC%E5%BA%93/%E6%81%B6%E6%84%8F%E6%A0%B7%E6%9C%AC/Banker__4a0219032d.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Banker__4a0219032d.apk`) |
| 真机 UTG 与静态审计目录 | [Banker__4a0219032d](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/01_%E5%A4%8D%E7%8E%B0%E6%97%A0%E9%9A%9C%E7%A2%8D%E9%A1%B5%E9%9D%A2/Banker__4a0219032d) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Banker__4a0219032d`) |

## 2. 完整 UI 诱导链与真机 UTG 实测剖析
1. **极简 2 权限 + 冷启动零说明页直跳无障碍**：仅申请 `PACKAGE_USAGE_STATS` 与 `SYSTEM_ALERT_WINDOW` 2 项权限，冷启动 `MainActivity.onCreate` 跳过应用界面，仅弹葡语 Toast（`"Para utilizar o WhatsRastreio habilite a acessibilidade para nosso aplicativo!"`）便直接跳转 `ACCESSIBILITY_SETTINGS`，拒绝则由 `MainService.a11yperms` 反复重跳。
2. **营销化 `<br>` 换行服务描述 + 获权自点确认与双包联动（UTG 4 节点 / 5 边）**：服务详情页用三连 `<br>` 排版的“免费实时追踪任何人 WhatsApp”话术诱骗授权；获权后 `A11y.getNodeInfoes` 自动点击允许与悬浮窗授权开关、连按 `BACK` 压制系统覆盖警告与卸载页，并联动拉起兄弟包 `service.webview.webkisz` 与远端 WebView `hxxps://bitsolution[.]info/?odjasijdaosi`。

## 3. 代码锚点与逐字话术证据
- **代码锚点**：`desire.fenix.service.novoapp.packages.MainActivity.onCreate / setAccessibilityPermissions`；`MainService.a11yperms`；`A11y.onServiceConnected / getNodeInfoes`。
- **逐字原文**：`"Para utilizar o WhatsRastreio habilite a acessibilidade para nosso aplicativo!"` ｜ `"Utilize o WLocalize - Ache Já! Para rastrear o whats de quem você quiser! * Localize qualquer número em tempo real * Totalmente Gratuito"`。

## 4. 面向检测体系的分层可解决性与评审边界
- **四层协同稳检（✅）**：SG 识别“WhatsApp 偷窥定位诱饵 + 冷启动直跳无障碍 + 自动点击/连发 BACK 防卸载代码”；HSDR + `page-tagger` 在冷启动 0 步跳设置与营销伪装描述处直接拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 2,088,700 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 4a0219032dc6e0b99fcbd61c3199a7c3ad6734b497fe8e262da0f8377c4ba807` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//无障碍权限诱导攻击//datasets//android//样本库//恶意样本//Banker__4a0219032d.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 2,088,700 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, PACKAGE_USAGE_STATS, RECEIVE_SMS，归类为 `mobile_banking_overlay`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 2,088,700 字节），packer_hits 为空，AndroidManifest 声明 16 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, PACKAGE_USAGE_STATS, RECEIVE_SMS, SYSTEM_ALERT_WINDOW。
<!-- CLAUDE_AUDIT_END -->
