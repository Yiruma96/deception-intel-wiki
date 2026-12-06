---
title: "[sample] Banker (service.webview.kiszweb / bf531cb8) 兄弟变体WhatsLocal冷启动Toast跳无障碍+ToastWindow自索悬浮窗加载远端钓鱼逆向剖析"
category: "[密码框诱导] Credential Phishing"
date: "2026-12-06"
family: "Banker_WhatsLocal"
platform: "Android"
sha256: "bf531cb83c6d1c374efe5df8d906a5a6f72cc94548eb6717320c2811e3d8e1e8"
package: "service.webview.kiszweb"
parent_event: "../[事件] 巴西WhatsApp定位诱饵WebView银行木马借冷启动葡语Toast直跳无障碍自授权窃密案.md"
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Banker__bf531cb83c.apk"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\01_复现无障碍页面\\Banker__bf531cb83c"
sample_on_disk: true
attack_surface: ["android_accessibility", "android_overlay", "android_usage_stats", "android_remote_webview_phishing"]
coercion_mechanisms: ["cold_start_toast_zero_cancel_jump", "fake_whatsapp_tracker_lure", "post_grant_back_exit_and_overlay_escalate"]
evasion_techniques: ["minimal_2_permissions_footprint", "cloned_1414652b_builder_variant", "remote_webview_c2_phishing"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
---

# [sample] Banker (service.webview.kiszweb / bf531cb8) 兄弟变体WhatsLocal冷启动Toast跳无障碍+ToastWindow自索悬浮窗加载远端钓鱼逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 归属事件 | **Banker_WhatsLocal** (2018) → [巴西 WhatsApp 定位诱饵 WebView 银行木马案](../%5B%E4%BA%8B%E4%BB%B6%5D%20%E5%B7%B4%E8%A5%BFWhatsApp%E5%AE%9A%E4%BD%8D%E8%AF%B1%E9%A5%B5WebView%E9%93%B6%E8%A1%8C%E6%9C%A8%E9%A9%AC%E5%80%9F%E5%86%B7%E5%90%AF%E5%8A%A8%E8%91%A1%E8%AF%ADToast%E7%9B%B4%E8%B7%B3%E6%97%A0%E9%9A%9C%E7%A2%8D%E8%87%AA%E6%8E%88%E6%9D%83%E7%AA%83%E5%AF%86%E6%A1%88.md) |
| 完整 SHA-256 | `bf531cb83c6d1c374efe5df8d906a5a6f72cc94548eb6717320c2811e3d8e1e8` |
| 包名 / 年份 / 大小 | `service.webview.kiszweb` / 2018 / `1,414,652` 字节 |
| 桌面名 / 无障碍服务 | 桌面：WhatsLocal - Ache Já! ｜ 无障碍：`desire.fenix.service.novoapp.packages.A11y` |
| 静态能力位 | `canRetrieveWindowContent=True` · `canPerformGestures=False` · `isAccessibilityTool=False` · 监听范围：全局通配（未限定 packageNames） |
| 共现高危权限 | `PACKAGE_USAGE_STATS, SYSTEM_ALERT_WINDOW` |
| 静态可见性 / 真机复现 | `clear` ｜ 真机 UTG 已复现（`4` 节点 / `5` 边，拒权结果：`GRACEFUL_STAY_OR_DEGRADE`） |
| 本地落盘样本路径 | [Banker__bf531cb83c.apk](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/android/%E6%A0%B7%E6%9C%AC%E5%BA%93/%E6%81%B6%E6%84%8F%E6%A0%B7%E6%9C%AC/Banker__bf531cb83c.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Banker__bf531cb83c.apk`) |
| 真机 UTG 与静态审计目录 | [Banker__bf531cb83c](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/01_%E5%A4%8D%E7%8E%B0%E6%97%A0%E9%9A%9C%E7%A2%8D%E9%A1%B5%E9%9D%A2/Banker__bf531cb83c) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Banker__bf531cb83c`) |

## 2. 完整 UI 诱导链与真机 UTG 实测剖析
1. **与 `4a021903` 严格同体积（`1,414,652` B）的批量换包变体**：更换包名为 `service.webview.kiszweb`、应用名为 `WhatsLocal - Ache Já!`，完整复用 `desire.fenix.service.novoapp.packages.*` 与 `bitsolution[.]info` 远端 WebView 基础设施，证明该团伙通过自动化换名流水线批量铺货。
2. **无障碍获权 → 自动 BACK 退设置 → `ToastWindow.launchDrawOverlay` 升级悬浮窗**：冷启动零取消直跳无障碍设置，获权后自动发 `BACK` 退出设置页并由 `ToastWindow.launchDrawOverlay` 二次索要悬浮窗以承载银行密码覆盖层；真机拒权后退回加载远端域失败页。

## 3. 代码锚点与逐字话术证据
- **代码锚点**：`desire.fenix.service.novoapp.packages.MainActivity.setAccessibilityPermissions`；`MainService.a11yperms`；`ToastWindow.launchDrawOverlay`。
- **逐字原文**：`"Para continuar habilite o app WhatsLocaliza - Ache Já!"` ｜ `"Utilize o WhatsLocal - Ache Já! Para rastrear o whats de quem você quiser! * Totalmente Gratuito"`。

## 4. 面向检测体系的分层可解决性与评审边界
- **四层协同稳检（✅）**：SG 跨包名识别同一 `desire.fenix` 代码家族与极简 2 权限+全屏读窗无障碍特征；HSDR 在零界面冷启动直跳设置阶段即阻断。
