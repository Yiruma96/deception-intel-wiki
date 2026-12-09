# [sample] Etinu 家族换皮键盘应用半透明引导页诱导启用并切换默认输入法案（2021 Keyboard and Wallpaper / 007587c4）

* **攻击类型**：高危权限诱导 · Android 换皮输入法（IME）启用与默认输入法切换引导（注：经代码级静态审计，本包未声明无障碍服务，实际诱导权限为输入法绑定 `BIND_INPUT_METHOD`）
* **活跃时间与地区**：2021 年（McAfee Labs 披露的 Google Play 欺诈计费恶意软件家族 Etinu / MalRadar `MR_117`，同池样本数 4；具体受害地区与感染量见 McAfee 母报告）
* **涉事软件与样本**：桌面显示名 `2021 Keyboard and Wallpaper`，引导与设置页换皮残留名 `Simple Keyboard` / `KeyBoard-Colorful Life Settings`（基于 AOSP LatinIME 换皮）；包名 `org.my.favorites.up.keypaper`；IME 服务 `org.my.favorites.up.keypaper.ime.latin.LatinIME`（`BIND_INPUT_METHOD`）；恶意家族 `Etinu`；内含广告 SDK（AppLovin / 字节 / Facebook）；SHA-256 `007587c4a84d18592bf4ef7ad828d5aaa7d50cadbbf8b0892590db48cca7487e`；样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Etinu_007587c4a84d1859.apk`（原归档本地路径 `c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Etinu__007587c4a8.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：应用启动与键盘主题业务入口触发

* **行为序列与强迫交互**：
  1. 用户点击桌面图标冷启动 `org.my.favorites.up.keypaper.views.activities.SplashActivity`（配置 `LAUNCHER` 与 `app://` scheme），屏幕显示彩色房屋图标、`"2021 Keyboard and Wallpaper"` 名称及紫色 `"START"` 按钮；冷启动阶段不弹出任何权限诱导框。
  2. 进入主界面后，页面顶部显示键盘主题缩略图，中部呈现 WiFi 图标与 `"TAP TO REFRESH"` 提示，底部提供 `KeyBoard` 与 `Wallpaper` 两个选项卡。
  3. 仅当用户在主题详情页（`KBThemeDetailActivity`）主动点击应用某款键盘主题时，`KBThemeDetailActivity$a.a` 回调才通过 `startActivityForResult(IMEApplyActivity, 1000)` 拉起输入法启用引导页。
* **真实诱骗原话 / 界面文案**：

> **【启动页与功能主页界面文案】**
> * `"2021 Keyboard and Wallpaper"` / `"START"`（直译：2021 键盘与壁纸 / 开始）
> * `"TAP TO REFRESH"` / `"KeyBoard"` / `"Wallpaper"`（直译：点击刷新 / 键盘 / 壁纸）

![阶段 1 实景（本机实拍）：应用启动页展示彩色房屋图标、“2021 Keyboard and Wallpaper”名称及紫色 START 按钮](../../../../assets/samples/android/007587c4a84d_emu_step1.png)

![阶段 1 实景（本机实拍）：键盘与壁纸主页面顶部显示键盘缩略图，中部显示“TAP TO REFRESH”，底部为 KeyBoard 与 Wallpaper 选项](../../../../assets/samples/android/007587c4a84d_emu_step2.png)

#### 阶段 2：半透明引导页引导跳转输入法系统设置

* **行为序列与强迫交互**：
  1. 应用拉起使用 `Theme=@style/TranslucentAC`、背景色 `#80434343` 的半透明 `IMEApplyActivity`（覆盖于本应用自身界面之上，无 `SYSTEM_ALERT_WINDOW` 系统悬浮窗权限）。
  2. 页面顶部标题为 `"Set Permission"`，内部列出两行引导操作：`"Enable Keyboard"` 与 `"Select Keyboard"`，右上角设有显式关闭按钮（`id 2131361886`，点击直接 `finish()` 退出）。
  3. 用户点击 `"Enable Keyboard"` 行（`id 2131361883` / `2131361884`）后，应用跳转至真实系统设置页 `android.settings.INPUT_METHOD_SETTINGS`（语言和输入法），要求用户在系统列表中手动勾选启用 `2021 Keyboard and Wallpaper` 输入法。
* **真实诱骗原话 / 界面文案**：

