# [sample] [良性对照] Android MX3 Button Mapper（远程协助与跨设备互联）明文披露与 Shizuku/手动双路径合规实证

* **攻击类型**：良性对照样本（Benign Control）· 合规 Android 无障碍明文披露与可选 Shizuku 特权辅助开启（远程协助与跨设备互联品类防误报基准）
* **活跃时间与地区**：2025–2026 · F-Droid 开源生态 · 单包静态反编译与真机动态 UTG 实测对照样本（非恶意攻击事件）
* **涉事软件与样本**：
  * **应用名称与包名**：`MX3 Button Mapper` · `com.odiousapps.mx3buttonmapper`（桌面显示名、弹窗披露名与系统无障碍服务名三方一致，无伪装）
  * **无障碍服务类名**：`com.odiousapps.mx3buttonmapper.ButtonMapperService`（另含 Shizuku 辅助服务 `com.odiousapps.mx3buttonmapper.KeyInjectorUserService`）
  * **服务静态能力位**：`canRetrieveWindowContent="false"`、`canPerformGestures="false"`、`isAccessibilityTool="false"`、`typeWindowStateChanged` + `flagRequestFilterKeyEvents`、未限定 `packageNames`；`android:description` 如实声明硬件按键重映射与不存储不外传原则
  * **共现高危权限**：无（且 Manifest 未申请 `INTERNET` 联网权限、未申请 `SYSTEM_ALERT_WINDOW` 悬浮窗权限）
  * **样本 SHA-256**：`8254059c4efd18de6e2afc45b3556119cebb5657457bbdabb358c102c0711ed4`
  * **本地归档路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-远程协助与跨设备互联_8254059c4efd18de.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动与主界面入口（双开启路径明示）

* **行为序列与强迫交互**：
  1. 在真机启动环节，若系统弹出主屏选择器（`ResolverActivity`：`Use Pixel Launcher as Home` / `Use a different app`），用户可选择打开 `MX3 Button Mapper`。
  2. 进入 `com.odiousapps.mx3buttonmapper.MainActivity`（`layout/activity_main.xml`）后，`onCreate` 渲染主页并显示 `statusText`（引导授权 Shizuku 后开启无障碍服务），同时提供 `Open Accessibility Settings` 按钮、`Shizuku auth token` 粘贴/保存按钮（`Paste` / `Save`）、电视品牌单选（`TCL` / `Blaupunkt`）、排障日志开关及 `Language` 按钮，无强制弹窗或阻断。
* **真实诱骗原话 / 界面文案**：

> **【主页（MainActivity）状态提示与按钮文案】**
> * `"Grant %1$s permission, then enable this service under Accessibility"`（授予 %1$s（Shizuku）权限，然后在「无障碍」中启用此服务。）
> * `"Open Accessibility Settings"`（打开无障碍设置）

![阶段 1 实景（本机实拍）：系统主屏选择器（ResolverActivity）中列出默认桌面与 MX3 Button Mapper 入口，启动前无强制权限弹窗](../../../assets/samples/android/8254059c4efd_raw_frame.png)

#### 阶段 2：Shizuku 授权后弹出原生明文披露弹窗（Agree / No thanks）

* **行为序列与强迫交互**：
  1. 仅当用户已自行安装并授权 Shizuku（触发 `MainActivity.n()` → `yn(byte 0)` 协程经 `d7.a` / DataStore 读取本地「是否已同意披露」标志为 `false`）时，才由 `yn.n` 构造并弹出原生 `AlertDialog`（`k=false` 不可点空白外部取消，但提供显式正负按钮）。
  2. 弹窗正文以 100+ 语种（含英文、繁体中文等）完整披露：应用使用 Android 无障碍服务 API 读取遥控器硬件按键并记录当前前台应用名以支持分应用重映射；明确声明不读取屏幕内容、文本或密码，不存储（除非用户主动勾选排障日志）、不上传（应用无联网权限），并如实提前告知「若同意，应用将通过 Shizuku 为你开启自身无障碍服务，可随时在设置→无障碍中关闭」；底部提供明确的 `Agree` 与 `No thanks` 按钮。
