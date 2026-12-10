# [sample] Android Anubis 银行木马借 Uber App 外壳伪造 Google Start Protect 并以 700ms 死循环逼授无障碍权限实样

* **攻击类型**：移动银行木马（Mobile Banking Trojan）· 同形品牌仿冒（`Google Start Protect` 仿冒 `Google Play Protect`）、700ms 不可逃逸重跳循环逼授 Android 无障碍权限、主动压制 Google Play Protect 及键盘记录/WebView 覆盖窃密
* **活跃时间与地区**：2019 年捕获归档（Zimperium 披露同源未知移动恶意软件活动；内置 `[en]`、`[zh]`、`[ru]`、`[pt]` 等 100 余语种 Toast 提示表，面向跨语区投放）；原文未披露本单包具体感染量或涉案金额
* **涉事软件与样本**：伪装应用桌面显示名 `Uber App`（无障碍列表伪装服务名 `Google Start Protect`；体积 `185,684` 字节；`targetSdk=27`、`minSdk=15`）；包名 `cihomy.iatfxismdobcaqqg.yikltdmmxgizz`；恶意家族 `Anubis`；签名证书 `Common Name: ryrl, Organization: lbfvx, Country: US`；C2 配置与日志端点 `/private/settings.php`、`/private/datakeylogger.php` 及远端配置 URL `https://9pjlin9ilj,9iulj9piloj.com`；AndroidManifest 声明 24 项权限（核心运行态声明含 19 项关键能力：`BIND_ACCESSIBILITY_SERVICE`、`CALL_PHONE`、`PACKAGE_USAGE_STATS`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`RECORD_AUDIO`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW`、`MediaProjection`、设备管理器 `API.a.c`）；SHA-256 `88eb93c07cfbf33ae0535f4500c43fa0ec58375ba7b6329283c71e47ecc555b3`；本地样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Anubis_88eb93c07cfbf33a.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动自我隐藏与后台定时链激活

* **行为序列与强迫交互**：
  1. 样本以 `Uber App` 作为桌面外壳诱骗安装；用户点击桌面图标冷启动 `MainActivity`（加载仅含全屏 `<WebView android:id="@id/webView" fill_parent/>` 的 `activity_main.xml`，仅在配置 `b.n=true` 时加载 `b.o` 远端 URL）。
  2. `MainActivity.onCreate()` 随即调用 `setComponentEnabledSetting(MainActivity, 2, 1)` 自禁用桌面组件并执行 `finish()`，使桌面图标瞬间消失、不留近期任务痕迹（所有辅助 Activity 均设 `excludeFromRecents=true` 与透明主题 `Theme.Translucent.NoTitleBar`）。
  3. 同时通过 `c.a(this, "startAlarm", ...)` 设置默认间隔 `10000ms` 的定时任务，并结合 `BOOT_COMPLETED`、`USER_PRESENT`、`SCREEN_ON` 广播转入后台 `StartWhileGlobal` 与 `ReceiverAlarm` / `Jobi` 持续驱动链。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（`MainActivity` 冷启动无本地可见说明文字）。

#### 阶段 2：空白壳页直跳系统无障碍与 700ms 不可逃逸循环逼授

* **行为序列与强迫交互**：
  1. 后台 `StartWhileRequest.onHandleIntent` 监测到设备未锁屏且本地 `startRequest` 不含 `Access=1` 标志时，直接拉起 `ActivityAccessibility`——其布局 `res/layout/activity_accessibility.xml` 为零子控件的纯空白 `<RelativeLayout android:id="@id/activity_go_adm"/>`，不含任何说明文字、图标、标题栏或跳过/取消按钮。
  2. `ActivityAccessibility.onCreate()` 唯一动作即执行 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))` 将用户送往系统无障碍服务列表页。
  3. 与此同时，样本首次拉起引导时启动 `ServiceToast`，调用 `setGravity(16, 0, 0)` 在系统设置页正中央叠加不可交互的 Toast 引导文案，利用系统列表内与官方 `Google Play Protect` 仅一词之差的服务名 `Google Start Protect` 误导用户点击开启。
  4. 若用户点击返回键或回到桌面拒权退出，`StartWhileRequest.onHandleIntent` 在 `TimeUnit.MILLISECONDS.sleep(700)` 到期后无条件再次以 `FLAG_ACTIVITY_NEW_TASK | FLAG_ACTIVITY_CLEAR_TOP` 压栈 `ActivityAccessibility` 重跳系统无障碍设置页（循环计数 `r13.d` 超过 25 后重置为 `-1` 无限续跑），形成每 700ms 一次的不可逃逸强制循环，直至 `Access=1` 达成。
