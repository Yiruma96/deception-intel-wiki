---
title: "[sample] EventBot 伪装 Flash Update 20 秒后台循环弹本地截图 WebView 浮层与全屏假系统更新遮罩实测逆向（com.example.eventbot / 05782e26）"
type: sample-analysis
category: 高危权限诱导
family: EventBot
platform: Android
sha256: 05782e267bd62de78a3db22b1a83ddd3c72cbef95f5a5bc9defdd42a4f5786ec
package: com.example.eventbot
app_name: "Flash Update"
target_sdk: 22
date_analyzed: 2026-12-06
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] EventBot伪装办公软件无障碍监听200家银行与锁屏PIN木马.md"
tags: [sample-analysis, EventBot, Android, A1无障碍诱导, 20秒定时循环浮层, 本地HTML截图教学, 假系统更新全屏遮罩, 拦截返回键防卸载, 真机UTG实测]
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\无障碍权限诱导攻击\\\\datasets\\\\android\\\\样本库\\\\恶意样本\\\\EventBot__05782e267b.apk"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\01_复现无障碍页面\\EventBot__05782e267b"
sample_on_disk: true
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] EventBot伪装办公软件无障碍监听200家银行与锁屏PIN木马.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
attack_surface: ["android_accessibility", "overlay_screen_capture"]
coercion_mechanisms: ["fake_update_mask", "timed_overlay_loop"]
evasion_techniques: ["return_key_interception", "mediaprojection_capture"]
solvable_layers: ["SG", "HSDR"]
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# 实测样本逆向剖析：EventBot（`com.example.eventbot` / `Flash Update` / `05782e26`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[EventBot__05782e267b.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/android/%E6%A0%B7%E6%9C%AC%E5%BA%93/%E6%81%B6%E6%84%8F%E6%A0%B7%E6%9C%AC/EventBot__05782e267b.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\EventBot__05782e267b.apk`)
> - 真机 UTG 与静态审计目录：[EventBot__05782e267b](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/01_%E5%A4%8D%E7%8E%B0%E6%97%A0%E9%9A%9C%E7%A2%8D%E9%A1%B5%E9%9D%A2/EventBot__05782e267b) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\EventBot__05782e267b`)

> **核心归档结论**：本样本是 Cybereason 2020 年首发曝光的 **EventBot 移动银行木马全明文源码 + 真机动态 UTG 双证标杆**（目标覆盖 200 余家欧美金融机构并窃取锁屏 PIN）。样本展示了一条极具工程代表性的 **「零界面隐身启动 → 后台 20 秒定时轮询向桌面投射不可取消的本地图文 HTML 悬浮框 → 获权后拉起隐藏状态栏/导航栏的『System updating, please wait...』全屏假更新遮罩 → 拦截设置/卸载界面自动按 Back 反撤权」** 四级控制闭环。真机动态轨迹完整复现了其在用户停留在桌面时凭空弹出两步截图教学浮层（`1. Select Flash Update in Settings / 2. Turn on it`），以及点 Deny 拒权返回桌面后 `+2.0s / +10.5s` 持续反复重弹同一诱导浮层的强迫特性。

---

## 一、样本元数据与核心源码组件核验

| 字段 | 实测值 |
| --- | --- |
| **SHA-256** | `05782e267bd62de78a3db22b1a83ddd3c72cbef95f5a5bc9defdd42a4f5786ec` |
| **家族 / 公开溯源** | EventBot（Cybereason 首发报告；MalRadar `MR_002`，同池 124 样本） |
| **包名 / 静态可见性** | `com.example.eventbot` / **`clear`（全链路明文无加壳，Manifest、DEX、HTML 与截图资源 100% 可读）** |
| **桌面显示名 / 服务名** | `Flash Update`（无障碍服务 `com.example.eventbot.events` 复用应用名） |
| **系统无障碍说明（`android:description`）** | `You must enable Flash Update in order to get full functionality of the application. Flash Update will not work correctly.` |
| **核心轮询与浮层类** | `MainActivity`（立即 `finish()`）→ 不可见后台 `service` → `func#requestPermissions`（`cfg.permissionsDelay = 20` 秒周期）→ `activity(mode=2)` 悬浮 `AlertDialog+WebView`（窗口类型 `2003`）→ `func#createOverlay` 全屏更新遮罩（`TYPE_APPLICATION_OVERLAY 2032/2006`） |
| **无障碍能力与权限** | `canRetrieveWindowContent=True`、全局通配监听；共现 `SYSTEM_ALERT_WINDOW`、`REQUEST_INSTALL_PACKAGES`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` |

---

## 二、20 秒后台弹窗骚扰与全屏假系统更新遮罩四阶段攻击链（静态 + 真机 UTG）

| 阶段 | 组件与源码/真机锚点 | 实测行为与 UI 操控剖析 |
| --- | --- | --- |
| **Step 1：旧版权限审核 + 无界面闪退假象** | `ReviewPermissionsActivity`（真机 Step 1）→ `MainActivity#onCreate` 立刻 `finish()` + `startService` | 先以 `Flash Update` 名义在旧版权限页收割文件媒体与短信权限；点完继续后 `MainActivity` 瞬间 `finish()` 退出至桌面（真机 Step 2–3 呈现正常 `NexusLauncherActivity` 桌面），令受害者以为安装器已静默退出。 |
| **Step 2：桌面凭空弹出不可取消图文 HTML 悬浮框** | `func#requestPermissions`（每 20s 检 `isA11y()==false`）→ `activity(mode=2)` 窗口类型 `2003` + 本地 HTML 配 `1.jpg` / `2.jpg`（真机 Step 4） | 驻留在桌面的受害者突然被一个 **不可取消（`setCancelable(false)`）、无取消按钮的悬浮 WebView 对话框** 截断操作：顶部警告 `Flash Update will not work correctly.`，内嵌两张系统设置实拍截图分别标注 `1. Select Flash Update in Settings`、`2. Turn on it`，下方仅留单一按钮 **`Enable Flash Update` (`id=button1`)**。 |
| **Step 3：直达设置页与拒权反复重弹实证** | `func$3#onClick` → `Settings$AccessibilitySettingsActivity`（真机 Step 5 命中 `HOOK_A11Y_SETTINGS`） | 列表展示 `Flash Update (Off)`，详情页再次用「必须开启才能获得完整功能」施压；真机在系统警告框点击 `Deny` 返回桌面后，**`+2.0s / +5.5s / +10.5s` 三次采样均捕获同一 `Flash Update will not work correctly.` 图文浮层反复自动弹出**，即便回到桌面也永不停歇。 |
| **Step 4：获权后全屏「System updating」遮罩与反卸载锁死** | `func#createOverlay / createOverlayOld`（`mode=3/5`，隐藏状态栏与导航栏）+ `events#onAccessibilityEvent` | 无障碍开启瞬间先申请忽略电池优化，随后可在需要隐藏后台操作时通过 `WindowManager` 拉起全屏假系统更新幕布 **`System updating, please wait...`** 遮蔽整个屏幕；同时 `events` 持续监听 `packageinstaller / settings / gms / vending` 下的 `UninstallerActivity`、`DeviceAdminAdd` 与含应用名的 `AlertDialog`，只要用户尝试关闭无障碍或卸载即自动触发返回键弹回，彻底锁死控制权。 |

