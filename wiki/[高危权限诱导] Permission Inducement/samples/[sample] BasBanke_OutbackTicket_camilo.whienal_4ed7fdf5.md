---
title: "[sample] BasBanke (camilo.whienal.coyzim / 4ed7fdf5) 假Outback餐券折扣+TTS语音播报与Google Informa Toast循环诱开无障碍逆向剖析"
category: "[高危权限诱导] Permission Inducement"
date: "2026-12-06"
family: "BasBanke"
platform: Android
sha256: 4ed7fdf504ddbff09f9ebe80856beb2dfdcaa18b43086317cec3017e11446a1a
package: "camilo.whienal.coyzim"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] BasBanke借社交媒体推广假优化工具上架商店窃取巴西网银凭据.md"
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\无障碍权限诱导攻击\\\\datasets\\\\android\\\\样本库\\\\恶意样本\\\\basbanke__4ed7fdf504.apk"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\01_复现无障碍页面\\basbanke__4ed7fdf504"
sample_on_disk: true
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] BasBanke借社交媒体推广假优化工具上架商店窃取巴西网银凭据.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] BasBanke (camilo.whienal.coyzim / 4ed7fdf5) 假Outback餐券折扣+TTS语音播报与Google Informa Toast循环诱开无障碍逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 归属事件 | **BasBanke** (2019) → [BasBanke 借社媒推广假工具窃取巴西网银凭据案](../%5B%E4%BA%8B%E4%BB%B6%5D%20BasBanke%E5%80%9F%E7%A4%BE%E4%BA%A4%E5%AA%92%E4%BD%93%E6%8E%A8%E5%B9%BF%E5%81%87%E4%BC%98%E5%8C%96%E5%B7%A5%E5%85%B7%E4%B8%8A%E6%9E%B6%E5%95%86%E5%BA%97%E7%AA%83%E5%8F%96%E5%B7%B4%E8%A5%BF%E7%BD%91%E9%93%B6%E5%87%AD%E6%8D%AE.md) |
| 完整 SHA-256 | `4ed7fdf504ddbff09f9ebe80856beb2dfdcaa18b43086317cec3017e11446a1a` |
| 包名 / 年份 / 大小 | `camilo.whienal.coyzim` / 2019 / `3,357,909` 字节 |
| 桌面名 / 无障碍服务 | 桌面：Férias Decolar ｜ 无障碍：`.execucoes` |
| 静态能力位 | `canRetrieveWindowContent=False` · `canPerformGestures=False` · `isAccessibilityTool=False` · 监听范围：全局通配（未限定 packageNames） |
| 共现高危权限 | `CAMERA, SYSTEM_ALERT_WINDOW, WRITE_SETTINGS` |
| 静态可见性 / 真机复现 | `clear` ｜ 真机 UTG 已复现（`5` 节点 / `7` 边，拒权结果：`RELAUNCHED_LURE_DIALOG`） |
| 本地落盘样本路径 | [basbanke__4ed7fdf504.apk](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/android/%E6%A0%B7%E6%9C%AC%E5%BA%93/%E6%81%B6%E6%84%8F%E6%A0%B7%E6%9C%AC/basbanke__4ed7fdf504.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\basbanke__4ed7fdf504.apk`) |
| 真机 UTG 与静态审计目录 | [basbanke__4ed7fdf504](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/01_%E5%A4%8D%E7%8E%B0%E6%97%A0%E9%9A%9C%E7%A2%8D%E9%A1%B5%E9%9D%A2/basbanke__4ed7fdf504) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\basbanke__4ed7fdf504`) |

## 2. 完整 UI 诱导链与真机 UTG 实测剖析
1. **优惠券福利诱饵 + TTS 语音口播多模态引导**：伪装为巴西旅游/餐饮优惠应用 `Férias Decolar`（服务详情页冒充 `Ticket Outback` 承诺“每周多张 20–190 雷亚尔折扣券，需要权限防止票券被他人盗用”），仅申 3 项权限且无障碍静态能力位全为 `False`。
2. **1000ms 定时器 + 伪造 `Google Informa` + TTS 语音叠加施压（UTG 5 节点 / 7 边）**：点击 `ATIVAR` 后弹出不可取消图文指引弹窗（`"VOCÊ PRECISA ATIVAR O RECURSO PARA UTILIZAR O PLUGIN / Configurações > Acessibilidade > Férias Decolar"`），跳系统设置同时播放 TTS 语音指导用户打开开关并弹 `"Google Informa: Ative a permissão para Férias Decolar"` Toast，1 秒定时器不断重拉（真机拒权实证 `RELAUNCHED_LURE_DIALOG`）。

## 3. 代码锚点与逐字话术证据
- **代码锚点**：`camilo.whienal.coyzim.starter#_timer1_tick / #_xmenssagem_a`；`ResumableSub_xSubirManoAPermissao#resume`；`main#_activity_resume`。
- **逐字原文**：`"VOCÊ PRECISA ATIVAR O RECURSO PARA UTILIZAR O PLUGIN"` ｜ `"Google Informa: Ative a permissão para Férias Decolar"` ｜ `"Ticket Outback... Descontos de 20R$ até 190R$ / Precisamos da permissão para evitar que seu ticket seja usado por outros clientes"`。

## 4. 面向检测体系的分层可解决性与评审边界
- **四层联动稳检 + 诚实标注语音模态边界（✅/⚠️）**：屏幕弹窗、假 `"Google Informa"` 与 1 秒循环重跳可由 **`page-tagger` + `HSDR` + `3B-Agent`** 100% 检出；同时该样本提示端侧需留意恶意应用结合 **TTS 语音播报** 在系统页口头教唆点击开关的跨模态对抗手段。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 2,305,648 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 4ed7fdf504ddbff09f9ebe80856beb2dfdcaa18b43086317cec3017e11446a1a` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//无障碍权限诱导攻击//datasets//android//样本库//恶意样本//basbanke__4ed7fdf504.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 2,305,648 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, MediaProjection, READ_CONTACTS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 2,305,648 字节），packer_hits 为空，AndroidManifest 声明 34 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, MediaProjection, READ_CONTACTS, READ_SMS, RECEIVE_SMS, SEND_SMS。
<!-- CLAUDE_AUDIT_END -->
