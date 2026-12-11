# [sample] Android 商业间谍软件 Hawkshaw 伪装 AppleProtect：无障碍死循环逼权与七连监控授权链案

* **攻击类型**：高危权限诱导 · 跨平台品牌冒充、内置凭据登录门槛、`onActivityResult` 无障碍死循环逼权、获权瞬时自动退栈、七项高危权限级联及受限设置四步教唆（Hawkshaw）
* **活跃时间与地区**：2021 年样本（MalRadar 2014–2021 样本池，对应 Check Point Research 2021 年披露的 Hawkshaw 商业间谍软件家族）；具体地理受害地区原文未披露；单包实测体积 6,181,995 字节（含 2 个未加壳 DEX 共 10,259,592 字节）
* **涉事软件与样本**：伪装应用与无障碍服务名 `AppleProtect`（跨平台冒用苹果安全防护品牌），包内同时残留 `se.joscarsson.privify`（Privify 照片保险箱）与 `me.hawkshaw`（远控框架）两套工程命名；包名 `se.spitfire.appleprotect.it`（`targetSdk=21`）；签名证书主体 `Common Name: Android Debug, Organization: Android, Country: US`；恶意家族 `Hawkshaw`；核心组件 `me.hawkshaw.HawkshawMainActivity`、`me.hawkshaw.tasks.Accessibility`、`me.hawkshaw.ui.TransparentActivity`、`CallRecorder`、`CameraRecorder`、`LocationMonitor`、`ScreenRecord`；Manifest 声明 35–42 项权限，含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`MediaProjection`、`SYSTEM_ALERT_WINDOW`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`REQUEST_INSTALL_PACKAGES`、`CALL_PHONE`、`CAMERA`、`PROCESS_OUTGOING_CALLS`、`READ_CONTACTS`、`READ_SMS`、`SEND_SMS`、`RECORD_AUDIO`；APK 实体 SHA-256 `4e0bcfc83f8a2714acbf1725262827ec17f61c5826cd5cf0837d1642fdc5b25e`；本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hawkshaw_4e0bcfc83f8a2714.apk`（另归档于 `无障碍权限诱导攻击/datasets/android/样本库/恶意样本/hawkshaw__4e0bcfc83f.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装 AppleProtect 与隐藏凭据登录门槛

* **行为序列与强迫交互**：
  1. 应用以 `AppleProtect` 为桌面与品牌伪装，冷启动系统权限复核页即批量申请文件与媒体、位置、短信、联系人、通话记录、麦克风、相机与电话共 8 项高危权限。
  2. `me.hawkshaw.HawkshawMainActivity#onCreate()` 在检测到 `FORCE_OPEN_PERMISSIONS` 额外参数为真或 `Companion.isPermissionsGiven()` 为假时，直接调用 `LoginUtils.initLogin()` 进入登录/口令表单（`activity_main_lib` 布局），实测运行界面显示蓝白挂锁图标、旧版 Android 兼容提示弹窗以及 `Choose passphrase` / `Repeat passphrase` 输入框。
  3. 实际登录账号密码已预先硬编码于 `AndroidManifest.xml` 元数据 `EMAIL`（`kioxZ6swXB14xxplXF1JXIGr5zK0Igqf`）与 `PASSWORD`（`5rAJl+VWaf0YH2EIjOtwMQ==`），不经过任何真实业务功能页，只要登录回调 `HawkshawMainActivity$onCreate$1#invoke(boolean z)` 返回真，便立即触发无障碍授权拦截。
* **真实诱骗原话 / 界面文案**：

> **【登录与口令界面文案（`res/values/strings.xml` / 实机界面）】**
> * `"Login"` / `"Password"` / `"OK"`（直译：「登录」/「密码」/「确定」——`strings.xml` 键 `login`、`pass`、`ok`）
> * `"Choose passphrase"` / `"Repeat passphrase"`（直译：「选择口令」/「重复口令」——实机 `PassphraseActivity` 表单占位提示）

![阶段 1 实景（本机实拍）：AppleProtect（Hawkshaw）真机 UTG 序列，依次展示携带苹果标识的系统 8 项高危权限复核页、旧版 Android 兼容警告弹窗、挂锁图标口令设置页（Choose passphrase / Repeat passphrase）及静态探针记录的启用无障碍回调与秘密拨号接收器路径](../../../../assets/samples/android/4e0bcfc83f8a_utg_storyboard.png)

#### 阶段 2：不可取消弹窗与 `onActivityResult` 无障碍死循环逼权

