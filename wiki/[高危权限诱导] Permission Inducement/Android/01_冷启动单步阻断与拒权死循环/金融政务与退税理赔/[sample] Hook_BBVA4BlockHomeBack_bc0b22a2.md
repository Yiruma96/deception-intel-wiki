# [sample] Hook仿冒BBVA银行采用数字后缀BBVA4规避比对并拦截返回主页键样本（bc0b22a2）

* **攻击类型**：Android 移动银行木马（Mobile Banking Trojan，`Hook` 家族）· 仿冒西班牙对外银行（BBVA），结合冷启动单空格透明入口、系统级 `type=2006` 全屏 WebView 引导、`BBVA4` 数字后缀规避同名核验、Android 13+ 受限设置引导、设置页压栈遮罩、`onKeyDown` 吞掉返回/主页键及 2 秒死循环重跳强迫授权。
* **活跃时间与地区**：2024 年捕获并完成真机 UTG 复现（来源池 `MalwareBazaar_2022_2026`）· 针对西班牙及欧洲 `BBVA` 移动银行用户（内置多语种 `<html lang>` 动态替换与 11 个主流全球应用换标别名；原档案未披露该单包具体感染规模与涉案金额）。
* **涉事软件与样本**：
  * **恶意家族**：`Hook`
  * **伪装应用与桌面名**：`BBVA`（冒充西班牙对外银行，运行期可切换为 `Facebook`、`Google Play`、`Gmail`、`WhatsApp`、`Instagram`、`TikTok`、`Telegram`、`Chrome`、`YouTube`、`Contacts` 等 11 个品牌别名）
  * **包名**：`com.fisececitinoje.lalole`
  * **无障碍服务组件与列表显示名**：服务类名 `com.pucovilejedilizu.cerodu.gehaxepojilo.xobopabepuwi`；系统无障碍列表服务名刻意设为 `BBVA4`（数字后缀，常量 `kutohitetazi.access1/access2`）
  * **核心引导与控制组件**：空白入口 `com.fisececitinoje.lalole.yamixesojotawe`（`successWork` / `enableIcon` / `disableAll`）、悬浮 WebView 主控 `com.pucovilejedilizu.cerodu.vixabafi`（`window type=2006`，JS 桥 `"Android"`）、设置页叠加遮罩 `com.pucovilejedilizu.cerodu.focigisega.kerafehocu`、跳转与重拉调度 `com.pucovilejedilizu.cerodu.tiwehemahosi.rotu`（`gotoAccessibilityService` / `ensureAccessibilityServiceEnabled`）、通知监听辅助 `DrawerSniffer`
  * **高危权限**：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`（`force-lock`、`reset-password`、`disable-keyguard-features`、`watch-login`）、`SYSTEM_ALERT_WINDOW`、`CALL_PHONE`、`CAMERA`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`
  * **SHA-256**：`bc0b22a27dc2865e3194c23a0555fb791a17da00ed8935b7d0a118262c786f0b`（未加壳单 DEX 结构，APK 压缩体积 `2,913,232` 字节，解压后 DEX `6,779,484` 字节，共 35 项权限）
  * **本地归档路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Hook_bc0b22a27dc2865e.apk`；本地实样实体 `c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Hook__bc0b22a27d.apk`；本地真机 UTG 实测目录 `c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Hook__bc0b22a27d`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒 `BBVA` 银行投放与单空格透明冷启动

* **行为序列与强迫交互**：
  1. 样本以西班牙对外银行 `BBVA` 的桌面名称与品牌图标诱导受害者安装，包名为随机拼音串 `com.fisececitinoje.lalole`。
  2. 点击桌面图标后，主入口 `yamixesojotawe` 使用 `@style/ACL` 半透明主题配合 `noHistory` 与 `excludeFromRecents`，在 `onCreate` 中仅执行 `setContentView(new TextView)` 渲染单个空格字符 `" "`，不展示任何银行功能界面；当 `hasAllPermission()` 返回 `false` 时立即调用 `Payload.INSTANCE.start2(this)` 进入强制诱权流。
* **真实诱骗原话 / 界面文案**：

> **【冷启动入口与桌面标识】**
> * 应用展示名称：`"BBVA"`
> * 冷启动入口界面文本：`" "`（仅单个空格字符，无任何说明或跳过按钮）

#### 阶段 2：`type=2006` 全屏 WebView 悬浮引导与 Android 13+ 受限设置跳转

* **行为序列与强迫交互**：
  1. `com.pucovilejedilizu.cerodu.vixabafi` 在 `onResume()` 调用 `work()`；当无障碍未启用且 `launchHttp=true` 时，将窗口类型设为 `2006`（系统级悬浮窗），以 `WindowManager.LayoutParams(-1, -1, 2, 262144, -2)` 全屏加载由 Base64 常量 `s227` 解码的引导 HTML，并通过 `addJavascriptInterface(..., "Android")` 暴露 `WebAppInterface.onData` 供网页按钮回调触发系统跳转。
  2. 当运行时权限与悬浮窗权限满足后，协程 `vixabafi$work$1$3#invokeSuspend$lambda-2` 构造 `Intent("android.settings.APPLICATION_DETAILS_SETTINGS").setData(Uri.fromParts("package", getPackageName(), null))` 并设置 `setClickAutoStart(false)`、`setStartAppDetail(true)`，先将用户送入本应用系统详情页，配合引导页教学引导用户在右上角菜单放行 Android 13+「受限设置」。
