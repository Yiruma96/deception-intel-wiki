---
title: "[sample] BanBra (com.brazil.android.free / b5a64791) Defensor Digital极简无信息弹窗+Firebase实时远控与FakeLock全屏GIF叠层逆向剖析"
category: "[密码框诱导] Credential Phishing"
date: "2026-12-06"
family: "BanBra"
platform: "Android"
sha256: "b5a64791728aa641838d2a478375f5d46f91c91b8df0cde34b21dda2d4d7d8a1"
package: "com.brazil.android.free"
parent_event: "../[事件] BanBra巴西银行木马伪装Defensor Digital数字防护借Firebase实时操控无障碍覆盖窃密案.md"
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\BanBra__b5a6479172.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\BanBra__b5a6479172"
sample_on_disk: true
attack_surface: ["android_accessibility", "android_overlay", "android_write_settings", "android_firebase_rat", "android_banking_overlay"]
coercion_mechanisms: ["cold_start_non_cancelable_single_button_dialog", "minimal_info_rationale_permission_needed", "overlay_permission_refusal_loop", "fullscreen_gif_touch_intercept_overlay"]
evasion_techniques: ["minimal_permission_footprint", "firebase_legit_cloud_c2", "reused_fakelock_template"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
---

# [sample] BanBra (`com.brazil.android.free` / `b5a64791`) `Defensor Digital` 极简无信息弹窗 + Firebase 实时远控与 FakeLock 全屏 GIF 叠层逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 归属事件 | **BanBra** → [BanBra 巴西银行木马借 Firebase 实时操控窃密案](../[事件]%20BanBra巴西银行木马伪装Defensor%20Digital数字防护借Firebase实时操控无障碍覆盖窃密案.md) |
| 完整 SHA-256 | `b5a64791728aa641838d2a478375f5d46f91c91b8df0cde34b21dda2d4d7d8a1` |
| 包名 / 年份 / 大小 | `com.brazil.android.free` / 2020 / `2,217,238` 字节 |
| 桌面名 / 服务名 | `Defensor Digital`（“数字防护者”安全人设）；主界面占位文本仅 `"Beginning Android"` |
| 无障碍服务类名 | `com.brazil.android.free.CommandService`（`android:description="Permission is needed"`） |
| 静态能力位 | `canRetrieveWindowContent=True` · `canPerformGestures=True` · `isAccessibilityTool=False` · 全局通配（获权后 `flags=89, eventTypes=-1`） |
| 共现高危权限 | **极简 2 项权限**：仅 `SYSTEM_ALERT_WINDOW`, `WRITE_SETTINGS`（放弃短信/通话/通讯录权限以降低静态报毒率！） |
| 静态可见性 / 真机复现 | `clear`（无加壳明文 Java + `assets/help.html`）｜ 真机 UTG 已复现（`3` 节点 / `4` 边，拒权结果：`STALE_SETTINGS_BACKSTACK`） |
| 本地落盘样本路径 | [BanBra__b5a6479172.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/BanBra__b5a6479172.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\BanBra__b5a6479172.apk`) |
| 真机 UTG 与静态审计目录 | [BanBra__b5a6479172](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/BanBra__b5a6479172) |

## 2. 极简权限面 + 三阶设置跳转与 Firebase 实时操控链

1. **三阶高敏设置连环拉起（UTG Step 1–4）**：`MainActivity.onCreate` 跳过业务界面（`activity_main.xml` 仅一行 `"Beginning Android"` 模板字样），依次拉起 `ACTION_MANAGE_OVERLAY_PERMISSION`（`requestCode=12`，`onActivityResult` 中未获权则无限重跳！）、`ACTION_MANAGE_WRITE_SETTINGS`（`requestCode=13`，真机首先停在“修改系统设置”页），再由 `SetAccessEnable()` 弹出 `setCancelable(false)` 且仅有一个 `OK` 按钮的极简弹窗（`Warning / Permission is needed`）直跳 `ACTION_ACCESSIBILITY_SETTINGS`。
2. **Firebase 实时云控收割全屏控件树与输入注入**：一旦授权，`CommandService.Configure_command()` 以 `android_id` 订阅 `hxxps://remotebrazil[.]firebaseio[.]com` 的 `cmd` 子节点，支持 `back/home/click/touch/text/screen/lock/unlock/recent/launch/close/uninstall/notification/getinfo/content/appList` 16 类远控命令，同时 `onAccessibilityEvent` 持续抓取全屏非 `systemui` 控件树回传攻击者，在受害者登录巴西网银输入密码时实时读取并操作转账。
3. **FakeLock 全屏 GIF 触摸截获遮罩**：远控触发 `TopService` 添加 `type=2006/2038` 全屏悬浮 `WebView` 加载 `assets/help.html`（`<title>FakeLock | Help</title>` + 满屏 `sample.gif`，注册 `OnTouchListener` 拦截全部点击），用于在远程操控转账或窃密时遮蔽屏幕。

## 3. 代码锚点与逐字话术证据

- **关键代码锚点**：`com.brazil.android.free.MainActivity.Check_over_permission` / `setTime_android` / `AccessEnable_Check` / `SetAccessEnable`；`CommandService.onServiceConnected` / `Configure_command`；`TopService.onCreate` + `assets/help.html`。
- **逐字原文**：`"Warning"` / `"Permission is needed"` / `"OK"`（弹窗与 `android:description` 共用极简零解释文案）；`"FakeLock | Help"`；云端路径 `hxxps://remotebrazil[.]firebaseio[.]com`。

## 4. 面向检测体系的分层可解决性与评审边界

- **极简权限面突破传统杀软，但 HSDR + page-tagger + 3B-Agent 可 100% 稳检（✅）**：该样本故意放弃短信/通话/通讯录等传统银行木马权限，证明“按权限数量打分”的粗粒度策略会漏检；而端侧通过 **HSDR** 捕获冷启动连环强跳悬浮窗/写系统设置/无障碍三类高敏设置（含悬浮窗拒权死循环），结合 **page-tagger** 识别“空壳界面 + 不可取消单按钮无解释 `Permission is needed`”，叠加 **SG** 检出 Firebase 远控全能力手势服务与 FakeLock 全屏覆盖窗，可精准检出。
