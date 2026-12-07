---
title: "[sample] Anubis 2025 (wocwvy.czyxoxmbauu.slsa / c7411c0d) Chrome更新自禁图标+1秒循环静默跳无障碍与自点击勾选防卸载逆向剖析"
category: "[高危权限诱导] Permission Inducement"
date: "2026-12-06"
family: "Anubis"
platform: Android
sha256: c7411c0daff520468c3accff4318076a66034b2d14cbae08a5d3ecec2c6ce9ed
package: "wocwvy.czyxoxmbauu.slsa"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Anubis伪装工具应用上架商店诱开无障碍并劫持数百金融覆盖层.md"
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\无障碍权限诱导攻击\\\\datasets\\\\android\\\\样本库\\\\恶意样本\\\\Anubis__c7411c0daf.apk"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\01_复现无障碍页面\\Anubis__c7411c0daf"
sample_on_disk: true
attack_surface: ["android_accessibility_overlay", "android_sms_otp_interception"]
coercion_mechanisms: ["usage_access_scare_dialog", "a11y_self_grant_loop"]
evasion_techniques: ["randomized_package_name", "icon_hiding"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Anubis伪装工具应用上架商店诱开无障碍并劫持数百金融覆盖层.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — DEX 命中 login/bank/webview 等 UI 文案串并具备 SYSTEM_ALERT_WINDOW 悬浮层能力，存在 SG 可判文本面。
- **落盘二进制精确校验**：`SHA-256 = c7411c0daff520468c3accff4318076a66034b2d14cbae08a5d3ecec2c6ce9ed` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//无障碍权限诱导攻击//datasets//android//样本库//恶意样本//Anubis__c7411c0daf.apk)

**实证复核摘要**：实测 268,344 字节单 DEX 无壳 APK，其权限与字符串证据确证为无障碍+悬浮层+短信/录音采集的 Android 银行木马；'1 秒静默跳转'等行为细节属动态观测，静态未逐指令复核。

**本地磁盘实测证据锚点**：
- 清单含 BIND_ACCESSIBILITY_SERVICE、SYSTEM_ALERT_WINDOW、READ/RECEIVE/SEND/WRITE_SMS、RECORD_AUDIO、PACKAGE_USAGE_STATS 等 23 项权限，与无障碍+悬浮层+短信窃取链吻合
- DEX 命中 login/bank/webview、AccessibilityNodeInfo、MediaProjection，且回连 URL 含 hxxp://en[.]utrace[.]de 等域名

**自查纠偏记录（较旧版报告修正项）**：
- '1 秒循环静默跳转/自点击勾选/图标自禁'等细节属动态观测，GT 静态清单不可直接证实
- 批注 DUP_PKG_CLUSTER 提示该样本与同包名簇重复，需在语料层去重
<!-- CLAUDE_AUDIT_END -->
