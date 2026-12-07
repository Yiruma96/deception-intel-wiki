---
title: "[sample] Anubis 冒充 MX Player 与 Google Play Protect 700ms 定时强跳及拒权级联电池优化实测逆向（ivo.baxkjggmgror.itiukv / 2d8c7e26）"
type: sample-analysis
category: 高危权限诱导
family: Anubis
platform: Android
sha256: 2d8c7e26be34608a9a78a7b9d0f8252f1ee7a910fbb540521f49af0c6ad513a8
package: ivo.baxkjggmgror.itiukv
app_name: "MX Player"
target_sdk: 26
date_analyzed: 2026-12-06
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Anubis伪装工具应用上架商店诱开无障碍并劫持数百金融覆盖层.md"
tags: [sample-analysis, Anubis, Android, A1无障碍诱导, 使用情况统计权限, 700ms定时强跳, 身份双轨分裂, 拒权级联电池优化, SystemError495防卸载, 真机UTG实测]
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\无障碍权限诱导攻击\\\\datasets\\\\android\\\\样本库\\\\恶意样本\\\\Anubis__2d8c7e26be.apk"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\01_复现无障碍页面\\Anubis__2d8c7e26be"
sample_on_disk: true
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Anubis伪装工具应用上架商店诱开无障碍并劫持数百金融覆盖层.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# 实测样本逆向剖析：Anubis（`ivo.baxkjggmgror.itiukv` / `MX Player` → `Google Play Protect` / `2d8c7e26`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[Anubis__2d8c7e26be.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/android/%E6%A0%B7%E6%9C%AC%E5%BA%93/%E6%81%B6%E6%84%8F%E6%A0%B7%E6%9C%AC/Anubis__2d8c7e26be.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Anubis__2d8c7e26be.apk`)
> - 真机 UTG 与静态审计目录：[Anubis__2d8c7e26be](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/01_%E5%A4%8D%E7%8E%B0%E6%97%A0%E9%9A%9C%E7%A2%8D%E9%A1%B5%E9%9D%A2/Anubis__2d8c7e26be) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Anubis__2d8c7e26be`)

> **核心归档结论**：本样本是 Zimperium 曾深度披露的经典 **Anubis 全明文银行窃密木马**（源码 100% 未加壳 + 真机 `emulator-5556` UTG 双核验）。样本最突出的攻击巧思在于 **「三层身份分裂 + 权限梯次围猎」**：桌面伪装成知名播放器 **`MX Player`**，进入系统无障碍列表却摇身一变冒充官方安全引擎 **`Google Play Protect`**；引导阶段先用不可取消弹窗（`setCancelable(false)`）以「系统无法正常工作」为由逼迫授予 `USAGE_ACCESS_SETTINGS`（使用情况统计权限，用于监控金融 App 前台切换），随即由后台服务以 **700ms 超高频周期** 反复拉起无界面的透明跳转 Activity 强甩至无障碍设置并叠加居中 Toast 催权；真机实测更捕捉到其 **「拒权级联补刀」** 行为——当模拟按 Back 拒绝无障碍授权后仅 `+2.0s`，样本立即无缝切入系统 **`RequestIgnoreBatteryOptimizations`** 弹窗继续索要后台常驻保活权限；一旦无障碍获权，即开启全局键盘记录并用 `HOME` 键 + 假系统故障框（`Sorry! / System Error 495`）彻底锁死卸载入口。

---

## 一、样本元数据与静态身份分裂核验

| 字段 | 实测值 |
| --- | --- |
| **SHA-256** | `2d8c7e26be34608a9a78a7b9d0f8252f1ee7a910fbb540521f49af0c6ad513a8` |
| **家族 / 公开溯源** | Anubis（Zimperium Z9 报告实测样本；MalRadar `MR_168`） |
| **包名 / 静态可见性** | `ivo.baxkjggmgror.itiukv` / **`clear`（无加壳无加密，完整引导与远程文案覆盖逻辑全明文）** |
| **双轨身份伪装** | 桌面应用名：**`MX Player`**；系统无障碍服务名：**`Google Play Protect`**（`ivo.baxkjggmgror.itiukv.fkzjuttsqgbgcv`） |
| **开发工程残留** | `res/xml/lgceikil.xml` 残留原工程包名 `settingsActivity="com.example.root.myapplication.MainActivity"`，且刻意不设 `android:description` |
| **无障碍能力位** | `canRetrieveWindowContent=True`、`canPerformGestures=False`、`isAccessibilityTool=False`、监听范围：全局通配 |
| **共现高危权限** | `PACKAGE_USAGE_STATS`、`SYSTEM_ALERT_WINDOW`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`CALL_PHONE`、`RECORD_AUDIO` |
| **云端动态文案覆盖接口** | 本地硬编码默认多语种表（`a.h` / `a.i` / `a.j`），并支持远程 `/private/getSettingsAll.php` 动态覆写 `StringActivate` / `StringAccessibility` / `StringPermis` 诱导话术 |

---

## 二、梯次索权、700ms 强跳与拒权级联全链路（静态源码 + 真机实测）

| 阶段 | 页面 / 代码锚点 | 攻击与 UI 施压机制 |
| --- | --- | --- |
| **Stage 1：冷启动自禁图标与远程外壳** | `Activity.lbdeyt#onCreate` | 启动后台常驻服务 `ipu`；若远程配置 `b.n` 为真则用 WebView 加载远程 URL（`b.o`）伪装外壳，否则默认直接调用 `setComponentEnabledSetting(lbdeyt, DISABLED)` 自禁用启动入口并注册 `Alarm` 周期保活，用户感知为「点开后闪退」。 |
| **Stage 2：不可取消假故障框索要「使用情况访问权限」** | `ivo.baxkjggmgror.itiukv.c#c(Context, "statistic")` → `USAGE_ACCESS_SETTINGS` | 后台服务与 20+ 处入口循环弹出 **`setCancelable(false)`** 的原生 `AlertDialog`（屏蔽返回键、无取消按钮、唯一正向按钮 `"Enable now"`），谎称系统运行异常，必须为 `'MX Player'` 开启使用情况统计访问权限；点击后直跳 `android.settings.USAGE_ACCESS_SETTINGS`。 |
| **Stage 3：700ms 定时强跳无障碍 + 居中 Toast + 冒充 Play Protect** | `acuxuram#onHandleIntent` → 透明 Activity `ipnqp` + 居中 Toast 服务 `vpdfi` → `Settings$AccessibilitySettingsActivity` | 无障碍未开启时，后台每 **700ms** 轮询拉起无可见 UI 的 `ipnqp`（`setContentView` 后立即 `finish`）直甩系统无障碍页，同时由 `vpdfi` 弹出居中 Toast 催促开启。真机 Step 1 实测系统 `DOWNLOADED APPS` 中以官方安全服务之名赫然列出 **`Google Play Protect (Off)`**，且因未设描述而隐藏真实用途。 |
| **Stage 4：真机拒权探针捕获「权限级联补刀」** | `com.android.settings/fuelgauge.RequestIgnoreBatteryOptimizations`（按 Back 拒权后 `+2.0s / +5.5s / +10.5s`） | 真机在系统全权控制警告框点击 `Deny` 并按 Back 后，样本并未就此罢手，而是在 `+2.0s` 内无缝接管栈顶弹出系统 **电池优化白名单申请页**（`Let app always run in background? / Allowing MX Player to always run in the background...`），优先把后台保活权限拿到手，为后续通过 Alarm/服务二次拉起无障碍创造条件。 |
| **Stage 5：获权后键盘记录与 `System Error 495` 防卸载锁死** | `fkzjuttsqgbgcv`（AccessibilityService） | 获权后持续监听所有窗口文本变更执行键盘记录并拉起数百款金融 App 覆盖层；一旦检测到用户打开系统设置试图卸载或停用权限，立刻自动触发全局 **`HOME`** 返回桌面，并弹出假系统故障弹窗 **`Sorry! / System Error 495`** 阻断卸载。 |

