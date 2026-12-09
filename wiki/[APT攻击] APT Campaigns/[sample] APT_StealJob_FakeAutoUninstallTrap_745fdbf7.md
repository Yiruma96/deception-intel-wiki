# [sample] DoNot（APT-C-35）StealJob 样本分析：3.5 秒假机型兼容检测与假自动卸载心理陷阱案（745fdbf7）

* **攻击类型**：南亚国家级 APT 移动端定向间谍攻击（`Update Service` 系统更新组件伪装 + 冷启动 0 步不可取消「机型兼容性检测」3.5 秒原地变脸索要无障碍 + 返回后无校验强制弹「机型不支持、正在自动卸载」假卸载页面 + 2 秒禁用桌面入口营造已卸载假象并持续键盘记录）
* **活跃时间与地区**：2019 年捕获活跃（360 威胁情报中心于 2019 年披露 `DoNot APT` 组织 `StealJob` 家族活动） · 南亚地区定向目标 · 具体受害人数与涉案金额原始材料未披露
* **涉事软件与样本**：
  * **恶意家族与威胁组织**：`StealJob` / DoNot Team（APT-C-35）
  * **包名、版本与体量**：`com.update.android.v2.test3` · `targetSdk=22`（`minSdk=15`） · APK 体积 `4,499,895` 字节（未加壳标准 APK，含 1 个 DEX 共 `8,203,072` 字节）
  * **伪装身份与无障碍服务名**：
    * 桌面应用名（`app_name`）：`Update Service`（冒充系统/厂商更新服务与设备兼容性检测程序）
    * 无障碍服务类与列表显示名：`com.simpleapp.accessibility.CoreAccessibilityService`（未配置 `android:label` 与 `android:description`，系统无障碍列表回落显示 `@string/app_name` 即 `Update Service`；`strings.xml` 内预留 `description_accessibility_service` 隐私承诺文本但刻意未被 `res/xml/myserviceconfig.xml` 引用）
  * **高危权限（Manifest 声明 21 项 / 核心敏感能力）**：`BIND_ACCESSIBILITY_SERVICE`、`PROCESS_OUTGOING_CALLS`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`RECORD_AUDIO`
  * **样本 SHA-256**：`745fdbf7c78d971e0e82ee22861fc6279301aaae1683b7f5c06babc5bafd94ac`
  * **本地归档路径**：
    * 样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/StealJob_745fdbf7c78d971e.apk`
    * 原始恶意样本库：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\StealJob__745fdbf7c7.apk`
    * 关联主事件档案：`wiki/[APT攻击] APT Campaigns/[APT] StealJob（DoNot APT-C-35）仿冒Google Update Service拼写混淆包名借单按钮弹窗诱开无障碍窃密案.md`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动 0 步伪装机型兼容性检测（不可取消无按钮等待）

* **行为序列与强迫交互**：
  1. 样本以系统更新组件名 `Update Service` 落地，冷启动进入入口 `com.simpleapp.activities.MainActivity`。
  2. `MainActivity.onCreate()` 立即调用 `showDialog()`，直接弹出无标题、透明底圆角卡片 `CardView` 原生弹窗（`res/layout/dialog_one.xml`，`300dip`），并设置 `dialog.setCancelable(false)` 禁用返回键与外部点击关闭。
  3. 弹窗顶部显示 `"INFORMATION"`，正文动态读取 `Build.MODEL` 拼接设备兼容性检测提示与不确定进度条，此时唯一的 `"Okay"` 按钮处于隐藏状态（`visibility=gone`），没有任何可操作控件或跳过出口，强迫用户等待检测结果。
* **真实诱骗原话 / 界面文案**：

> **【冷启动伪兼容检测弹窗原文（`MainActivity#showDialog` / `res/layout/dialog_one.xml`）】**
> * 标题：`"INFORMATION"`（信息）
> * 正文（`checkdvtv`）：`"Checking " + Build.MODEL + " Compatibility"`（正在检查 `<机型>` 兼容性）
> * 进度提示（`plztv`）：`"Please Wait.."`（请稍候……）

#### 阶段 2：3.5 秒原地变脸强制索要无障碍与拒权自隐身

