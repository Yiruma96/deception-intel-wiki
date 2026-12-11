# [事件] TOASTAMIGO伪装应用锁借全屏半透明遮罩与GIF动图覆盖设置页诱导无障碍劫持国产启动器

* **攻击类型**：Android 高危权限诱导 / Toast 悬浮覆盖（Toast Overlay）与全屏半透明 GIF 遮罩压栈引导、无障碍静默安装推广及防卸载对抗
* **活跃时间与地区**：2017 年（趋势科技 Trend Micro 披露 Toast Overlay 攻击链研究；MalRadar 实样年份均标注为 `2017`）；波及国内及全球 Android 用户，其无障碍监听配置及 JSON 任务表针对国内主流 OEM 定制系统与启动器（小米 MIUI、vivo、OPPO、魅族、三星）以及 Google Play / 系统安装器实施定向覆盖与分流适配（多份实样关联广州有米 `O=Youmi, L=Guangzhou, C=CN` 签名证书链）。（原始公开报告未披露具体总感染量与涉案金额）
* **涉事软件与样本**：
  * **实样 1（Smart AppLocker 明文全链双证样本）**：桌面名与无障碍列表回退名 `Smart AppLocker`，包名 `com.agomi.applocker`（2017 年，`targetSdk 22`，6,969,952 字节 DEX），无障碍服务类 `com.goami.applocker.AppLocker.MyAccessibilityServiceTmp`（继承捆绑省电框架基类 `com.luna.powersaver.gp.service.a`）；定向监听包名：`com.miui.home`、`com.bbk.launcher2`、`com.oppo.launcher`、`com.sec.android.app.launcher`、`com.umiplus.screenlock`、`com.android.vending`、`com.android.settings`、`com.android.packageinstaller`、`com.google.android.packageinstaller`；高危权限与能力：`BIND_ACCESSIBILITY_SERVICE`、`canRetrieveWindowContent=true`、`canRequestFilterKeyEvents=true`、`SYSTEM_ALERT_WINDOW`、`PACKAGE_USAGE_STATS`、`WRITE_SETTINGS`、`CAMERA`；SHA-256：`79b0f540de2b82075f42725e8ba8ccfc2748ff6f7826bff7920ce18904d14983` · 本地总库路径：[TOASTAMIGO_79b0f540de2b8207.apk](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/TOASTAMIGO_79b0f540de2b8207.apk)
  * **实样 2（Smart AppLocker / `com.luna.powersaver` 框架样本）**：包名 `com.agomi.applocker`（2017 年，8,057,434 字节），显示名 `Smart AppLocker`（内部标签 `Appz Lock Preference`）；高危权限：`BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`PACKAGE_USAGE_STATS`、`WRITE_SETTINGS`；SHA-256：`5236d23c1c97fbf88f6aea34a2eaceaed085224d65d2322e94a8f5bc0a8002e9` · 本地总库路径：[TOASTAMIGO_5236d23c1c97fbf8.apk](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/TOASTAMIGO_5236d23c1c97fbf8.apk)
  * **实样 3（Smart AppLocker `canRequestFilterKeyEvents` 变体）**：包名 `com.goami.applocker`（2017 年，9,822,963 字节），显示名 `Smart AppLocker`，服务描述弱化为 `App Locker` 锁应用；高危权限：`BIND_ACCESSIBILITY_SERVICE`、`canRequestFilterKeyEvents=true`、`SYSTEM_ALERT_WINDOW`、`PACKAGE_USAGE_STATS`、`WRITE_SETTINGS`；SHA-256：`97272fffe08226996d1ccffc7bc6d6e77125117dc5244504790de5c161bba4ee` · 本地总库路径：[TOASTAMIGO_97272fffe0822699.apk](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/TOASTAMIGO_97272fffe0822699.apk)
  * **实样 4（Migo AppLocker 免悬浮窗权限 Toast 遮罩早期样本）**：包名 `com.luna.applocker.gp`（2017 年，`targetSdk 24`，DEX 2,015,444 字节），签名证书 `CN=Migo, OU=Amigo, O=Youmi, L=Guangzhou, ST=GuangDong, C=CN`，服务类 `com.luna.applocker.gp.AppLocker.Service.MyAccessibilityService`；远端接口：`http://amigo.ws/get/`；高危权限：`BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`；SHA-256：`ec5c0f12884158b179a5592002c8e9c10f17035afb27c1f66e53fca8b983e2c0` · 本地总库路径：[TOASTAMIGO_ec5c0f12884158b1.apk](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/TOASTAMIGO_ec5c0f12884158b1.apk)
  * **实样 5（Smart AppLocker 360 加固 + ROM 分流 JSON 任务表进阶样本）**：包名 `com.agomi.applocker`（2017 年，`targetSdk 24`），签名证书 `CN=Migo, OU=Amigo, O=Youmi, L=Guangzhou, ST=GuangDong, C=CN`，采用 360 加固壳（`com.stub.StubApp` / `assets/libjiagu*.so` / `assets/slogan.gpt`）与明文 76KB 配置表 `assets/conf/set1.conf`；SHA-256：`2366a679bfb69522f37cfe92507e1b028e10b84d4e784568b14211941b5236d5` · 本地总库路径：[TOASTAMIGO_2366a679bfb69522.apk](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/TOASTAMIGO_2366a679bfb69522.apk)
  * **实样 6（Smart AppLocker `com.goami.applocker` 360 加固对照样本）**：包名 `com.goami.applocker`（2017 年，`targetSdk 24`），`com.qihoo.util.StubApp1555239919` + 7.0MB `assets/slogan.gpt`；SHA-256：`1ecdaa38b5bb203cc7684b4bb74f46a4433b778c58d0e7d581e10164f9b71298` · 本地总库路径：[TOASTAMIGO_1ecdaa38b5bb203c.apk](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/TOASTAMIGO_1ecdaa38b5bb203c.apk)

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：应用锁合法外衣、常驻通知锚定与 800ms 延时自检