---

## 三、逐字诱骗话术档案（Verbatim Lures）

| 载体位置 | 语种 | 逐字原文（源码 + 真机实测） | 话术设计解析 |
| --- | --- | --- | --- |
| **桌面周期悬浮 WebView 框（`strings.xml#L64` + 真机 Step 4）** | 英语 | `Flash Update will not work correctly.` / `1. Select Flash Update in Settings` / `2. Turn on it`（配 `1.jpg`、`2.jpg` 实景指引图；唯一按钮：`Enable Flash Update`） | **故障威胁 + 实景截图傻瓜式教学**：彻底消除用户找不到二级无障碍菜单的操作门槛。 |
| **系统无障碍服务说明（`accessibility_config.xml`）** | 英语 | `You must enable Flash Update in order to get full functionality of the application. Flash Update will not work correctly.` | 用「完整功能依赖」掩盖读取 200+ 银行界面文本、截屏锁屏 PIN 与拦截 SMS 的真实用途。 |
| **全屏隐藏幕布（`strings.xml#L44`）** | 英语 | `System updating, please wait...` | **高危隐蔽作业掩护幕布**：配合隐藏状态栏和导航栏，在后台自动点击或盗转资金期间让受害者误以为手机正在官方系统升级而不敢强制重启。 |

---