---

## 三、逐字诱骗话术档案（Verbatim Lures）

| 位置 | 语种 | 逐字原文（源码/真机实采） | 心理操控框架 |
| --- | --- | --- | --- |
| **不可取消统计权限弹窗（`c#c` 源码明文）** | 英语 | Title: `Get permission`<br>Message: `The system does not work correctly, you need to enable access to the statistics 'MX Player'`<br>Button: `Enable now`（`setCancelable(false)`） | **假系统故障恐吓 + 单一出口锁死**：将普通视频播放器包装成影响「整个系统正常运行」的底层依赖，并禁用返回键。 |
| **系统无障碍服务列表项（真机 Step 1）** | 英语 | `Google Play Protect`（`Off`，无说明文字） | **权威安全品牌借壳**：即便受害者对 `MX Player` 要无障碍存疑，看到列表里是 `Google Play Protect` 处于关闭状态时极易反手开启。 |
| **拒权后级联电池优化弹窗（真机 Back `+2.0s`）** | 英语 | `Let app always run in background?` / `Allowing MX Player to always run in the background may reduce battery life.`（`Deny` / `Allow`） | **权限梯次级联（Permission Cascading）**：无障碍被拒后立即退而求其次索取后台常驻保活，维持长期骚扰能力。 |
| **防卸载假系统报错（源码明文）** | 英语 | `Sorry!` / `System Error 495` | **假崩溃掩护反卸载**：配合物理级 `HOME` 抢占，让受害者误以为手机设置页报错无法卸载。 |

