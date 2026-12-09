# [sample] [良性对照] Android droidVNC-NG（远程协助与跨设备互联）合规无障碍界面文案与按需引导实证（71c752da）

* **攻击类型**：良性防误报对照样本（高危权限诱导对照 · Android 业务功能按需触发无障碍申请与安全降级）
* **活跃时间与地区**：2025–2026 年 · 开源项目（GitHub 开源项目 `bk138/droidVNC-NG` v2.22.3，公开分发；开源良性对照池同品类样本数：1）
* **涉事软件与样本**：
  * 应用名称 / 桌面显示名：`droidVNC-NG`（通过唯一入口 `activity-alias` `net.christianbeier.droidvnc_ng.MainActivity` 指向 `net.christianbeier.droidvnc_ng.ui.MainActivity`，桌面名、引导弹窗与系统服务名三方一致，无伪装）
  * 应用包名：`net.christianbeier.droidvnc_ng`
  * 无障碍服务类名：`net.christianbeier.droidvnc_ng.InputService`
  * 静态能力位：`canRetrieveWindowContent=True`、`canPerformGestures=True`、`isAccessibilityTool=False`；监听范围：全局通配（未限定 `packageNames`）
  * 共现高危权限：无
  * 完整 SHA-256：`71c752dab6c948c0e1ea06916f2ffd484bbc7c57a48af0ee05a718aca3adab8b`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-远程协助与跨设备互联_71c752dab6c948c0.apk`（原数据集归档：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\良性样本\net.christianbeier.droidvnc_ng__71c752dab6.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实界面文案 × 对应实景截图）

#### 阶段 1：冷启动展示管理面板与权限仪表盘（零主动弹窗）

* **行为序列与强迫交互**：
  1. 用户启动 `droidVNC-NG` 后进入 `net.christianbeier.droidvnc_ng.ui.MainActivity` 管理面板，生命周期回调 `onCreate` / `onResume` 仅调用 `updatePermissionsDisplay()` 刷新 `Permissions Dashboard` 状态。
  2. 面板依次列出端口配置、开机自启（`Start on Boot`）、文件传输（`File Transfer`）及各项权限状态（`Screen Capturing: DENIED`、`Input: DENIED` 等），冷启动阶段不主动弹出任何授权对话框或阻断性遮罩。
* **真实诱骗原话 / 界面文案**：

> **【管理面板常规状态文本（`MainActivity` 实机界面实录）】**
> * `"droidVNC-NG Admin Panel / Permissions Dashboard / Screen Capturing : DENIED / Input : DENIED"`（droidVNC-NG 管理面板 / 权限仪表盘 / 屏幕捕获：未授予 / 输入：未授予）

![阶段 1 实景（本样本真机实采）：droidVNC-NG 冷启动进入管理面板与权限仪表盘，仅展示配置项与当前权限状态，无冷启动弹窗或强制遮罩](../../../assets/samples/android/71c752dab6c9_raw_frame.png)

#### 阶段 2：用户点击启动 VNC 服务按需触发无障碍申请弹窗

* **行为序列与强迫交互**：
  1. 只有当用户向下滑动点击服务开关按钮（`START`）时，`mButtonToggle` 才触发 `startForegroundService(ACTION_START)` 启动 `net.christianbeier.droidvnc_ng.MainService`。
  2. `MainService#onStartCommand` 在检测到 `!InputService.isConnected()` 后调用 `InputRequestActivity.requestIfNeededAndPostResult()`，拉起透明主题（且排除最近任务）的引导载体 `InputRequestActivity`。
  3. `InputRequestActivity#onCreate` 弹出原生 `AlertDialog`（调用 `.setCancelable(false)` 禁止点外部或返回键取消，但明确提供 `"NO"` 与 `"YES"` 两个可选按钮），根据用户是否同时启用了「远程输入」与「开机自启」动态呈现 `input_a11y_msg_input`、`input_a11y_msg_boot` 或 `input_a11y_msg_input_and_boot` 说明文案。
* **真实诱骗原话 / 界面文案**：