* **行为序列与强迫交互**：
  1. **工具外衣与既成事实锚定**：恶意软件以 `Smart AppLocker` 或 `Migo AppLocker` 等“智能应用锁”实用工具名义进入应用商店及第三方分发渠道。
  2. **Migo AppLocker（`ec5c0f12`）首启流程**：首次启动先进入 `SetPasswordActivity` 引导用户设定数字 PIN 解锁密码（`Set password`），完成密码配置并加载应用列表后，若检测无障碍未开启，立即启动 `DetectorService` 前台服务并弹出 `Attention` 引导框。
  3. **Smart AppLocker（`79b0f540` / `5236d23c` / `97272fff`）延时自检与状态错觉**：冷启动 `ApplicationListActivity` 时先渲染看似正常的应用加锁列表页，同时在顶部通知栏常驻 `AppLocker / 服务运行中` 通知横幅，制造应用锁已开始运转的错觉；在 `onResume()` 中刻意通过 `k.a(new ApplicationListActivity$2(this), 800L)` 延迟 **800ms** 再调用 `g()` 检查 `getEnabledAccessibilityServiceList(-1)` 中是否包含自身无障碍服务。
* **真实诱骗原话 / 界面文案**：

> **【主界面状态与常驻通知文案】**
> * `"Set password"`（设置密码 — `Migo AppLocker` 首启数字锁设置页）
> * `"Please wait"` / `"Gathering application..."`（请稍候 / 正在收集应用… — `Migo AppLocker` 加载提示）
> * `"AppLocker"` / `"服务运行中"`（`Smart AppLocker` 顶部常驻通知栏横幅）
> * `"Applocker Server"` / `"Service is Running"`（Applocker 服务 / 服务正在运行 — `2366a679` 首页开关与状态文本）

![阶段 1 实景（本机实拍）：Migo AppLocker（ec5c0f12）首启进入 SetPasswordActivity 数字 PIN 设置页建立“合法应用锁”心理预期](../../../../assets/samples/android/ec5c0f128841_utg_storyboard.png)

#### 阶段 2：「高于 Android 4.0.3」伪兼容借口与 Android 5.0+ 不可取消弹窗

