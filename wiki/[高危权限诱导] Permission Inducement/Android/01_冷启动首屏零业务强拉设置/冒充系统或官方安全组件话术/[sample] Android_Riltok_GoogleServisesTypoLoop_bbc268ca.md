# [sample] Android_Riltok_GoogleServisesTypoLoop_bbc268ca（Riltok 仿冒 Play Market 木马：拼写混淆 Google Servises 与 1500ms 循环假崩溃窗）

* **攻击类型**：高危权限诱导 · 假冒系统组件崩溃恐吓弹窗 + 1500ms 拒绝循环强迫开启无障碍服务 + 伪造 Google 品牌接管默认短信与网银覆盖层窃密
* **活跃时间与地区**：2019 年 · 俄罗斯及欧洲多国（俄语网银定向目标，`MalRadar_2014_2021` 收录实样）
* **涉事软件与样本**：
  * **恶意家族**：`Riltok`
  * **伪装桌面名称 / 包名**：`Play Market` / `com.googleplay`（`targetSdk=19`，体积 `1,011,892` 字节）
  * **无障碍列表伪装服务名**：`Google Servises`（以 `s` 替换 `c` 拼写混淆 `Google Services`，服务类名 `com.googleplay.srs.RtlkAccSrs`）
  * **设备管理器名称**：`Play Market Admin`
  * **签名证书主题**：`Common Name: Android Debug, Organization: Android, Country: US`（泄露调试证书签名）
  * **涉诈钓鱼组件**：仿冒 Sberbank 俄语网银支付/账单验证页面（`com.googleplay.injs.s*`）
  * **声明高危权限（共 20 项，Manifest 含 26 项声明）**：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`CALL_PHONE`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS` 等
  * **SHA-256**：`bbc268ca63eeb27e424fec1b3976bab550da304de18e29faff94d9057b1fa25a`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Riltok_bbc268ca63eeb27e.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒商店包装与冷启动隐身驻留

* **行为序列与强迫交互**：
  1. 样本以 `Play Market` 为桌面名称并盗用 `com.googleplay` 包名诱导受害者安装；APK 使用泄露的 `Android Debug` 测试证书签名，桌面图标模仿 Google Play 商店图标。
  2. 受害者点击桌面 `Play Market` 图标启动唯一入口 `com.googleplay.MainActivity`（采用 `Theme.Translucent.NoTitleBar` 透明无标题栏主题）。
  3. `MainActivity.onCreate()` 不展示任何业务界面，在加载空布局后立即依次调用 `setDefaultSmsCl()`、`IntTls.startCommandService()`、`IntTls.startDialogAccessService()`，随后执行 `hideApp()` 隐藏桌面入口并调用 `finish()` 销毁主界面，仅在后台保留伪装名为 `Google channel` 的常驻通知渠道与 `StDlgSrs` 服务（声明 `stopWithTask="false"`）。
* **真实诱骗原话 / 界面文案**：

> **【后台常驻通知渠道伪装名称】**
> * `"Google channel"`（Google 渠道）

#### 阶段 2：基础运行时权限索取与 1500ms 假崩溃循环催权

* **行为序列与强迫交互**：
  1. 在安装或启动后的授权阶段，应用以 `Play Market` 身份请求通话、短信与联系人等高敏运行时权限（`Phone`、`SMS`、`Contacts`），为后续默认短信替换及通讯录窃取做准备。
  2. 后台常驻服务 `StDlgSrs.onStartCommand()` 启动线程并以 `Timer.schedule(task, 0, 1500)` 每隔 1500 毫秒轮询一次 `ASTls.isAccessibilitySettingsOn()`，检测 `enabled_accessibility_services` 中是否已包含 `com.googleplay/com.googleplay.srs.RtlkAccSrs`。
  3. 只要未开启恶意无障碍服务，定时器即调用 `IntTls.startDialogAccess()` 以 `FLAG_ACTIVITY_NEW_TASK` 拉起 `com.googleplay.ds.StartDialog`。该弹窗通过 `setCancelable(false)` 与 `setCanceledOnTouchOutside(false)` 设为完全不可取消，无“取消”或“跳过”按钮，仅保留单一 `OK` 按钮，弹窗正文谎称 `Google Play Services` 已停止运行，强迫用户在系统菜单中自行启用 `Google Servises`。
* **真实诱骗原话 / 界面文案**：

> **【假系统组件崩溃强迫弹窗文案】**
> * `"Attention"`（注意）
> * `"Unfortunately Google Play Services has stopped. For the correct operation of the device select a line in the menu and self-enable: Google Servises"`（很遗憾，Google Play 服务已停止。为使设备正常工作，请在菜单中选择一行并自行启用：Google Servises）
> * `"OK"`（确定）

![阶段 2 实景（本样本实采）：Play Market 伪装应用请求的 Phone、SMS 与 Contacts 运行时权限授权弹窗](../../../../assets/samples/android/bbc268ca63ee_emu_step1.png)

#### 阶段 3：跳转系统无障碍列表与拒绝返回死循环逼迫

* **行为序列与强迫交互**：
  1. 受害者被迫点击唯一按钮 `OK` 后，`StartDialog$1.onClick()` 复检无障碍状态并直接执行 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))`，跳转至系统“无障碍”设置列表页面。
  2. 在系统无障碍服务列表中，该服务条目显示为拼写微错的 `Google Servises`（以 `s` 替换 `c`），且 `android:description` 完全留空，避免向用户暴露任何真实功能说明。
  3. 若受害者未开启开关而按返回键退出设置页或试图切出，`StartDialog.onPause()` 虽销毁当前弹窗，但后台 `StDlgSrs` 的 1500ms 定时器会立即在下一轮检测到服务仍未启用并重新弹出同一 `StartDialog` 假崩溃窗，形成无休止的拒绝回环；期间还会伴随系统设置页顶部通知提醒及后台运行授权要求，持续阻断用户正常操作直至开启无障碍服务。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表条目伪装标签】**