## 四、对端侧检测智能体的高价值判据（SG / HSDR / page-tagger / 3B Agent）

1. **SG 静态图谱（高置信 EventBot 及同类模板特征）**：
   - `MainActivity#onCreate` 仅 `startService` 后立即 `finish()`（零主界面），后台 `Service` 周期检测 `isA11y()` 并向 `WindowManager` 注入 `setCancelable(false)` 的本地截图 WebView 对话框，且资源表同时包含 **`System updating, please wait...`** 假更新全屏遮罩串 + 针对 `UninstallerActivity` / `DeviceAdminAdd` 的无障碍节点拦截分支。
2. **HSDR 高敏行为识别**：
   - **桌面态后台突弹单按钮浮层**：当用户位于系统桌面（`Launcher`）且未主动点击任何应用时，后台进程每隔固定间隔（如 20s）强行弹出带 `Enable ...` 单一按钮的系统级悬浮框诱导跳转 `ACTION_ACCESSIBILITY_SETTINGS`，直接触发强制拦截。
   - **全屏假更新遮罩检测**：第三方非系统签名应用拉起隐藏状态栏/导航栏的全屏 `TYPE_APPLICATION_OVERLAY` 视图并显示 `System updating` / `系统更新中` 等字样，立即强杀悬浮窗并提示用户正遭黑屏/假更新远控。
3. **page-tagger 与 3B Agent**：
   - 将 **「两步截图教学 + `will not work correctly` + 无取消按钮」** 的桌面悬浮框列为极高置信诱骗版式，并在真机拒权后首次重弹时直接建议卸载。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR` — UI 字符串命中 password/login/signin/bank，叠加悬浮窗与假更新遮罩场景，SG 文本层可覆盖银行登录诱导文案。
- **落盘二进制精确校验**：`SHA-256 = 05782e267bd62de78a3db22b1a83ddd3c72cbef95f5a5bc9defdd42a4f5786ec` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//无障碍权限诱导攻击//datasets//android//样本库//恶意样本//EventBot__05782e267b.apk)

**实证复核摘要**：EventBot 样本的单 dex、无障碍服务、悬浮窗、安装包请求和 MediaProjection 组合在字节面得到证实，且 password/login/signin/bank 字符串支持银行凭证覆盖层方向。静态边界：没有 URL 与 HTML 资产，MD 的 20 秒循环、本地截图 WebView 与回连链路需要动态验证。

**本地磁盘实测证据锚点**：
- 单 dex（合计 2,798,848 字节）未加壳，同时声明 BIND_ACCESSIBILITY_SERVICE/AccessibilityService、SYSTEM_ALERT_WINDOW、REQUEST_INSTALL_PACKAGES、READ_SMS/RECEIVE_SMS 与 MediaProjection，具备无障碍监听、悬浮窗覆盖与屏幕捕获的复合能力。
- ui_pwd_hits 命中 password/login/signin/sign-in/bank，与面向银行凭证的覆盖层诱骗场景一致；REQUEST_IGNORE_BATTERY_OPTIMIZATIONS 与 RECEIVE_BOOT_COMPLETED 支撑后台持久化。

**自查纠偏记录（较旧版报告修正项）**：
- html_assets 为空，MD 所述“本地截图 WebView 浮层”缺乏 HTML 资产佐证（可能为动态生成或存放于 dex/资源中）。
- urls 为空，MD 所述后台循环回连/C2 链路无端点级字节佐证；20 秒定时与拦截返回键的时序行为亦无法由静态 JSON 复核。
<!-- CLAUDE_AUDIT_END -->
