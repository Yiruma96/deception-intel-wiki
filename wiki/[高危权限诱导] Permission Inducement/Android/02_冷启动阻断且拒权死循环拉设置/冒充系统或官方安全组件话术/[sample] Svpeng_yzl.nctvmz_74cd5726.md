# [sample] Svpeng 盗用 Google 服务条款全文塞满无障碍标签并 200ms 死循环强跳样本分析（74cd5726）

* **攻击类型**：Android 移动银行木马与覆盖层凭据窃取（`Adobe Flash Player` 假更新伪装 · 无障碍标签法律文本洪水挤出 · `200ms` 定时器死循环强跳授权 · 银行/Google Play 卡密 WebView 覆盖层与假执法勒索锁屏）
* **活跃时间与地区**：2017 年在野捕获（MalRadar `MR_011` / 卡巴斯基 Securelist 公开披露样本家族；样本内置俄语区 `ru` 地理围栏自退出规避）
* **涉事软件与样本**：
  * **伪装应用与桌面名**：`Adobe Flash Player`（`targetSdkVersion=22`；内部另含 `Google services` 字符串及冒充系统框架类的 Activity 标题 `android.app.ServiceProvider`、`android.app.DialogWindow`、`android.app.DialogActivityX`）
  * **恶意家族**：`Svpeng`
  * **包名**：`yzl.nctvmzbwcbmjrzxpfibmjvptielpyasykfpprzz.rhiefdziwmvbmueyvbfcbbmehxbtzcutjjgmb`（81 字符纯小写随机串，`sharedUserId="android.uid.guest"`）
  * **无障碍服务与设备管理组件**：`.pkjhfgobzebfdycwinvzsqzyjrvlabxjfmxurgktyvwcotchssuwdmpaqgentlqonxlduairpkheim`（无障碍服务）；`bmrlccyxnvsylnadoaczgikoeveihfzutefpsbzdxquomwfpaqmhkdgxjsurgpqttvknwrwijjhbyl`（设备管理员接收器，伪装序列号 `S/N_003615488`）；WebView 弹窗组件 `zuoug...`
  * **高危权限（Manifest 共声明 30 项权限）**：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`WRITE_SETTINGS`、`PACKAGE_USAGE_STATS`、`MediaProjection`
  * **样本 SHA-256**：`74cd5726209dee35f7284f27d08aa6265a54e7b338996db26f30140f92156494`
  * **样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Svpeng_74cd5726209dee35.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假更新打包索权与冷启动隐身

* **行为序列与强迫交互**：
  1. 样本以 `Adobe Flash Player` 为桌面图标名诱骗安装；由于 `targetSdkVersion` 设为 `22`，在较新 Android 系统中首次启动会先触发系统旧版权限审阅页 `ReviewPermissionsActivity`，一次性将通话记录（`Call logs`）、通讯录（`Contacts`）、文件与媒体（`Files and media`）、电话（`Phone`）和短信（`SMS`）五类敏感权限全部默认拨至开启态，引导用户直接点击右下角 `Continue` 完成打包授权。
  2. 用户点按桌面图标进入入口 `tsygbdchpbonfezzjrqziygvrolnvmcsmbpltdylxijaqvpcfuoxmxkdkrqwthsfwguinauekajweh#onCreate` 后，木马先执行环境与地理围栏检测：若 SIM 卡或网络国家码为 `ru`，或系统 `FINGERPRINT`、`MODEL` 命中 `generic`、`Emulator`、`Genymotion`，立即调用 `System.exit(9)` 退出以规避沙箱与特定地区分析。
  3. 通过检测后，入口 Activity 不展示任何自建应用界面，直接 `startService` 拉起检测服务与常驻服务，随即调用 `setComponentEnabledSetting(getComponentName(), 2, 1)` 禁用自身桌面图标并执行 `finish()` 隐身。
* **真实诱骗原话 / 界面文案**：

