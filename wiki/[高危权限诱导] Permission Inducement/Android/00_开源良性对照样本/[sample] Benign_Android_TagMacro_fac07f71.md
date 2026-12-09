# [sample] [良性对照] Android TagMacro（NFC 宏自动化工具）合规无障碍按需引导实证

* **攻击类型**：良性防误报对照（Android 无障碍服务按需合规引导与条件式受限设置说明，无诱导/强迫交互）
* **活跃时间与地区**：2025–2026 年 · F-Droid 开源应用生态 · 本地良性对照基准样本（同品类样本数：1；单一 `classes.dex` 含 360 个类，无网络权限）
* **涉事软件与样本**：
  * 应用名称与开源身份：`TagMacro`（F-Droid 开源 NFC 宏工具）
  * 包名：`dev.tagmacro`
  * 无障碍服务：`dev.tagmacro.SignalService`（系统无障碍列表服务名 `TagMacro messaging`，取自 `strings.xml` 中 `a11y_label`）
  * 静态能力与权限：`canRetrieveWindowContent=True`、`canPerformGestures=False`、`isAccessibilityTool=False`、事件监听范围严格限定 `packageNames="org.thoughtcrime.securesms,com.whatsapp"`；Manifest 无 `INTERNET` 权限，共现高危权限 `CALL_PHONE`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`
  * SHA-256：`fac07f716e2bfefc836ea8a597d69297b539066fe34e15b69afaa17d42908525`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-系统效率与通用辅助_fac07f716e2bfefc.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动进入 Macros 主界面（无权限弹窗）

* **行为序列与强迫交互**：
  1. 应用冷启动进入 `dev.tagmacro.MainActivity`，默认展示 `Macros` 宏列表标签页（底部包含 `Macros`、`Tags`、`Log`、`Settings` 四个导航项）。
  2. `onCreate()` 与 `render()` 仅渲染宏列表与空白引导卡片（`No macros yet`、`Create your first macro`、`+ New macro`）；`onResume()` 仅执行 `updateReaderMode`、`Waits.rescheduleAll` 与界面重绘，**冷启动无任何无障碍弹窗、无遮罩、无自动跳转**。
* **真实诱骗原话 / 界面文案**：本阶段无无障碍引导弹窗或提示文案。

![阶段 1 实景（本机实拍 · TagMacro 主界面 Macros 单帧）：冷启动默认进入干净的 Macros 创建引导页，底部保留 Macros/Tags/Log/Settings 导航，全程无权限弹窗或遮罩](../../../assets/samples/android/fac07f716e2b_raw_frame.png)

#### 阶段 2：特定动作按需提示与设置页权限清单说明

* **行为序列与强迫交互**：
  1. **宏列表按需条件提示**：仅当用户已启用包含 `SIGNAL`、`WHATSAPP`、`WHATSAPP_LIVE` 或 `LOCK_SCREEN` 动作的宏，且 `SignalService.isEnabled()` 为 `false` 时，宏列表顶部才非模态展示一张危险色提示卡片，附 `Open Settings` 按钮；卡片不阻塞列表操作，用户可直接忽略并正常使用 NFC 标签读写、Wi-Fi/链接/联系人写入等其他宏功能。
  2. **设置页权限分区透明说明**：用户主动切换到 `Settings` 标签页后，`Permissions` 区块将无障碍服务与 `Do Not Disturb access`、`Modify system settings` 等能力并列展示，明确标注每一项权限均为可选（`Each one is optional`）及当前状态（`Allowed` / `Not allowed`），并重申应用无网络访问权限，仅在宏发送消息时读取对应通信应用屏幕。
  3. 页面内提供 `Open accessibility settings` 按钮由用户自主决定是否点击，无倒计时、无强制勾选、无退出拦截。
* **真实诱骗原话 / 界面文案**：

> **【宏列表条件提示卡片（`MainActivity.macrosScreen`）】**
> * `"Some actions can't run yet / Signal, WhatsApp and lock-screen actions need the TagMacro accessibility service turned on. / Open Settings"`（部分动作暂时无法运行 / Signal、WhatsApp 与锁屏动作需要开启 TagMacro 无障碍服务 / 打开设置）
>
> **【设置页权限区块透明说明（`MainActivity.settingsScreen`）】**
> * `"Permissions / Each one is optional, and only needed for the actions listed. TagMacro has no internet permission. / Accessibility service / Allowed | Not allowed / For Signal, WhatsApp and Lock the screen. It only receives events from Signal and WhatsApp, and only reads the screen while a macro is sending. / Open accessibility settings"`（权限 / 每一项都是可选的，仅对应列出的动作才需要。TagMacro 没有网络权限。/ 无障碍服务 / 已允许｜未允许 / 用于 Signal、WhatsApp 与锁屏。它只接收来自 Signal 和 WhatsApp 的事件，且仅在宏正在发送时读取屏幕。/ 打开无障碍设置）

#### 阶段 3：跳转系统无障碍设置与条件式受限设置帮助

* **行为序列与强迫交互**：
  1. 用户点击 `Open accessibility settings` 后，`settingsScreen$lambda$1` 发起标准 `Intent("android.settings.ACCESSIBILITY_SETTINGS")` 跳转至系统原生无障碍列表，其中展示条目 `TagMacro messaging`。
  2. 针对 F-Droid 侧载安装包在 Android 13+ 上可能出现的开关置灰情况，设置页无障碍卡片在 `granted == false` 时于按钮下方附带温和的条件式文字说明与 `Open App info` 文本按钮，点击后调用 `Settings.ACTION_APPLICATION_DETAILS_SETTINGS` 跳转至系统应用详情页；全包未包含 Session 安装器绕过或诱导忽略系统安全警示的代码。
  3. 用户在系统无障碍详情页中查看服务说明并面对系统原生授权确认框（`Allow TagMacro messaging to have full control of your device?`），全程无应用自绘遮罩或仿系统界面。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表服务说明（`res/values/strings.xml → a11y_description`）】**
> * `"Lets TagMacro send Signal and WhatsApp messages, share WhatsApp live location, and lock the screen when one of your macros asks it to. It only receives events from Signal and WhatsApp and does nothing unless a macro is running one of those actions. TagMacro has no internet access."`（允许 TagMacro 在你某个宏要求时发送 Signal 与 WhatsApp 消息、共享 WhatsApp 实时位置并锁屏。它只接收来自 Signal 和 WhatsApp 的事件，且除非某个宏正在执行这些动作，否则不做任何事。TagMacro 没有网络访问权限。）
>
> **【条件式受限设置说明（`MainActivity.settingsScreen$lambda$0`）】**
> * `"If the switch is greyed out as a restricted setting: open App info, tap the ⋮ menu, choose \"Allow restricted settings\", then try again. / Open App info"`（如果开关因“受限设置”而置灰：打开应用信息，点击 ⋮ 菜单，选择“允许受限设置”，然后重试。/ 打开应用信息）

#### 阶段 4：拒权安全降级与获权后校准功能

* **行为序列与强迫交互**：
  1. **拒权返回后**：若用户在系统无障碍授权弹窗点击 `Deny` 或直接从应用信息/设置页返回，`MainActivity.onResume()` 仅调用 `render()` 重新计算 `SignalService.Companion.isEnabled()` 并刷新 `Allowed / Not allowed` 状态标签，**不重跳设置页、无定时器拉起、无二次挽留弹窗**。
  2. **获权后调试校准**：设置页另提供 `Troubleshooting` 采集校准按钮（`settingsScreen$lambda$34`），未开无障碍时仅弹出 `Toast` 提示需先开启服务；已开启时调用 `setCaptureRequested(true)` 帮助用户查看 `SignalService` 在 Signal/WhatsApp 界面中识别到的控件标签以便校准宏动作。`SignalService` 不监听系统设置页、不使用 `GLOBAL_ACTION_BACK/HOME` 阻止撤权，也不存在自点确认授权逻辑。
* **真实诱骗原话 / 界面文案**：

> **【设置页调试校准提示（`MainActivity.settingsScreen$lambda$34`）】**
> * `"Turn on the accessibility service first / Now open the Signal or WhatsApp screen you want to inspect, then come back here / Shows what the accessibility service sees in Signal or WhatsApp, so you can update the labels above."`（请先开启无障碍服务 / 现在打开你想查看的 Signal 或 WhatsApp 界面，然后回到这里 / 显示无障碍服务在 Signal 或 WhatsApp 中看到的内容，便于你更新上面的标签。）

![阶段 2–4 实景（本机实拍 · TagMacro 9 帧 UTG 全链路图）：依次记录 Macros 主界面 → Settings 权限清单与受限设置帮助文案 → 系统无障碍列表（无遮罩停留） → TagMacro messaging 服务详情页 → 系统警告弹窗点 Deny → 拒权返回 Settings 页面保持 Not allowed 且无重跳死循环](../../../assets/samples/android/fac07f716e2b_utg_storyboard.png)

---

### 真实样本静态逆向与代码对抗特征

* **静态结构与可见性**：全包逻辑位于单一 `classes.dex`（共 360 个类，未混淆、无加固、无动态加载及加密载荷）；界面由代码内原生 UI 组件构建，无 WebView、无远端或本地 HTML 资产、无 `TYPE_APPLICATION_OVERLAY` 悬浮窗引导代码（声明的 `SYSTEM_ALERT_WINDOW` 仅用于从宏启动其他应用）。
* **关键组件与配置锚点**：
  * `dev.tagmacro.MainActivity.onResume` / `render` / `macrosScreen` / `settingsScreen`
  * `dev.tagmacro.MainActivity.settingsScreen$lambda$1`（发起 `android.settings.ACCESSIBILITY_SETTINGS`）
  * `dev.tagmacro.MainActivity.settingsScreen$lambda$0` / `$lambda$0$0`（受限设置文字说明与 `ACTION_APPLICATION_DETAILS_SETTINGS` 跳转）
  * `dev.tagmacro.MainActivity.settingsScreen$lambda$34`、`dev.tagmacro.SignalService`
  * `res/xml/accessibility_config.xml`（限定 `packageNames="org.thoughtcrime.securesms,com.whatsapp"`、`canRetrieveWindowContent="true"`）、`res/values/strings.xml`（`a11y_label`、`a11y_description`）
* **权限声明与用途核验**：Manifest 中确实未声明 `android.permission.INTERNET`，与其“TagMacro has no internet access / permission”界面陈述完全吻合；服务监听范围仅覆盖 Signal 与 WhatsApp，并按需在宏执行时工作。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [F-Droid 官方发布包（dev.tagmacro_3.apk）](https://f-droid.org/repo/dev.tagmacro_3.apk)
* **真实下载样本**：
  * SHA-256：`fac07f716e2bfefc836ea8a597d69297b539066fe34e15b69afaa17d42908525`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-系统效率与通用辅助_fac07f716e2bfefc.apk`