* **行为序列与强迫交互**：
  1. 登录成功后，`HawkshawMainActivity#a(this, 0, 1, null)` 立即弹出 `setCancelable(false)` 的原生 `AlertDialog`（返回键与点击弹窗外部均无法关闭），标题为 `Enable Accessibility Settings`，要求用户去系统设置找到 `AppleProtect` 并开启无障碍。
  2. 点击 `OK`（`HawkshawMainActivity$enableAccessibility$1#onClick`）调用 `startActivityForResult(new Intent("android.settings.ACCESSIBILITY_SETTINGS"), reqCode)` 打开系统无障碍列表；列表中服务名称伪装为 `AppleProtect`，说明文字将全局读屏权包装为设备安全保护（配置声明 `canRetrieveWindowContent=true`、全局通配监听且未限定 `packageNames`）。
  3. 弹窗虽提供 `Cancel` 按钮（`enableAccessibility$2`），但点击后仅回传 `resultCode=0`。无论用户点 `Cancel` 还是在系统无障碍页未开开关直接返回，均触发 `HawkshawMainActivity#onActivityResult(requestCode=0)`，经 `b()` 遍历 `getEnabledAccessibilityServiceList(-1)` 未匹配 `se.spitfire.appleprotect.it/me.hawkshaw.tasks.Accessibility` 时，无条件再次调用 `a(this, 0, 1, null)` 重弹同一弹窗，形成无退出死循环。
* **真实诱骗原话 / 界面文案**：

> **【无障碍诱导弹窗与系统列表伪装描述（`res/values/strings.xml` / `res/xml/accessibility_service_config.xml`）】**
> * `"Enable Accessibility Settings"`（直译：「启用无障碍设置」——`key=enable_accessibility_header`）
> * `"Locate app AppleProtect and enable accessibility."`（直译：「在设置中找到应用 AppleProtect 并开启无障碍。」——`key=enable_accessibility_message`，模板 `"Locate app %1$s and enable accessibility."` 填入 `AppleProtect`）
> * `"OK"` / `"Cancel"`（直译：「确定」/「取消」——弹窗按钮）
> * `"Accessibility helps us to secure your device"`（直译：「无障碍功能帮助我们保护您的设备安全」——`key=accessibility_service_description`）

#### 阶段 3：获权瞬时自动退栈与六连高危权限级联索取

* **行为序列与强迫交互**：
  1. 一旦用户在系统无障碍页开启 `AppleProtect` 服务，系统回调 `me.hawkshaw.tasks.Accessibility#onServiceConnected()`：当 `this.a` 为真时，代码立即执行 `performGlobalAction(1)`（即 `GLOBAL_ACTION_BACK`），并配合 `new Handler().postDelayed(..., 300L)` 在 300 毫秒内自动把刚开启服务的系统无障碍页退栈，掩盖授权过程并回落至主引导链。
  2. 随后 `HawkshawMainActivity#onActivityResult()` 以 `requestCode` 递增（`case 1` 至 `case 7`）递归串行推进，在无障碍之上再连环索取 6 项系统级高危权限（共 7 项核心权限链）：
     - `case 1`：请求电池优化白名单（`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`）。
     - `case 2`：请求屏幕录制（`MediaProjectionManager.createScreenCaptureIntent`，经空白 `me.hawkshaw.ui.TransparentActivity` 透传），并以提示文案教唆用户勾选系统警告中的“不再显示”。
     - `case 3`：弹出内联硬编码 `setCancelable(false)` 对话框，编造“提升用户体验并促进学习进度”的无关话术诱骗开启通知监听。
     - `case 4`：请求激活设备管理器（`ADD_DEVICE_ADMIN`），声称点击激活即可保护应用，实质用于持久化抗卸载。
     - `case 5`：针对小米设备定向拉起 `com.miui.securitycenter` 的 `PermissionsEditorActivity` 放行自启动与后台权限。
     - `case 6`：跳转悬浮窗权限（`MANAGE_OVERLAY_PERMISSION`）。
* **真实诱骗原话 / 界面文案**：

> **【录屏、通知监听与设备管理器诱导文案（`res/values/strings.xml` / `HawkshawMainActivity.onActivityResult`）】**
> * `"Please select **don't show again** ! ! !"`（直译：「请勾选“不再显示”！！！」——`key=media_projection_message` 录屏授权前置提示）
> * `"Enable Read Notifications"`（直译：「启用读取通知」——`case 3` 通知监听弹窗标题）
> * `"Locate AppleProtect in settings and enable it.\nPush notifications give you a better user experience and promote your learning progress. You can change this at any time in App-Settings"`（直译：「在设置中找到 AppleProtect 并开启它。推送通知能带来更好的使用体验并促进你的学习进度，你随时可在应用设置中更改」——`case 3` 内联硬编码正文）
> * `"Click on Activate button to secure your application."`（直译：「点击激活按钮以保护你的应用。」——`key=device_admin_explanation`）