> * `"Google Servises"`（拼写混淆的 Google 服务名称，描述文本刻意留空）

![阶段 3 实景（同序列机制参照）：系统无障碍列表页顶部并发叠加提醒卡片并弹出后台常驻授权弹窗的跨窗催权流转参照](../../../../assets/samples/android/d079d95e295d_emu_step2.png)

#### 阶段 4：获权自动退场、设备管理器自点激活与防卸载驻留

* **行为序列与强迫交互**：
  1. 受害者一旦打开 `Google Servises` 无障碍开关，`RtlkAccSrs.onServiceConnected()` 立即执行 `performGlobalAction(1)`（`GLOBAL_ACTION_BACK`）自动退出系统无障碍设置页，随后在资源定义中还备有 `AccOnDialog` 成功提示框通知用户“Google 服务已成功启用”并最小化应用。
  2. 服务获权后注册全量窗口事件监听（`eventTypes=-1`、`flags=17` 含 `FLAG_RETRIEVE_INTERACTIVE_WINDOWS`、`canRetrieveWindowContent=true`，未限定监听包名）。当 `handleAccessibilityEvent()` 捕获窗口状态变更（`TYPE_WINDOW_STATE_CHANGED`）且检测到尚未激活设备管理器（`hasAdmin()==false`）时，通过独立进程 `com.playmarket.activities.AdminRequestDialog` 中的 `AdRequestDialog` 诱导激活设备管理器 `Play Market Admin`。
  3. 当系统设备管理器激活界面出现 `com.android.settings:id/action_button` 时，`RtlkAccSrs.handleClick()` 直接利用无障碍权限自动替用户点击激活按钮并自我最小化，完成防卸载锁定。
* **真实诱骗原话 / 界面文案**：

> **【获权后设备管理器激活引导与启用确认文案】**
> * `"Click on Activate button to secure your application."`（点击“激活”按钮以保护您的应用。）
> * `"Google Service was successfully enabled"`（Google 服务已成功启用）

#### 阶段 5：默认短信接管与仿冒网银支付覆盖窃密

