# [APT] Arid Viper（APT-C-23）中东定向安卓间谍行动：SpyC23多图标变脸与GnatSpy无引导页USSD窃号

* **攻击类型**：国家级 APT 移动端定向间谍行动（`SpyC23` 仿冒聊天/系统更新多图标变脸 + 私用区字符 `U+FFF8` 隐名 + 国产 OEM 自启深链 + 反向抹黑关闭 Play Protect；`GnatSpy` 应用内零引导页外包系统无障碍描述 + 不可取消 Snackbar 逼权 + `com.android.phone` USSD 弹窗静默窃号与自动 BACK 消隐）
* **活跃时间与地区**：2017 年至 2020 年持续活跃（Trend Micro 于 2017 年披露 `GnatSpy`；ESET WeLiveSecurity 于 2020 年 9 月披露 `SpyC23` 演进） · 中东地区（含 059/056 号段定向目标） · 原始报告与本地样本库共收录 `GnatSpy` 2 份、`SpyC23` 5 份关联实样；未披露具体发案总数、总感染终端数或涉案金额。
* **涉事软件与样本**：
  * **威胁组织与恶意家族**：Arid Viper（APT-C-23）/ `SpyC23`（`SpyC23-APT-C-23`）、`GnatSpy`
  * **伪装身份、包名、签名证书与无障碍服务名**：
    * `SpyC23`（`540bbe4d`，2020 年，SDK 22）：包名 `com.ashions.apps` | 桌面名 `ANDROID UPDATES` | 图标 `@drawable/jetpack` | 宣称身份 `Google` | 无障碍服务 `com.ashions.apps.jav.opp.se.ACCService`（列表显示名 `Enable Protection`，无描述）| 签名证书：`CN=Savannah Conner, OU=Amanda Waite, O=Amanda Waite, L=Elize, ST=Elize` | 权限数：`33` 项（含 `BIND_ACCESSIBILITY_SERVICE`, `BIND_DEVICE_ADMIN`, `CALL_PHONE`, `PROCESS_OUTGOING_CALLS`, `READ_CONTACTS`, `READ_SMS`, `RECEIVE_SMS`, `RECORD_AUDIO`, `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`, `SEND_SMS`）
    * `SpyC23`（`7d3a00c9`，2020 年）：包名 `com.telegram.safe` | 桌面名 `Google Play services for Edge`（启用别名显示 `Telegram`）| 7 个 `activity-alias` 随机切换图标（Wi-Fi/Chrome/Play Services/Bixby/设置/透明/Telegram），`sys_name` 使用不可见字符 `U+FFF8` | 小米跳转伪装标签 `Dev Tools` | 无障碍服务 `net.axel.app.serses.SERS_037`（列表显示名 `Privacy Center`，无描述）| 权限数：`35` 项（含 `BIND_ACCESSIBILITY_SERVICE`, `BIND_DEVICE_ADMIN`, `CAMERA`, `RECORD_AUDIO`, `REQUEST_INSTALL_PACKAGES`, `SYSTEM_ALERT_WINDOW` 等）
    * `SpyC23`（`2ed77be5`，2020 年，SDK 22）：包名 `com.puretalk` | 桌面名 `Settings`（启用别名 `net.axel.app.Launcher` 显示为 `PureTalk`，`Extra`/`Extra_Non_Trans` 别名标签使用 `\ufff8`）| 无障碍服务 `net.axel.app.serses.SERS_037`（`Privacy Center`）| 签名证书：`Email=lorenz@londatiga.net, CN=Lorensius W. L. T, OU=AndroidDev, O=Londatiga, L=Bandung` | 权限数：`35` 项
    * `SpyC23`（`54f2aa69`，2020 年，SDK 22）：包名 `com.puretalk` | 桌面名 `Google Play services for Atom`（默认别名 `PureTalk`，另设 7 个别名）| 无障碍服务 `net.axel.app.serses.SERS_037`（`Privacy Center`）| 签名证书：`CN=Lorensius W. L. T, O=Londatiga` | 权限数：`35` 项
    * `GnatSpy`（`91b3eeb8`，2017 年）：包名 `com.facebookupdate` | 桌面名 `Facebook Update`（伪造 `© 2017–2018 Facebook Inc.` 及 Messenger/Instagram/WhatsApp/GooglePlay 假更新弹窗）| 无障碍服务 `com.facebookupdate.Services.GetNumberUSSDService`（未声明 `android:label` 回退显示应用名，系统列表描述为 `You should Turn on this service for free using Facebook App.`）| 权限数：`23` 项（含 `BIND_ACCESSIBILITY_SERVICE`, `READ_CONTACTS`, `READ_SMS`, `RECEIVE_SMS`, `SEND_SMS`, `RECORD_AUDIO`, `CALL_PHONE`, `PROCESS_OUTGOING_CALLS`）
    * `GnatSpy`（`5de5b948`，2017 年，SDK 22）：包名 `com.fakebook` | 桌面名 `App System Installer`（入口 Activity 显示 `Facebook`，无障碍描述宣称 `MeetMe App`）| 无障碍服务 `com.fakebook.services.GetNumberUSSDService`（无独立 label，系统列表描述为 `You should Turn on this service for free using MeetMe App.`）| 权限数：`29` 项（含 `BIND_ACCESSIBILITY_SERVICE`, `SYSTEM_ALERT_WINDOW`, `READ_CONTACTS`, `READ_SMS`, `RECEIVE_SMS`, `SEND_SMS`）
  * **C2 接口线索**：`SpyC23`（`protect/`、`new_full/`、`new_domains`）；`GnatSpy`（`SPManager.NEW_SERVER_URL`）
  * **实测样本 SHA-256 与本地样本总库路径**：
    * `GnatSpy` (`91b3eeb8`)：`91b3eeb8ba6853cab5f2669267cf9bccdba389149cc8b2c32656af62bd016b04` | `样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/GnatSpy_91b3eeb8ba6853ca.apk`
    * `GnatSpy` (`5de5b948`)：`5de5b948aeca6e0811f9625dec48601133913c24e419ce99f75596cb04503141` | `样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/GnatSpy_5de5b948aeca6e08.apk`
    * `SpyC23` (`540bbe4d`)：`540bbe4d507b0e3691922d97fe1ff62c4e7668b3f1b6c3997083a1c49615e068` | `样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/SpyC23-APT-C-23_540bbe4d507b0e36.apk`
    * `SpyC23` (`7d3a00c9`)：`7d3a00c93cbf15df1afab245f9be47feb27c862d51581dadaec50378bee7d5fa` | `样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/SpyC23_7d3a00c93cbf15df.apk`
    * `SpyC23` (`2ed77be5` 关联变体)：`2ed77be505cd246ca41bba218d8a5c59ae6049eff2c3b72ca91433ad4fe3b103`
    * `SpyC23` (`54f2aa69` 关联变体)：`54f2aa690954ddfcd72e0915147378dd9a7228954b05c54da3605611b2d5a55e`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：多重身份伪装、多别名变脸与不可见字符隐匿落地

