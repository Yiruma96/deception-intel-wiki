---
title: "[sample] Android_ToastAmigo_SmartAppLocker_JSONRomGifAutoAntiUninstall_2366a679（TOASTAMIGO进阶实样Smart AppLocker：明文JSON任务表按ROM分流+全屏GIF录屏教学遮罩+无障碍自动点确定与拦截卸载警告）"
category: 高危权限诱导
platform: Android
family: TOASTAMIGO
sha256: 2366a679bfb69522f37cfe92507e1b028e10b84d4e784568b14211941b5236d5
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\TOASTAMIGO__2366a679bf.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\TOASTAMIGO__2366a679bf"
source_pool: Pool02_UTG_NoA11y
attack_surface: ["android_a11y_hijack", "gif_overlay_coaching", "anti_uninstall_intercept"]
coercion_mechanisms: ["fullscreen_gif_overlay_coaching", "a11y_auto_confirm"]
evasion_techniques: ["libjiagu_packer_stub", "packed_dex_concealment"]
solvable_layers: ["HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] TOASTAMIGO伪装应用锁借全屏半透明遮罩与GIF动图覆盖设置页诱导无障碍劫持国产启动器.md"
analyzed_at: 2026-12-07
wave: overnight-wave-31
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] TOASTAMIGO伪装应用锁借全屏半透明遮罩与GIF动图覆盖设置页诱导无障碍劫持国产启动器.md"
deception_subtype: android_accessibility_abuse
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] Android_ToastAmigo_SmartAppLocker_JSONRomGifAutoAntiUninstall_2366a679（TOASTAMIGO进阶实样Smart AppLocker：明文JSON任务表按ROM分流+全屏GIF录屏教学遮罩+无障碍自动点确定与拦截卸载警告）

> **一句话画像**：`TOASTAMIGO` 工程化演进实样 `Smart AppLocker`（`com.agomi.applocker`，20 项权限，同属广州 `O=Youmi` 证书链）：内置**明文 JSON 任务表按国产/国际 ROM 与系统版本自动分流跳转路径**，在系统设置页上叠放**全屏半透明 GIF 动图录屏教学遮罩**引导开启无障碍，获权后自动帮用户点选确认框，并对后续“关闭服务/卸载应用”警告自动点击取消按钮实现防卸载驻留。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `2366a679bfb69522f37cfe92507e1b028e10b84d4e784568b14211941b5236d5` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android/APK` / `TOASTAMIGO` |
| 样本来源池 / 年份 / 静态可见性 | `Pool02_UTG_NoA11y` / `2017` / `packed_or_encrypted` |
| 包名 / 显示名 / TargetSDK | `com.agomi.applocker` / `Smart AppLocker` / `SDK 24` |
| 权限数 / 无障碍 / 设备管理 / VPN | `20` 项 / `a11y=1` / `admin=0` / `vpn=0` |
| 签名证书 Subject | `Common Name: Migo, Organizational Unit: Amigo, Organization: Youmi, Locality: Guangzhou, State/Province: GuangDong, Country: CN` |
| DEX 高危原语命中 | `packed_or_minimal` |
| 本地 APK 实体路径 | [TOASTAMIGO__2366a679bf.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/TOASTAMIGO__2366a679bf.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\TOASTAMIGO__2366a679bf.apk`) |
| 本地 UTG/静态审计目录 | [TOASTAMIGO__2366a679bf](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/TOASTAMIGO__2366a679bf) · [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/TOASTAMIGO__2366a679bf/静态审计报告.md) |
| 挂载主事件档案 | [[[事件] TOASTAMIGO伪装应用锁借全屏半透明遮罩与GIF动图覆盖设置页诱导无障碍劫持国产启动器]] |

## 2. 实际攻击手法与静态逆向实证

- **ROM 自适应 JSON 脚本 + GIF 动态教学**：标志着端侧无障碍诱导从静态文字提示升级为按机型/ROM 版本精准分流的动态 GIF 教学工程，与本库 2025–2026 年 `%IS_XIAOMI%/%IS_SAMSUNG%` OEM 适配木马一脉相承。
- **同类加壳分支对照**：同证书同期另一实样 `com.goami.applocker`（`1ecdaa38`，包名仅 `agomi/goami` 字母互换）进一步套用 360 加固壳（`com.qihoo.util.StubApp1555239919` + `libjiagu`）隐藏全部核心类，形成“明文版 vs 商业加固版”精准对照。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_accessibility_hijack, android_gif_overlay_coaching, android_anti_uninstall_auto_cancel`
  - 诱导/胁迫机制：`rom_adaptive_json_task_table_routing, fullscreen_gif_tutorial_overlay_get_it_button, auto_click_cancel_on_disable_uninstall_warning`
  - 规避与对抗特征：`package_namespace_transposition_agomi_goami, a11y_label_vs_guide_text_mismatch, commercial_packer_stub_launcher`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：扫描 assets 中针对系统设置控件 ID/文本的 ROM 分流 JSON 任务表与加壳无障碍入口组合。
  - **HSDR（高敏行为识别）**：在系统“停用无障碍/卸载应用”确认窗触发时，严格禁止无障碍服务代点“取消”按钮。
  - **page-tagger / 3B-Agent**：拦截设置页全屏 GIF 教学遮罩及引导文案（`App Locker`）与真实服务名（`Smart AppLocker`）错配诱导。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, page-tagger, 3B-Agent` — DEX 由 libjiagu 加固壳保护，静态文本证据不足，按静态边界不主张 SG 可解；诱导遮罩更多依赖运行时观察。
- **落盘二进制精确校验**：`SHA-256 = 2366a679bfb69522f37cfe92507e1b028e10b84d4e784568b14211941b5236d5` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/TOASTAMIGO__2366a679bf.apk)

**实证复核摘要**：TOASTAMIGO 加固实样，静态可确认无障碍与悬浮窗/使用统计权限以及 GIF 渲染原生库，但核心业务逻辑被 libjiagu 壳封装；MD 的明文 JSON 任务表与遮罩文案需运行时或脱壳后复核。

**本地磁盘实测证据锚点**：
- 实测含 libjiagu 及其 a64/ls/x64/x86 五枚 SO 与 libpl_droidsonroids_gif.so，指向加固壳加 GIF 渲染能力
- manifest 含 BIND_ACCESSIBILITY_SERVICE、AccessibilityService、SYSTEM_ALERT_WINDOW、PACKAGE_USAGE_STATS 与 WRITE_SETTINGS

**自查纠偏记录（较旧版报告修正项）**：
- packer_hits 显示 libjiagu 加固，MD 宣称的“明文 JSON 任务表”缺乏静态佐证，应降级表述
- ui_pwd_hits 含 password/login/cvv，但无真实密码框 UI 证据，不宜标为密码弹窗子类
<!-- CLAUDE_AUDIT_END -->
