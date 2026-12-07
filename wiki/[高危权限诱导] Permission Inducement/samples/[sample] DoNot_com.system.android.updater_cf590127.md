---
title: "[sample] DoNot Team（APT-C-35）零应用内引导自隐藏桌面图标冒充 Google Play Service 无障碍键盘记录实测逆向（com.system.android.updater / cf590127）"
type: sample-analysis
category: 高危权限诱导
family: DoNot Team
platform: Android
sha256: cf59012780efc61b5b43f871b930f641aefe5f8ec87290c20ab643fb60d86fc3
package: com.system.android.updater
app_name: "Google Play Service"
target_sdk: 22
date_analyzed: 2026-12-06
parent_event: "wiki/[高危权限诱导] Permission Inducement/[APT] DoNot Team伪装南亚安全聊天应用弹窗诱导开启安卓无障碍权限窃密.md"
tags: [sample-analysis, APT, DoNotTeam, APT-C-35, Android, A1无障碍诱导, 零应用内引导, 自隐藏桌面图标, 仿冒GooglePlayService, 真机UTG实测, 键盘记录]
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\无障碍权限诱导攻击\\\\datasets\\\\android\\\\样本库\\\\恶意样本\\\\donot__cf59012780.apk"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\01_复现无障碍页面\\donot__cf59012780"
sample_on_disk: true
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[APT] DoNot Team伪装南亚安全聊天应用弹窗诱导开启安卓无障碍权限窃密.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
attack_surface: ["android-accessibility", "sms-and-contacts"]
coercion_mechanisms: ["fake-system-app-branding", "a11y-service-prompt"]
evasion_techniques: ["icon-self-hiding", "legacy-target-sdk"]
solvable_layers: ["HSDR", "3B-Agent"]
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# 实测样本逆向剖析：DoNot Team / APT-C-35（`com.system.android.updater` / `Google Play Service` / `cf590127`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[donot__cf59012780.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/android/%E6%A0%B7%E6%9C%AC%E5%BA%93/%E6%81%B6%E6%84%8F%E6%A0%B7%E6%9C%AC/donot__cf59012780.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\donot__cf59012780.apk`)
> - 真机 UTG 与静态审计目录：[donot__cf59012780](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/01_%E5%A4%8D%E7%8E%B0%E6%97%A0%E9%9A%9C%E7%A2%8D%E9%A1%B5%E9%9D%A2/donot__cf59012780) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\donot__cf59012780`)

> **核心归档结论**：本样本是南亚国家级 APT 组织 **DoNot Team（APT-C-35）** 真实在野 Android 窃密木马（静态源码全明文 + 断网真机 `emulator-5556` UTG 双模实测）。与金融木马高频弹窗、暴力循环强跳系统设置截然不同，该 APT 样本展示了一种极度反常规的 **「零应用内 UI 诱导 + 启动即自毁图标隐身 + 守株待兔式系统条目仿冒」** 战术：冷启动 `MainActivity` 不渲染任何界面，先借旧版 Android 权限审查页一次性打包收割短信/通讯录/通话记录/录音/定位权限，随即调用 `setComponentEnabledSetting(..., COMPONENT_DISABLED)` 并广播 `UNINSTALL_SHORTCUT`（`"ServiceUpdate"`）令自身从桌面彻底消失；**代码从不主动调用 `ACTION_ACCESSIBILITY_SETTINGS`**（从而完全绕过所有监控该 Intent 的动态钩子），而是把全局通配无障碍服务直接命名为 `"Google Play Service"`（描述同为 `"Google Play Service"`），诱使目标受害者在日常排查系统无障碍列表或受外围社工语音/文字指引时误认为官方 Google 核心组件而手动开启，获权后通过 `TYPE_VIEW_TEXT_CHANGED` 静默全量键盘记录并持续外发。

---

## 一、样本元数据与 APT 静态取证

| 字段 | 实测值 |
| --- | --- |
| **SHA-256** | `cf59012780efc61b5b43f871b930f641aefe5f8ec87290c20ab643fb60d86fc3` |
| **归属组织 / 公开溯源** | **DoNot Team（APT-C-35）**（360 威胁情报中心披露链路；MalRadar 实测入库） |
| **包名 / 桌面显示名** | `com.system.android.updater` / `Google Play Service` |
| **静态可见性** | **`clear`（无加壳、无加密载荷，`classes.dex` 全量反编译可读）** |
| **无障碍服务类名** | `com.system.android.updater.nine.ninere` |
| **系统无障碍列表名 / 描述** | `Google Play Service` / `Google Play Service`（`res/xml/accessibility.xml` 复用 `@string/app_name`） |
| **无障碍能力位** | `canRetrieveWindowContent=True`、`canPerformGestures=False`、`isAccessibilityTool=False`、监听范围：**全局通配（未限定 `packageNames`）** |
| **共现高危权限** | `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`CALL_PHONE`、`PROCESS_OUTGOING_CALLS`、`RECORD_AUDIO`、`WRITE_SETTINGS`、定位与存储全量权限 |
| **后台持久化采集模块** | `com.system.android.updater.ten.ten`（`IntentService`）调度多模块采集器 `One/two/three/four/five/nine/eleven/thirteen` |

