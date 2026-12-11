# [sample] Android Ghimob 伪装在线 PDF 系统银行木马样本（80c29c90：字体资源键藏密文与显式直跳无障碍设置）

* **攻击类型**：Android 银行覆盖层木马与无障碍键盘记录窃密（`Ghimob` 家族 · 伪装“在线 PDF 系统组件”冷启动显式直跳无障碍详情页 + 拒权循环 + 银行应用密码采集）
* **活跃时间与地区**：2020 年 · 主要针对巴西银行及金融支付应用（监控 100+ 巴西银行/支付包名，界面与采集词为葡萄牙语；本档案为单体在野 APK 静态逆向实样，原文未披露该单包独立感染量与涉案金额）
* **涉事软件与样本**：
  * 伪装应用与桌面名：`Habilite o sistema online PDF`（伪装为系统级“在线 PDF 系统 / 系统插件”，包内无任何 PDF 功能）
  * 包名与基础信息：`com.sysdroidpack.addons`（`targetSdkVersion` 27，`minSdkVersion` 24，体积 `997,681` 字节，未加壳单 DEX `963,256` 字节）
  * 恶意家族：`Ghimob`
  * 签名证书主体：`Common Name: zzqq, Organizational Unit: sina, Organization: coder, Locality: be, State/Province: beijing, Country: 86`
  * 无障碍服务组件：`com.sysdroidpack.addons.a3k`（配置 `res/xml/serg.xml`，未声明独立 `android:label`，系统无障碍列表与 `android:description` 均显示应用名 `Habilite o sistema online PDF`；能力位 `canRetrieveWindowContent=true`、`canPerformGestures=true`、`isAccessibilityTool=false`、全局通配监听）
  * 高危权限与原生能力：`AndroidManifest.xml` 实测声明 10 项权限（含 `BIND_ACCESSIBILITY_SERVICE`、`DISABLE_KEYGUARD`、`GET_ACCOUNTS`、`RECEIVE_BOOT_COMPLETED`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`WAKE_LOCK` 等，未声明 `SYSTEM_ALERT_WINDOW`）；DEX 明文命中 `AccessibilityService`、`AccessibilityNodeInfo`、`dispatchGesture`、`WindowManager.addView` 及 `password`/`login`/`credential`/`webview` 相关字符串，包内无静态 HTML 覆盖资产
  * 样本哈希与本地归档：`SHA-256: 80c29c908818ebeec6d1f12e4c73019cbac7c8b3f5f06c43d6914242c21cb136`（本地样本总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Ghimob_80c29c908818ebee.apk`；原样本路径：`无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Ghimob__80c29c9088.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装安装、反调试自杀与冷启动静默判定

* **行为序列与强迫交互**：
  1. 攻击者以系统插件包名 `com.sysdroidpack.addons` 和葡语名称 `"Habilite o sistema online PDF"`（启用在线 PDF 系统）诱导用户安装。
  2. 用户点击桌面图标进入 `com.sysdroidpack.addons.mok#onCreate()`（父类 `q.l`/`g.k` 为壳式基类）时，首先执行 `mok#l()` 模拟器检测及 `Debug.isDebuggerConnected()` / `FLAG_DEBUGGABLE` 检测，命中即执行 `finish() + killProcess()` 静默退出。
  3. 通过检测后调用 `setContentView`，将界面上的两个控件通过 `setVisibility(8)` 全部隐藏，使其呈现为无可见业务功能的空壳窗口，并注册 30 分钟周期 `Timer(U)` 定时重新拉起。
  4. 紧接着 `mok#onResume()` 调用 `mok#o()` 读取 `Settings.Secure` 的 `accessibility_enabled` 与 `enabled_accessibility_services`，比对 `com.sysdroidpack.addons/a3k` 是否在列；若已开启则直接隐藏控件并 `finish()` 驻留后台，未开启则转入强制授权流程。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段页面内的额外正文文案（`mok` 界面控件被 `setVisibility(8)` 隐藏，仅保留应用标题 `"Habilite o sistema online PDF"`）。

#### 阶段 2：常驻通知施压与显式直跳系统无障碍详情页

