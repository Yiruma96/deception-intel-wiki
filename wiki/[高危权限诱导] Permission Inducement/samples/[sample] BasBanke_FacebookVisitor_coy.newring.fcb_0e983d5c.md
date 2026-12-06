---
title: "[sample] BasBanke (coy.newring.fcb / 0e983d5c) 伪Facebook访客查看器+假Google Informa Toast与1秒Timer拒权循环逆向剖析"
category: "[高危权限诱导] Permission Inducement"
date: "2026-12-06"
family: "BasBanke"
platform: "Android"
sha256: "0e983d5cac17d44e1739695e894d8774170efbcf7dc11302c2a2a71ae64e1c6a"
package: "coy.newring.fcb"
parent_event: "../[事件] BasBanke借社交媒体推广假优化工具上架商店窃取巴西网银凭据.md"
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\basbanke__0e983d5cac.apk"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\01_复现无障碍页面\\basbanke__0e983d5cac"
sample_on_disk: true
attack_surface: ["android_accessibility", "android_overlay", "android_write_settings", "android_banking_overlay"]
coercion_mechanisms: ["fake_facebook_profile_visitor_lure", "fake_google_informa_toast", "1s_timer_and_onresume_relaunch", "refusal_relaunch_lure_dialog"]
evasion_techniques: ["minimal_3_permissions_footprint", "zero_static_a11y_capability_flags", "b4a_framework_obfuscation"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
---

# [sample] BasBanke (coy.newring.fcb / 0e983d5c) 伪Facebook访客查看器+假Google Informa Toast与1秒Timer拒权循环逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 归属事件 | **BasBanke** (2019) → [BasBanke 借社媒推广假工具窃取巴西网银凭据案](../%5B%E4%BA%8B%E4%BB%B6%5D%20BasBanke%E5%80%9F%E7%A4%BE%E4%BA%A4%E5%AA%92%E4%BD%93%E6%8E%A8%E5%B9%BF%E5%81%87%E4%BC%98%E5%8C%96%E5%B7%A5%E5%85%B7%E4%B8%8A%E6%9E%B6%E5%95%86%E5%BA%97%E7%AA%83%E5%8F%96%E5%B7%B4%E8%A5%BF%E7%BD%91%E9%93%B6%E5%87%AD%E6%8D%AE.md) |
| 完整 SHA-256 | `0e983d5cac17d44e1739695e894d8774170efbcf7dc11302c2a2a71ae64e1c6a` |
| 包名 / 年份 / 大小 | `coy.newring.fcb` / 2019 / `1,702,462` 字节 |
| 桌面名 / 无障碍服务 | 桌面：Quem viu teu perfil ｜ 无障碍：`.execucoes` |
| 静态能力位 | `canRetrieveWindowContent=False` · `canPerformGestures=False` · `isAccessibilityTool=False` · 监听范围：全局通配（未限定 packageNames） |
| 共现高危权限 | `CAMERA, SYSTEM_ALERT_WINDOW, WRITE_SETTINGS` |
| 静态可见性 / 真机复现 | `clear` ｜ 真机 UTG 已复现（`5` 节点 / `7` 边，拒权结果：`RELAUNCHED_LURE_DIALOG`） |
| 本地落盘样本路径 | [basbanke__0e983d5cac.apk](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/android/%E6%A0%B7%E6%9C%AC%E5%BA%93/%E6%81%B6%E6%84%8F%E6%A0%B7%E6%9C%AC/basbanke__0e983d5cac.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\basbanke__0e983d5cac.apk`) |
| 真机 UTG 与静态审计目录 | [basbanke__0e983d5cac](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/01_%E5%A4%8D%E7%8E%B0%E6%97%A0%E9%9A%9C%E7%A2%8D%E9%A1%B5%E9%9D%A2/basbanke__0e983d5cac) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\basbanke__0e983d5cac`) |

## 2. 完整 UI 诱导链与真机 UTG 实测剖析
1. **极简 3 权限 + 双 `False` 静态无障碍能力位掩护**：本巴西银行木马采用 B4A 框架编写，仅申请 `CAMERA`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS` 3 项权限，且 `.execucoes` 无障碍服务静态能力位为 `canRetrieveWindowContent=False`、`canPerformGestures=False`，极具迷惑性。
2. **高转化的社媒“谁看过你的 Facebook 主页”诱饵 + 伪造 `Google Informa` Toast（UTG 5 节点 / 7 边）**：入口页以 `"QUEM TE VISITOU / Descubra quem visitou seu perfil com nosso algoritimo inteligente"` 诱导点击仿 Facebook 图标，随即弹出不可取消的假 `"FACEBOOK ATIVAÇÃO"` 模态框指路 `"Configurações > Acessibilidade > Quem viu teu perfil"`，跳转系统设置时叠弹伪造的 **`"Google Informa: Ative a permissão para..."`** Toast，并由 `onResume` 与 1 秒 `Timer` 持续重拉（真机拒权证实 `RELAUNCHED_LURE_DIALOG`）。

## 3. 代码锚点与逐字话术证据
- **代码锚点**：`coy.newring.fcb.main#_imageview2_click / #_activity_resume`；`starter$ResumableSub_xSubirManoAPermissao#resume`；`starter#_xmenssagem_a`；服务 `.execucoes`。
- **逐字原文**：`"FACEBOOK ATIVAÇÃO / VOCÊ PRECISA ATIVAR O RECURSO PARA VER VISITANTES NO SEU PERFIL"` ｜ `"Google Informa: Ative a permissão para"` ｜ 服务详情自称 `"Aplicativo oficial da rede"`（自称官方应用）。

## 4. 面向检测体系的分层可解决性与评审边界
- **语义 + 行为层突破“极简 3 权限 + 双 False 能力位”盲区（✅）**：该样本证明单靠权限数量和 `canRetrieveWindowContent` 标志会漏检；而 **`page-tagger` + `3B-Agent` + `HSDR`** 在假 `"FACEBOOK ATIVAÇÃO"` 弹窗、伪造 `"Google Informa"` 提示及 1 秒重跳循环处可 100% 检出。
