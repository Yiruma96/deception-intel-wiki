---
title: "[sample] StealJob / DoNot APT-C-35 (com.update.gooqle / d86e5400) 包名形近字仿冒Google更新借单按钮弹窗诱开无障碍与拒权自隐身逆向剖析"
category: "[APT攻击] APT Campaigns"
date: "2026-12-06"
family: "StealJob"
apt_group: "DoNot Team (APT-C-35)"
platform: "Android"
sha256: "d86e540090342256986bfb56795f5d6ae3a3fb2814c2a3f3f85d8fb98929fcf9"
package: "com.update.gooqle"
parent_event: "../[APT] StealJob（DoNot APT-C-35）仿冒Google Update Service拼写混淆包名借单按钮弹窗诱开无障碍窃密案.md"
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\StealJob__d86e540090.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\StealJob__d86e540090"
sample_on_disk: true
attack_surface: ["android_accessibility", "android_sms_call_mic_location"]
coercion_mechanisms: ["cold_start_non_cancelable_single_button_dialog", "fake_update_impersonation", "brand_impersonation_google", "trapped_blank_screen_on_refusal"]
evasion_techniques: ["package_name_typosquatting", "self_hide_launcher_icon_on_exit", "uninstall_shortcut_broadcast"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
---

# [sample] StealJob / DoNot APT-C-35 (`com.update.gooqle` / `d86e5400`) 包名形近字仿冒 Google 更新借单按钮弹窗诱开无障碍与拒权自隐身逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| APT 组织 / 家族 | **DoNot Team (APT-C-35) — StealJob** → [StealJob 定向窃密事件](../[APT]%20StealJob（DoNot%20APT-C-35）仿冒Google%20Update%20Service拼写混淆包名借单按钮弹窗诱开无障碍窃密案.md) |
| 完整 SHA-256 | `d86e540090342256986bfb56795f5d6ae3a3fb2814c2a3f3f85d8fb98929fcf9` |
| 包名 / 年份 / 大小 | `com.update.gooqle`（字母 `q` 仿冒 `google`）/ 2019 / `1,040,491` 字节 |
| 桌面名 / 服务名 / 描述 | 三处统一伪装为 `Google Update Service`（`android:description="@string/app_name"`） |
| 无障碍服务类名 | `com.jgoogle.android.gservicekns.nine.ninere` |
| 静态能力位 | `canRetrieveWindowContent=True` · `canPerformGestures=False` · `isAccessibilityTool=False` · 全局通配监听 8/16/32/2048 文本事件 |
| 共现高危权限 | `CALL_PHONE`, `PROCESS_OUTGOING_CALLS`, `READ_CONTACTS`, `READ_SMS`, `RECEIVE_SMS`, `RECORD_AUDIO`, `SEND_SMS`, `WRITE_SETTINGS` |
| 静态可见性 / 真机复现 | `clear`（无加壳明文 Java）｜ 真机 UTG 已复现（`7` 节点 / `8` 边，拒权结果：`TRAPPED_ON_LURE_SCREEN`） |
| 本地落盘样本路径 | [StealJob__d86e540090.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/StealJob__d86e540090.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\StealJob__d86e540090.apk`) |
| 真机 UTG 与静态审计目录 | [StealJob__d86e540090](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/StealJob__d86e540090) |

## 2. 定向 APT 诱导链与反排查自隐身机制

1. **大批量运行时权限前置收割（UTG Step 1–2）**：目标用户点击伪造的 `Google Update Service` 后，先在旧版 `targetSdk=22` 系统权限审查页一次性索取短信、文件媒体、联系人、通话记录、电话、麦克风与定位 7 大敏感权限组。
2. **硬编码单按钮不可取消强阻断弹窗（UTG Step 3）**：`MainActivity.onCreate` 注册 `job_demo_tag` 周期任务后检查 `enabled_accessibility_services`，未包含 `com.jgoogle.android.gservicekns.nine.ninere` 即以 `AlertDialog.Builder.setCancelable(false)` 硬编码弹出仅含单一 `Ok` 按钮的弹窗：
   - 原文：`"Please enable 'Accessibility' for 'Google Update Service' to get this working. Tap on 'Ok' to go to Accessibility Settings."`
3. **点击直跳系统设置 + 退出即自毁桌面图标**：点 `Ok` 执行 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))`；而只要用户触发 `onBackPressed` 或 `onDestroy`，`MainActivity#a()` 立即调用 `setComponentEnabledSetting(..., COMPONENT_ENABLED_STATE_DISABLED, DONT_KILL_APP)` 并发送 `UNINSTALL_SHORTCUT` 广播抹除桌面图标，阻止目标人工复核与撤权。真机点 `Deny` 后，+2.0s / +5.5s / +10.5s 界面被困在空白 `MainActivity` 中无正常功能出口。

## 3. 代码锚点与逐字话术证据

- **关键代码锚点**：`com.jgoogle.android.gservicekns.MainActivity#onCreate` / `MainActivity$1#onClick` / `MainActivity#a()`（自隐藏）；`com.jgoogle.android.gservicekns.nine.ninere#onAccessibilityEvent`；`res/xml/accessibility.xml`。
- **逐字原文**：`"Please enable 'Accessibility' for 'Google Update Service' to get this working. Tap on 'Ok' to go to Accessibility Settings."` ｜ 按钮：`"Ok"` ｜ 描述：`"Google Update Service"`。

## 4. 面向检测体系的分层可解决性与评审边界

- **SG + HSDR + page-tagger + 3B-Agent（四层全命中 ✅）**：SG 精准捕获包名形近字（`gooqle` / `jgoogle`）冒充 `Google Update Service` 与 8 项通信/录音高危权限共现；`page-tagger` 与 `3B-Agent` 在原生弹窗阶段即可基于“冒充系统更新 + 不可取消单按钮强导无障碍”零延迟拦截，无需等待桌面图标自毁。
