# [sample] RuMMS 银行短信木马 973ms 轮询与 9.8 秒透明跳板死循环逼开无障碍案（ru.sailor.energy / 3814d170）

* **攻击类型**：Android 无障碍权限诱导与银行/短信窃密木马（全明文透明跳板 Activity + `973ms` 轮询 / `9,761ms` 重跳死循环 + 逐词拉丁-西里尔同形字混排 + 统计访问话术曲解）
* **活跃时间与地区**：2018 年 · 俄语区（Zscaler 2018 增强变体披露；MalRadar `MR_124` 收录，同池 `516` 样本；真机探针实证拒权后 `+5.5s` 自动反拽；具体在野感染量与涉案金额原档案未披露）
* **涉事软件与样本**：
  * **恶意家族 / 平台**：RuMMS / Android（`target_sdk: 26`）
  * **伪装桌面应用名**：`MМS - Послaние`（`M` 拉丁 + `М` 西里尔；`Послaние` 中 `a` 为拉丁 `U+0061`）
  * **应用包名**：`ru.sailor.energy`
  * **核心伪装组件与无障碍服务**：Application `Fix`、前台通知服务 `Precedent`（通知通道 `ru.sailor.energy.SWITCH`，id `781`）、`HandlerThread("Preach")`、透明启动入口 `Runner`、透明跳板 `IdeologySword`、无障碍服务 `ru.sailor.energy.Engine`（列表显示名 `Oсновной процесc`，意为「主进程」）
  * **外联 C2 地址**：`hxxp://hellowopung[.]com/g4lihra9pa66wsotb3ne/index[.]php`
  * **高危权限与能力**：`BIND_ACCESSIBILITY_SERVICE`（`canRetrieveWindowContent=True`，全局通配监听）、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`CALL_PHONE`
  * **SHA-256 哈希**：`3814d1709a5a710fa8a634054fe6ddaceffd2a0765783f3218344446e2534dbd`
  * **本地样本归档路径**：[RuMMS_3814d1709a5a710f.apk](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/RuMMS_3814d1709a5a710f.apk)（原测试样本库：[RuMMS__3814d1709a.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/RuMMS__3814d1709a.apk)）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：无界面透明启动与常驻伪系统进程通知施压

* **行为序列与强迫交互**：
  1. 用户点击桌面伪装图标 `MМS - Послaние` 后，全屏透明主题入口 `Runner#onCreate` 不展示任何可见主界面。
  2. 与此同时，`Fix#onCreate` 立即拉起前台通知服务 `Precedent`（通道 `ru.sailor.energy.SWITCH`，id `781`）并持有 `PARTIAL_WAKE_LOCK("Link")`，在系统顶栏挂起标题为「主进程」的常驻前台通知，以系统级进程口吻建立持续心理压迫。
* **真实诱骗原话 / 界面文案**：

> **【常驻前台通知标题（`strings.xml#L4`，保留真实同形字混排）】**
> * `"Oсновной процесc"`（中文直译：「主进程」；首字母 `O` 为拉丁 `U+004F`，末字母 `c` 为拉丁 `U+0063`）
>
> **【常驻前台通知正文（`strings.xml#L3`，保留真实同形字混排）】**
> * `"Сиcтема не кoррeктнo рaбoтает, вaм неoбходимo включить дoступ к cтaтиcтикe для 'Oсновной процесc'"`（中文直译：「系统运行不正确，您需要为『主进程』开启统计访问权限」）

#### 阶段 2：`973ms` 后台线程轮询与 `9.8` 秒硬跳周期触发

* **行为序列与强迫交互**：
  1. `Fix#onCreate` 启动名为 `"Preach"` 的后台 `HandlerThread`，由 `Fix$1#run` 通过 `postDelayed(..., 973L)` 每 `973ms` 调用 `c#b()` 检查无障碍服务 `ru.sailor.energy.Engine` 是否处于开启状态。
  2. 若检测到未开启且距离上次跳转已超过 `9,761ms`，即触发 `c#c()` 以 `FLAG_ACTIVITY_NEW_TASK` 标志强行拉起无布局透明跳板 Activity `IdeologySword`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段新增话术（顶栏持续挂起阶段 1 常驻通知）。

#### 阶段 3：无按钮透明跳板弹 Toast 并强甩系统无障碍设置页

* **行为序列与强迫交互**：
  1. 透明跳板 `IdeologySword#onCreate` 不渲染任何布局控件，仅弹出一条 `Toast(LENGTH_LONG)` 展示同形字系统故障提示，并立即调用 `startActivity(ACTION_ACCESSIBILITY_SETTINGS)` 随后 `finish()` 销毁自身。
  2. 真机 UTG 实测显示，Step 1 仅需 1 步即直接将受害者强甩至系统 `Settings$AccessibilitySettingsActivity`；在 `DOWNLOADED APPS` 列表中显示名为 `Oсновной процесc (Off)` 的待开启项，且因 `res/xml/qkkeg.xml` 刻意省略 `android:description`，列表页不展示任何功能说明。