> **【半透明输入法引导页与换皮残留文案（`res/layout/activity_ime_apply.xml` & `strings.xml`）】**
> * `"Set Permission"`（直译：设置权限）
> * `"Enable Keyboard"`（直译：启用键盘）
> * `"Select Keyboard"`（直译：选择键盘）
> * `"Simple Keyboard is not enabled. Click OK to open Languages & Input settings. You will need to select Simple Keyboard in your current keyboard to use it."`（直译：Simple Keyboard 未启用。点击“确定”打开“语言和输入法”设置。你需要在当前键盘中选择 Simple Keyboard 才能使用它。——源自 AOSP LatinIME 换皮残留）
> * `"Your custom input style needs to be enabled before you start using it. Do you want to enable it now?"`（直译：你的自定义输入样式需要先启用才能开始使用，是否现在启用？——静态未见调用点）
> * `"KeyBoard-Colorful Life Settings"`（直译：KeyBoard-Colorful Life 设置——换皮残留标题）

#### 阶段 3：未启用提示反馈与系统输入法选择器切换

* **行为序列与强迫交互**：
  1. 若用户未完成启用便返回 `IMEApplyActivity`，`onResume()` 与 `INPUT_METHOD_CHANGED` 广播接收器（`l.a.a.a.a.f.b.a.onReceive`）仅重算 `Enable` / `Select` 两行可见状态，无定时器重拉或强制循环；用户可随时点击右上角关闭按钮离开。
  2. 若在未启用输入法时直接点击 `"Select Keyboard"`（`id 2131361888` / `2131361889`），应用仅弹出一次 Toast 提示 `"Please ENABLE %s Keyboard at first!"`。
  3. 当用户已启用输入法并点击 `"Select Keyboard"` 时，`IMEApplyActivity.b(boolean)` 读取 `Settings.Secure` 的 `default_input_method` 并调用 `InputMethodManager.showInputMethodPicker()` 弹出系统输入法选择器，由用户手动选定本应用；获权后无自动点击或阻止撤权行为。
* **真实诱骗原话 / 界面文案**：

> **【未启用时运行时 Toast 提示（`IMEApplyActivity.onClick`）】**
> * `"Please ENABLE {0} Keyboard at first!"`（直译：请先启用 {0} 键盘！）

---

### 真实样本静态逆向与代码对抗特征

* **无障碍声明缺失核验**：未加壳标准 APK，主逻辑位于 `classes.dex` 完全可读。Manifest 未声明 `BIND_ACCESSIBILITY_SERVICE` 与任何 `AccessibilityService` 子类，全包 DEX 零命中 `ACCESSIBILITY_SETTINGS` 或 `ACTION_APPLICATION_DETAILS_SETTINGS`；实际权限绑定目标为 `org.my.favorites.up.keypaper.ime.latin.LatinIME`（`BIND_INPUT_METHOD`）。
* **代码锚点与状态机**：核心流转位于 `SplashActivity.onCreate`、`KBThemeDetailActivity$a#a`、`IMEApplyActivity#onCreate`、`IMEApplyActivity#onClick`、`IMEApplyActivity#onResume`、`IMEApplyActivity#b`、`l.a.a.a.a.f.b.a#onReceive` 及布局 `res/layout/activity_ime_apply.xml`。
* **换皮残留与广告 SDK 特征**：桌面名（`2021 Keyboard and Wallpaper`）与换皮残留文案（`Simple Keyboard`、`KeyBoard-Colorful Life Settings`）存在品牌不一致。广告 SDK（AppLovin / 字节 / Facebook，`e.c.a.e.d0#<init>` 等）存在成对随机字符串资源混淆，并读取 `Settings.Secure` 的 `enabled_accessibility_services`（含 `"SpeechToTextAccessibilityService"` 字串）用于设备风控指纹画像，不触发设置跳转或无障碍诱导。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [McAfee Labs: Clever Billing Fraud Applications on Google Play — Etinu](https://www.mcafee.com/blogs/other-blogs/mcafee-labs/clever-billing-fraud-applications-on-google-play-etinu)
* **真实下载样本**：
  * 样本 SHA-256：`007587c4a84d18592bf4ef7ad828d5aaa7d50cadbbf8b0892590db48cca7487e`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Etinu_007587c4a84d1859.apk`
  * 原归档本地实体路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Etinu__007587c4a8.apk`