> **【系统旧版权限审阅界面（伪装应用名呈现）】**
> * `"Choose what to allow Adobe Flash Player to access"`（选择允许 Adobe Flash Player 访问的内容）
> * `"Call logs: read and write phone call log / Contacts: access your contacts / Files and media: access photos, media, and files on your device / Phone: make and manage phone calls / SMS: send and view SMS messages"`（通话记录：读写通话记录 / 通讯录：访问联系人 / 文件和媒体：访问设备照片、媒体和文件 / 电话：拨打和管理通话 / 短信：发送和查看短信）
>
> **【包内预置 Adobe 条款伪装资源（`res/values/strings.xml` key=`warn`）】**
> * `"Product licenses and terms of use — These terms govern your use of our website or services such as the Adobe Corporation (collectively, “Services”) and software that we include as part of the Services, including any applications, Content Files (defined below), scripts, instruction sets, and any related documentation (collectively “Software”). By using the Services or Software, you agree to these terms."`（产品许可与使用条款——本条款约束您对我们网站或服务（如 Adobe Corporation，统称“服务”）以及作为服务一部分提供的软件的使用。使用服务或软件即表示您同意本条款。）

![阶段 1 实景（本机实拍）：伪装 Adobe Flash Player 的 ReviewPermissionsActivity 权限打包审阅页，五类高敏权限默认处于开启状态，底部提供 Cancel 与 Continue 按钮](../../../../assets/samples/android/74cd5726209d_raw_frame.png)

#### 阶段 2：200ms 高频定时器强跳与拒权死循环

* **行为序列与强迫交互**：
  1. 后台检测服务 `jskeyduttyhxoqaprbjrczvfvfbewlnxlepyocijazvgwgbdmmpslnwiqitngmskuckduqzhhxafro#onCreate` 启动 `ScheduledExecutorService.scheduleAtFixedRate` 周期任务 `l#run`。
  2. 一旦检测到自身无障碍服务尚未启用，即启动定时任务 `m`（初始延迟 `100ms`，周期 `200ms`），高频调用 `jskey...a(t.h, context)` 检查 `getEnabledAccessibilityServiceList` / `enabled_accessibility_services`；只要返回未启用，便将状态位置 `200`，构造 `new Intent("android.settings.ACCESSIBILITY_SETTINGS").addFlags(FLAG_ACTIVITY_NEW_TASK)` 强制拉起系统无障碍设置页，并紧接着发送 `sendBroadcast("android.intent.action.CLOSE_SYSTEM_DIALOGS")` 压制系统弹窗干扰。
  3. 若系统版本 `SDK_INT >= 23` 且 `!Settings.canDrawOverlays`，后台同步启动另一路 `200ms` 定时任务 `n`，交替强制拉起 `MANAGE_OVERLAY_PERMISSION` 悬浮窗授权页。
  4. 真机 UTG 拒权实测证实：当在系统无障碍设置页按下返回键（Back）拒绝授权后，`200ms` 定时器在 `+2.0s` 内即再次强制拉起 `Settings$AccessibilitySettingsActivity`（触发 `RELAUNCHED_A11Y_SETTINGS`），全程无取消、无跳过、无“稍后提醒”出口，仅当检测到无障碍已启用后才停止服务、跳回 `CATEGORY_HOME` 并 `Timer.cancel()`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（本阶段不展示应用内自建引导页，直接强跳系统设置页）。

#### 阶段 3：Google 服务条款全文淹没系统无障碍列表

* **行为序列与强迫交互**：
  1. 当用户被强拽进入系统「无障碍 → 已下载的应用（`DOWNLOADED APPS`）」列表后，页面中同时弹出旧版 Android 兼容性提醒弹窗（`This app was built for an older version of Android and may not work properly.`）。
  2. 在 `DOWNLOADED APPS` 列表中，恶意无障碍服务的 `android:label` 与 `android:description` 同时引用了 `res/values/strings.xml` 中长达 8 个自然段、逾 2,200 字符的 Google 官方服务条款全文，而非简短的应用或功能名称。
  3. 该超长法务文本将真实服务主体与系统风险界限淹没在看似官方的 Google 条款中，既借 Google 品牌心理背书消解用户戒心，又撑满列表可视区域以挤出警告信息，诱使用户点开条目并拨开无障碍开关。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表条目 `android:label` 与 `android:description` 冒用全文（`res/values/strings.xml#L7-L23`）】**