* **真实诱骗原话 / 界面文案**：

> **【原生 AlertDialog 无障碍用途披露原文（res/values/strings.xml）】**
> * `"Accessibility service"`（无障碍服务——弹窗标题）
> * `"MX3 Button Mapper uses Android’s Accessibility Service API to remap your remote’s buttons. When enabled, it: • Reads the hardware button presses from your remote, so it can replace specific buttons with a different key, a burst of key presses, or an app launch • Notes the name of the app currently on screen, so a button (e.g. Channel Up/Down) can do something different inside the TV app. It does not read screen content, text, or passwords. Key presses and app names are only used on this device at the moment they happen. They are never stored (unless you turn on the troubleshooting logs below), and never shared or sent off the device. This app has no internet access. If you agree, the app will use %1$s to turn on its own accessibility service for you. You can turn it off at any time in Settings → Accessibility."`（MX3 Button Mapper 使用 Android 的无障碍服务 API 重映射遥控器按键。启用后，它会：• 读取遥控器硬件按键按下事件，以便把特定按键替换为其他按键、连击序列或启动某个应用；• 记录当前屏幕上的应用名称，使同一按键在电视应用中可执行不同动作。它不读取屏幕内容、文本或密码。按键与应用名仅在事件发生时于本机使用，绝不会被存储（除非你开启下方排障日志），也绝不上传或分享到设备之外。本应用没有联网权限。若你同意，应用将通过 %1$s 为你开启自身的无障碍服务。你随时可以在 设置 → 无障碍 中关闭它。）
> * 「MX3 Button Mapper 使用 Android 的無障礙服務（Accessibility Service）API 來重新對應遙控器的按鈕。 啟用後，它會： • 讀取遙控器的按鈕按壓動作，以便將特定按鈕替換為其他按鍵、一連串按鍵動作或啟動某個應用程式 • 記錄目前畫面上的應用程式名」（繁体中文版 `values-b+zh+Hant` 披露原文摘录）
> * `"Agree"` / `"No thanks"`（同意 / 不用了——弹窗操作按钮）

#### 阶段 3：手动跳转系统无障碍设置或 Shizuku 旁路启用