* **真实诱骗原话 / 界面文案**：原文未披露 `s227` 运行期解密后的 HTML 诱导正文（DEX 反编译中 `vixabafi$Companion$s227$2.invoke()` 返回空串，实际文案需运行期从 WebView 抓取）。

#### 阶段 3：`BBVA4` 数字后缀伪装、“先关再开”话术与设置页遮罩叠层

* **行为序列与强迫交互**：
  1. `openAccessabilitySettings()` 先销毁前置悬浮 WebView，再调用 `rotu.gotoAccessibilityService(this)` 启动 `Intent("android.settings.ACCESSIBILITY_SETTINGS").addFlags(335544320)` 直达系统无障碍服务列表，同时立即压栈 `com.pucovilejedilizu.cerodu.focigisega.kerafehocu`（`exported=true`、`noHistory`、`@style/ACL`），解码 `s228` 并替换 `<html lang>` 后通过 `WindowManager.addView(webView, LayoutParams(-1, -2, 2, 262152, -3))` 覆盖在系统设置页之上（小米且 SDK≥29 机型调整为 `gravity=80` 底部条状贴边指引）。
  2. 在系统无障碍服务列表中，应用刻意不在桌面名 `BBVA` 后保持一致，而是将服务名设为带数字后缀的 `"BBVA4"`，以极小编辑距离变体规避“桌面名=无障碍服务名”的静态同名比对规则，并在系统通知栏持续弹出 `"BBVA / Enable BBVA4"` 横幅引导。
  3. 进入 `BBVA4` 服务详情页后，`res/values/strings.xml` 第 33 行 `text_accessibility_service_description` 显示 `"If accessibility permission has been on, please turn off then turn on."` 引导语，淡化风险并催促用户开启，随后弹出系统高危确认框 `"Allow BBVA4 to have full control of your device?"`。
* **真实诱骗原话 / 界面文案**：

> **【通知栏横幅、系统无障碍列表名与详情页说明原文（`strings.xml` 与真机 UTG 实测）】**
> * 常驻通知栏横幅：`"BBVA"` / `"Enable BBVA4"`（启用 BBVA4）
> * 系统无障碍列表服务名：`"BBVA4"`
> * 无障碍服务说明（`text_accessibility_service_description`）：`"If accessibility permission has been on, please turn off then turn on."`（如果无障碍权限已经处于开启状态，请先关闭再重新打开。）

![阶段 3a 实景（本机实拍）：本样本（bc0b22a27dc2）真机 6 帧 UTG 完整流转，展示通知栏 "BBVA / Enable BBVA4"、系统列表项 "BBVA4"、服务详情页 "Use BBVA4" 与 "If accessibility permission has been on, please turn off then turn on." 说明、系统确认框 "Allow BBVA4 to have full control of your device?"，以及点击 Deny 后重拉无障碍设置页（RELAUNCHED_A11Y_SETTINGS）](../../../../assets/samples/android/bc0b22a27dc2_utg_storyboard.png)

![阶段 3b 实景（本机实拍）：本样本（bc0b22a27dc2）真机通知栏悬浮推送 "BBVA / Enable BBVA4" 与系统无障碍列表显示 "BBVA4 (Off)" 的高清单帧画面](../../../../assets/samples/android/bc0b22a27dc2_raw_frame.png)

#### 阶段 4：`onKeyDown` 拦截导航键与 2 秒定时器死循环拒权回跳

* **行为序列与强迫交互**：
  1. 若用户在系统无障碍页点击 `Deny` 拒绝授权或试图按导航键离开，`vixabafi.onKeyDown` 对 `HOME(3)`、`BACK(4)` 与 `MENU(82)` 按键直接 `return true` 予以吞没，`onBackPressed()` 亦改为重新调用 `work()`。
  2. `vixabafi.onResume()` 每次回到前台无条件重新执行 `work()`；同时 `rotu.ensureAccessibilityServiceEnabled` 在检测到服务未开启时通过 `cucibi.getMainHandler().postDelayed(gotoAccessibilityService, 2000)` 每 2 秒周期性重跳 `ACCESSIBILITY_SETTINGS` 并重新压栈 `kerafehocu` 遮罩（真机 UTG 实测在系统警示框点击 `Deny` 后 2 秒内即触发 `RELAUNCHED_A11Y_SETTINGS` 重新拉回设置页）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段额外弹窗文字（强制流转由按键屏蔽、常驻通知 `"Enable BBVA4"` 与设置页重跳驱动）。

