# [sample] Android 木马 TOASTAMIGO 伪装应用锁 Migo AppLocker 借全屏半透明 Toast 遮罩与拒权死循环诱开无障碍实样分析（ec5c0f12）

* **攻击类型**：高危权限诱导 · 伪装应用锁冷启动弹窗阻断 + 免权限 `TYPE_TOAST` 全屏半透明遮罩覆盖系统设置页 + 取消即退出与 `onResume` 拒权死循环
* **活跃时间与地区**：2017 年在野捕获（收录于 MalRadar 2014–2021 样本池，关联趋势科技披露的 TOASTAMIGO 攻击活动） · 主要面向 Android 7.0 及以下系统终端用户
* **涉事软件与样本**：
  * **恶意家族**：TOASTAMIGO
  * **伪装应用名称与包名**：`Migo AppLocker`（`com.luna.applocker.gp`，配套域名前缀 `amigo.ws` 与包名前缀 `com.luna`、`com.noahmob`；`targetSdkVersion=24`）
  * **签名证书**：`Common Name: Migo, Organizational Unit: Amigo, Organization: Youmi, Locality: Guangzhou, State/Province: GuangDong, Country: CN`（广州有米证书）
  * **无障碍服务组件**：`com.luna.applocker.gp.AppLocker.Service.MyAccessibilityService`（基类 `com.luna.powersaver.gp.service.a`）
  * **C2 / 远端下发接口**：`http://amigo.ws/get/?pakcage=com.luna.applocker.gp&vc=7&cn=0`
  * **高危权限与原语**：`AndroidManifest.xml` 静态核验声明 14 项权限（核心权限精简为 11 项功能足迹，开启无障碍 `a11y=1`、无设备管理 `admin=0`、无 VPN `vpn=0`），命中 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`；DEX 命中 `a11y_find_by_id`、`a11y_find_by_text`、`a11y_global_action`、`a11y_window_content`、`keyguard_pin_check`
  * **本地实样 SHA-256 与路径**：`ec5c0f12884158b179a5592002c8e9c10f17035afb27c1f66e53fca8b983e2c0`（未加壳单 DEX，共 `2,015,444` 字节；本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/TOASTAMIGO_ec5c0f12884158b1.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动强制设密与后台应用列表加载

* **行为序列与强迫交互**：
  1. 用户安装并点击桌面图标启动 `Migo AppLocker`，进入入口页面 `com.luna.applocker.gp.AppLocker.ApplicationListActivity`（声明 `excludeFromRecents` 与 `singleInstance`）。
  2. `onCreate()` 读取 `SharedPreferences` `'data'.isfirst` 判断是否首次启动：若为首次启动（`i()` 返回 `false`），记录埋点 `FIRST_OPEN` 后立即 `finish()` 并跳转 `SetPasswordActivity`，在深蓝底白盾牌徽章页面通过 0-9 数字键盘强制要求用户设置解锁密码。
  3. 非首次启动时，页面弹出加载进度框异步扫描并收集已安装应用列表，随后在 `SDK >= 15` 条件下调用 `a(true)` 检查无障碍服务授权状态。
* **真实诱骗原话 / 界面文案**：

> **【数字密码设置页与列表加载进度框原话】**
> * `"Set password"`（「设置密码」）
> * `"Please wait / Gathering application... "`（「请稍候 / 正在收集应用…」）

![阶段 1 实景（本机实拍）：`Migo AppLocker`（`ec5c0f128841`）冷启动进入 `SetPasswordActivity` 密码设置页，呈深蓝底白盾牌图标与 0-9 数字键盘](../../../../assets/samples/android/ec5c0f128841_utg_storyboard.png)

#### 阶段 2：冷启动「Android 4.0.3+」借口弹窗与全屏 Toast 遮罩压栈系统设置页

* **行为序列与强迫交互**：
  1. `ApplicationListActivity.a(boolean)` 通过 `e()`（`AccessibilityManager.getEnabledAccessibilityServiceList` 遍历匹配 `<pkg>/.AppLocker.Service.MyAccessibilityService`）与 `f()`（读取 `Settings.Secure.accessibility_enabled` 及 `enabled_accessibility_services`）双校验判定无障碍未开启后，首先调用 `g()` 启动前台保活服务 `DetectorService` 常驻通知栏，随即调用 `d()` 弹出自定义 `AlertDialog`（`com.luna.applocker.gp.AppLocker.a.b`）。
  2. 该对话框以 `"Attention"` 为标题，声称设备版本高于 Android 4.0.3 而要求前往无障碍设置开启 `"App Locker"`；虽然 `setCancelable(true)` 允许返回或取消，但负向按钮的点击处理（`ApplicationListActivity$5.a`）会直接执行 `finish()` 退出应用，使拒绝授权者完全无法使用应用。
  3. 当用户点击正向按钮（`ApplicationListActivity$4.a`），应用上报 Flurry 埋点 `ACCESS_START` 并调用 `ApplicationListActivity.c(this)`：在执行 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))` 跳转系统无障碍设置列表的同时，**在同一方法体内立即触发 `toast.show()`**，利用 Android 7.0（`SDK 24`）以前系统 `TYPE_TOAST` 无需 `SYSTEM_ALERT_WINDOW` 权限即可跨窗浮层的特性，将全屏半透明黑色布局 `res/layout/hint_set_accessibility.xml`（`#aa000000`、`gravity=TOP`、宽高占满屏幕像素）压栈覆盖在系统设置页上方，显示白色提示指引寻找开关。
  4. 系统无障碍列表内该服务显示为 `Migo AppLocker`，说明文本（`android:description`）仅泛称用于便捷锁应用（含拼写错误 `thr purpose`），未向用户披露其 `canRetrieveWindowContent=True` 的全局窗口内容读取能力。