* **行为序列与强迫交互**：
  1. 自检确认无障碍尚未开启后，`ApplicationListActivity.f()` 立刻弹出自定义对话框 `com.goami.applocker.AppLocker.a.b`（标题 `Attention`），在代码中显式写入 `setCancelable(Build.VERSION.SDK_INT < 20)`，使其在所有 Android 5.0 及以上机型中强制锁死物理返回键与外部点击关闭。
  2. 对话框正文利用普通用户对 Android 权限演变的不了解，编造「本设备版本高于 Android 4.0.3，因此必须前往无障碍设置开启 App Locker 才能正常锁应用」的伪专业系统兼容借口，底部设置 `Cancel` 与 `Confirm`（在 `Migo AppLocker` 中点击 `Cancel` 并非降级使用，而是直接调用 `finish()` 强制退出应用）。
* **真实诱骗原话 / 界面文案**：

> **【Attention 伪兼容借口弹窗（`strings.xml: alp_42447968_cmd_Attention / alp_42447968_cmd_android_m_above`）】**
> * 标题：`"Attention"`（注意）
> * 正文：`"This device version is above Android 4.0.3 .Please Go Setting->AccessibilityService->App Locker and Open it."`（本设备版本高于 Android 4.0.3。请进入 设置->无障碍服务->App Locker 并将其打开。）
> * 按钮：`"Cancel"` / `"Confirm"`（取消 / 确认）

![阶段 2 实景（本机实拍）：TOASTAMIGO（79b0f540）冷启动后在应用锁列表页上方弹出蓝底不可取消 Attention 弹窗，以设备高于 Android 4.0.3 为由强迫跳转设置页](../../../../assets/samples/android/79b0f540de2b_raw_frame.png)

![阶段 2 实景（本机实拍）：TOASTAMIGO 变体（5236d23c）复现同一蓝底不可取消 Attention 引导弹窗，顶部状态栏同步常驻服务运行锁图标](../../../../assets/samples/android/5236d23c1c97_raw_frame.png)

#### 阶段 3：跳设置瞬间压栈 `#aa000000` 全屏遮罩与循环 GIF 录屏教学

* **行为序列与强迫交互**：
  1. 受害者点击 `Confirm` 后，回调 `ApplicationListActivity$4.a()` 调用 `e()` 执行 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))` 跳入系统无障碍列表页。
  2. **就在同一方法体跳转的瞬间**：
     * `Smart AppLocker` 系列（`79b0f540`、`5236d23c`、`97272fff`、`2366a679`）立刻调用 `WindowManager.addView()` 向系统设置页上方压栈一层 `TYPE_SYSTEM_ALERT(2005)` 全屏宽高（`-1×-1`、`flags=526208`）半透明黑色遮罩 `res/layout/hint_set_accessibility.xml`（背景 `#aa000000`），内嵌 `GifImageView` 以 `1000ms` 节拍循环播放 **298KB 录屏动图 `pic_accessibility_guide.gif`** 逐帧演示如何寻找条目并拨开无障碍开关，底部仅置一个 `"Get It"` 按钮（除 `Get It` 外全部引导步骤均封装于纯图像 GIF 中，文本控件树不可见）。
     * `Migo AppLocker`（`ec5c0f12`）则巧妙利用 Android 7.0（`SDK 24`）以前系统 Toast 无需 `SYSTEM_ALERT_WINDOW` 权限的特性，在跳转同时弹出全屏 `#aa000000` 自定义 `Toast` 遮罩，叠加白色引导文案 `"Find out Migo Applocker and open its accessibility switch."`。
  3. 遮罩关闭后呈现的系统无障碍列表条目名为 `Smart AppLocker`（与弹窗提示用户寻找的 `"App Locker"` 不一致），其服务详情页描述刻意弱化为仅允许轻松锁应用，完全隐瞒了全窗口内容读取与按键过滤能力。
* **真实诱骗原话 / 界面文案**：

> **【全屏半透明遮罩层与系统无障碍详情页文案】**
> * `"Get It"`（知道了 / 开始 — `79b0f540`、`2366a679` `#aa000000` 全屏 GIF 遮罩底部唯一按钮）
> * `"Find out Migo Applocker and open its accessibility switch."`（找到 Migo Applocker 并打开它的无障碍开关。 — `ec5c0f12` `#aa000000` 全屏 Toast 遮罩提示语）
> * `"The service for the purpose of Android 4.0.3 and above to lock apps easily."`（本服务用于在 Android 4.0.3 及以上系统中轻松锁定应用。 — `79b0f540`、`5236d23c`、`97272fff`、`2366a679`、`1ecdaa38` 无障碍详情页说明；`ec5c0f12` 中拼写为 `"thr purpose"`）