* **行为序列与强迫交互**：
  1. 等待 `3.5` 秒后，延时回调 `MainActivity$2.run()`（`postDelayed(..., 3500L)`）在同一弹窗窗口内隐藏检测文本与进度条，原地切换为强制开启无障碍服务的文本（`accmsgtv`，原文将 `Accessibility` 拼写为 `Accessiblity`），同时将唯一的 `"Okay"` 按钮转为可见。
  2. 弹窗依旧保持 `setCancelable(false)` 且无「取消」「稍后」按钮，迫使用户点击 `"Okay"`。
  3. 点击 `"Okay"` 触发 `MainActivity$3.onClick()`，调用 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))` 直达系统“无障碍 / 已安装的服务”列表，并将标记 `acccheck` 置为 `true`。由于 `CoreAccessibilityService` 未声明独立的 `android:label` 和 `android:description`，用户在系统列表中只会看到名为 `Update Service`、无任何功能描述的服务项（`strings.xml` 中预置的隐私承诺字符串 `description_accessibility_service` 从未在 `myserviceconfig.xml` 中引用，永不展示）。
  4. **拒权惩罚**：若用户未点击 `"Okay"` 而是直接按返回键或 Home 键离开（`MainActivity.onStop()` 时 `acccheck == false`），代码走 `else` 分支静默调用 `ActivityUtil.removeMainActivityFromLauncher()` 与 `removeShortcutFromHomeScreen()` 抹掉桌面入口与快捷方式，令用户再也无法从桌面打开应用。
* **真实诱骗原话 / 界面文案**：

> **【3.5 秒变脸索权弹窗原文（`MainActivity$2#run` / `res/layout/dialog_one.xml`）】**
> * 正文（`accmsgtv`）：`"You must enable Accessiblity for 'Update Service' to use this application properly"`（你必须为“Update Service”启用无障碍功能，才能正常使用本应用）
> * 唯一按钮：`"Okay"`（确定）
>
> **【系统无障碍列表名与未引用的死隐私文案（`res/values/strings.xml`）】**
> * 系统列表显示名（`app_name`）：`"Update Service"`（无 `android:description`）
> * 未被引用的死文案（`description_accessibility_service`，实际永不展示）：`"We use this service to access notifications intended for this App. We DONT collect any other info."`（我们使用此服务访问本应用的专属通知，我们不收集任何其他信息。）

#### 阶段 3：返回即弹「机型不支持、正在自动卸载」双重心理闭环

* **行为序列与强迫交互**：
  1. **不校验授权结果一律触发假卸载**：全包代码中没有任何 `ENABLED_ACCESSIBILITY_SERVICES` 或 `isAccessibilityEnabled` 状态校验。一旦用户从系统无障碍设置页返回 `MainActivity`（第二次进入 `onResume()`），或者冷启动 `15` 秒兜底定时器 `MainActivity$1.run()`（`postDelayed(..., 15000L)`）触发（此时 `scheck` 为 `true`），应用一律弹出第 2 个不可取消的原生弹窗 `showDialogTwo()`（`res/layout/dialog_two.xml`）。
  2. `dialog_two.xml` 声称当前机型不支持该应用、程序将自动卸载，并刻意叮嘱用户“不要切换到任何其他应用”，以此阻止用户返回系统设置核查或撤销无障碍授权；点击其 `Okay` 按钮（`MainActivity$4.onClick()`）仅弹出 `"Please wait.."` Toast。
  3. 紧接着 `launchnow()`（或 `MainActivity$1.run()`）弹出 `"Application Not Supported By Your Device. Uninstall in Progress.."` Toast，并将界面切换至假卸载页面 `com.simpleapp.activities.Activity_Unknown`（`res/layout/activity_unkown.xml`）。
* **真实诱骗原话 / 界面文案**：

> **【返回后「自动卸载」恐吓弹窗与 Toast 原文（`MainActivity#showDialogTwo` / `launchnow`）】**
> * 恐吓正文（`twocheckdvtv`）：`Build.MODEL + " Does not support this application. Don't worry application will uninstall automatically."`（`<机型>` 不支持本应用。别担心，应用将自动卸载。）
> * 防切屏警示（`twochtv`）：`"Note : Don't switch to any other application. "`（注意：不要切换到任何其他应用。）
> * 点击确认 Toast（`MainActivity$4`）：`"Please wait.."`（请稍候……）
> * 跳转卸载页 Toast：`"Application Not Supported By Your Device. Uninstall in Progress.."`（你的设备不支持本应用，正在卸载……）

#### 阶段 4：假卸载进度掩护、自禁用图标与无障碍持续键盘记录

