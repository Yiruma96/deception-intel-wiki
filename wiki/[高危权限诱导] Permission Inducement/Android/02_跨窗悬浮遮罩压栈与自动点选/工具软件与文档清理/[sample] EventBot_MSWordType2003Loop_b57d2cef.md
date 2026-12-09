# [sample] EventBot（`com.example.eventbot` / `b57d2cef`）仿冒 Microsoft Word 权限诱导与 `type=2003` 后台浮窗循环机制剖析

* **攻击类型**：密码框诱导（Android 移动网银覆盖层与短信窃取木马 + 仿冒 Microsoft Word 品牌功能依赖恐吓 + 后台线程系统浮窗循环索权）
* **活跃时间与地区**：2020 年首次捕获（在野移动银行木马家族） · 面向欧美及国际 Android 英语用户 · 未加固 APK 体积 `1,979,725` 字节（内含 1 个未加固 DEX，大小 `2,796,904` 字节）
* **涉事软件与样本**：
  * **恶意家族**：EventBot
  * **应用包名与伪装名称**：`com.example.eventbot` / 桌面与系统列表显示为 `Microsoft Word`（使用伪装 Word 图标 `ic_launcher`）
  * **SHA-256**：`b57d2cef4419ca3dfac736825dc0e444e52d22bb517ca185d415f13af856d966`
  * **核心类名缩写混淆**：`func`（含 `func.doActivity`）、`cfg`、`events`、`activity`（含 `sendShortMsg`、`.recvPushMsg`）
  * **C2 与钓鱼 URL 边界**：静态样本字节级扫描未提取到硬编码 C2 或外连钓鱼 URL（`urls` 字段为空）
  * **高危权限与组件**：`BIND_ACCESSIBILITY_SERVICE`、`AccessibilityService`、`AccessibilityNodeInfo`、`SYSTEM_ALERT_WINDOW`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_INSTALL_PACKAGES`、`MediaProjection`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒 Microsoft Word 品牌投放与冷启动自隐蔽

* **行为序列与强迫交互**：
  1. 攻击者将恶意 APK 的桌面显示名与图标直接伪装为办公软件 `Microsoft Word`（使用 Word 图标 `ic_launcher`），但底层构建包名仍保留原始工程名 `com.example.eventbot`，存在显性包名与品牌身份错配。
  2. 静态与逆向分析显示，应用冷启动后会立即调用 `finish()` 隐藏自身主界面，转而在后台驻留服务中通过 `while(true)` 循环线程接管界面调度，规避常规静态启动页审查。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：实机运行期文件/短信授权提示与重拉循环（真机 UTG 实测）

* **行为序列与强迫交互**：
  1. 在真机 UTG 实测环境（共捕获 `8` 帧画面）中，启动伪装的 `Microsoft Word` 后，系统权限控制界面 `ReviewPermissionsAct` 立即弹出权限申请页，以蓝底白色 `W` 图标请求授予 `Files and media`（文件与媒体）和 `SMS`（发送与查看短信）两项敏感权限。
  2. 测试人员点击 `Cancel` 拒绝授权后退回桌面启动器（`NexusLauncherActivit`）；随后通过重新打开包名及触发 `func.doActivity`、`sendShortMsg`、`.recvPushMsg` 等入口，系统再次连续拉起相同的 `Choose what to allow Microsoft Word to access` 权限页。
  3. 需要如实说明的是：本次真机沙箱测试归属「跑通 UTG 但未触发无障碍」池——在真机 UTG 流程中核心无障碍引导页与 `type=2003` 悬浮循环未能完整触发闭环，仅观测到上述文件与短信权限反复拉起行为。
* **真实诱骗原话 / 界面文案**：

> **【真机实测 `ReviewPermissionsAct` 权限申请界面原文】**
> * `"Choose what to allow Microsoft Word to access"`（选择允许 Microsoft Word 访问的内容）
> * `"Files and media: access photos, media, and files on your device"`（文件和媒体：访问设备上的照片、媒体和文件）
> * `"SMS: send and view SMS messages"`（短信：发送和查看短信）

![阶段 2 实景（本机实拍）：真机 UTG 8 帧实采过程（伪装 Microsoft Word 反复拉起 ReviewPermissionsAct 请求 Files and media 与 SMS 权限，点 Cancel 返回桌面后再次被拉起）](../../../../assets/samples/android/b57d2cef4419_utg_storyboard.png)

#### 阶段 3：后台 15 秒 `type=2003` 不可取消悬浮引导与“不开启无法运行”恐吓（逆向机制）

* **行为序列与强迫交互**：
  1. 结合对样本逻辑与同类 EventBot 机制的逆向剖析，当后台条件满足时，后台服务 `while(true)` 线程每隔 `15` 秒拉起自建 Activity，弹出配置了 `setCancelable(false)` 且窗口类型为 `setType(2003)`（旧式系统级悬浮窗）的 WebView 弹窗。
  2. 该引导页以 `Microsoft Word` 身份配合图文说明教导用户进入系统无障碍设置列表启用同名服务 `Microsoft Word`，唯一操作按钮直跳 `ACCESSIBILITY_SETTINGS`；若用户拒绝开启，后台线程继续每 15 秒无限重弹浮窗。
  3. 同时，样本在无障碍服务说明中将权限缺失包装为办公软件自身功能障碍（借用类似系统依赖口吻声称不开启将导致 Microsoft Word 无法正常运行），向受害者施加心理压迫。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务说明局部原文】**
> * `"Microsoft Word will not work correctly"`（Microsoft Word 将无法正常运行）

#### 阶段 4：金融凭据覆盖层、短信验证码拦截与锁屏/录屏窃密

* **行为序列与强迫交互**：
  1. 样本 DEX 内静态明文包含 `password`、`login`、`signin`、`sign-in`、`bank` 等典型银行登录界面字符串，配合 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`READ_SMS`/`RECEIVE_SMS`、`MediaProjection` 与 `REQUEST_INSTALL_PACKAGES` 权限组合。
  2. 获权后木马可监听前台金融应用并覆盖 WebView 登录及卡密核验表单，同时借助短信读取与屏幕捕获能力窃取银行登录口令、支付信息、OTP 短信及锁屏 PIN 码。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（以下两图为同类 Android WebView 账密及银行卡核验覆盖层行为序列参照）。

![阶段 4 实景（同序列参照实拍）：Android 恶意样本 WebView 登录表单覆盖层行为序列参照（页面显示 Hey, Login Now、输入框、Next 提交按钮及 Forgot password? 链接）](../../../../assets/samples/android/b8ea74902684_utg_storyboard.png)

![阶段 4 实景（同序列参照实拍）：二阶段银行卡核验 WebView 覆盖层参照（白底页面显示 Enter card details、American Express/Visa/MasterCard 等卡组织图标、Card number 输入框及蓝色 Continue 按钮）](../../../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **APK 与 DEX 静态取证锚点**：
  * 未加固标准 APK（1 个 DEX，体积 `2,796,904` 字节，无商业加壳特征），APK 总大小 `1,979,725` 字节。
  * 静态敏感权限与组件命中：`BIND_ACCESSIBILITY_SERVICE`、`AccessibilityService`、`AccessibilityNodeInfo`、`SYSTEM_ALERT_WINDOW`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_INSTALL_PACKAGES`、`MediaProjection`。
  * 静态口令 UI 字符串命中：`password`、`login`、`signin`、`sign-in`、`bank`（注：样本中未检出硬编码 C2 URL）。