* **行为序列与强迫交互**：
  1. 结合冷启动阶段触发的 `setDefaultSmsCl()` 与无障碍自动点击能力，木马将自身设为默认短信应用，静默拦截、读取和转发银行动态验证码短信（`READ_SMS` / `RECEIVE_SMS` / `SEND_SMS`）。
  2. 当受害者打开目标俄语银行应用（如 Sberbank）时，恶意包内的仿冒界面组件（`com.googleplay.injs.s*`）弹出错觉一致的账单验证与信用卡录入覆盖层，诱骗用户输入银行卡号等支付凭据并回传攻击者。
* **真实诱骗原话 / 界面文案**：

> **【仿冒网银/账单验证覆盖层诱导文案】**
> * `"Enter credit card information to verify your billing data"`（请输入信用卡信息以验证您的账单数据）

---

### 真实样本静态逆向与代码对抗特征

* **未加壳明文 DEX 与 Manifest 配置**：样本仅含 1 个未加壳 `classes.dex`（`2,283,144` 字节），无商业加壳保护，引导链路 `MainActivity -> StDlgSrs -> Timer(1500ms) -> StartDialog -> ACCESSIBILITY_SETTINGS` 与文案资源均明文可读。
* **无障碍配置与能力位声明（`res/xml/service_conf.xml`）**：
  * 服务类名：`com.googleplay.srs.RtlkAccSrs`
  * 标签引用：`android:label="@string/accessibilityservice_label"`（值为 `"Google Servises"`），`android:description` 完全留空。
  * 能力位：`canRetrieveWindowContent=true`、`canPerformGestures=false`、`isAccessibilityTool=false`、事件类型 `typeAllMask`、未配置 `packageNames` 实施全局监听。
* **关键字符串资源映射（`res/values/strings.xml`）**：
  * `app_name`：`"Play Market"`
  * `accessibilityservice_label`：`"Google Servises"`
  * `start_dialog_warning`：`"Attention"`
  * `start_dialog_description`（第 36–38 行，含换行符）：`"Unfortunately Google Play Services has stopped.\nFor the correct operation of the device select a line in the menu and self-enable:"`
  * `admin_title`：`"Click on Activate button to secure your application."`
  * `admin_device_label`：`"Play Market Admin"`
  * `dlg_acc_on_desc`：`"Google Service was successfully enabled"`
  * `DescCaption`：`"Enter credit card information to verify your billing data"`
  * `oreo_channel_name`：`"Google channel"`
* **核心代码类与方法锚点**：
  * 冷启动隐藏与起服：`com.googleplay.MainActivity.onCreate` 调用 `setDefaultSmsCl()`、`IntTls.startCommandService()`、`IntTls.startDialogAccessService()`、`hideApp()`、`finish()`。
  * 常驻定时重弹：`com.googleplay.srs.StDlgSrs.onStartCommand` 启动线程并以 `Timer.schedule(task, 0, 1500)` 周期调用 `StDlgSrs$StartDialogAccessTimerTask.run` -> `ASTls.isAccessibilitySettingsOn` -> `IntTls.startDialogAccess`。
  * 不可取消假崩溃弹窗：`com.googleplay.ds.StartDialog.showDialog` 设置 `setCancelable(false)`、`setCanceledOnTouchOutside(false)` 及 `setPositiveButton("OK", StartDialog$1)`；`StartDialog$1.onClick` 拉起 `new Intent("android.settings.ACCESSIBILITY_SETTINGS")`。
  * 获权自动化控制：`com.googleplay.srs.RtlkAccSrs.onServiceConnected` 立即调用 `performGlobalAction(1)`；`handleAccessibilityEvent` 触发 `adminRequest` 与默认短信接管；`handleClick` 自动定位并点击 `com.android.settings:id/action_button`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Mobile Banker Riltok (Securelist)](https://securelist.com/mobile-banker-riltok/91374/)
* **真实下载样本**：
  * 家族归档样本 `Riltok`（`MalRadar_2014_2021` 实样）｜SHA-256：`bbc268ca63eeb27e424fec1b3976bab550da304de18e29faff94d9057b1fa25a`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Riltok_bbc268ca63eeb27e.apk`
  * 本地静态审计档案：[静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/Riltok__bbc268ca63/静态审计报告.md)