---

## 二、反常规 APT 隐蔽诱导链（静态源码 + 真机动态 UTG 双证）

| 步骤 | 页面 / 组件 | 触发逻辑与源码锚点 | 受害者界面所见与真实意图 |
| --- | --- | --- | --- |
| **Step 1：旧版全量权限打包收割** | `com.google.android.permissioncontroller/ReviewPermissionsActivity`（真机实测 Step 1） | 刻意维持低 `targetSdk`，首次运行由系统弹出旧版一次性权限审查列表，列出短信、文件媒体、联系人、通话记录、电话、录音、定位等全部敏感权限。 | 顶部以 **`Google Play Service`** 伪装官方系统组件名，降低受害者点击 `Continue` 的心理阻力。 |
| **Step 2：冷启动零界面自隐身** | `com.system.android.updater.MainActivity#onCreate` → `#removeShortcut()` | 无 `setContentView`；先启动后台总控服务 `ten.class`，随即调用 `PackageManager.setComponentEnabledSetting(getComponentName(), COMPONENT_DISABLED, DONT_KILL_APP)` 禁用自身入口组件，并发送 `UNINSTALL_SHORTCUT` 广播清除 `"ServiceUpdate"` 快捷方式。 | 受害者仅看到旧版 Android 兼容性提示（`This app was built for an older version of Android... / OK`），点完 `OK` 后应用界面为空、桌面图标凭空消失，误以为安装失败或已在后台完成系统更新。 |
| **Step 3：零代码跳转规避动态 Intent 监控** | `com.system.android.updater.nine.nine#isAccessibilitySettingsOn`（未调用死代码） | 源码静态审计证实：样本保留了检测无障碍是否开启的辅助方法，但交叉引用为空，且**全包从不调用 `ACTION_ACCESSIBILITY_SETTINGS`**。 | 彻底规避依赖「监控恶意进程拉起系统无障碍设置」的常规动态沙箱与行为规则；无障碍开启完全依赖系统列表中的高仿名称或 APT 配合定向鱼叉聊天/指导完成。 |
| **Step 4：系统无障碍列表冒名潜伏** | 系统「设置 → 无障碍 → 已下载的服务」条目 `nine.ninere` | Manifest 中 `<service android:label="@string/app_name">` 与 `res/xml/accessibility.xml` 中 `android:description="@string/app_name"` 均渲染为 **`Google Play Service`**。 | 与系统原生 Google Play 服务几乎同名（仅差末尾字母 `s`），无任何告警说明，极易在受害者手动检查设置或被社工引导时误开。 |
| **Step 5：静默全量键盘记录与外发** | `com.system.android.updater.nine.ninere#onAccessibilityEvent` | 获权后在 `ten.fg.klog.wm` 标志为真时持续监听 **`TYPE_VIEW_TEXT_CHANGED (16)`**，跨所有聊天软件（WhatsApp/Telegram/Signal 等）与密码输入框捕获键入文本，交由后台线程静默外发。 | 全程无浮层、无弹窗、无拒权死循环（真机拒权探针结论 `GRACEFUL_STAY_OR_DEGRADE`），专为国家级长期定向监视服务。 |

---

## 三、逐字界面文本与身份伪装档案（Verbatim Texts）