* **真实诱骗原话 / 界面文案**：

> **【居中 Toast 引导文案（`ServiceToast.onStartCommand` / `b.h`–`b.i` 多语言数组）】**
> * `"Enable access for 'Google Start Protect'"`（中文直译：为“Google Start Protect”启用访问权限；同包内置中文「使访问 'Google Start Protect'」、俄文 `"Включите доступ для"` 等 100 余语种表，按系统语言动态匹配）
> * `"activate"`（中文直译：激活）
>
> **【系统无障碍列表伪装服务名（`AndroidManifest.xml`）】**
> * `"Google Start Protect"`（`serviceconfig.xml` 未声明 `android:description`，列表中不展示任何用途说明）

![阶段 2 实景（本样本实拍截图）：深色主题 Android Accessibility“DOWNLOADED APPS”列表中显示冒用 Google 品牌名一词替换的“Google Start Protect”（Off，配 Uber 风格图标）](../../../../assets/samples/android/88eb93c07cfb_emu_step1.png)

#### 阶段 3：电池白名单常驻、防卸载拦截与压制 Google Play Protect

* **行为序列与强迫交互**：
  1. 一旦用户开启无障碍服务使 `Access=1` 生效，`StartWhileRequest` 在 `SDK >= 23` 且未忽略电池优化时立即跳转 `android.settings.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 申请加入电池不优化白名单（`ReceiverAlarm#a` 亦重复该跳转）。
  2. `ServiceAccessibility.onServiceConnected()` 将无障碍监听全量扩容（`eventTypes=-1`、`flags=1`、`canRetrieveWindowContent=true`）。当监测到用户试图卸载样本或重新开启系统防护时，`ServiceAccessibility.a()` 先发 `Intent.ACTION_MAIN + CATEGORY_HOME` 退回桌面，再压栈 `ActivityAlert2`（携带 `extra="blockDelete"` / `"deleteApp"`）并跳转 `APPLICATION_DETAILS_SETTINGS` 阻断卸载；`ReceiverBoot` 同步监听 `PACKAGE_REMOVED`，另有 `API.a.c` `DeviceAdminReceiver` 强化卸载阻力。
  3. 当锁屏且 `foregroundwhile=true` 时，`StartWhileGlobal` 弹出假更新提示；当 C2 `/private/settings.php` 置位 `play_protect` 开关时，样本拉起 `ActivityPlayProtect` 不可取消弹窗（`setCancelable(false)`，仅设单一 `setNegativeButton`），诱导用户跳转 `com.google.android.gms.security.settings.VerifyAppsSettingsActivity` 关闭系统 Google Play Protect。
* **真实诱骗原话 / 界面文案**：

> **【假系统更新与压制 Play Protect 弹窗文案（`ActivityPlayProtect` / `StartWhileGlobal`）】**
> * 弹窗标题：`"Google Play Protect"`（正文 `textPlayProtect` 与唯一按钮 `buttonPlayProtect` 由 C2 `/private/settings.php` 下发）
> * 锁屏假更新提示：`"Update Google Play Service"`（中文直译：更新 Google Play 服务）

#### 阶段 4：全量键盘记录与网银 WebView 覆盖层窃密

* **行为序列与强迫交互**：
  1. 获得全量无障碍监听权限后，`ServiceAccessibility.onAccessibilityEvent` 对 `KEY1`、`KEY2`、`KEY3` 实施持续按键与界面输入捕获，并将日志 POST 回传至 C2 接口 `/private/datakeylogger.php`（同时记录如 `"Request to disable <Google Play Protect>!"`、`"Trying to enable <Google Play Protect>!"` 等安全状态日志）。
  2. 结合 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`CALL_PHONE`、`RECORD_AUDIO`、`MediaProjection` 等高危能力与全屏 WebView 覆盖层，在用户登录网银及金融应用时截取账号密码、银行卡信息与短信 OTP 验证码。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体覆盖层话术。