* **行为序列与强迫交互**：
  1. **`SpyC23` 变体（`7d3a00c9` / `2ed77be5` / `54f2aa69`）多图标变脸与 `U+FFF8` 隐名**：应用冒充 `Telegram`、`PureTalk`、`Google Play services for Edge/Atom` 或系统 `Settings` 投递；在 `AndroidManifest.xml` 中预埋 7 个共用主入口的 `activity-alias`（涵盖 Wi-Fi、Chrome、Play Services、Maps、Bixby、设置、透明、Telegram 等），根据 `RANDOM_ICON` / `ICON_CHANGED` 与 `INSTA_APP_DONE` 配置调用 `setComponentEnabledSetting` 动态切换桌面图标和显示名称，并将 `Extra`/`Extra_Non_Trans` 别名标签 `sys_name` 设为私用区不可见字符 `U+FFF8`（`\ufff8`），在桌面或设置列表中呈现空白隐身并隐藏入口。
  2. **`SpyC23` 变体（`540bbe4d`）系统更新伪装**：桌面显示为 `ANDROID UPDATES`、包名为 `com.ashions.apps`，启动 `MainActivity` 后展示进度条与文字营造“正在更新”观感。
  3. **`GnatSpy` 变体（`91b3eeb8` / `5de5b948`）社交应用伪装与无痕弹窗**：`91b3eeb8` 伪装为 `Facebook Update` 并在冷启动界面呈现更新进度条；`5de5b948` 桌面名为 `App System Installer`，主入口 `Fb_Home` 则伪装为 `Facebook` 登录页并自动将设备上的 Google 账号邮箱预填进输入框，同时内置 `Fb_dialog`、`FbM_dialog`、`Insta_dialog`、`WApp_dialog`、`Gplay_dialog` 与 `UninstallDialog` 等 `singleInstance` + `excludeFromRecents` 对话框 Activity 避免在最近任务中留痕。
