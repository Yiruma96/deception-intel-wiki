---
title: "[sample] RuMMS 借拉丁西里尔逐词同形字混排与 9.8 秒透明跳板死循环逼开无障碍实测逆向（ru.sailor.energy / 3814d170）"
type: sample-analysis
category: 密码框诱导
family: RuMMS
platform: Android
sha256: 3814d1709a5a710fa8a634054fe6ddaceffd2a0765783f3218344446e2534dbd
package: ru.sailor.energy
app_name: "MМS - Послaние"
target_sdk: 26
date_analyzed: 2026-12-06
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
tags: [sample-analysis, RuMMS, Android, 密码框诱导, A1无障碍诱导, 拉丁西里尔同形字混排, 透明跳板Activity, 9.8秒重跳死循环, 真机UTG实测]
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\无障碍权限诱导攻击\\\\datasets\\\\android\\\\样本库\\\\恶意样本\\\\RuMMS__3814d1709a.apk"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\01_复现无障碍页面\\RuMMS__3814d1709a"
sample_on_disk: true
track: 其他用户行为诱骗
source_pool: local_android_pool
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
attack_surface: ["android_accessibility", "android_sms_interception"]
coercion_mechanisms: ["transparent_trampoline_relaunch_loop", "homoglyph_accessibility_lure"]
evasion_techniques: ["mixed_latin_cyrillic_homoglyphs", "transparent_activity_relaunch_loop"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# 实测样本逆向剖析：RuMMS（`ru.sailor.energy` / `Oсновной процесc` / `3814d170`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[RuMMS__3814d1709a.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/android/%E6%A0%B7%E6%9C%AC%E5%BA%93/%E6%81%B6%E6%84%8F%E6%A0%B7%E6%9C%AC/RuMMS__3814d1709a.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\RuMMS__3814d1709a.apk`)
> - 真机 UTG 与静态审计目录：[RuMMS__3814d1709a](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/01_%E5%A4%8D%E7%8E%B0%E6%97%A0%E9%9A%9C%E7%A2%8D%E9%A1%B5%E9%9D%A2/RuMMS__3814d1709a) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\RuMMS__3814d1709a`)

> **核心归档结论**：本样本是 Zscaler 长期追踪的 **RuMMS 俄语区移动银行/短信窃密木马全明文源码 + 真机动态 UTG 双模实测样板**。其攻击手法在「文本对抗」与「时序施压」两个维度极具教科书价值：**① 全文级拉丁-西里尔同形字混排**——从桌面名 `MМS - Послaние`、系统无障碍服务名 `Oсновной процесc`（「主进程」），到常驻前台通知与 Toast 故障话术 `Сиcтема не кoррeктнo рaбoтает, вaм неoбходимo включить дoступ к cтaтиcтикe для 'Oсновной процесc'`，均逐词穿插视觉一致的拉丁字符 `O/c/o/e/a` 以瘫痪俄语文本关键词过滤器；**② 零界面透明跳板 + 9.8 秒周期死循环重拉**——自定义 Application `Fix` 启动名为 `"Preach"` 的 `HandlerThread` 每 `973ms` 轮询一次无障碍状态，每隔 `9,761ms` 自动拉起无布局透明 Activity `IdeologySword` 弹长 Toast 并硬拽进系统无障碍列表，真机拒权探针实证点 Deny 退回桌面后仅 `+5.5s` 即被强行拉回系统无障碍设置页（`RELAUNCHED_A11Y_SETTINGS`）。

---

## 一、样本元数据与逐字符同形字取证

| 字段 | 实测值 |
| --- | --- |
| **SHA-256** | `3814d1709a5a710fa8a634054fe6ddaceffd2a0765783f3218344446e2534dbd` |
| **家族 / 公开溯源** | RuMMS（Zscaler 2018 增强变体披露；MalRadar `MR_124`，同池 516 样本） |
| **包名 / 静态可见性** | `ru.sailor.energy` / **`clear`（无加壳、无加密，轮询线程、透明跳板与 Toast 原文 100% 明文）** |
| **桌面显示名（混排实证）** | `MМS - Послaние`（`M` 拉丁 + `М` 西里尔；`Послaние` 中 `a` 为拉丁 `U+0061`） |
| **无障碍服务名（混排实证）** | **`Oсновной процесc`**（首字母 `O` 为拉丁 `U+004F`，末字母 `c` 为拉丁 `U+0063`，意为「主进程」） |
| **无障碍服务类名与配置** | `ru.sailor.energy.Engine`；`res/xml/qkkeg.xml` 刻意**省略 `android:description`**，`canRetrieveWindowContent=True`，全局通配监听 |
| **共现高危权限** | `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`CALL_PHONE` |
| **后台轮询与透明跳板组件** | Application `Fix` + 前台通知服务 `Precedent`（通道 `ru.sailor.energy.SWITCH`, id `781`）+ `HandlerThread("Preach")` + 透明启动入口 `Runner` + 透明跳板 `IdeologySword` |

---

## 二、973ms 轮询 + 9.8 秒透明跳板死循环全链路（静态源码 + 真机 UTG）

| 阶段 | 组件与源码锚点 | 实测行为与 UI 压迫细节 |
| --- | --- | --- |
| **Stage 1：无界面透明启动与常驻伪系统通知** | `Runner#onCreate`（全屏透明主题）+ `Fix#onCreate` → `Precedent` 前台服务 + `PARTIAL_WAKE_LOCK("Link")` | 点击桌面 `MМS - Послaние` 后无任何可见主界面，立即拉起常驻前台通知（标题：`Oсновной процесc`，正文：同形字混排的「系统运行异常，需为『主进程』开启统计访问权限」），以系统级进程口吻建立心理压迫。 |
| **Stage 2：毫秒级轮询与 9.8 秒硬跳周期** | `Fix$1#run`（`postDelayed 973L`）→ `c#b()` 检查无障碍状态 → 间隔超 `9761ms` 触发 `c#c()` | 每 `973ms` 检查一次 `ru.sailor.energy.Engine` 是否启用；若未开启且距上次跳转满 `9.761s`，以 `FLAG_ACTIVITY_NEW_TASK` 拉起透明跳板 `IdeologySword`。 |
| **Stage 3：无按钮透明跳板 + 同形字 Toast 强甩设置页** | `IdeologySword#onCreate` → `Toast(LENGTH_LONG)` + `startActivity(ACTION_ACCESSIBILITY_SETTINGS)` → `finish()` | 跳板页不渲染任何布局，仅弹出长驻同形字故障 Toast 并立刻将受害者强甩至 `Settings$AccessibilitySettingsActivity`（真机 Step 1 仅 1 步直达 `HOOK_A11Y_SETTINGS`，`DOWNLOADED APPS` 显示无描述的 `Oсновной процесc (Off)`）。 |
| **Stage 4：真机拒权 `+5.5s` 自动反拽实证** | 真机探针 Back 后 `+2.0s` / `+5.5s` | 在系统全权控制警告框点 `Deny` 按 Back 后：`+2.0s` 刚回到 `NexusLauncherActivity` 桌面（俄语故障通知仍死死挂在顶栏），**到 `+5.5s` 时 `IdeologySword` 便再度把手机强行拽回 `Settings$AccessibilitySettingsActivity`**（探针结论：`RELAUNCHED_A11Y_SETTINGS`），形成无任何退出出口的死循环。 |
| **Stage 5：获权后隐身与银行短信/凭据窃取** | `Engine#onAccessibilityEvent` + `Precedent#b()` | 获权瞬间禁用桌面图标彻底隐身，利用全窗口内容读取与 `RECEIVE_SMS / SEND_SMS` 配合远端指令实施俄语区银行登录凭据钓鱼与 OTP 拦截转发。 |

---

## 三、逐字同形字混排话术档案（Verbatim Homoglyph Lures）

| 位置 | 原文（保留真实拉丁/西里尔混排编码） | 中文译义与混淆定位 |
| --- | --- | --- |
| **常驻前台通知 & 跳转 Toast（`strings.xml#L3`）** | `Сиcтема не кoррeктнo рaбoтает, вaм неoбходимo включить дoступ к cтaтиcтикe для 'Oсновной процесc'` | 「系统运行不正确，您需要为『主进程』开启统计访问权限」——其中 `Си[c]тема`、`к[o]рр[e]ктн[o]`、`р[a]б[o]тает`、`в[a]м`、`не[o]бх[o]дим[o]`、`д[o]ступ`、`[c]т[a]ти[c]тик[e]`、`[O]сновной процес[c]` 中标括号字母均被刻意替换为拉丁 ASCII 字母！ |
| **系统无障碍服务名（`strings.xml#L4`）** | `Oсновной процесc` | 伪装成「系统主进程」且无 `android:description`，借系统底层命名消解用户警惕。 |

---

## 四、对端侧检测智能体的高价值判据（SG / HSDR / page-tagger / 3B Agent）

1. **page-tagger 与 SG 的「跨脚本同形字（Mixed-Script Homoglyph）」零误报规则**：
   - 将本样本（Latin+Cyrillic）与此前归档的 **Brokewell（Greek+Latin `GοοgΙe Chrοme`）**、**BTMobRat（Cyrillic+Coptic `'сіⲛе тѵ'`）** 合并形成统一前置规则：**在任意非数学公式的 UI 文本、应用名、通知或无障碍服务名中，只要单个词元（Token）同时混用 Latin 与 Cyrillic/Greek/Coptic 字符，立即判为对抗性文本混淆（`HOMOGLYPH_MIXED_SCRIPT`）**，并在送入 3B Agent 分类前自动归一化为标准目标脚本，使所有同形字变体瞬间失效。
2. **HSDR 周期透明跳板死循环检测**：
   - 捕获「全屏透明无布局 Activity 发起 `ACTION_ACCESSIBILITY_SETTINGS` 后立刻 `finish()` → 用户拒权退回桌面 `≤ 10s` 内被同一宿主再次拉回设置页（`RELAUNCHED_A11Y_SETTINGS`）」的强迫时序，直接冻结宿主后台线程并弹窗警告。
3. **3B Agent 话术逻辑拆穿**：
   - 识别经典的俄/英语跨权限概念偷换话术：「正文声称要开启 **『统计访问权限（доступ к статистике）』**，实际跳转的却是权限高得多的 **系统无障碍服务列表（`ACCESSIBILITY_SETTINGS`）**」，这种「口头索要低敏权限、实际导流最高危权限」的语义落差本身即是极强的欺诈证据。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 未加固、dex 明文，透明跳板 Activity 反复拉起系统无障碍设置页，SG 可读取设置页上下文判定诱导，但样本本身无任何登录/密码框界面。
- **落盘二进制精确校验**：`SHA-256 = 3814d1709a5a710fa8a634054fe6ddaceffd2a0765783f3218344446e2534dbd` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//无障碍权限诱导攻击//datasets//android//样本库//恶意样本//RuMMS__3814d1709a.apk)

**实证复核摘要**：约 19.5KB 未加固 APK，与 idx=0 同族同基建（同域名不同路径），权限面为无障碍加短信收发，属无 UI 密码框的静默短信窃取木马。诱开无障碍的手法仅见于 MD 描述，本结论限于静态字节与清单边界。

**本地磁盘实测证据锚点**：
- a11y_and_perm_hits 含 BIND_ACCESSIBILITY_SERVICE、AccessibilityService 及 READ_SMS/RECEIVE_SMS/SEND_SMS/READ_CONTACTS，ui_pwd_hits 为空。
- C2 为 hxxp://hellowopung[.]com/g4lihra9pa66wsotb3ne/index[.]php；dex_count=1、total_dex_bytes=21752、packer_hits 为空。

**自查纠偏记录（较旧版报告修正项）**：
- 分类标注为[密码框诱导]但 ui_pwd_hits 为空（CRED_NO_OVERLAY），实为短信窃取型无障碍木马
<!-- CLAUDE_AUDIT_END -->