* **真实诱骗原话 / 界面文案**：

> **【冷启动无障碍引导 `AlertDialog` 原话（`ApplicationListActivity.d()`）】**
> * 标题：`"Attention"`（「注意」）
> * 正文：`"This device version is above Android 4.0.3 .Please Go Setting->AccessibilityService->App Locker and Open it."`（「本设备版本高于 Android 4.0.3。请前往 设置->无障碍服务->App Locker 并将其打开。」）
>
> **【全屏半透明 `#aa000000` Toast 遮罩原话（`res/layout/hint_set_accessibility.xml`）】**
> * `"Find out Migo Applocker and open its accessibility switch."`（「找到 Migo Applocker 并打开它的无障碍开关。」）
>
> **【包内备用提示字符串（`strings.xml` `alp_42447968_cmd_android_m_above_toast`）】**
> * `"Find Setting->AccessibilityService->App Locker and Open it."`（「找到 设置->无障碍服务->App Locker 并打开它。」）
>
> **【系统无障碍列表服务说明（`res/xml/phone_accessibility.xml` 引用）】**
> * `"The Service for thr purpose of Android 4.0.3 and above to lock apps easily."`（「该服务用于 Android 4.0.3 及以上系统以便捷地锁定应用。」）

![阶段 2 实景（同序列系统机制参照）：应用说明引导弹窗跳转 Android 系统 Accessibility 服务列表，并弹出「Allow ... to have full control of your device?」系统无障碍授权确认框流转参照](../../../../assets/samples/android/69f1433daddd_utg_storyboard.png)

#### 阶段 3：`onResume` 拒权死循环重弹与云控不可取消更新弹窗

* **行为序列与强迫交互**：
  1. 若用户进入系统无障碍设置页后未开启开关即返回应用，`ApplicationListActivity.onResume()` 在每次回到前台时均会再次执行 `e()` 与 `f()` 双重校验；只要无障碍仍未开启且远端更新开关未抑制流程，应用立即再次调用 `d()` 重弹同一 `"Attention"` 对话框，不提供跳过或仅观看等良性降级出口，迫使用户在「授权」与「闪退退出」之间二选一。
  2. 此外，`onResume()` 还会通过 `accessibility.c.a()` 向远端接口 `http://amigo.ws/get/?pakcage=com.luna.applocker.gp&vc=7&cn=0` 发起请求；当服务端返回 `c==0` 且 `update==1` 时，程序置标志位 `m=true`（暂时抑制无障碍弹窗），并调用 `a(ApplicationListActivity, String)` 弹出设置 `setCancelable(false)` 与 `setCanceledOnTouchOutside(false)` 的不可取消 `"Version Check"` 对话框，正文为远端下发的 `updatetip`，仅提供唯一正向按钮跳转 Google Play。