* **类混淆与诱导实现特征**：
  * 身份错配：包名 `com.example.eventbot` vs 桌面图标 `ic_launcher` 与显示名 `Microsoft Word`。
  * 简写类名与入口：`func`（`func.doActivity`）、`cfg`、`events`、`activity`（`sendShortMsg`、`.recvPushMsg`）。
  * 反沙箱与强迫弹窗特征：冷启动即 `finish()`，后台服务线程轮询拉起 `setCancelable(false)` + `setType(2003)` 悬浮 WebView（注：真机 UTG 测试中核心无障碍诱导与 15 秒循环未在沙箱闭环复现，属于静态与动态行为存在边界的样本）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无新增独立外部网页报告（本档案为本地在野 APK 静态逆向与真机 UTG 实测记录，母事件详见同目录 `[事件] ERMAC v3.0 源码泄露与700+银行加密应用覆盖木马.md`）
* **真实下载样本**：
  * 完整 SHA-256：`b57d2cef4419ca3dfac736825dc0e444e52d22bb517ca185d415f13af856d966`
  * 样本总库归档路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/EventBot_b57d2cef4419ca3d.apk`
  * 本地磁盘路径：[EventBot__b57d2cef44.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/EventBot__b57d2cef44.apk) ｜ 真机 UTG 目录：[EventBot__b57d2cef44](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/EventBot__b57d2cef44)