#### 阶段 5：11 品牌图标变脸隐身、拉起真银行 App 与凭据/短信劫持

* **行为序列与强迫交互**：
  1. 获权后，`work()` 依次校验并循环请求通知使用权（`DrawerSniffer.hasPermission`）、全部运行时权限、悬浮窗及电池优化豁免；随即 `yamixesojotawe.successWork()` 读取 `appToStart` 与内置目标包名清单，调用 `getLaunchIntentForPackage` 静默拉起真实银行或社交应用，并调用 `enableIcon()` / `disableAll()` 启用 `AndroidManifest.xml` 中预置的 11 个 `activity-alias`（`Facebook`、`Google Play`、`Gmail`、`WhatsApp`、`Instagram`、`TikTok`、`Telegram`、`Chrome`、`YouTube`、`Contacts` 等）切换桌面图标伪装。
  2. `xobopabepuwi` 无障碍服务启用 `typeAllMask`、`canRetrieveWindowContent`、`canPerformGestures`、`flagRequestFilterKeyEvents` 与 `flagRetrieveInteractiveWindows`，在真实银行 App 前台运行时实施读屏、手势代点与覆盖层凭据窃取，同时依托 `BIND_DEVICE_ADMIN`（`force-lock`、`reset-password`、`disable-keyguard-features`、`watch-login`）防止撤权与卸载，并结合 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS` 拦截验证码。
* **真实诱骗原话 / 界面文案**：原文未披露获权后动态加载的银行覆盖层表单正文。

![阶段 5 实景（同行为序列机制参照）：移动木马监测目标应用切前台后压栈的全屏 WebView 登录表单机制参照（图示为另一样本的 "Hey, Login Now" / "Employee ID" 输入框与 "Next"、"Forgot password?" 界面流转）](../../../../assets/samples/android/b8ea74902684_utg_storyboard.png)

![阶段 5 实景（同行为序列机制参照）：网银覆盖层串联二阶段银行卡信息核验 WebView 覆盖层参照（白底网页展示 "Enter card details" 标题、卡组织标识、"Card number" 输入框与蓝色 "Continue" 按钮）](../../../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

1. **`BBVA` vs `BBVA4` 数字后缀伪装与 11 别名切换**：
   * 样本未加壳（1 个 DEX 共 `6,779,484` 字节），桌面显示名 `android:label="BBVA"`，无障碍服务（`res/xml/yeka.xml`）`android:label="BBVA4"`，两者刻意保留 1 字符数字差异；11 个 `activity-alias` 均将 `targetActivity` 指向空白入口 `yamixesojotawe`。
2. **按键屏蔽、受限设置跳转与 2 秒死循环实现**：
   * `vixabafi.onKeyDown` 拦截 `keyCode 3 / 4 / 82` 直接返回 `true`；`vixabafi$work$1$3#invokeSuspend$lambda-2` 构造 `ACTION_APPLICATION_DETAILS_SETTINGS` 跳转应用详情页放行 Android 13+ 受限设置；`rotu.ensureAccessibilityServiceEnabled` 使用 `Handler.postDelayed(gotoAccessibilityService, 2000)` 持续拉起无障碍设置。
   * **分析边界说明**：Manifest 权限（35 项）、无障碍 XML、Java/Kotlin 控制流、按键拦截与重拉定时器均在未加壳 DEX 中完整静态可证；唯一不可静态还原的内容为 `vixabafi` 与 `kerafehocu` 所调用的 `s227`/`s228` Base64 HTML 字符串（反编译返回空串），需运行期从 `loadDataWithBaseURL` 捕获正文。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原档案未附外部网页报道 URL（本档案依据 `MalwareBazaar_2022_2026` 样本池实样静态逆向与本地真机 UTG 实测整理）。
* **真实下载样本**：
  * **样本实体（`Hook` · `BBVA` / 无障碍名 `BBVA4`）**：
    * 完整 SHA-256：`bc0b22a27dc2865e3194c23a0555fb791a17da00ed8935b7d0a118262c786f0b`
    * 样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Hook_bc0b22a27dc2865e.apk`
    * 本地实样实体与实测目录：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Hook__bc0b22a27d.apk`、`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Hook__bc0b22a27d`