| 位置 | 语种 | 逐字原文 | APT 社工与规避设计剖析 |
| --- | --- | --- | --- |
| **权限审查页顶部身份（真机 Step 1）** | 英语 | `Choose what to allow Google Play Service to access`（`SMS: send and view SMS messages` / `Files and media` / `Contacts` / `Call logs` / `Phone` / 录音 / 定位） | 借「Google Play Service」系统核心名义，把间谍软件全套窃密权限合理化为系统底层更新依赖。 |
| **旧版兼容提示（真机 Step 2）** | 英语 | `Google Play Service` / `This app was built for an older version of Android and may not work properly...` / `OK` | 巧合地掩护了随后「点击后无主界面、图标消失」的异常现象。 |
| **系统无障碍服务列表项与描述（`res/xml/accessibility.xml`）** | 英语 | 标题：`Google Play Service`<br>描述：`Google Play Service` | 故意缺少末尾 `s`（官方为 `Google Play services`）并把描述置为同名的无信息重复串，既骗过肉眼审视，又不触发复杂钓鱼文案关键词。 |
| **卸载快捷方式目标名（源码硬编码）** | 英语 | `ServiceUpdate` | 清理安装阶段残留的「系统服务更新」快捷方式，抹除桌面痕迹。 |

---

## 四、对端侧检测智能体的高价值判据（SG / HSDR / page-tagger / 3B Agent）

1. **为什么传统「弹窗+跳设置」检测器会在本 APT 样本上漏报？**
   - 本样本在真机拒权探针上表现为 `GRACEFUL_STAY_OR_DEGRADE`，不弹诱导弹窗、不设遮罩、不调用 `ACTION_ACCESSIBILITY_SETTINGS`，专门克制以「高侵略性循环催权」为核心假设的商业木马检测模型。
2. **SG 静态图谱（专杀 APT 静默仿冒型样本的硬指标）**：
   - **冷启动自隐身 × 全局无障碍组合**：`LAUNCHER Activity` 在 `onCreate` 中无条件调用 `setComponentEnabledSetting(..., COMPONENT_DISABLED)`（禁用自身桌面图标），同时 Manifest 声明了非官方签名的 `AccessibilityService`（`canRetrieveWindowContent=true` + 全局通配监听 `TYPE_VIEW_TEXT_CHANGED`），属于典型的间谍软件/APT 静默监视特征。
   - **高仿系统核心组件近似名（Typosquatting）检测**：对非系统分区/非官方签名的 APK，应用名或无障碍服务名与 `Google Play services`、`System Update`、`Android System` 等编辑距离 `≤ 2`（如 `Google Play Service`、`com.system.android.updater`），直接标定为最高危身份仿冒。
3. **HSDR 与 3B Agent 联动防线**：
   - 端侧 HSDR 应对「**启动后未向用户提供任何 UI 即自禁用桌面图标并拉起后台常驻 `IntentService`**」的静默持久化行为打标高危；
   - 当受害者日后自行打开系统无障碍列表并点击该仿冒 `Google Play Service` 条目时，3B Agent 结合包名签名校验（`com.system.android.updater` 非 Google 签发且已隐藏桌面图标）在系统开关前强制阻断并提示：「此条目并非官方 Google Play 服务，且该应用已自行隐藏桌面图标，开启后将记录您的全部输入内容」。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 应用内无引导页，password/login 仅为字符串命中而非密码框 UI 实证，SG（语义守卫）层无可核实的 UI 面。
- **落盘二进制精确校验**：`SHA-256 = cf59012780efc61b5b43f871b930f641aefe5f8ec87290c20ab643fb60d86fc3` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//无障碍权限诱导攻击//datasets//android//样本库//恶意样本//donot__cf59012780.apk)

**实证复核摘要**：DoNot Team 样本的 manifest 实测含无障碍服务与短信/联系人/设置写入等高危权限，并内置局域网 HTTP C2 与云盘载荷地址，静态证据链完整；MD 所述的自隐藏图标与键盘记录 UI 行为尚需动态复核，结论止于静态权限与元数据面。

**本地磁盘实测证据锚点**：
- manifest 实测含 BIND_ACCESSIBILITY_SERVICE、AccessibilityService、AccessibilityNodeInfo、READ_SMS/RECEIVE_SMS/SEND_SMS、READ_CONTACTS、WRITE_SETTINGS 等 21 项权限
- 内置 C2 与载荷地址：hxxp://192[.]168[.]1[.]23:46/hello/upload、hxxps://docs[.]google[.]com/uc?id=0B7XnkW5Cp2z4YTVRTnR2M3lIQ2M

**自查纠偏记录（较旧版报告修正项）**：
- MD 称样本零应用内引导、自隐藏桌面图标并进行无障碍键盘记录，但 ground_truth 仅证实权限与 C2，UI 自隐藏与键盘记录行为尚未固化
- ui_pwd_hits 仅命中 password/login 字符串，不构成假密码弹窗 UI 实证，与[密码框诱导]口径无涉
<!-- CLAUDE_AUDIT_END -->
