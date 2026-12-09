# [sample] Android BankBot 假宝石手游 Jewels Star Classic 抄袭 Google 服务条款诱导无障碍与假更新遮罩实样

* **攻击类型**：移动银行木马（Mobile Banking Trojan）· 休闲消除手游伪装潜伏（1 分钟延迟激活）、单按钮不可取消弹窗、整段抄袭 Google 服务条款作无障碍描述、`TYPE_SYSTEM_ALERT` 假系统更新进度遮罩及无障碍自动代点与防撤权
* **活跃时间与地区**：2017 年 9 月由 ESET（WeLiveSecurity）披露活跃分发（曾混入 Google Play 商店；`MalRadar_2014_2021` 样本池）；原文未披露本单包具体感染量或涉案金额
* **涉事软件与样本**：伪装应用 `Jewels Star Classic`（Unity 消除类手游外壳；`targetSdk=22`）；包名 `com.mygamejewelsclassic.app`（检测二阶段目标包 `com.w8fjgwopjmv.ngfes.app`；外部 `settingsActivity` 指向 `com.moba11y.basicaccessibilityservice.SettingsActivity`）；恶意家族 `BankBot`；签名证书 `Common Name: GameLab`；内置二阶段载荷路径 `assets/app.apk` -> `/Download/app.apk`；AndroidManifest 仅声明 10 项权限（`a11y=1`、`admin=0`、`vpn=0`，含 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`；无障碍服务类 `com.mygamejewelsclassic.app.MyAccessibilityService`；DEX 命中 `AccessibilityNodeInfo`、`a11y_find_by_id`、`a11y_find_by_text`、`a11y_global_action`、`a11y_window_content`、`keyguard_pin_check`、`package_installer_session`、`type_accessibility_overlay`）；SHA-256 `6e2efaf4f1895d6468e8b628ce20b361635094ee39f2451689b2ef5e36c6e8ea`；本地样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/BankBot_6e2efaf4f1895d64.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：休闲手游外壳冷启动与 1 分钟静默潜伏

* **行为序列与强迫交互**：
  1. 用户安装并启动 `Jewels Star Classic` 后，系统先弹出权限复核页请求访问文件媒体与电话权限，随后进入正常的 `UnityPlayerActivity` 消除游戏界面（经山景 `Loading...` 过渡至包含 `ARCADE` 与 `CLASSIC` 模式按钮的主菜单），运行期间游戏画面本身无任何可疑异常提示。
  2. 在后台，`AlarM.onReceive` 触发 `MyIntentService.onHandleIntent`，先调用 `TimeUnit.MINUTES.sleep(1L)` 延迟等待 1 分钟以躲避短时沙箱或初启人工审查；随后检测设备上是否已安装二阶段目标包 `com.w8fjgwopjmv.ngfes.app`，若未安装则以 `flags=268468224`（`FLAG_ACTIVITY_NEW_TASK | FLAG_ACTIVITY_NO_ANIMATION`）强行拉起 `Main2Activity`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段额外诱骗文案（游戏主界面仅呈现正常游戏 UI）。

![阶段 1 实景（本样本实拍 UTG 序列）：应用先经系统权限复核申请文件媒体与电话权限，随后正常加载 Unity 消除游戏 Loading 页及 ARCADE/CLASSIC 主菜单，同时在后台执行 1 分钟潜伏计时](../../../../assets/samples/android/6e2efaf4f189_utg_storyboard.png)

#### 阶段 2：不可取消单按钮“Google Service”弹窗诱跳无障碍设置

* **行为序列与强迫交互**：
  1. `Main2Activity` 采用 `Theme.DeviceDefault.Light.Dialog.NoActionBar` 系统对话框样式，在检测到 `SDK_INT >= 19` 且默认短信应用（`Telephony.Sms.getDefaultSmsPackage()`）不等于自身包名时，弹出 `setCancelable(false)` 的原生 `AlertDialog`。
  2. 弹窗以“Google 服务”为名恐吓用户“为使应用正常工作，请启用 Google 服务！”，仅提供唯一 `"OK"` 按钮，无任何取消、跳过或返回出口。
  3. 点击 `"OK"` 后，`p.onClick` 直接调用 `startActivityForResult(new Intent("android.settings.ACCESSIBILITY_SETTINGS"), 1)` 并 `finish()` 自身，将用户送入系统无障碍列表。若用户拒权退出，后台 `AlarM` 与 `MyIntentService` 每轮延迟 60 秒后再次重弹 `Main2Activity`。
* **真实诱骗原话 / 界面文案**：

> **【原生弹窗引导文案（`Main2Activity.onCreate` 经 `c.H` / `n.ALLATORIxDEMO` XOR 解密）】**
> * 标题：`"Google Service"`（中文直译：Google 服务）
> * 正文：`"For applications to work properly, enable Google Service!"`（中文直译：为使应用正常工作，请启用 Google 服务！）
> * 唯一按钮：`"OK"`（中文直译：确定）

#### 阶段 3：整段抄袭 Google 服务条款掩饰说明 + 假更新半透明遮罩

* **行为序列与强迫交互**：
  1. 在系统无障碍服务列表中，`MyAccessibilityService` 将服务显示名 `android:label` 伪造为 `"Google Service"`，并在说明字段 `android:description`（`@string/aa`）中**整段抄袭正版 Google 服务条款原文**，利用长篇官方条款制造的阅读疲劳，将高危无障碍全控授权伪装成同意 Google 官方条款。
  2. 与此同时，跳转设置前后 `MainActivity.onCreate`（`onStart` 睡 3 秒后移除）与 `HUD` 服务（接收 extra `"gus"` 挂载、`"del"` 移除）分别通过 `WindowManager.addView` 以 `TYPE_SYSTEM_ALERT(2003)`、`alpha=0.75` 全屏叠放 `res/layout/floatingview.xml`，显示 `"Google service update"`、进度条与 `"Wait..."`，在真实界面上方营造系统正在更新的假象并干扰用户操作。
* **真实诱骗原话 / 界面文案**：

> **【假系统更新全屏遮罩文案（`res/layout/floatingview.xml`）】**
> * `"Google service update"`（中文直译：Google 服务更新）
> * `"Wait..."`（中文直译：请稍候……）
>
> **【系统无障碍列表服务说明原文（`res/values*/strings.xml` `key=aa`，整段抄袭 Google 服务条款）】**
> * `"The Services are provided by Google Inc. (“Google”), located at 1600 Amphitheatre Parkway, Mountain View, CA 94043, United States. By using our Services, you are agreeing to these terms. Please read them carefully. Our Services are very diverse, so sometimes additional terms or product requirements (including age requirements) may apply. Additional terms will be available with the relevant Services, and those additional terms become part of your agreement with us if you use those Services. You must follow any policies made available to you within the Services. Don’t misuse our Services. For example, don’t interfere with our Services or try to access them using a method other than the interface and the instructions that we provide. You may use our Services only as permitted by law, including applicable export and re-export control laws and regulations. We may suspend or stop providing our Services to you if you do not comply with our terms or policies or if we are investigating suspected misconduct. ..."`（中文直译：服务由位于美国加州山景城 1600 Amphitheatre Parkway 的 Google Inc. 提供。使用我们的服务即表示您同意这些条款，请仔细阅读……请勿滥用我们的服务……）

#### 阶段 4：自动代点确认、连发返回键防撤权与释放二阶段银行窃密载荷

* **行为序列与强迫交互**：
  1. 无障碍服务获权或激活后，`MyAccessibilityService.onServiceConnected` 将服务配置扩容至 `flags=91`、`eventTypes=-1` 全量事件监听，并将包内 `assets/app.apk` 释放至 `/Download/app.apk`。
  2. `onAccessibilityEvent` 持续监听 `com.android.settings:id/main_content`，自动遍历节点执行 `performAction(16)` 开启目标开关并查找点击 `android:id/button1` 完成确认；当 `L==-1` 时连续发出 3 次 `performGlobalAction(1)`（模拟返回键）把用户压回设置页或阻止撤销权限。
  3. 随后借助 `package_installer_session` 代点安装二阶段载荷并结合 `keyguard_pin_check`、`type_accessibility_overlay` 能力，在目标网银及打车/支付应用切入前台时弹出现场高仿 WebView 登录与银行卡核验覆盖层窃取凭据。
* **真实诱骗原话 / 界面文案**：原文未披露二阶段覆盖层具体逐字话术。

![阶段 4 实景（同行为序列真机实拍参照）：侦测目标应用切前台后压栈的通用 WebView 登录覆盖层（示例如 Chameleon 同序列样本中渲染“Hey, Login Now”“Employee ID”“Next”与“Forgot password?”表单）](../../../../assets/samples/android/b8ea74902684_utg_storyboard.png)

![阶段 4 实景（同行为序列包内提取参照）：移动网银覆盖层二阶段银行卡号核验表单（白底网页显示“Enter card details”、卡组织图标、“Card number”输入框与蓝色“Continue”按钮）](../../../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **未加壳明文 DEX 结构**：经本地二进制取证校验，该 APK 未检测到商用加壳器，含 1 个 `classes.dex`（`2,797,348` 字节），Manifest 仅声明 10 项权限却涵盖完整的无障碍自点与二阶段投放窃密能力。
* **单字节 XOR 字符串混淆**：引导关键常量经单字节异或混淆以规避明文关键字扫描（`c.H` 使用 `'|'` / `'}'`，`n.ALLATORIxDEMO` 使用 `0x09` / `0x13` 按末位交替逐字符异或），静态解密可完整还原 `'android.settings.ACCESSIBILITY_SETTINGS'`、`'For applications to work properly, enable Google Service!'`、`'Google Service'`、`'app.apk'`、`'/Download/app.apk'`、`'com.w8fjgwopjmv.ngfes.app'`、`'com.android.settings:id/main_content'` 与 `'android:id/button1'`。
* **核心代码锚点**：
  * `com.mygamejewelsclassic.app.AlarM#onReceive` / `MyIntentService#onHandleIntent`：延迟 1 分钟校验 `com.w8fjgwopjmv.ngfes.app` 并拉起 `Main2Activity`。
  * `com.mygamejewelsclassic.app.Main2Activity#onCreate` 与 `p#onClick`：构建 `setCancelable(false)` 单 `OK` 按钮对话框并跳转无障碍设置。
  * `res/layout/floatingview.xml`、`MainActivity#ALLATORIxDEMO` 与 `HUD#ALLATORIxDEMO`：使用 `TYPE_SYSTEM_ALERT(2003)`、`alpha=0.75` 全屏挂载假 Google 更新遮罩。
  * `res/xml/accessibility_service_config.xml` 与 `res/values*/strings.xml`（`key=aa`）：引用 Google 服务条款原文作 `android:description`，`accessibilityEventTypes=typeAllMask`、`canRetrieveWindowContent=true`，`settingsActivity` 指向外部类 `com.moba11y.basicaccessibilityservice.SettingsActivity`。
  * `com.mygamejewelsclassic.app.MyAccessibilityService#onServiceConnected` / `#onAccessibilityEvent`：释放 `assets/app.apk`、自动点击 `android:id/button1` 并连发 3 次 `performGlobalAction(1)` 阻止用户退出与撤权。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Banking Trojan Returns to Google Play (WeLiveSecurity / ESET, 2017-09-25)](https://www.welivesecurity.com/2017/09/25/banking-trojan-returns-google-play/)
* **真实下载样本**：
  * 完整 SHA-256：`6e2efaf4f1895d6468e8b628ce20b361635094ee39f2451689b2ef5e36c6e8ea`
  * 本地 `样本总库_All_Samples` 路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/BankBot_6e2efaf4f1895d64.apk`（另一持久化实样路径：`无障碍权限诱导攻击/datasets/android/样本库/恶意样本/BankBot__6e2efaf4f1.apk`）
