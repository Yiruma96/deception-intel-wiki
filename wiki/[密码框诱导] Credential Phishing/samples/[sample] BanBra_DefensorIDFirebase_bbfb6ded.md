---
title: "[sample] BanBra_DefensorIDFirebase_bbfb6ded（真机UTG池02：假身份防护DEFENSOR ID拒悬浮窗递归重跳+Firebase远控全屏GIF假锁屏）"
category: 密码框诱导
platform: Android
family: BanBra
sha256: bbfb6dedc01492ca3ac0c4f77343a22162518b306660e9ce958f2a6369ffaf13
first_seen: 2020
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] BanBra巴西银行木马伪装Defensor Digital数字防护借Firebase实时操控无障碍覆盖窃密案.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\BanBra__bbfb6dedc0.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\BanBra__bbfb6dedc0"
attack_surface: ["android-overlay-phishing", "accessibility-credential-harvest"]
coercion_mechanisms: ["fake-banking-login-overlay"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 反沙箱未触发池02, 个案逆向剖析, Android, 密码框诱导, BanBra]
created: 2026-12-06
updated: 2026-12-06
track: 密码框诱导
source_pool: local_android_pool
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] BanBra巴西银行木马伪装Defensor Digital数字防护借Firebase实时操控无障碍覆盖窃密案.md"
deception_subtype: mobile_banking_overlay
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] BanBra_DefensorIDFirebase_bbfb6ded（真机UTG池02：假身份防护DEFENSOR ID拒悬浮窗递归重跳+Firebase远控全屏GIF假锁屏）

> **一句话核心结论**：巴西 **BanBra** 银行木马实测样本（`com.secure.protect.world`，`DEFENSOR ID`），空壳主界面弹单按钮不可取消弹窗直跳无障碍、拒授悬浮窗即递归重跳，获权后注册为 Firebase 远控节点下发全屏 WebView GIF 假锁屏实施后台网银盗刷。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `bbfb6dedc01492ca3ac0c4f77343a22162518b306660e9ce958f2a6369ffaf13` |
| 威胁家族 / 平台 / 年份 | **BanBra** / Android / `2020` |
| 实测池分类 / 静态可见性 | `Pool02_NoA11yTrigger` / `clear` |
| 包名 / 桌面显示名 | `com.secure.protect.world` / `DEFENSOR ID` |
| 宣称伪装品牌 | DEFENSOR ID（公共辩护人/身份保护类安全工具人设） |
| 系统无障碍列表服务名 | `DEFENSOR ID` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] BanBra巴西银行木马伪装Defensor Digital数字防护借Firebase实时操控无障碍覆盖窃密案]] |
| 本地 APK 实体路径 | [BanBra__bbfb6dedc0.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/BanBra__bbfb6dedc0.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\BanBra__bbfb6dedc0.apk`, `2,155,885` 字节) |
| 本地真机 UTG 实测目录 | [BanBra__bbfb6dedc0](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/BanBra__bbfb6dedc0) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\BanBra__bbfb6dedc0`) |

## 2. 静态逆向与反沙箱触发链路证据

- **核心申请与诱导路径**：空壳主界面冷启动即弹出唯一按钮的不可取消 "Warning / Permission is needed" 弹窗，一步直跳系统无障碍列表，并在拒绝悬浮窗授权时递归重跳；获权后把设备注册为 Firebase 远控节点，执行锁屏/点击/文本读取/卸载等指令，锁屏由全屏 WebView GIF 遮罩实现。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍 android:description 被压缩为极简模糊文案 "Please check the permission for App"，不披露 typeAllMask 全事件监听、canRetrieveWindowContent 读取全部窗口内容与 canPerformGestures 手势注入；服务标签复用 app_name 冒充同一安全品牌；assets/he
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`CARRIER_NATIVE_DIALOG_OR_ACTIVITY`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`CARRIER_WEBVIEW_LOCAL_HTML`、`CARRIER_OVERLAY_MASK_OR_GUIDE`、`CARRIER_GIF_OR_IMAGE_GUIDE`、`COERCE_NO_SKIP_NON_CANCELABLE`、`COERCE_REFUSAL_LOOP_RELAUNCH`、`COERCE_OVERLAY_STACK_ON_SETTINGS`
- **个案关键洞察**：无障碍描述刻意压缩为一句空话 `'Please check the permission for App'` 隐瞒全事件、读屏与手势能力。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/签名/品牌错配、假系统组件、伪 `isAccessibilityTool`、ZIP 伪加密、`.css`/`.so` 伪装 DEX 与私用区字符 | **直接命中** |
| `HSDR` | 监测运行期触发系统设置页强跳、Root/Xposed 改写 `Settings.Secure`、假取消按钮跳转、自藏图标及 LiveKit/录屏外泄 | **直接命中** |
| `page-tagger` | 识别假兼容/假自动卸载页、动态换标 HTML 引导、红绿清单与设置页伪开关手指浮层 | **直接命中** |
| `3B-Agent` | 识破刻意错拼文案（`Accessiblility`）、假免费/隐私承诺与非必要无障碍诱导，实现语义级鲁棒拦截 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_overlay`, `android_fakelock_gif_mask`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`cold_start_single_btn_warning_dialog`, `recursive_overlay_refusal_relaunch`, `firebase_remote_webview_gif_lockscreen`
- **对抗规避手法（`evasion_techniques`）**：`minimal_vague_a11y_description`, `firebase_realtime_db_c2`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 3,358,004 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = bbfb6dedc01492ca3ac0c4f77343a22162518b306660e9ce958f2a6369ffaf13` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/BanBra__bbfb6dedc0.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 3,358,004 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, SYSTEM_ALERT_WINDOW, WRITE_SETTINGS，归类为 `mobile_banking_overlay`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 3,358,004 字节），packer_hits 为空，AndroidManifest 声明 10 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, SYSTEM_ALERT_WINDOW, WRITE_SETTINGS；内嵌 HTML/JS 资产 1 份。
<!-- CLAUDE_AUDIT_END -->