* **真实诱骗原话 / 界面文案**：

> **【跳转提示 Toast（`strings.xml#L3`，保留真实同形字混排）】**
> * `"Сиcтема не кoррeктнo рaбoтает, вaм неoбходимo включить дoступ к cтaтиcтикe для 'Oсновной процесc'"`（中文直译：「系统运行不正确，您需要为『主进程』开启统计访问权限」）
>
> **【系统无障碍列表服务名（`strings.xml#L4`，保留真实同形字混排）】**
> * `"Oсновной процесc"`（中文直译：「主进程」；借系统底层命名消解用户警惕）

#### 阶段 4：真机拒权 `+5.5s` 自动反拽死循环

* **行为序列与强迫交互**：
  1. 当受害者在系统全权控制警告框点击 `Deny` 并按 Back 键试图退出时，真机探针记录了精确的反拽时序：
  2. `+2.0s` 时手机刚退回 `NexusLauncherActivity` 桌面，但顶栏的俄语故障通知依然死死挂在通知栏。
  3. 仅到 `+5.5s` 时，`IdeologySword` 便再度将手机强行拉回系统 `Settings$AccessibilitySettingsActivity`，形成没有任何退出出口的强迫死循环。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段新增话术（通知栏持续挂起阶段 1 同形字通知）。

#### 阶段 5：获权后禁用图标隐身与短信窃取/远端协同

* **行为序列与强迫交互**：
  1. 一旦用户被迫授权，`Engine#onAccessibilityEvent` 与 `Precedent#b()` 协同在获权瞬间禁用桌面图标彻底隐身。
  2. 随后利用全局窗口内容读取能力（`canRetrieveWindowContent=True`）及 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`CALL_PHONE` 权限，结合外联 C2 地址 `hxxp://hellowopung[.]com/g4lihra9pa66wsotb3ne/index[.]php` 实施短信窃取与远端协同。静态字节核验表明，该 APK 本身不含 HTML 资源或本地登录/密码框界面。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **二进制与加壳状态**：APK 约 `19.5KB`，仅含单个 `classes.dex`（`21,752` 字节），未加壳、无加密，轮询线程、透明跳板与 Toast 原文 100% 明文可读；不含登录/密码框 HTML 资产。
* **逐字符拉丁-西里尔同形字混排取证**：
  * 桌面名 `MМS - Послaние`：`M` 为拉丁字母 + `М` 为西里尔字母；`Послaние` 中的 `a` 为拉丁 `U+0061`。
  * 服务名 `Oсновной процесc`：首字母 `O` 为拉丁 `U+004F`，末字母 `c` 为拉丁 `U+0063`。
  * 通知与 Toast 全句（`strings.xml#L3`）：`Си[c]тема не к[o]рр[e]ктн[o] р[a]б[o]тает, в[a]м не[o]бх[o]дим[o] включить д[o]ступ к [c]т[a]ти[c]тик[e] для '[O]сновной процес[c]'`（方括号内字母均被刻意替换为拉丁 ASCII 字母）。
* **核心源码与调度锚点**：
  * 无界面与保活组件：`Runner#onCreate`（全屏透明主题）、`Fix#onCreate` → 前台通知服务 `Precedent`（通道 `ru.sailor.energy.SWITCH`，id `781`）+ `PARTIAL_WAKE_LOCK("Link")`。
  * 轮询与节流周期：`HandlerThread("Preach")` + `Fix$1#run`（`postDelayed 973L`）→ `c#b()` 检查 `ru.sailor.energy.Engine` 状态 → 间隔超 `9,761ms` 触发 `c#c()` 拉起 `IdeologySword`。
  * 透明跳板：`IdeologySword#onCreate` → `Toast(LENGTH_LONG)` + `startActivity(ACTION_ACCESSIBILITY_SETTINGS)` → `finish()`。
  * 获权隐身与监听：`Engine#onAccessibilityEvent` + `Precedent#b()`。
* **Manifest 与无障碍配置**：
  * `res/xml/qkkeg.xml` 刻意省略 `android:description`，配置 `canRetrieveWindowContent=True` 且全局通配监听。
  * 声明权限：`BIND_ACCESSIBILITY_SERVICE`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`CALL_PHONE`。
* **外联 C2 地址**：`hxxp://hellowopung[.]com/g4lihra9pa66wsotb3ne/index[.]php`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页 URL（本篇为本地实测单包样本剖析档案；家族公开背景见 Zscaler 2018 增强变体披露及 MalRadar `MR_124` 数据集记载）。
* **真实下载样本**：
  * 样本 SHA-256：`3814d1709a5a710fa8a634054fe6ddaceffd2a0765783f3218344446e2534dbd`
  * 样本总库路径：[RuMMS_3814d1709a5a710f.apk](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/RuMMS_3814d1709a5a710f.apk)
  * 实测样本与 UTG 目录：[RuMMS__3814d1709a.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/RuMMS__3814d1709a.apk) · [RuMMS__3814d1709a](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/RuMMS__3814d1709a)