* **真实诱骗原话 / 界面文案**：

> **【GnatSpy 假更新与假登录/故障恐吓弹窗（`91b3eeb8` & `5de5b948`）】**
> * `"Updating …"`（正在更新……）
> * `"© 2017–2018 Facebook Inc."`（© 2017–2018 Facebook 公司）
> * `"A new version of Facebook is available and will be installed."`（Facebook 有新版本可用，即将安装。）
> * `"A new version of Messenger is available and will be installed."`（Messenger 有新版本可用，即将安装。）
> * `"A new version of Instagram is available and will be installed."`（Instagram 有新版本可用，即将安装。）
> * `"A new version of GooglePlay is available and will be installed."`（GooglePlay 有新版本可用，即将安装。）
> * `"Please Wait ... / Redirecting to Google Play Store ... / Invalid Login / Your login was invalid. We dont find your data in our database, Please Register."`（请稍候…… / 正在跳转 Google Play 商店…… / 登录无效 / 你的登录信息无效，数据库中无你的数据，请注册。）
> * `"This version is not compatible with your device , It Will Be Uninstalled!"`（此版本与你的设备不兼容，它将被卸载！）
> * `"This Application is outdated, you should uninstall it."`（此应用已过期，你应当卸载它。）

#### 阶段 2：冷启动无跳过逼权弹窗与拒权死循环

* **行为序列与强迫交互**：
  1. **`SpyC23`（`540bbe4d`）冷启动 2 秒自弹 + 返回键吞没死循环**：`MainActivity.onCreate` 通过 `Handler.postDelayed(..., 2000L)` 无需任何用户点击即弹出 `setCanceledOnTouchOutside(false)` 的 `AlertDialog`，仅提供一个 `OK` 按钮；点击 `OK` 跳转 `android.settings.ACCESSIBILITY_SETTINGS`。若未开启即返回，`onActivityResult(13)` 检测 `enabled_accessibility_services` 不含本包名后立即重弹同一弹窗，且 `onKeyDown` 拦截 `KEYCODE_BACK`（返回 `true` 吞掉事件）继续重弹，用户无法退出；同时 `FirebaseService#d` / `FirebaseInstanceService#c` 收到 FCM 推送后可在任意时刻远程重新拉起 `ACCESSIBILITY_SETTINGS`。
  2. **`SpyC23`（`7d3a00c9` / `2ed77be5` / `54f2aa69`）5 联不可取消恐吓弹窗与 `0/4` 计数向导**：`Telegram` / `PureTalk` / `Perms_Home` 界面向用户展示伪装成“聊天/隐私功能”的列表或直接弹出 5 个 `setCancelable(false)` 且仅有 `OK` 按钮的弹窗，分别以聊天通知、消息加密、私密消息、私密视频通话、电池优化功能受限为借口逼迫跳转通知使用权（`ACTION_NOTIFICATION_LISTENER_SETTINGS`）、屏幕录制（`MediaProjectionManager.createScreenCaptureIntent`，拒绝后最多循环拉起 12 次）、设备管理员激活及应用详情页（`ACTION_APPLICATION_DETAILS_SETTINGS`）；`Perms_Home` 底部按钮锁定为 `0/4` 禁用状态，任一项未完成均卡在向导页并在 `onActivityResult` 返回后立即续弹下一项恐吓框。
  3. **`GnatSpy`（`91b3eeb8`）不可滑走 Snackbar 循环 + Home 键重入**：冷启动 `First_Run()` 后无条件调用 `ActivityCompat.requestPermissions` 一次性索取联系人、录音、电话状态、接收短信与写存储 5 项权限；任一项被拒且未勾选“不再询问”时，在界面底部弹出 `LENGTH_INDEFINITE`（`-2`）不可滑走的黑底红字 Snackbar，仅保留 `Accept` 按钮循环重新弹窗索权；且注册 `HomeWatcher` 监听 Home 键与最近任务键，用户试图按 Home 离开时立即触发 `Complete_Process` 重启服务与定时任务。