![阶段 4 实景（同行为序列真机实拍参照）：侦测目标应用切前台后压栈的通用 WebView 登录覆盖层（示例如 Chameleon 同序列样本中渲染“Hey, Login Now”“Employee ID”“Next”与“Forgot password?”表单）](../../../../assets/samples/android/b8ea74902684_utg_storyboard.png)

![阶段 4 实景（同行为序列包内提取参照）：移动网银覆盖层二阶段银行卡号核验表单（白底网页显示“Enter card details”、卡组织图标、“Card number”输入框与蓝色“Continue”按钮）](../../../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **未加壳明文 DEX 结构**：经本地二进制取证校验，该 APK 未加壳、无 VMP 或本地加密载荷，包含 1 个明文 `classes.dex`（`267,756` 字节）；仅 `ActivityPlayProtect` 的正文 `textPlayProtect` 与按钮 `buttonPlayProtect` 由 C2 `/private/settings.php` 远端下发，整条无障碍引导与抗卸载链均完全静态可见。
* **同形品牌仿冒与 Manifest 隐藏技巧**：
  * 桌面应用名为 `Uber App`，而无障碍服务 `cihomy.iatfxismdobcaqqg.yikltdmmxgizz.ServiceAccessibility` 的 `android:label` 设为 `Google Start Protect`（仅将官方 `Play` 替换为 `Start`）。
  * `res/xml/serviceconfig.xml` 未声明 `android:description`，且 `settingsActivity` 指向非本应用且不存在的 `com.example.root.myapplication.MainActivity`。
  * 除 `MainActivity` 外其余 Activity 的 `android:label` 均为空串、图标统一为 `@drawable/im`、声明 `excludeFromRecents=true` 并采用 `Theme.Translucent.NoTitleBar`。
* **核心代码锚点**：
  * `cihomy.iatfxismdobcaqqg.yikltdmmxgizz.Activity.MainActivity#onCreate`：启动后立即调用 `setComponentEnabledSetting(MainActivity, 2, 1)` 禁用自身桌面入口并 `finish()`，调用 `c.a(this, "startAlarm", ...)` 拉起后台定时链。
  * `cihomy.iatfxismdobcaqqg.yikltdmmxgizz.Activity.ActivityAccessibility#onCreate`：加载无子控件的 `res/layout/activity_accessibility.xml`，直接执行 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))`。
  * `cihomy.iatfxismdobcaqqg.yikltdmmxgizz.ServiceToast#onStartCommand`：以 `setGravity(16, 0, 0)` 屏幕居中弹出 Toast，文案由 `c.b(Context, String, String)` 从 `b.h`–`b.m` 静态多语言数组按 `Locale.getDefault().getLanguage()` 选取并写入 `SharedPreferences`（`StringActivate` / `StringAccessibility` / `StringPermis` / `StringYes`）。
  * `cihomy.iatfxismdobcaqqg.yikltdmmxgizz.StartWhileRequest#onHandleIntent`：核心 `TimeUnit.MILLISECONDS.sleep(700)` + `r13.d > 25` 归 `-1` 的 700ms 无限重跳循环，以及达成 `Access=1` 后跳转 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`。
  * `cihomy.iatfxismdobcaqqg.yikltdmmxgizz.Activity.ActivityPlayProtect#onCreate` 与 `ActivityPlayProtect$1#onClick`：构建 `setCancelable(false)` 对话框并调用 `setClassName("com.google.android.gms", "com.google.android.gms.security.settings.VerifyAppsSettingsActivity")` 诱导关闭 Play Protect。
  * `cihomy.iatfxismdobcaqqg.yikltdmmxgizz.ServiceAccessibility#onServiceConnected` / `#onAccessibilityEvent` / `#a()`：全量无障碍扩容、按键日志 POST `/private/datakeylogger.php` 及先发 HOME 再压栈 `ActivityAlert2(extra="blockDelete")` 阻断卸载。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [How Zimperium's z9 Detected Unknown Mobile Malware Overlooked by the AV Industry (Zimperium)](https://blog.zimperium.com/how-zimperiums-z9-detected-unknown-mobile-malware-overlooked-by-the-av-industry/)
* **真实下载样本**：
  * 完整 SHA-256：`88eb93c07cfbf33ae0535f4500c43fa0ec58375ba7b6329283c71e47ecc555b3`
  * 本地 `样本总库_All_Samples` 路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Anubis_88eb93c07cfbf33a.apk`（另一持久化实样路径：`无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Anubis__88eb93c07c.apk`）