#### 阶段 4：受限设置四步拆盾教唆与全量商业间谍监视

* **行为序列与强迫交互**：
  1. 在 `onActivityResult` 末环 `case 7`，应用弹出不可取消的 `Additional Permissions` 对话框，通过 `additional_permissions_text` 逐条指导用户完成 4 项拆盾与隐匿操作：开启自启动、允许“其他权限”中显示弹窗、关闭任何电池省电限制、关闭通知。点击 `OK`（`HawkshawMainActivity$openAppSettings$1`）直接跳转至 `android.settings.APPLICATION_DETAILS_SETTINGS` 应用详情页（同时对应 Android 13+ 放开“受限设置”及国产 ROM 后台管控的操作入口）。
  2. 全部步骤完成后，`default` 分支写入 `IS_PERMISSIONS_GIVEN=true` 并调用 `finish()`。此后应用在后台驻留运行 `CallRecorder`、`CameraRecorder`、`LocationMonitor`、`ScreenRecord` 与无障碍全局事件监听，实施通话录音、拍照录像、定位跟踪、屏幕录制、短信及通讯录读取等商业间谍监视，并具备借由全局返回动作阻止用户撤权的能力。
* **真实诱骗原话 / 界面文案**：

> **【受限设置与系统管控四步拆盾教学文案（`res/values/strings.xml` `additional_permissions_text`）】**
> * `"Additional Permissions"`（直译：「附加权限」——`case 7` 弹窗标题）
> * `"Please take a look at settings and provide extra permissions if needed.\n 1. Enable AutoStart.\n 2. Allow display pop-up window from \"Other Permissions\".\n 3. Disable any battery saver for the app.\n 4. Disable Notifications."`（直译：「请查看设置并按需提供额外权限。1. 开启自启动。2. 允许“其他权限”中显示弹窗。3. 关闭该应用的任何电池省电策略。4. 关闭通知。」）

---

### 真实样本静态逆向与代码对抗特征

* **二进制与组件静态可见性**：APK 实测 6,181,995 字节，含 2 个未加壳 DEX（共 10,259,592 字节），无商用加壳特征；全条授权诱导链路与 `GLOBAL_ACTION_BACK` 均在 DEX1 明文可见（未展开分析的 `me.hawkshaw.tasks.Accessibility.a(AccessibilityEvent)` 具体窃密指令解析与远端 C2 协议属静态外延部分）。
* **工程混杂与权限过载**：Manifest 声明 35–42 项权限，明文命中 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`MediaProjection`、`READ_CONTACTS`、`READ_SMS`、`REQUEST_INSTALL_PACKAGES`；包内同时存在 `se.spitfire.appleprotect.it`（外层包名）、`se.joscarsson.privify`（Privify 照片保险箱遗留）与 `me.hawkshaw`（远控框架）三套冲突命名空间，而对无障碍引导实测完全使用原生 `AlertDialog` 与系统页（包内未见本地 HTML/WebView 引导页，DEX 中亦无 `TYPE_APPLICATION_OVERLAY` 与 `SYSTEM_ALERT_WINDOW` 遮罩调用点）。
* **关键代码与资源锚点**：
  * 登录与权限串联：`me.hawkshaw.HawkshawMainActivity.onCreate` / `.a(HawkshawMainActivity,int,int,Object)` / `.onActivityResult` / `.b()`
  * 无障碍跳转与详情页放行：`me.hawkshaw.HawkshawMainActivity$enableAccessibility$1.onClick`、`HawkshawMainActivity$openAppSettings$1`
  * 获权即刻退栈：`me.hawkshaw.tasks.Accessibility.onServiceConnected`
  * 资源文件：`res/values/strings.xml`、`res/xml/accessibility_service_config.xml`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Going Rogue: A Mastermind Behind Android Malware Returns With a New RAT](https://research.checkpoint.com/2021/going-rogue-a-mastermind-behind-android-malware-returns-with-a-new-rat/)
* **真实下载样本**：
  * 样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hawkshaw_4e0bcfc83f8a2714.apk`
  * 本地样本、UTG 与审计归档：[hawkshaw__4e0bcfc83f.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/hawkshaw__4e0bcfc83f.apk) · [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/hawkshaw__4e0bcfc83f/静态审计报告.md)
  * SHA-256：`4e0bcfc83f8a2714acbf1725262827ec17f61c5826cd5cf0837d1642fdc5b25e`