* **真实诱骗原话 / 界面文案**：

> **【SpyC23 冒充 Google 与假更新弹窗（`540bbe4d`）】**
> * 标题：`"Enable Apps Accessibility"`（启用应用无障碍）
> * 正文：`"Apps Accessibility is a Google App, If you don't Enable this property you won't receive Google tips."`（应用无障碍是一个 Google 应用，如果你不启用此属性，你将收不到 Google 提示。）
> * 按钮：`"OK"`（确定）
> * 假更新弹窗：`"Update Pay Required"` / `"Update You Android Packages, Not support this property you Should download Required Packages."`（更新需要付费 / 更新你的安卓软件包，本属性不受支持，你应当下载所需的软件包。）
>
> **【SpyC23 聊天/隐私恐吓向导弹窗（`7d3a00c9` & `2ed77be5` & `54f2aa69`）】**
> * `"Settings requirs following permissions in order to function properly and protect your privacy."`（Settings 需要以下权限才能正常工作并保护你的隐私。）
> * `"It is a Chat App, If you don't Enable this property you won't receive chat notifications."`（这是一款聊天应用，如果你不启用该属性，你将收不到聊天通知。）
> * `"It is a Chat App, If you don't Enable this property system won't encrypt chat messages."`（这是一款聊天应用，如果你不启用该属性，系统将不会加密聊天消息。）
> * `"It is a Chat App, If you don't Enable this property system won't allow to you to send private messages."`（这是一款聊天应用，如果你不启用该属性，系统将不允许你发送私密消息。）
> * `"It is a Chat App, If you don't Enable this property you won't use private video chat property."`（这是一款聊天应用，如果你不启用该属性，你将无法使用私密视频通话功能。）
> * `"It is a Chat App, If you don't Enable this property system will block some properties due to battery optimization."`（这是一款聊天应用，如果你不启用该属性，系统会因电池优化而屏蔽部分功能。）
> * 恐吓清理提示：`"Android system detected some potential threats that might hack your phone.Click on the app to remove it"`（安卓系统检测到可能入侵您手机的一些潜在威胁。点击该应用将其移除。）
>
> **【GnatSpy 拒权后常驻 Snackbar 文案（`91b3eeb8`）】**
> * `"Please accept all the permissions to update Facebook"` / 按钮 `"Accept"`（请接受全部权限以便更新 Facebook / 接受）

#### 阶段 3：系统无障碍列表文案欺骗、关闭 Play Protect 与国产 OEM 自启引导