* **行为序列与强迫交互**：
  1. 在 `mok#onResume()` 判定无障碍未开启后，首先调用 `x.T#J(this, getString(0x7F0B00BB), "")` 在通知栏创建渠道为 `channel_111100` 的常驻通知（标记含 `FLAG_ONGOING_EVENT`，用户无法手动滑动清除，点击即通过 `PendingIntent` 以 `FLAG_ACTIVITY_NEW_TASK | CLEAR_TOP` 拉回 `mok`）。
  2. 样本不弹任何自绘说明弹窗、不加载本地或远端教学 HTML，而是紧接调用 `Intent.setComponent(new ComponentName("com.android.settings", "com.android.settings.Settings$AccessibilityInstalledServiceActivity"))` 发起 `startActivityForResult(..., 333)`，直接将用户推入系统无障碍“已安装的服务”页面（异常兜底走隐式 `android.settings.ACCESSIBILITY_SETTINGS`）。
  3. 系统无障碍列表中该服务未设置独立 `android:label`，直接回退显示应用名 `"Habilite o sistema online PDF"`，且 `res/xml/serg.xml` 的 `android:description` 同样为 `"Habilite o sistema online PDF"`，用户无法从列表中分辨其真实用途为银行键盘记录木马。
* **真实诱骗原话 / 界面文案**：

> **【常驻通知标题、应用名与无障碍列表服务名/说明（`resId 0x7F0B00BB` & `res/xml/serg.xml`）】**
> * `"Habilite o sistema online PDF"`（启用在线 PDF 系统）
>
> **【跳转无障碍页前解码提示串（`abc_font_family_display_10_15` 经 `x.T.E(this, 15)` 解密）】**
> * `"Ative as configurações de acessibilidade: "`（启用无障碍设置：）

![阶段 2 实景（同序列真机参照）：Android 系统无障碍服务列表与全权控制授权弹窗 7 步 UTG 流转对照（画面所示服务为同序列样本 Protezione Cliente，点击进入无描述服务详情页后弹出“Allow ... to have full control of your device?”授权框，用于对照说明本样本直跳系统无障碍设置后的授权交互形态）](../../../../assets/samples/android/0960616a0aeb_utg_storyboard.png)

#### 阶段 3：拒权返回死循环与 30 分钟定时回拉

* **行为序列与强迫交互**：
  1. 用户在系统无障碍设置页未开启服务而点击返回键时，`mok#onActivityResult(333, RESULT_CANCELED)` 立即以 `FLAG_ACTIVITY_NEW_TASK` 再次发送 `ACTION_ACCESSIBILITY_SETTINGS`，调用 `startActivityForResult(..., 20)` 强行把用户推回系统无障碍页。
  2. 同时 `onCreate()` 注册的 `Timer(U)` 每隔 30 分钟自动重发常驻通知并重启 `mok`。全链路不提供任何“跳过 / 取消 / 手动模式 / 仅观看模式”等良性降级出口，用户只能开启服务或强杀进程。
* **真实诱骗原话 / 界面文案**：

> **【拒权后常驻通知与重复拉起标题】**
> * `"Habilite o sistema online PDF"`（启用在线 PDF 系统）

#### 阶段 4：获权秒退设置页并监测 100+ 巴西银行实施窃密

* **行为序列与强迫交互**：
  1. 用户开启无障碍服务后，系统回调 `com.sysdroidpack.addons.a3k#onServiceConnected()`，木马立即连续调用 `performGlobalAction(1)`（`HOME`）与 `performGlobalAction(2)`（`BACK`）主动压掉并退出系统设置页，防止用户在设置页停留核对或撤权，同时在 `filesDir` 写入 `ok` / `ocult.log` 标记。
  2. 服务将 `serviceInfo.flags` 设为 `119`（含过滤按键与读取窗口内容）、`eventTypes = -1`，并调用 `a3k#g()` 中的 `WindowManager.addView` 叠加程序化绘制的自有浮层，在线程池中监听 100 余个巴西银行与支付应用包名，采集 `SENHA`（密码）及控件文本/描述/类名，并识别电源菜单项（`Desligar` / `Reiniciar`）以防关机或阻断干预。
  3. 需说明的是，该样本 `AndroidManifest.xml` 中未声明 `SYSTEM_ALERT_WINDOW` 权限且包内不存在静态内置 HTML 覆盖文件，其凭据表单（字节串含 `password`、`login`、`credential`、`webview`）依赖运行时无障碍采集与动态/远端投递形态完成窃密。
* **真实诱骗原话 / 界面文案**：