![阶段 3 实景（本机实拍）：TOASTAMIGO（79b0f540）从 Attention 引导页跳转系统无障碍列表与 Smart AppLocker 详情页、触发完全控制授权框并在拒权返回 +2.0s/+10.5s 死循环重弹](../../../../assets/samples/android/79b0f540de2b_utg_storyboard.png)

![阶段 3 实景（本机实拍）：TOASTAMIGO（5236d23c）完整 UTG 流转实景，记录了无障碍列表展示与拒权返回 800ms 后重弹 Attention 对话框的循环施压](../../../../assets/samples/android/5236d23c1c97_utg_storyboard.png)

![阶段 3 实景（本机实拍）：TOASTAMIGO 按键过滤变体（97272fff）弹出白色 Attention 诱导窗、展示弱化描述并触发拒权返回循环重弹](../../../../assets/samples/android/97272fffe082_utg_storyboard.png)

#### 阶段 4：拒权返回 `800ms` 死循环重弹与远端强制更新弹窗

* **行为序列与强迫交互**：
  1. 点击遮罩 `"Get It"` 仅执行 `removeView`，或在系统「允许完全控制设备」警告框点击 `Deny` 返回应用列表后，页面重获焦点触发 `ApplicationListActivity.onResume()`。
  2. 800ms 定时自检 `g()` 再次判定无障碍未开启，立即重弹同一不可取消 `Attention` 弹窗（真机探针在 `+2.0s / +5.5s / +10.5s` 均捕获 `RELAUNCHED_LURE_DIALOG`）。
  3. 在 `Migo AppLocker`（`ec5c0f12`）中，应用还在 `onResume` 请求远端接口 `http://amigo.ws/get/?pakcage=com.luna.applocker.gp&vc=7&cn=0`；若服务端返回 `update==1`，立即弹出 `setCancelable(false)` 的 `"Version Check"` 对话框并仅提供 `"Go to Google Play"` 按钮强制引流更新。
* **真实诱骗原话 / 界面文案**：

> **【拒权重弹 Toast 与远端强制更新弹窗文案】**
> * `"Find Setting->AccessibilityService->App Locker and Open it."`（找到 设置->无障碍服务->App Locker 并将其打开。 — `1ecdaa38`、`2366a679`、`ec5c0f12` 资源键值 `alp_42447968_cmd_android_m_above_toast`）
> * `"Version Check"` / `"Go to Google Play"`（版本检查 / 前往 Google Play — `ec5c0f12` 远端下发不可取消更新框）

#### 阶段 5：获权后自点确认、定向监听国产 OEM 启动器与自动取消防撤权/防卸载

* **行为序列与强迫交互**：
  1. 在进阶样本 `2366a679` 中，包内内置一份 **76KB 明文 JSON 任务表（`assets/conf/set1.conf`）**，按手机 ROM（`normal` / `6.0+` / `7.0+` / `meizu` / `samsung` / `oppo` / `vivo`）动态分流系统设置路径，在 `打开辅助7.0`（`intent_time: 1500ms`）任务中执行 `open_accessibility -> check_package_as_check_close_7.0 -> click_package_as_check -> click_enter_must`，由无障碍服务代为勾选开关并自动点击系统「确定」完成授权。
  2. 获权后，无障碍服务 `MyAccessibilityServiceTmp` 依据配置文件 `res/xml/phone_accessibility.xml` 开启 `typeAllMask` 全事件监听、`canRetrieveWindowContent=true` 与 `canRequestFilterKeyEvents=true`（全键盘/按键拦截过滤），定向盯防 **小米（`com.miui.home`）、vivo（`com.bbk.launcher2`）、OPPO（`com.oppo.launcher`）、三星启动器（`com.sec.android.app.launcher`）、Google Play（`com.android.vending`）、系统设置（`com.android.settings`）及系统安装器（`com.android.packageinstaller`、`com.google.android.packageinstaller`）**，实施静默安装推广、应用打分及拦截按键。
  3. 当用户尝试在系统设置中关闭无障碍或卸载该应用时，`set1.conf` 后台任务 `bgAsprotectDialog`（`辅助防止关掉对话框`）、`bgSettingUninstallDialog`（`设置防止卸载对话框`）及 `桌面防卸载` 会持续监控 `com.android.settings` 与 `com.android.packageinstaller` 的 `android.app.AlertDialog`，通过 `check_dialog_title_is_want -> check_dialog_content_is_want -> click_cancel_enter` **自动点击系统警告弹窗中的「取消」按钮**，同时配置任务阻止安全软件（`停止360security/lbe/cclear`）与开启未知来源安装（`打开未知来源`、`6.0自动安装`）。