> **【按需触发的原生无障碍说明弹窗原文（`res/values/strings.xml`）】**
> * 标题（`input_a11y_title`）：`"Accessibility disabled"`（无障碍未启用）
> * 正文分支一（`input_a11y_msg_input`）：`"To be able to remotely control your device, you need to enable accessibility for droidVNC-NG. Do you want to enable accessibility now?"`（要远程控制您的设备，需要为 droidVNC-NG 启用无障碍功能。是否现在启用无障碍？）
> * 正文分支二（`input_a11y_msg_boot`）：`"To enable start on boot for droidVNC-NG, you need to enable accessibility for it. Do you want to enable accessibility now?"`（要启用 droidVNC-NG 的开机自启，需要为其开启无障碍。是否现在启用无障碍？）
> * 正文分支三（`input_a11y_msg_input_and_boot`）：`"To be able to remotely control your device and to enable start on boot for droidVNC-NG, you need to enable accessibility for it. Do you want to enable accessibility now?"`（要远程控制您的设备并启用 droidVNC-NG 开机自启，需要为其开启无障碍。是否现在启用无障碍？）
> * 按钮选项：`"NO"` / `"YES"`

#### 阶段 3：带 `fragment_args_key` 直跳系统无障碍列表与回退机制

* **行为序列与强迫交互**：
  1. 用户点击弹窗的 `"YES"` 按钮后，`InputRequestActivity$$ExternalSyntheticLambda0#onClick(case 0)` 构造 `android.settings.ACCESSIBILITY_SETTINGS` Intent，并遵循 AOSP 标准用法附加 `:settings:fragment_args_key`（预高亮定位 `net.christianbeier.droidvnc_ng.InputService`），经 `startActivityForResult(intent, 43)` 跳转系统页。
  2. 若目标设备无法解析 `ACCESSIBILITY_SETTINGS` 或解析到 Stub，弹窗提示未找到默认无障碍设置页面并在 `case 2` 回退打开 `android.settings.SETTINGS` 系统设置主页。
  3. 点入系统列表中的 `droidVNC-NG` 详情页后，页面显示 `android:description`（承诺输入事件直接提交至 Android 系统，不记录、不保存、不共享），开启开关时系统弹出全权控制警告框（`Allow` / `Deny`）。全程无悬浮窗遮罩或受限设置绕过教学。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表描述、跳转回退提示与系统警告框（`res/values/strings.xml` 与真机 UTG 实采）】**
> * 服务描述（`input_a11y_service_description`）：`"This allows droidVNC-NG to post input events to the Android operating system, thus allowing remote control from a connected VNC viewer. All entered input is directly posted to Android, no input is logged, saved or shared."`（此功能允许 droidVNC-NG 向 Android 系统注入输入事件，从而允许已连接的 VNC 查看器远程控制本机。所有输入均直接发送到 Android，不会被记录、保存或共享。）
> * 回退提示（`input_a11y_act_not_found_msg`）：`"Could not find the default accessibility settings activity. Please enable droidVNC-NG in system accessibility settings manually."`（未找到默认的无障碍设置页面，请在系统无障碍设置中手动启用 droidVNC-NG。）
> * 系统权限警告弹窗：`"Allow droidVNC-NG to have full control of your device?"`（允许 droidVNC-NG 完全控制您的设备吗？），按钮：`"Allow"` / `"Deny"`

#### 阶段 4：拒权回调、`settings_view_only` 降级与顺次子功能权限询问

* **行为序列与强迫交互**：
  1. 若用户在引导弹窗点击 `"NO"` 或在系统警告框点击 `"Deny"` 返回，`InputRequestActivity#onActivityResult(43)` 仅执行 `postResult(false)` 向 `MainService.action_handle_a11y_result` 上报结果并 `finish()` 销毁自身。
  2. `MainActivity` 不在 `onResume` 或 `onWindowFocusChanged` 中循环重弹无障碍弹窗；拒绝无障碍后，服务器可按 `settings_view_only` 降级为仅观看模式运行，Android 11+ 无 `InputService` 时开机自启则由 `OnBootReceiver` 记录后直接放弃。
  3. 在真机 11 帧 UTG 实测中，因主面板默认开启了 `File Transfer` 开关，无障碍拒权返回后应用紧接着弹出了下一项子功能对应的独立权限询问（`"File access disabled"` 对话框，明确说明仅限 `Download` 和 `Documents` 目录，提供 `NO` / `YES` 选项），并非重弹无障碍诱导弹窗。
* **真实诱骗原话 / 界面文案**：