> **【`resources.arsc` 解密后采集与电源拦截关键词（索引 96、119–122 及 `a3k` 采集模板）】**
> * `"SENHA"`（密码）
> * `"[TEXTO: / [DESCRICAO: / [CLASSE:"`（采集模板标记：文本 / 描述 / 类名）
> * `"Desligar / Reiniciar / DESLIGAR / REINICIAR"`（关机 / 重启，用于电源菜单识别与拦截）

![阶段 4 实景（同序列真机参照）：WebView 全屏账号登录覆盖层示例（来自 Chameleon 样本实采：画面显示“Hey, Login Now”标题、“Employee ID”输入框、蓝色“Next”按钮及“Forgot password?”链接，第 6 帧跳转至“Document”标题与蓝色三人图标页，用于对照说明目标应用切前台时压栈伪造登录表单的窃密形态）](../../../../assets/samples/android/b8ea74902684_utg_storyboard.png)

![阶段 4 实景（同序列实样提取参照）：银行卡信息窃取 WebView 覆盖层示例（画面显示白底网页“Enter card details”标题、American Express / Visa / MasterCard / Diners Club / Discover / JCB 卡组织图标、“Card number”输入框与蓝色“Continue”按钮，对应网银木马二阶段卡密核验窃取页面）](../../../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **AndroidX 字体资源键名伪装加密**：
  * 全包未商用加壳，DEX 仅含 `mok`、`a3k`、`r0st` 3 个核心自有类（字符串解密工具为 `x.T`），但将全部运行期界面文案、采集关键词及系统标识串写入 `resources.arsc`，并将资源键名伪装成 AndroidX 字体资源名 `abc_font_family_display_10_<n>`，值采用 Base64 + 自定义双字母算术编码（固定偏移 `666`），由 `x.T.v()` / `x.T.E()` 在运行时解码还原，借此规避基于常见 `strings` 的静态特征匹配。
* **极简权限轮廓与直跳系统组件**：
  * `AndroidManifest.xml` 实测仅声明 10 项权限（如 `BIND_ACCESSIBILITY_SERVICE`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`DISABLE_KEYGUARD`、`GET_ACCOUNTS`、`RECEIVE_BOOT_COMPLETED`、`WAKE_LOCK`），未声明 `SYSTEM_ALERT_WINDOW`，降低安装时权限风险暴露；服务 `<service>` 不设独立 `android:label` 而借应用名顶替，且获权瞬间使用 `performGlobalAction(1)`/`(2)` 离开设置页实现反取证。
* **核心代码与配置锚点**：
  * `com.sysdroidpack.addons.mok#onCreate` / `mok#l`：反调试与模拟器检测、隐藏控件、`Timer(U)` 30 分钟定时唤醒。
  * `com.sysdroidpack.addons.mok#onResume` / `mok#o` / `x.T#J`：校验无障碍状态、发送 `channel_111100` `FLAG_ONGOING_EVENT` 常驻通知、显式 `ComponentName` 跳 `Settings$AccessibilityInstalledServiceActivity`。
  * `com.sysdroidpack.addons.mok#onActivityResult`：`requestCode == 333` 返回 `RESULT_CANCELED` 后立即以 `FLAG_ACTIVITY_NEW_TASK` 重跳 `ACTION_ACCESSIBILITY_SETTINGS`（`requestCode == 20`）。
  * `com.sysdroidpack.addons.a3k#onServiceConnected` / `a3k#onAccessibilityEvent` / `a3k#g`：秒退设置页、写入 `ocult.log`、监听 100+ 巴西银行/支付应用并调用 `WindowManager.addView`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Ghimob: Tetrade threat moves to mobile devices (Kaspersky Securelist)](https://securelist.com/ghimob-tetrade-threat-mobile-devices/99228/)
  * 关联事件档案：[[事件] BanBra巴西银行木马伪装Defensor Digital数字防护借Firebase实时操控无障碍覆盖窃密案](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/wiki/[密码框诱导] Credential Phishing/[事件] BanBra巴西银行木马伪装Defensor Digital数字防护借Firebase实时操控无障碍覆盖窃密案.md)
* **真实下载样本**：
  * `SHA-256: 80c29c908818ebeec6d1f12e4c73019cbac7c8b3f5f06c43d6914242c21cb136`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Ghimob_80c29c908818ebee.apk`
  * 原始样本与静态审计目录：[Ghimob__80c29c9088.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Ghimob__80c29c9088.apk) ｜ [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/Ghimob__80c29c9088/静态审计报告.md)