* **真实诱骗原话 / 界面文案**：

> **【明文 JSON 任务表 `assets/conf/set1.conf` 内嵌对抗动作标识（`2366a679`）】**
> * `"打开辅助7.0"` / `"打开Tes2辅助"` / `"辅助防止关掉对话框"` / `"设置防止卸载对话框"` / `"桌面防卸载"` / `"打开未知来源"` / `"6.0自动安装"` / `"停止360security"` / `"gp打星星"`（任务表 `task_name` 字段原文）

---

### 真实样本静态逆向与代码对抗特征

* **定向 OEM 启动器与安装器白名单掩护（`res/xml/phone_accessibility.xml`）**：
  * 样本未将该字段留空，而是精准罗列了国产与国际主流桌面及安装器包名以缩小静态审查面，同时暗中启用 `canRequestFilterKeyEvents="true"`：
    ```xml
    <!-- res/xml/phone_accessibility.xml (TOASTAMIGO 79b0f540 / 2366a679 / 1ecdaa38) -->
    <accessibility-service
        android:accessibilityEventTypes="typeAllMask"
        android:accessibilityFeedbackType="feedbackAllMask"
        android:accessibilityFlags="flagDefault|flagIncludeNotImportantViews|flagReportViewIds|flagRequestFilterKeyEvents"
        android:canRequestFilterKeyEvents="true"
        android:canRetrieveWindowContent="true"
        android:description="@string/accessibility_service_description"
        android:packageNames="com.miui.home,com.umiplus.screenlock,com.android.vending,com.android.settings,com.android.packageinstaller,com.google.android.packageinstaller,com.sec.android.app.launcher,com.bbk.launcher2,com.oppo.launcher" />
    ```
* **全屏半透明遮罩与 GIF 教学视图（`res/layout/hint_set_accessibility.xml`）**：
  * `ApplicationListActivity.e()` 在发起 `startActivity(ACTION_ACCESSIBILITY_SETTINGS)` 后立即调用 `WindowManager.addView` 压入 `type=2005`（`TYPE_SYSTEM_ALERT`）、`-1×-1`、`flags=526208`、背景 `#aa000000` 的全屏半透明遮罩，内嵌 `pl.droidsonroids.gif.GifImageView`（依赖 `libpl_droidsonroids_gif.so`）以 `1000ms` 间隔循环播放 `res/drawable-xxhdpi-v4/pic_accessibility_guide.gif`。