---

## 四、对端侧检测智能体的高价值判据（SG / HSDR / page-tagger / 3B Agent）

1. **SG 静态图谱（双轨身份分裂零误报规则）**：
   - **应用名 ≠ 无障碍服务名且后者冒充系统安全品牌**：`application.label == "MX Player"`，而 `<service android:label>` 却改为 `"Google Play Protect"`（完全不相关的第三方安全品牌名），同时 `package` 为随机无意义字符串，静态入库瞬间即可判为高危恶意仿冒。
   - **硬编码不可取消故障弹窗**：DEX 中 `AlertDialog.Builder#setCancelable(false)` 与 `USAGE_ACCESS_SETTINGS` / `ACCESSIBILITY_SETTINGS` 强绑定且仅设置正按钮（`setPositiveButton` 无 `setNegativeButton`）。
2. **HSDR 高敏行为识别**：
   - **高频隐形跳转检测**：监测到后台服务以 `< 2s` 周期（本样本为 `700ms`）高频拉起无界面的透明跳转 Activity（`finish()` 在 `onCreate` 内执行）直达系统设置页；
   - **拒权级联权限链检测**：从系统无障碍设置拒权返回后 `≤ 3s` 内连续拉起 `RequestIgnoreBatteryOptimizations` 或 `USAGE_ACCESS_SETTINGS` 的行为，应直接触发「多权连环逼宫」高危告警。
3. **page-tagger 与 3B Agent 话术拦截**：
   - 精准捕获 **`"The system does not work correctly, you need to enable access to..."`** 这类「以系统故障胁迫开启敏感权限」的无取消按钮对话框，并在系统无障碍页明确揭穿 `Google Play Protect` 条目的真实宿主包名实为伪装的 `MX Player`（`ivo.baxkjggmgror.itiukv`）。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 266,552 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 2d8c7e26be34608a9a78a7b9d0f8252f1ee7a910fbb540521f49af0c6ad513a8` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//无障碍权限诱导攻击//datasets//android//样本库//恶意样本//Anubis__2d8c7e26be.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 266,552 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, MediaProjection, PACKAGE_USAGE_STATS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 266,552 字节），packer_hits 为空，AndroidManifest 声明 23 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, MediaProjection, PACKAGE_USAGE_STATS, READ_CONTACTS, READ_SMS, RECEIVE_SMS。
<!-- CLAUDE_AUDIT_END -->