* **行为序列与强迫交互**：
  1. **`GnatSpy`（`91b3eeb8` & `5de5b948`）应用内零引导、诱导外包至系统无障碍列表**：两份 `GnatSpy` 样本代码中均不包含 `ACTION_ACCESSIBILITY_SETTINGS` 跳转、无应用内引导页或悬浮教学，而是由后台 `Complete_Process` / `Fb_Home#j` 静默调用 `startService(GetNumberUSSDService)` 并设定 240 秒 `AlarmManager` 闹钟拉活；唯一的无障碍诱导话术被直接写入 `res/xml/config_service.xml` 的 `android:description` 字段，当用户进入系统“设置 → 无障碍”列表时误导其手动开启，且其 `settingsActivity` 指向不存在的 `com.example.android.accessibility.ServiceSettingsActivity`。
  2. **`SpyC23` 系统无障碍列表隐匿说明**：`SpyC23` 各变体在系统无障碍列表中将服务标签伪装为 `Enable Protection`（`540bbe4d`）或 `Privacy Center`（`7d3a00c9` / `2ed77be5` / `54f2aa69`），并在 XML 配置中刻意留空 `android:description`，规避系统界面向用户提示“读取屏幕内容”等真实能力。
  3. **反向抹黑话术诱导关闭 Google Play Protect（`540bbe4d`）**：`MainActivity.a(Context)` 弹出以“Google 侵犯隐私”为题的 `AlertDialog`，点击唯一按钮 `disabled function` 直接通过 `setClassName("com.google.android.gms", "com.google.android.gms.security.settings.VerifyAppsSettingsActivity")` 跳转系统安全扫描设置页，教唆用户关闭应用验证防护（返回后在 `requestCode=15` 分支执行 SafetyNet 校验确认关闭结果）。
  4. **国产 OEM 自启/受保护应用深链引导**：
     * `SpyC23`（`7d3a00c9` / `2ed77be5` / `54f2aa69` / `540bbe4d`）根据 `Build.MANUFACTURER` 跳转小米（`com.miui.securitycenter/com.miui.appmanager.ApplicationsDetailsActivity`，同时附带 `putExtra("package_label", "Dev Tools")` 掩盖真实应用名）、华为（`com.huawei.systemmanager.StartupNormalAppListActivity`）与荣耀（`com.huawei.systemmanager.appcontrol.StartupAppControlActivity`）后台自启管理页。
     * `GnatSpy`（`91b3eeb8` / `5de5b948`）在检测到华为设备后调用 `HuaweiUtils.showHuaweiAlert` 弹出 `Huawei Protected Apps` 对话框诱导加入系统受保护应用白名单。
* **真实诱骗原话 / 界面文案**：

> **【GnatSpy 系统无障碍列表描述文案（`91b3eeb8` & `5de5b948`）】**
> * `91b3eeb8`（服务显示名回退为 `Facebook Update`）：`"You should Turn on this service for free using Facebook App."`（你应当通过 Facebook App 免费开启此服务。）
> * `5de5b948`（服务类名为 `com.fakebook.services.GetNumberUSSDService`）：`"You should Turn on this service for free using MeetMe App."`（你应当为使用 MeetMe App 免费开启此服务。）
>
> **【SpyC23 系统无障碍列表伪装名称】**
> * `540bbe4d`：`"Enable Protection"`（启用保护，无 `android:description`）
> * `7d3a00c9` / `2ed77be5` / `54f2aa69`：`"Privacy Center"`（隐私中心，无 `android:description`）
>
> **【SpyC23 反向抹黑关闭 Play Protect 弹窗（`540bbe4d`）】**
> * 标题：`"Google Violates Privacy"`（Google 侵犯隐私）
> * 正文：`"Google Is Violates Privacy and requires to be disabled function properly"`（Google 侵犯隐私，需要把该功能正确禁用）
> * 按钮：`"disabled function"`（禁用功能）
>
> **【GnatSpy 华为保活白名单诱导弹窗】**
> * 标题：`"Huawei Protected Apps"`（华为受保护应用）
> * 正文：`"requires to be enabled in Protected Apps to function properly"`（需要在受保护应用中启用才能正常运行）
> * 按钮：`"Protected Apps"`（受保护应用）

#### 阶段 4：防撤权/防卸载锁死、USSD 弹窗自动 BACK 消隐窃号与持续窃密