* **双拼写域名/包名混用、省电基类捆绑与 360 加固分支对照**：
  * 样本 `79b0f540`、`5236d23c`、`2366a679` 的包名均为 `com.agomi.applocker`，而内部无障碍服务与引导类代码命名空间却为字母互换的 `com.goami.applocker`；无障碍服务类 `MyAccessibilityServiceTmp` 刻意以 `Tmp` 后缀伪装临时类，实则继承自 `com.luna.powersaver.gp.service.a`（并伴随旁路导出服务 `com.luna.powersaver.gp.service.GuardService` 与 `CPlusReceiver` 监听 `BOOT_COMPLETED`、`CONNECTIVITY_CHANGE`、`USB_STATE`）。
  * 加固分支 `2366a679` 与 `1ecdaa38` 进一步引入 360 加固壳（`com.stub.StubApp` / `com.qihoo.util.StubApp1555239919`、`assets/libjiagu*.so` 与 `assets/slogan.gpt` 加密容器）隐藏全部 DEX 业务代码，仅将 `assets/conf/set1.conf` 明文 JSON 任务表与静态 XML 资源暴露在外。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Toast Overlay Attack Used to Weaponize and Install Android Malware in a Single Attack Chain (Trend Micro, 2017)](https://www.trendmicro.com/en_us/research/17/k/toast-overlay-weaponized-install-android-malware-single-attack-chain.html)
* **真实下载样本**：
  * `TOASTAMIGO` (`79b0f540de2b82075f42725e8ba8ccfc2748ff6f7826bff7920ce18904d14983`)：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/TOASTAMIGO_79b0f540de2b8207.apk` · [分析报告](./%5Bsample%5D%20TOASTAMIGO_com.agomi.applocker_79b0f540.md)
  * `TOASTAMIGO` (`5236d23c1c97fbf88f6aea34a2eaceaed085224d65d2322e94a8f5bc0a8002e9`)：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/TOASTAMIGO_5236d23c1c97fbf8.apk` · [分析报告](./%5Bsample%5D%20TOASTAMIGO_AppLockerGIFOverlay_5236d23c.md)
  * `TOASTAMIGO` (`97272fffe08226996d1ccffc7bc6d6e77125117dc5244504790de5c161bba4ee`)：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/TOASTAMIGO_97272fffe0822699.apk` · [分析报告](./%5Bsample%5D%20TOASTAMIGO_KeyEventFilterGIF_97272fff.md)
  * `TOASTAMIGO` (`ec5c0f12884158b179a5592002c8e9c10f17035afb27c1f66e53fca8b983e2c0`)：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/TOASTAMIGO_ec5c0f12884158b1.apk` · [分析报告](../../01_%E5%86%B7%E5%90%AF%E5%8A%A8%E9%A6%96%E5%B1%8F%E9%9B%B6%E4%B8%9A%E5%8A%A1%E5%BC%BA%E6%8B%89%E8%AE%BE%E7%BD%AE/%E4%BC%AA%E9%80%A0%E6%95%85%E9%9A%9C%E6%8A%A5%E9%94%99%E4%B8%8E%E7%B4%A7%E8%BF%AB%E6%81%90%E5%90%93%E8%AF%9D%E6%9C%AF/%5Bsample%5D%20Android_ToastAmigo_MigoAppLocker_11Perms_BlackToastOverlay_ec5c0f12.md)
  * `TOASTAMIGO` (`2366a679bfb69522f37cfe92507e1b028e10b84d4e784568b14211941b5236d5`)：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/TOASTAMIGO_2366a679bfb69522.apk` · [分析报告](../%E6%97%A0%E8%AF%B1%E5%AF%BC%E8%AF%9D%E6%9C%AF_%E5%B9%B3%E5%AE%9E%E5%8A%9F%E8%83%BD%E8%AF%B4%E6%98%8E%E6%88%96%E7%AB%AF%E5%86%85%E6%97%A0%E6%96%87%E5%AD%97/%5Bsample%5D%20Android_ToastAmigo_SmartAppLocker_JSONRomGifAutoAntiUninstall_2366a679.md)
  * `TOASTAMIGO` (`1ecdaa38b5bb203cc7684b4bb74f46a4433b778c58d0e7d581e10164f9b71298`)：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/TOASTAMIGO_1ecdaa38b5bb203c.apk` · [分析报告](../../05_%E5%B8%B8%E8%A7%84%E4%B8%9A%E5%8A%A1%E6%B5%81%E5%8F%AF%E5%8F%96%E6%B6%88%E5%BC%95%E5%AF%BC/%E6%97%A0%E8%AF%B1%E5%AF%BC%E8%AF%9D%E6%9C%AF_%E5%B9%B3%E5%AE%9E%E5%8A%9F%E8%83%BD%E8%AF%B4%E6%98%8E%E6%88%96%E7%AB%AF%E5%86%85%E6%97%A0%E6%96%87%E5%AD%97/%5Bsample%5D%20TOASTAMIGO_TOASTAMIGO_1ecdaa38b5_1ecdaa38.md)