* **真实诱骗原话 / 界面文案**：

> **【远端云控不可取消更新对话框原话（`ApplicationListActivity.a`）】**
> * 标题：`"Version Check"`（「版本检查」）
> * 正文：`<updatetip 远端下发更新提示文案>`
> * 唯一按钮：`"Go to Google Play"`（「前往 Google Play」）

#### 阶段 4：无障碍获权后服务驻留与全局窗口监控接管

* **行为序列与强迫交互**：
  1. 用户开启无障碍开关后，`MyAccessibilityService.onServiceConnected()` 立即停止先前常驻的前台保活服务 `DetectorService`，注册内部广播 `com.noahmob.AppLocker.applicationpassedtest`，并上报 Flurry 事件 `ACCESS_OPEN`。
  2. `MyAccessibilityService.onAccessibilityEvent()` 监听全局包名（未限定 `packageNames`），在捕获 `TYPE_WINDOW_STATE_CHANGED(32)` 事件且目标包名不在白名单（跳过 `systemui`、`inputmethod`、`packageinstaller` 等）时拉起 `LockScreenActivity` 或 `LockScreenPatternActivity` 拦截画面；其无障碍基类 `com.luna.powersaver.gp.service.a` 及 DEX 代码中亦命中 `a11y_find_by_id`、`a11y_find_by_text`、`a11y_global_action`、`a11y_window_content`、`keyguard_pin_check` 等高危交互操控原语。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体诱骗话术。

---

### 真实样本静态逆向与代码对抗特征

* **未加壳明文 DEX 与核心代码锚点**：
  * 样本含 1 个未加壳标准 DEX（`2,015,444` 字节），无商用加壳混淆，全诱导链路均为明文 Java 与本地 XML/字符串资源：
    * `com.luna.applocker.gp.AppLocker.ApplicationListActivity.d`：构建 `"Attention"` 引导弹窗（引用 `res/values/strings.xml` 中 `alp_42447968_cmd_Attention` 与 `alp_42447968_cmd_android_m_above`）。
    * `com.luna.applocker.gp.AppLocker.ApplicationListActivity.c`：执行 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))` 并同步调用全屏 Toast 遮罩。
    * `com.luna.applocker.gp.AppLocker.ApplicationListActivity.onResume` 及 `e()` / `f()`：实现 `AccessibilityManager` 与 `Settings.Secure` 双重校验拒权回环；负向按钮 `ApplicationListActivity$5.a` 直接 `finish()`。
    * `com.luna.applocker.gp.AppLocker.ApplicationListActivity.a(ApplicationListActivity, String)` 与 `accessibility.c.a`：拉取 `http://amigo.ws/get/` 并弹出不可取消的 `Version Check` 弹窗。
* **免权限 `TYPE_TOAST` 全屏遮罩布局配置**：
  * `res/layout/hint_set_accessibility.xml` 采用 `LinearLayout`（`fill_parent`），设置半透明黑色背景 `#aa000000`、`gravity=TOP` 及白色提示 `TextView`（`@string/str_set_accessibility_hint`），在 `SDK 24`（Android 7.0）及以下无需激活 `SYSTEM_ALERT_WINDOW` 即可叠加在系统设置页之上。
  * `res/xml/phone_accessibility.xml` 配置全局通配无障碍监听（未限定 `packageNames`），`canRetrieveWindowContent=True`、`canPerformGestures=False`、`isAccessibilityTool=False`，仅在 `accessibility_service_description` 中给出笼统且含拼写误差的说明。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Trend Micro: Toast Overlay Weaponized to Install Android Malware in Single Attack Chain](https://www.trendmicro.com/en_us/research/17/k/toast-overlay-weaponized-install-android-malware-single-attack-chain.html)
* **真实下载样本**：
  * [MalwareBazaar: ec5c0f12884158b1](https://bazaar.abuse.ch/sample/ec5c0f12884158b179a5592002c8e9c10f17035afb27c1f66e53fca8b983e2c0/) | SHA-256: `ec5c0f12884158b179a5592002c8e9c10f17035afb27c1f66e53fca8b983e2c0` | 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/TOASTAMIGO_ec5c0f12884158b1.apk`