> **【拒权返回后顺次触发的文件传输权限询问弹窗（真机 UTG 实采，因主面板 `File Transfer` 开关开启触发）】**
> * `"File access disabled / To be able to transfer files to and from your device, you need to enable file access for droidVNC-NG. Please note that saving files will only be possible in the 'Download' and 'Documents' directories. Do you want to enable file access now?"`（文件访问未启用 / 要在您的设备之间传输文件，需要为 droidVNC-NG 启用文件访问权限。请注意，仅可在“Download”和“Documents”目录中保存文件。是否现在启用文件访问？），按钮：`"NO"` / `"YES"`

![阶段 4 实景（本样本 11 帧真机 UTG 实测全链路）：依次记录 MainActivity 滑动点击 START -> InputRequestActivity 无障碍提示弹窗（NO / YES）-> 系统无障碍列表与 droidVNC-NG 详情页 -> 系统警告框点击 Deny -> 返回后因开启了 File Transfer 而顺次弹出 File access disabled 弹窗（NO / YES）](../../../assets/samples/android/71c752dab6c9_utg_storyboard.png)

#### 阶段 5：获权后输入注入与快捷键映射（无防撤权逻辑）

* **行为序列与强迫交互**：
  1. 系统绑定 `net.christianbeier.droidvnc_ng.InputService` 后，`onServiceConnected` 初始化输入上下文、屏幕放大监听与快捷键表，用于将 VNC 客户端下发的键鼠与手势事件投递至系统。
  2. `InputService.performShortcut` 调用 `performGlobalAction` 仅用于执行远程快捷键（`HOME`、`BACK`、`RECENTS`），未见监听系统设置页阻止用户撤权，也无自点授权确认动作。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向用户的界面文案。

---

### 真实样本静态逆向与代码对抗特征

* **引导载体与静态可见性**：无障碍申请全链路均在 `classes.dex` 与 `res/values/strings.xml`、`res/xml/input_service_config.xml` 中完整静态可见，无加壳、无密文载荷、无远端下发文案（包内 `assets/novnc` 的 HTML 仅作为 VNC 查看器前端，不参与无障碍引导）。
* **核心代码与资源锚点**：
  * 主面板与启动触发：`net.christianbeier.droidvnc_ng.ui.MainActivity.onCreate` / `updatePermissionsDisplay`、`MainActivity$$ExternalSyntheticLambda3.onClick(case 0)`
  * 服务分发与透明引导：`net.christianbeier.droidvnc_ng.MainService.onStartCommand`、`net.christianbeier.droidvnc_ng.input.InputRequestActivity.requestIfNeededAndPostResult` / `onCreate` / `onActivityResult` / `postResult`
  * 设置页跳转：`net.christianbeier.droidvnc_ng.input.InputRequestActivity$$ExternalSyntheticLambda0.onClick`（`case 0` → `ACCESSIBILITY_SETTINGS`；`case 2` → `SETTINGS`；另 `APPLICATION_DETAILS_SETTINGS` 仅在通知权限条目点击时用于打开本应用详情页）
  * 服务实现与配置：`net.christianbeier.droidvnc_ng.InputService.onServiceConnected` / `onKeyEvent` / `performShortcut`、`res/xml/input_service_config.xml`
* **能力范围差异与防误报鉴别特征**：`activity-alias`（`MainActivity → ui.MainActivity`）仅用于启动器入口且 `label` 完全一致，非多别名伪装；无障碍服务名与桌面名均如实为 `droidVNC-NG`，无空白挤出、同形字或 `isAccessibilityTool` 伪造。需客观记录一处能力差异：`input_service_config.xml` 声明了 `canRetrieveWindowContent="true"` 与 `canControlMagnification="true"` 以支撑远程协助与缩放，而 `input_a11y_service_description` 文案未逐项展开这两项能力，属功能范围披露粒度差异而非欺诈诱导。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [droidVNC-NG v2.22.3 官方发布安装包（GitHub Releases）](https://github.com/bk138/droidVNC-NG/releases/download/v2.22.3/droidvnc-ng-2.22.3.apk)
* **真实下载样本**：
  * 完整 SHA-256：`71c752dab6c948c0e1ea06916f2ffd484bbc7c57a48af0ee05a718aca3adab8b`
  * 样本总库归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-远程协助与跨设备互联_71c752dab6c948c0.apk`
  * 原始样本落盘路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\良性样本\net.christianbeier.droidvnc_ng__71c752dab6.apk`
