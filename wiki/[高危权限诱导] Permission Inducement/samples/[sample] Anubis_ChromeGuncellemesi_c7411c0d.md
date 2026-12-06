---
title: "[sample] Anubis 2025 (wocwvy.czyxoxmbauu.slsa / c7411c0d) Chrome更新自禁图标+1秒循环静默跳无障碍与自点击勾选防卸载逆向剖析"
category: "[高危权限诱导] Permission Inducement"
date: "2026-12-06"
family: "Anubis"
platform: "Android"
sha256: "c7411c0daff520468c3accff4318076a66034b2d14cbae08a5d3ecec2c6ce9ed"
package: "wocwvy.czyxoxmbauu.slsa"
parent_event: "../[事件] Anubis伪装工具应用上架商店诱开无障碍并劫持数百金融覆盖层.md"
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Anubis__c7411c0daf.apk"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\01_复现无障碍页面\\Anubis__c7411c0daf"
sample_on_disk: true
attack_surface: ["android_accessibility", "android_usage_stats", "android_overlay", "android_sms_call_mic"]
coercion_mechanisms: ["1s_infinite_silent_a11y_jump_loop", "non_cancelable_usage_access_scare_dialog", "auto_click_self_grant_in_settings", "anti_uninstall_home_kickback"]
evasion_techniques: ["immediate_icon_hiding", "brand_mismatch_chrome_vs_android_security", "blank_a11y_description"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
---

# [sample] Anubis 2025 (wocwvy.czyxoxmbauu.slsa / c7411c0d) Chrome更新自禁图标+1秒循环静默跳无障碍与自点击勾选防卸载逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 归属事件 | **Anubis** (2025) → [Anubis 伪装工具诱开无障碍与银行覆盖层案](../%5B%E4%BA%8B%E4%BB%B6%5D%20Anubis%E4%BC%AA%E8%A3%85%E5%B7%A5%E5%85%B7%E5%BA%94%E7%94%A8%E4%B8%8A%E6%9E%B6%E5%95%86%E5%BA%97%E8%AF%B1%E5%BC%80%E6%97%A0%E9%9A%9C%E7%A2%8D%E5%B9%B6%E5%8A%AB%E6%8C%81%E6%95%B0%E7%99%BE%E9%87%91%E8%9E%8D%E8%A6%86%E7%9B%96%E5%B1%82.md) |
| 完整 SHA-256 | `c7411c0daff520468c3accff4318076a66034b2d14cbae08a5d3ecec2c6ce9ed` |
| 包名 / 年份 / 大小 | `wocwvy.czyxoxmbauu.slsa` / 2025 / `268,344` 字节 |
| 桌面名 / 无障碍服务 | 桌面：Chrome Güncellemesi ｜ 无障碍：`wocwvy.czyxoxmbauu.slsa.egxltnv` |
| 静态能力位 | `canRetrieveWindowContent=True` · `canPerformGestures=False` · `isAccessibilityTool=False` · 监听范围：全局通配（未限定 packageNames） |
| 共现高危权限 | `CALL_PHONE, PACKAGE_USAGE_STATS, READ_CONTACTS, READ_SMS, RECEIVE_SMS, RECORD_AUDIO, REQUEST_IGNORE_BATTERY_OPTIMIZATIONS, SEND_SMS, SYSTEM_ALERT_WINDOW` |
| 静态可见性 / 真机复现 | `partial_dynamic_or_remote` ｜ 真机 UTG 已复现（`4` 节点 / `5` 边，拒权结果：`GRACEFUL_STAY_OR_DEGRADE`） |
| 本地落盘样本路径 | [Anubis__c7411c0daf.apk](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/android/%E6%A0%B7%E6%9C%AC%E5%BA%93/%E6%81%B6%E6%84%8F%E6%A0%B7%E6%9C%AC/Anubis__c7411c0daf.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Anubis__c7411c0daf.apk`) |
| 真机 UTG 与静态审计目录 | [Anubis__c7411c0daf](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/01_%E5%A4%8D%E7%8E%B0%E6%97%A0%E9%9A%9C%E7%A2%8D%E9%A1%B5%E9%9D%A2/Anubis__c7411c0daf) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Anubis__c7411c0daf`) |

## 2. 完整 UI 诱导链与真机 UTG 实测剖析
1. **桌面与服务双身份错配**：2025 年样本外层以土耳其语 `Chrome Güncellemesi`（Chrome 更新）诱装，启动瞬间自禁用桌面图标隐身，而在系统无障碍列表中却将服务 `egxltnv` 伪装为英文安全组件 **`Android Security`** 且完全省略 `android:description`（真机详情页显示 `"No description provided."`）。
2. **1 秒高频循环 + 自点击勾选 + 卸载拦截**：后台服务 `jtfxlnc.onHandleIntent` 以 1 秒周期持续拉起无界面跳转页 `fymeshs` 强跳无障碍设置，并用不可取消弹窗（`"Sorry! You have no permission to use this app! / Get permission"`）胁迫开启使用情况访问；获权后 `egxltnv.onAccessibilityEvent` 在 `com.android.settings` 中按文本检索自动点击确认，命中卸载关键词则立刻触发 `GLOBAL_ACTION_HOME` 阻断卸载。

## 3. 代码锚点与逐字话术证据
- **代码锚点**：`wocwvy.czyxoxmbauu.slsa.ncec.myvbo.onCreate`；`jtfxlnc.onHandleIntent`；`fymeshs.onCreate`；`egxltnv.onAccessibilityEvent`。
- **逐字原文**：`"Chrome Güncellemesi"` ｜ `"Android Security"` ｜ `"Sorry! / You have no permission to use this app! / Get permission"`。

## 4. 面向检测体系的分层可解决性与评审边界
- **四层高置信全覆盖（✅）**：268 KB 极简无界面包 + 9 项全量隐私/悬浮窗权限 + 1 秒级后台重跳循环 + `Chrome 更新` vs `Android Security` 身份错配，SG 与 HSDR 均可秒级拦截。