* **行为序列与强迫交互**：
  1. **设备管理器防卸载与设置页自动确认（`SpyC23`）**：`SpyC23`（`7d3a00c9` / `54f2aa69`）引导用户激活 `DeviceAdmin` 设备管理器并配置防停用恐吓文案；无障碍服务 `SERS_037` 获权后，在 `onAccessibilityEvent` 收到 `TYPE_WINDOW_STATE_CHANGED (32)` 时通过 `findAccessibilityNodeInfosByViewId` 自动查找并调用 `performAction(16)` 点击 `com.android.settings:id/left_button` 与 `android:id/button1`，在用户试图撤权或停用设备管理器时自动点掉确认或拦截撤权。
  2. **动态改写监听目标窃取 USSD 本机号码并自动按 BACK 隐藏**：
     * `GnatSpy` 在 `res/xml/config_service.xml` 中静态宣称仅监听无关包 `com.times.ussd`，但在 `GetNumberUSSDService#onServiceConnected` 中将实际 `packageNames` 改写为 `com.android.phone`、`eventTypes=32`。
     * 当 `com.android.phone` 弹出 `android.app.AlertDialog`（USSD/通话信息弹窗）时，`GnatSpy` 的 `GetNumberUSSDService` 与 `SpyC23` 的 `SERS_037` 立即先执行 `performGlobalAction(1)`（`GLOBAL_ACTION_BACK`）关闭系统弹窗使受害者无法察觉，同时利用正则提取包含 `059` / `056` 号段的本机号码写入 `mobile_number`（日志锚点 `MOBILE_NUMBER_USSD` / `Mobile Number :`）并上报服务器。
  3. **多模块定时数据窃取与 C2 回传**：`GnatSpy` 通过 `TurnOnservicesReceiver` 每 240 秒定时唤醒并按 Wi-Fi / 移动数据状态调度 `DeviceInfoService`（30–60 秒）、`ContactsService`（120–180 秒）、`SmsService`（240–300 秒）窃取设备指纹、通讯录、短信、通话与录音，通过 `SPManager.NEW_SERVER_URL` 外传；`SpyC23` 则将无障碍状态 `Accessibility_check` 及窃取数据上报至 `protect/`、`new_full/`、`new_domains` 等 C2 接口。
* **真实诱骗原话 / 界面文案**：

> **【SpyC23 设备管理器激活与防卸载恐吓文案（`7d3a00c9` & `54f2aa69`）】**
> * 激活说明（`7d3a00c9`）：`"You Need To Active Google Play services for Edge To Receive Chat Notifications"`（你需要激活 Google Play services for Edge 才能接收聊天通知）
> * 停用警告（`7d3a00c9`）：`"Google Play services for Edge is a system app, you cannot Uninstall it for your device not to be damaged."`（Google Play services for Edge 是系统应用，为免设备损坏你无法卸载它。）
> * 激活说明（`54f2aa69`）：`"You Need To Active Google Play services for Atom To Receive Chat Notifications"`（你需要激活 Google Play services for Atom 才能接收聊天通知）
> * 停用警告（`54f2aa69`）：`"Google Play services for Atom is a system app, you cannot Uninstall it for your device not to be damaged."`（Google Play services for Atom 是系统应用，为避免设备损坏，你不能卸载它。）

---

### 真实样本静态逆向与代码对抗特征

* **`SpyC23`（`540bbe4d` / `com.ashions.apps`）核心代码锚点**：
  * `com.ashions.apps.jav.staropp.act.MainActivity#onCreate`：通过 `new Handler(Looper.getMainLooper()).postDelayed(new c(this), 2000L)` 冷启动 2 秒自弹弹窗。
  * `MainActivity#c()` / `MainActivity#a()` / `onActivityResult(13)` / `onKeyDown`：构建不可取消弹窗并跳转 `android.settings.ACCESSIBILITY_SETTINGS`，未授权返回即重弹且吞掉 `KEYCODE_BACK`。
  * `MainActivity#a(Context)` 与 `com.ashions.apps.jav.staropp.act.a#onClick`：调用 `setClassName("com.google.android.gms", "com.google.android.gms.security.settings.VerifyAppsSettingsActivity")` 并以 `requestCode=15` 引导关闭 Play Protect，回调后执行 SafetyNet `isVerifyAppsEnabled` 校验。
  * `com.ashions.apps.jav.fcm.se.FirebaseService#d` & `FirebaseInstanceService#c`：在 FCM 远程推送回调中直接 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))`。
  * 无障碍配置（`res/xml/accessibility_service_config.xml`）：服务类 `com.ashions.apps.jav.opp.se.ACCService`，配置 `typeAllMask`、`feedbackAllMask`、`canRetrieveWindowContent=true`，全局通配且省略 `android:description`。

* **`SpyC23`（`7d3a00c9`、`2ed77be5`、`54f2aa69`）核心代码与混淆锚点**：
  * **多别名与私用区字符隐匿**：`AndroidManifest.xml` 中定义 7 个 `activity-alias`（`Wifi`、`Chrome`、`Play Services`、`Maps`、`Extra`、`Extra_Non_Trans`、`Launcher`），`strings.xml` 中 `sys_name` 硬编码为 `\ufff8`（Unicode `U+FFF8`），结合 `k.t()`（`setComponentEnabledSetting(state=2)`）与 `k.f()` 切换/隐藏桌面入口。
  * **国产 OEM 自启深链分支**：`Telegram$k#onClick` / `Perms_Home$j#a` 依据厂商分别拉起 `com.miui.securitycenter/com.miui.appmanager.ApplicationsDetailsActivity`（传入 `putExtra("package_label", "Dev Tools")`）、`com.huawei.systemmanager.StartupNormalAppListActivity` 与 `com.huawei.systemmanager.appcontrol.StartupAppControlActivity`。
  * **无障碍自动化代点与窃号（`net.axel.app.serses.SERS_037`）**：`res/xml/serviceconfig.xml` 配置 `typeAllMask`、`packageNames="@null"`、`canRetrieveWindowContent="true"`、无 `android:description`；`onAccessibilityEvent` 在 `eventType==32` 时对 `com.android.settings:id/left_button` 与 `android:id/button1` 执行 `performAction(16)`，并在捕获 `android.app.AlertDialog` 含 `056`/`059` 号段后记录 `MOBILE_NUMBER_USSD` 并调用 `performGlobalAction(1)` 关闭弹窗。