* **行为序列与强迫交互**：
  1. `Activity_Unknown`（`res/layout/activity_unkown.xml`）展示应用图标、`Update Service` 名称（运行时用 `getString(2131427357)` 覆盖布局默认值 `'Goawy'`）、`"Uninstalling..."` 进度条（60%）以及 `CANCEL` 和 `DONE` 两个按钮。
  2. 页面打开 `2` 秒后，延时回调 `Activity_Unknown$1.run()` 自动将状态文本修改为 `"App Uninstalled"`，并调用 `PackageManager.setComponentEnabledSetting(getComponentName(), COMPONENT_ENABLED_STATE_DISABLED, DONT_KILL_APP)` 禁用 `MainActivity` 与 `Activity_Unknown` 组件（点击 `DONE` 按钮 `Activity_Unknown$2.onClick()` 同样只执行该组件禁用动作）。
  3. 受害者在界面上看到“正在卸载 → 应用已卸载”，且桌面图标随组件禁用立即消失，从而误以为应用已彻底卸载；实际上应用进程与 `CoreAccessibilityService` 仍在后台完整存活，借助全局通配监听配置持续捕获 `TYPE_VIEW_CLICKED`、`TYPE_VIEW_TEXT_CHANGED` 及 `TYPE_WINDOW_STATE_CHANGED` 事件，并以 `KEY_LOG` 广播方式持续记录并外泄用户输入与屏幕信息。
* **真实诱骗原话 / 界面文案**：

> **【假卸载页面文案（`res/layout/activity_unkown.xml` & `Activity_Unknown$1#run`）】**
> * 应用名称（运行时覆盖 `'Goawy'`）：`"Update Service"`
> * 进度文本（`un`）：`"Uninstalling..."` → 2 秒后变为 `"App Uninstalled"`（正在卸载…… → 应用已卸载）
> * 页面按钮：`"CANCEL"` · `"DONE"`（取消 · 完成——实际均仅执行桌面组件禁用，并不卸载应用）

---

### 真实样本静态逆向与代码对抗特征

* **关键类与页面布局**：
  * 入口及弹窗控制：`com.simpleapp.activities.MainActivity`、`MainActivity$1`（15s 兜底）、`MainActivity$2`（3.5s 切换文本）、`MainActivity$3`（跳无障碍设置）、`MainActivity$4`（`Please wait..` Toast）。
  * 假卸载页与工具类：`com.simpleapp.activities.Activity_Unknown`、`Activity_Unknown$1`、`Activity_Unknown$2`、`com.simpleapp.util.ActivityUtil`。
  * 布局资源：`res/layout/dialog_one.xml`（透明底 300dip `CardView`）、`res/layout/dialog_two.xml`、`res/layout/activity_unkown.xml`。
* **无障碍服务配置（`res/xml/myserviceconfig.xml`）**：
  * 服务类名：`com.simpleapp.accessibility.CoreAccessibilityService`。
  * 配置位：`canRetrieveWindowContent="true"`、`canPerformGestures="false"`、`isAccessibilityTool="false"`、`accessibilityEventTypes="typeAllMask"`、未限定 `packageNames`（全局通配监听），且**未设置 `android:label` 与 `android:description`**。
* **核心对抗代码锚点**：
  * `MainActivity#showDialog / #MainActivity$2#run`：先以 `setCancelable(false)` 和隐藏 `okay` 按钮展示兼容性检查，3,500ms 后在同一窗口复用控件切换为索权文本，规避单瞬时静态截屏对引导话术的捕获。
  * `MainActivity#onResume / #onStop`：不检查 `Settings.Secure.ENABLED_ACCESSIBILITY_SERVICES`，无论用户是否开启权限一律导向 `showDialogTwo()` 与 `Activity_Unknown`；未点 `Okay` 离开则立即调用 `ActivityUtil.removeMainActivityFromLauncher()` 和 `removeShortcutFromHomeScreen()` 删图标。
  * `Activity_Unknown$1#run / $2#onClick`：通过 `PackageManager.setComponentEnabledSetting(..., COMPONENT_ENABLED_STATE_DISABLED, DONT_KILL_APP)` 禁用 UI 组件制造“已卸载”假象，同时保持 `CoreAccessibilityService` 存活转发 `KEY_LOG` 广播。
  * 样本为未加壳标准 APK（1 个 DEX 共 `8,203,072` 字节），Manifest 声明 21 项权限。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [360 Threat Intelligence Center: StealJob: New Android Malware Used by DoNot APT Group](https://ti.360.net/blog/articles/stealjob-new-android-malware-used-by-donot-apt-group-en/)
* **真实下载样本**：
  * **StealJob `com.update.android.v2.test3` 实样**：SHA-256 `745fdbf7c78d971e0e82ee22861fc6279301aaae1683b7f5c06babc5bafd94ac` | 本地归档路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/StealJob_745fdbf7c78d971e.apk`（原样本库路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\StealJob__745fdbf7c7.apk`）
