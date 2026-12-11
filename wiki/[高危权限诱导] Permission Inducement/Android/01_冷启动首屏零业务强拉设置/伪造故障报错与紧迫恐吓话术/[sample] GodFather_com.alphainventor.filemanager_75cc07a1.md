# [sample] GodFather 土耳其语音乐与设置伪装木马（`com.alphainventor.filemanager` / `75cc07a1`）不可见方向符混淆与无障碍覆盖层样本剖析

* **攻击类型**：密码框诱导 · 基于不可见 Unicode 字符混淆、`TYPE_ACCESSIBILITY_OVERLAY` 无悬浮窗权限覆盖及录屏劫持的 Android 银行木马
* **活跃时间与地区**：2024 年（MalwareBazaar 捕获） · 土耳其语区（针对当地移动网银与加密钱包用户） · 同组对照样本覆盖 `75cc07a1af57` 与 `a6ed100ae42e` 两枚在野变体，DEX 体积 `4,538,732` 字节，声明 `24` 项系统权限
* **涉事软件与样本**：
  * **恶意家族**：`GodFather`
  * **核心实测样本（`75cc07a1`）**：包名 `com.alphainventor.filemanager`（冒用知名文件管理器包名），显示名 `'Ş\u200ea\u200er\u200ek\u200eı\xa0E\u200ev\u200er\u200ee\u200en\u200ei'`（在“Şarkı Evreni”中插入 9 个不可见 `U+200E` LRM 控制符与 `U+00A0` 不间断空格），`targetSdk=31`，签名证书为 AOSP 公开测试密钥 `android@android.com`（`2008-04-15`），无障碍服务类 `com.viber.voip.InputService`（冒充 Viber 通讯软件类名），SHA-256 `75cc07a1af57d9d2a9a06840a25d1b9b368b1ddd57d98bac9a5a5f2f4d0d931d`
  * **同源对照变体（`a6ed100ae42e`）**：包名 `com.motivities.grubroot`，桌面显示名留空（`app_name = ""`），内部字符串 `appname` 伪装为 `Settings` / `tr: Ayarlar`、`allow` 为 `İzin Ver`，`targetSdk=33`，伪造证书 `CN=drolls, O=Bedlingtonshire, ST=trampage`（`2024-07-11`），无障碍服务类 `com.motivities.grubroot.tatouays`
  * **高危权限与 API**：`BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`；DEX 命中 `dispatchGesture`、`performGlobalAction`、`findAccessibilityNodeInfosByViewId`、`findAccessibilityNodeInfosByText`、`getRootInActiveWindow`、`KeyguardManager`、`createScreenCaptureIntent`、`createVirtualDisplay`、`PackageInstaller$Session`、`TYPE_ACCESSIBILITY_OVERLAY`、`MediaProjection`
  * **本地样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/GodFather_75cc07a1af57_75cc07a1af57d9d2a9a06840a25d1b9b368b1ddd57d98bac9a5a5f2f4d0d931d.zip`；`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/GodFather_75cc07a1af57d9d2.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：字符混淆伪装与极简冷启动落盘

* **行为序列与强迫交互**：
  1. 样本 `75cc07a1af57` 冒用正版文件管理器包名 `com.alphainventor.filemanager` 并采用 AOSP 公开测试密钥签发，桌面应用名逐字嵌入 `U+200E`（LRM 左到右方向控制符）和 `U+00A0`（不间断空格）形成 `'Ş\u200ea\u200er\u200ek\u200eı\xa0E\u200ev\u200er\u200ee\u200en\u200ei'`，干扰字符串匹配与文本审计。
  2. 对照变体 `a6ed100ae42e` 则直接将桌面标签 `app_name` 设为 `""`（空字符串）隐藏桌面图标名称，并在内部资源中伪装为土耳其语系统“设置（`Ayarlar`）”。
  3. 样本冷启动进入空白启动页（`vivacissimoselftimer`），画面仅在白底居中显示紫色音符皇冠图标，无任何正常播放器功能界面。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段应用内诱导文字。

![阶段 1 实景（本机实拍）：SHA-256 75cc07a1af57 真机冷启动画面，白底屏幕中央仅展示紫色音符皇冠图标（Şarkı Evreni 启动页 vivacissimoselftimer），无任何功能说明](../../../../assets/samples/android/75cc07a1af57_raw_frame.png)

#### 阶段 2：假更新激活横幅与拒权回环强迫无障碍授权

* **行为序列与强迫交互**：
  1. 应用启动后自动跳转至 Android 系统无障碍设置列表（`Settings$AccessibilitySettingsActivity`），列表中显示可疑项 `Şarkı Evreni`（开关 `Off`），同时持续弹出“请激活以保持更新生效”的通知横幅诱使用户点击进入服务详情。
  2. 进入服务详情页后点击开启，系统弹出全权控制警告框（询问是否允许 `Şarkı Evreni` 完全控制设备，列明读取屏幕内容与代为执行操作）。
  3. 真机 UTG 实测表明，即使用户在警告弹窗点击 `Deny`（拒绝）退回启动页，样本仍会在约 `2s` 后触发回弹，并在 `5.5s` 内再次强制拉起系统无障碍设置列表（`RELAUNCHED_A11Y_SETTINGS`），形成强迫死循环。
  4. 变体中亦内置 `PackageInstaller$Session` 会话安装器调用能力，用于进一步绕过 Android 13+ 受限设置或投放后续组件。
* **真实诱骗原话 / 界面文案**：