> * `"The Services are provided by Google Inc. (“Google”), located at 1600 Amphitheatre Parkway, Mountain View, CA 94043, United States. By using our Services, you are agreeing to these terms: Our Services are very diverse, so sometimes additional terms or product requirements (including age requirements) may apply. Additional terms will be available with the relevant Services, and those additional terms become part of your agreement with us if you use those Services. You must follow any policies made available to you within the Services. Don’t misuse our Services. For example, don’t interfere with our Services or try to access them using a method other than the interface and the instructions that we provide. You may use our Services only as permitted by law, including applicable export and re-export control laws and regulations. We may suspend or stop providing our Services to you if you do not comply with our terms or policies or if we are investigating suspected misconduct. Using our Services does not give you ownership of any intellectual property rights in our Services or the content you access. You may not use content from our Services unless you obtain permission from its owner or are otherwise permitted by law. These terms do not grant you the right to use any branding or logos used in our Services. Don’t remove, obscure, or alter any legal notices displayed in or along with our Services. Our Services display some content that is not Google’s. This content is the sole responsibility of the entity that makes it available. We may review content to determine whether it is illegal or violates our policies, and we may remove or refuse to display content that we reasonably believe violates our policies or the law. But that does not necessarily mean that we review content, so please don’t assume that we do. In connection with your use of our Services, we may send you service announcements, administrative messages, and other information. You may opt out of some of those communications. Some of our Services are available on mobile devices. Do not use such Services in a way that distracts you and prevents you from obeying traffic or safety laws."`（服务由 Google Inc. 提供，地址为美国加州山景城 Amphitheatre Parkway 1600 号……使用我们的服务即表示您同意以下条款……请勿滥用我们的服务……部分服务可在移动设备上使用，请勿以分散注意力、妨碍遵守交通或安全法规的方式使用这些服务。）

![阶段 3 实景（本机实拍）：Svpeng 实测 5 帧 UTG 流转序列图，展示 Step 1 权限审阅页、Step 2 无障碍 DOWNLOADED APPS 列表被 2,200+ 字符 Google 服务条款全文占满并弹出 Adobe Flash Player 兼容提示、+0.8s/+2.0s 探针及拒权返回 +2.0s 后被再次强拉回无障碍设置页的完整闭环](../../../../assets/samples/android/74cd5726209d_utg_storyboard.png)

#### 阶段 4：获权后自动点按授权、劫持默认短信与窃卡/勒索收割

* **行为序列与强迫交互**：
  1. 无障碍服务一旦启用，`pkjhfg...#onAccessibilityEvent` 即监听 `TYPE_WINDOW_STATE_CHANGED` 事件并按前台窗口类名分发自动化点击逻辑：
     * 针对 `com.android.settings`、`com.android.settings.SubSettings`、`InstalledAppDetailsTop` 与 `ManagePermissionsActivity` 启动 `D` 线程遍历并自动点按控件；
     * 针对 `GrantPermissionsActivity` 启动 `C` 线程自动放行运行时权限；
     * 针对 `SmsDefaultDialog`、`UninstallerActivity`、`AlertDialog`、`ManageDefaultAppsActivity`、`MediaProjectionPermissionActivity` 自动勾选 `com.android.systemui:id/remember` 并点按 `android:id/button1`、`permission_allow_button`，随后连续执行 `performGlobalAction(1)` 关闭遮挡界面，实现默认短信应用接管、设备管理器激活、录屏授权与防卸载拦截。
  2. 获权后木马持续监测移动网银与 Google Play 等目标应用切前台事件，由 WebView 组件 `zuoug...`（标题伪装为 `android.app.DialogWindow`）按远端 `link` 参数拉起高仿银行登录或银行卡/CVC 核验覆盖层窃取账密与卡号信息，并配合 SMS 拦截与转发窃取双因素验证码；部分变体亦可弹出全屏假执法勒索锁屏。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 公开报告披露 Svpeng 在获取无障碍与覆盖层权限后，会在银行应用与 Google Play 界面上方渲染高仿登录与银行卡凭据采集覆盖层（索取卡号、有效期与 CVC），并在部分场景弹出全屏假执法勒索锁屏（本样本 WebView 覆盖层 HTML 由远端 `link` 参数运行期下发，包内未静态固化覆盖层文案）。