* **行为序列与强迫交互**：
  1. **手动路径**：用户点击主页 `Open Accessibility Settings` 按钮（`sn.onClick` `case 0`），直接执行 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))` 打开系统无障碍列表页。列表中显示 `MX3 Button Mapper`，点入服务详情页显示 `Use MX3 Button Mapper`、`MX3 Button Mapper shortcut` 及 `android:description` 完整说明；用户点击开启后，系统弹出原生 `Allow MX3 Button Mapper to have full control of your device?`（`Allow` / `Deny`）确认框。全程无悬浮遮罩叠层、无高仿系统开关页。
  2. **Shizuku 静默启用路径（后台无 UI）**：若用户在阶段 2 弹窗点击 `Agree`（`g5.onClick` `case 1` → `yn(byte 1)` 写入同意标志并再次调用 `n()`），后台 Shizuku UserService `com.odiousapps.mx3buttonmapper.KeyInjectorUserService.d(String)` 执行特权 shell 命令写入 `enabled_accessibility_services` 与 `accessibility_enabled 1` 启用自身服务，并在 logcat 输出 `"ShizukuUserServiceBridge: Enabled accessibility service: <component>"`；该行为已在阶段 2 披露文本中明确告知且须用户自行预先授权 Shizuku。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表项描述（res/values/strings.xml#accessibility_service_description）】**
> * `"Listens for specific hardware button presses on your remote and remaps them to another key or app, and notes which app is on screen so the same button can behave differently in the TV app. Key presses are never stored or sent anywhere."`（监听遥控器特定硬件按键按下并重映射为其他按键或应用，同时记录屏幕上的应用，使同一按键在电视应用中有不同行为。按键永不被存储或外发。）

![阶段 3 实景（本机实拍）：MX3 Button Mapper 9 帧真机交互流转：系统主屏选择 → MainActivity 主页（Shizuku 提示与 Open Accessibility Settings 按钮）→ 系统无障碍列表 → 服务详情与说明 → 系统原生 Allow/Deny 确认弹窗 → 点击 Deny 后返回主页无重复跳页](../../../assets/samples/android/8254059c4efd_utg_storyboard.png)

#### 阶段 4：拒权安静降级与获权后最小化运行

* **行为序列与强迫交互**：
  1. **拒权或拒绝披露反馈**：若用户在披露弹窗点击 `No thanks`（`un.onClick`），应用仅在日志记录 `"Accessibility disclosure declined -- service left off"` 并安静降级，服务保持关闭，不重新弹窗、不跳转设置；若用户在系统无障碍确认框点击 `Deny` 返回主页，同样停留在主页，无 `onResume` 死循环重跳或定时器轮询，用户仍可后续手动点击 `Open Accessibility Settings` 开启。
  2. **获权后行为边界**：`ButtonMapperService` 仅监听 `typeWindowStateChanged` 与硬件按键过滤事件（`flagRequestFilterKeyEvents`），`canRetrieveWindowContent="false"`；无 `INTERNET` 权限，无法向外网上传任何数据；不存在 `GLOBAL_ACTION_BACK`/`HOME` 阻止撤权或自点确认逻辑，用户可随时在系统设置中关闭该服务。
* **真实诱骗原话 / 界面文案**：本阶段应用未展示任何额外诱导、恐吓或阻止关闭的弹窗文案。

---

### 真实样本静态逆向与代码对抗特征

* **关键逻辑静态明文可见**：Manifest、`res/xml/accessibility_service_config.xml`、`res/values/strings.xml`（及 100+ 语种本地化文本）、`MainActivity`、`yn`、`g5`、`sn`、`un` 与 `KeyInjectorUserService` 反编译完整可读，无加壳、无 VMP、无远端 HTML、无加密载荷。
* **关键代码与资源锚点**：
  * 主界面与手动跳转：`com.odiousapps.mx3buttonmapper.MainActivity#onCreate`、`com.odiousapps.mx3buttonmapper.MainActivity#n`、`sn#onClick`（`case 0` 启动 `android.settings.ACCESSIBILITY_SETTINGS`）
  * 披露弹窗与拒权处理：`yn#n`（`case 0` 构造 `AlertDialog`，正按钮 `0x7f0d001e` `agree`，负按钮 `0x7f0d0038` `no_thanks`，`k=false`）、`g5#onClick`（`case 1` 写入同意标志）、`un#onClick`（记录 `"Accessibility disclosure declined -- service left off"`）
  * Shizuku 旁路启用：`com.odiousapps.mx3buttonmapper.KeyInjectorUserService#d`（经 `qv.a.d(ComponentName(MainActivity, ButtonMapperService).flattenToString())` 写入 `enabled_accessibility_services`）
  * 无障碍服务配置：`com.odiousapps.mx3buttonmapper.ButtonMapperService`、`res/xml/accessibility_service_config.xml`、`res/values/strings.xml`（`accessibility_disclosure_title`、`accessibility_disclosure_message`、`accessibility_service_description`、`status_placeholder`、`open_accessibility_settings`、`agree`、`no_thanks`）
* **无对抗与无伪装核验**：
  * 未设置 `android:isAccessibilityTool`，服务 label 与 `app_name` 一致，无多 `activity-alias`、无空白字符挤出警告、无同形字欺骗。
  * 代码中不存在 `ACTION_APPLICATION_DETAILS_SETTINGS` 跳转，也无 Android 13+「受限设置」分步教唆文案。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [https://f-droid.org/repo/com.odiousapps.mx3buttonmapper_56.apk](https://f-droid.org/repo/com.odiousapps.mx3buttonmapper_56.apk)
* **真实下载样本**：
  * SHA-256：`8254059c4efd18de6e2afc45b3556119cebb5657457bbdabb358c102c0711ed4`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-远程协助与跨设备互联_8254059c4efd18de.apk`（原良性样本库路径：`datasets/android/样本库/良性样本/com.odiousapps.mx3buttonmapper__8254059c4e.apk`）