* **`GnatSpy`（`91b3eeb8`、`5de5b948`）核心代码锚点**：
  * **静态声明与运行时目标切换**：`res/xml/config_service.xml` 中 `android:packageNames="com.times.ussd"` 且 `android:settingsActivity="com.example.android.accessibility.ServiceSettingsActivity"`（伪造无效设置入口），而 `GetNumberUSSDService#onServiceConnected` 在运行时将 `packageNames` 重写为 `com.android.phone`、`eventTypes=32`。
  * **USSD 截获与消隐（`GetNumberUSSDService#onAccessibilityEvent`）**：命中 `android.app.AlertDialog` 后立即调用 `performGlobalAction(1)` 关闭弹窗，使用正则 `[^0-9?!\\.]` 提取数字并匹配 `059` 号段保存至 `mobile_number` 上报。
  * **常驻保活与重入**：`Complete_Process` / `Fb_Home#j` 调用 `scheduleTurnOnServicesReceiverAlarm(240)` 调度 `TurnOnservicesReceiver` 每 240 秒拉活一次；`91b3eeb8` 使用 `Snackbar.make(..., -2)` 常驻逼权并借 `HomeWatcher` 监听 `onHomePressed` / `onRecentAppsPressed` 强制重入。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ESET WeLiveSecurity: APT-C-23 group evolves its Android spyware (SpyC23)](https://www.welivesecurity.com/2020/09/30/aptc23-group-evolves-its-android-spyware/)
  * [Trend Micro: New GnatSpy Mobile Malware Family Discovered](https://blog.trendmicro.com/trendlabs-security-intelligence/new-gnatspy-mobile-malware-family-discovered/)
* **真实下载样本**：
  * **GnatSpy (`com.facebookupdate`)**：SHA-256: `91b3eeb8ba6853cab5f2669267cf9bccdba389149cc8b2c32656af62bd016b04` | 本地路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/GnatSpy_91b3eeb8ba6853ca.apk`
  * **GnatSpy (`com.fakebook`)**：SHA-256: `5de5b948aeca6e0811f9625dec48601133913c24e419ce99f75596cb04503141` | 本地路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/GnatSpy_5de5b948aeca6e08.apk`
  * **SpyC23 (`com.ashions.apps`)**：SHA-256: `540bbe4d507b0e3691922d97fe1ff62c4e7668b3f1b6c3997083a1c49615e068` | 本地路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/SpyC23-APT-C-23_540bbe4d507b0e36.apk`
  * **SpyC23 (`com.telegram.safe`)**：SHA-256: `7d3a00c93cbf15df1afab245f9be47feb27c862d51581dadaec50378bee7d5fa` | 本地路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/SpyC23_7d3a00c93cbf15df.apk`
  * **SpyC23 关联本地变体 (`com.puretalk`)**：SHA-256: `2ed77be505cd246ca41bba218d8a5c59ae6049eff2c3b72ca91433ad4fe3b103`；SHA-256: `54f2aa690954ddfcd72e0915147378dd9a7228954b05c54da3605611b2d5a55e`