![阶段 4 实景（机制参照 · 同序列银行卡信息覆盖层）：展示移动网银木马在获权后弹出的通用全屏银行卡号核验表单（标题 Enter card details，含主流卡组织标识、Card number 输入框与蓝色 Continue 按钮）](../../../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **DEX 明文结构与极简混淆特征**：经本地 ZIP/AXML/DEX 取证核验，样本为未加壳标准 APK（含 1 个未加壳 DEX，总计 `272,868` 字节，无商用加壳特征），全部无障碍诱导与自动点击逻辑均静态明文可读。
* **系统身份冒用与多组件隐身**：
  * 包名（81 字符）与无障碍服务类名 `.pkjhfgobzeb...` 全部采用随机小写长串，并配置 `sharedUserId="android.uid.guest"`；
  * 多个 Activity 设置 `excludeFromRecents="true"` 与 `noHistory="true"` 隐匿任务栈痕迹，并在 `AndroidManifest.xml` 中将 Activity 标题伪装为 Android 框架内部类名（`android.app.ServiceProvider`、`android.app.DialogWindow`、`android.app.DialogActivityX`），另置无意义服务标签 `AivGAuvchIAg` 及设备管理员描述 `S/N_003615488`。
* **无障碍能力与自动点击代码锚点**：
  * 静态能力位：`canRetrieveWindowContent=True`、`canPerformGestures=False`、`isAccessibilityTool=False`，监听范围未限定 `packageNames`（全局通配）。
  * 核心方法锚点：
    * `tsygb...#onCreate`：地理/模拟器检测与自隐身；
    * `jskey...#onCreate` / `l#run` / `m#run`：`200ms` `ScheduledExecutorService` 循环拉起 `android.settings.ACCESSIBILITY_SETTINGS` 与 `MANAGE_OVERLAY_PERMISSION`，并广播 `android.intent.action.CLOSE_SYSTEM_DIALOGS`；
    * `pkjhfg...#onAccessibilityEvent`：分窗口自动点击授权确认按钮并调用 `performGlobalAction(1)` 压制返回；
    * `res/values/strings.xml#L7-L23`：将 2,200+ 字符 Google 服务条款全文同时绑定至无障碍服务 `android:label` 与 `android:description`，对抗基于短服务名或孤立良性法务词汇的文本检测。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [A new era in mobile banking trojans - Securelist](https://securelist.com/a-new-era-in-mobile-banking-trojans/79198/)
* **真实下载样本**：
  * **SHA-256**：`74cd5726209dee35f7284f27d08aa6265a54e7b338996db26f30140f92156494`
  * **样本总库归档路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Svpeng_74cd5726209dee35.apk`
  * **本地磁盘样本与 UTG 实测目录**：[Svpeng__74cd572620.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/android/%E6%A0%B7%E6%9C%AC%E5%BA%93/%E6%81%B6%E6%84%8F%E6%A0%B7%E6%9C%AC/Svpeng__74cd572620.apk) · [Svpeng__74cd572620](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/01_%E5%A4%8D%E7%8E%B0%E6%97%A0%E9%9A%9C%E7%A2%8D%E9%A1%B5%E9%9D%A2/Svpeng__74cd572620)