> **【样本激活诱导通知横幅（真机实测截图内文本）】**
> * `"Şarkı Evreni: Please activate for updates to be active"`（Şarkı Evreni：请激活以使更新生效）
>
> **【对照变体 `a6ed100ae42e` 内部伪装界面词条（`strings.xml`）】**
> * `"Settings"` / `"Ayarlar"`（设置）
> * `"İzin Ver"`（允许）

![阶段 2 实景（本机实拍）：SHA-256 75cc07a1af57 完整 8 帧真机 UTG 状态流转图，依次展示冷启动页、自动跳转无障碍列表、弹出「Please activate for updates to be active」通知、服务详情与系统全权控制警告框，以及点击 Deny 拒权后 5.5 秒内强迫重拉无障碍设置页面](../../../../assets/samples/android/75cc07a1af57_utg_storyboard.png)

#### 阶段 3：利用 `TYPE_ACCESSIBILITY_OVERLAY` 瞬时注入高仿网银覆盖层

* **行为序列与强迫交互**：
  1. 获取 `com.viber.voip.InputService`（或 `tatouays`）无障碍权限后，木马利用 `accessibilityEventTypes="0xFFFFFFFF"` 实时监听前台窗口切换事件。
  2. 一旦检测到受害者打开目标移动网银或加密钱包应用，木马无需依赖单独引导开启 `SYSTEM_ALERT_WINDOW` 悬浮窗权限，即可直接调用 **`TYPE_ACCESSIBILITY_OVERLAY`** 窗口类型，在正版应用上方叠放全屏 WebView 登录表单与卡密核验页，窃取账号、登录口令、银行卡号及 CVV。
* **真实诱骗原话 / 界面文案**：原文未披露特定银行覆盖层逐字话术（覆盖层 HTML 由远端 C2 动态下发并渲染全屏登录与银行卡表单）。

![阶段 3 实景（同序列机制参照）：移动网银木马侦测目标应用切前台后压栈的通用 WebView 登录表单参照画面，含「Hey, Login Now」标题、账号输入框与「Next」按钮](../../../../assets/samples/android/b8ea74902684_utg_storyboard.png)

![阶段 3 实景（同序列机制参照）：套取登录口令后串联的二阶段银行卡核验 WebView 覆盖层参照画面，显示「Enter card details」、卡组织标识、「Card number」输入框及蓝色「Continue」按钮](../../../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

#### 阶段 4：锁屏 PIN 窃取、录屏劫持与无感盗刷

* **行为序列与强迫交互**：
  1. 在获取到无障碍覆盖与全权控制能力后，木马调用 `KeyguardManager` 探测或窃取锁屏 PIN/凭据，并通过 `createScreenCaptureIntent` 与 `createVirtualDisplay` 启动 `MediaProjection` 屏幕录制，实时窥视受害者屏幕动态及一次性验证码。
  2. 随后结合 `TYPE_ACCESSIBILITY_OVERLAY` 呈现黑屏/伪装等待遮罩，后台利用 `dispatchGesture` 与 `performGlobalAction` 在受害者设备上自动化点击完成转账与资金收割。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **APK 与 DEX 静态实证**：`75cc07a1af57` 为未加壳标准 APK，含 1 个 DEX（`4,538,732` 字节），`AndroidManifest.xml` 声明 `24` 项权限（含 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`）。
* **Unicode `Cf` 类方向控制符混淆**：桌面应用名字符序列为 `'Ş\u200ea\u200er\u200ek\u200eı\xa0E\u200ev\u200er\u200ee\u200en\u200ei'`，插入 9 个 `U+200E`（LRM）不可见格式化字符与 `U+00A0` 空格，使外观正常显示为 `Şarkı Evreni` 但精确字符串匹配失效。
* **无障碍服务全权 XML 配置（`res/xml/serviceconfig.xml` & `res/xml/preferences.xml`）**：
```xml
<accessibility-service
    android:accessibilityEventTypes="0xFFFFFFFF"
    android:accessibilityFeedbackType="0x00000010"
    android:notificationTimeout="50"
    android:accessibilityFlags="0x00000001"
    android:canRetrieveWindowContent="true"
    android:canRequestEnhancedWebAccessibility="true"
    android:canPerformGestures="true" />
```
* **免悬浮窗权限覆盖与远控 API 组合**：DEX 中明文命中 `AccessibilityNodeInfo`、`AccessibilityService`、`findAccessibilityNodeInfosByViewId`、`findAccessibilityNodeInfosByText`、`getRootInActiveWindow`、`dispatchGesture`、`performGlobalAction`、`TYPE_ACCESSIBILITY_OVERLAY`、`KeyguardManager`、`MediaProjection`、`createScreenCaptureIntent`、`createVirtualDisplay`、`PackageInstaller$Session`。其中 `TYPE_ACCESSIBILITY_OVERLAY` 允许无障碍服务直接挂载顶层覆盖窗口，跳过额外引导用户手动授权 `SYSTEM_ALERT_WINDOW` 的步骤。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原归档未附额外外部网页报告链接（归属家族事件：`[事件] GodFather虚拟化宿主与Herodotus与Sturnus与PromptSpy覆盖层木马.md`）。
* **真实下载样本**：
  * **SHA-256**：`75cc07a1af57d9d2a9a06840a25d1b9b368b1ddd57d98bac9a5a5f2f4d0d931d`
  * **本地样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/GodFather_75cc07a1af57_75cc07a1af57d9d2a9a06840a25d1b9b368b1ddd57d98bac9a5a5f2f4d0d931d.zip`；`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/GodFather_75cc07a1af57d9d2.apk`
