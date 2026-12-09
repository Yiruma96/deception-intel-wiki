# [sample] Android GodFather 跨品牌仿冒海贝音乐与 Viber 无障碍银行木马样本（3bbef6f3：7×U+200E 零宽混淆与虚拟屏覆盖窃密）

* **攻击类型**：Android 银行覆盖层木马、无障碍手势劫持与虚拟屏窃密（`GodFather` 家族 · 跨品牌包名/服务名仿冒 + `7×U+200E` 零宽字符应用名隐身 + 虚拟显示/录屏/锁屏凭据窃取）
* **活跃时间与地区**：2023 年 1 月 17 日首次捕获 · 应用名显示为土耳其语 `"DEHA Müzik"`（本档案为在野单体 APK 静态逆向实样，原文未披露该单包独立感染量与涉案金额）
* **涉事软件与样本**：
  * 伪装应用与桌面名：包名仿冒国产无损播放器海贝音乐 `com.hiby.music`，桌面显示名为 `'D\u200eE\u200eH\u200eA\xa0M\u200eü\u200ez\u200ei\u200ek'`（肉眼渲染为土耳其语音乐应用名 `DEHA Müzik`，实则夹杂 7 枚零宽字符 `U+200E` 与 1 枚不间断空格 `U+00A0`）
  * 跨品牌无障碍服务：`com.viber.voip.InputService`（在包名仿冒 `com.hiby.music` 的同时，无障碍服务组件名却跨品牌仿冒即时通讯应用 Viber）
  * 基础信息：`targetSdkVersion` 31，APK 体积 `4,677,804` 字节，未加壳单 DEX `4,552,640` 字节；携带原生动态库 `libviber.so` 与 `libjson.so`
  * 恶意家族：`GodFather`
  * 签名证书主体：`Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: California, Country: US`（公开泄露的 AOSP 平台测试签名密钥）
  * 高危权限与原生能力：`AndroidManifest.xml` 声明 24 项权限（含 `BIND_ACCESSIBILITY_SERVICE`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`SYSTEM_ALERT_WINDOW` 等，未申请设备管理器与 VPN 权限）；DEX 字节明文命中 `AccessibilityService`、`AccessibilityNodeInfo`、`dispatchGesture`、`performGlobalAction`、`KeyguardManager`、`MediaProjection`（`createScreenCaptureIntent`）、`createVirtualDisplay`、`TYPE_ACCESSIBILITY_OVERLAY` 及 `PackageInstaller$Session`
  * 样本哈希与本地归档：
    * 解包 APK `SHA-256: 3bbef6f36e2e673df2620a01463f9b598d0f70c76f450601ec29873d8eba5b7a`
    * 原始加密归档 ZIP `SHA-256: fed2c229c9f25858c4c5ddf39bc9f3e12f5c5d9bc5bece9690472d10d6b6c543`（密码 `infected`）
    * 本地样本总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/GodFather_3bbef6f36e2e673d.apk`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/GodFather_3bbef6f36e2e_3bbef6f36e2e673df2620a01463f9b598d0f70c76f450601ec29873d8eba5b7a.zip`（原样本库路径：`诱骗类调研wiki/corpus/samples/unpacked/3bbef6f36e2e673d/3bbef6f36e2e673df2620a01463f9b598d0f70c76f450601ec29873d8eba5b7a.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：跨品牌包名伪装与零宽控制符隐身投放

* **行为序列与强迫交互**：
  1. 攻击者将木马包名设置为知名音乐播放器包名 `com.hiby.music`，同时在应用显示名称中向每个字符之间嵌入 7 枚不可见 Unicode 从左至右标记（`U+200E`，LRM）及 1 枚不间断空格（`U+00A0`，NBSP），构造出 `'D\u200eE\u200eH\u200eA\xa0M\u200eü\u200ez\u200ei\u200ek'`。
  2. 受害者手机桌面及应用列表中仅看到正常的土耳其语音乐应用名 `DEHA Müzik`，借此绕过基于明文字符串的常规黑名单匹配与人工排查。
* **真实诱骗原话 / 界面文案**：

> **【桌面显示名称（含 7× `U+200E` 与 `U+00A0` 不可见字符）】**
> * `"D\u200eE\u200eH\u200eA\xa0M\u200eü\u200ez\u200ei\u200ek"`（肉眼视觉呈现：`DEHA Müzik`）

#### 阶段 2：诱导进入系统无障碍服务授权（伪装 Viber 输入服务）

* **行为序列与强迫交互**：
  1. 应用运行后利用 `QUERY_ALL_PACKAGES` 等高危权限清单结合无障碍服务引导流程，诱导用户在系统无障碍设置中开启其内置的无障碍服务组件 `com.viber.voip.InputService`。
  2. 该服务在包名 `com.hiby.music` 下跨品牌冒用 `Viber` 组件标识，索取完整无障碍控制权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段应用内引导弹窗的具体文字话术（仅记录桌面显示名及无障碍服务类名 `com.viber.voip.InputService`）。

![阶段 2 实景（同序列真机参照）：Android 系统无障碍服务列表与全权控制授权弹窗 7 步 UTG 流转对照（画面所示服务为同序列样本 Protezione Cliente，展示从系统 Accessibility 列表进入服务详情并弹出“Allow ... to have full control of your device?”授权框的交互流，用于对照说明本样本诱导开启系统无障碍开关的授权环节）](../../assets/samples/android/0960616a0aeb_utg_storyboard.png)

#### 阶段 3：目标银行监测、虚拟屏创建与覆盖层凭据窃取

* **行为序列与强迫交互**：
  1. 获权开启无障碍服务后，木马通过 `a11y_window_content` 与 `a11y_find_by_id/text` 实时监测前台窗口切换，精准识别目标金融与银行应用切至前台的时机。
  2. 依托 DEX 内集成的 `TYPE_ACCESSIBILITY_OVERLAY` 与 `SYSTEM_ALERT_WINDOW` 覆盖能力，在合法银行应用界面之上渲染伪造登录表单与银行卡核验页窃取账密，同时利用 `KeyguardManager` 原语拦截或窃取锁屏 PIN 凭据。
* **真实诱骗原话 / 界面文案**：原文未披露本单包样本远端下发覆盖层 HTML 的具体逐字文本。

![阶段 3 实景（同序列真机参照）：WebView 全屏账号登录覆盖层示例（来自 Chameleon 样本实采：画面显示“Hey, Login Now”标题、“Employee ID”输入框、蓝色“Next”按钮及“Forgot password?”链接，第 6 帧跳转至“Document”标题与蓝色三人图标页，用于对照说明目标应用切前台时压栈伪造登录表单的窃密形态）](../../assets/samples/android/b8ea74902684_utg_storyboard.png)

![阶段 3 实景（同序列实样提取参照）：银行卡信息窃取 WebView 覆盖层示例（画面显示白底网页“Enter card details”标题、American Express / Visa / MasterCard / Diners Club / Discover / JCB 卡组织图标、“Card number”输入框与蓝色“Continue”按钮，对应网银木马二阶段卡密核验窃取页面）](../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

#### 阶段 4：后台虚拟显示操控、`MediaProjection` 录屏与静默装包

* **行为序列与强迫交互**：
  1. 除了覆盖层窃密外，该样本 DEX 字节层同时完整集成了 `createVirtualDisplay` 隐蔽虚拟屏幕创建与 `MediaProjection`（`createScreenCaptureIntent`）实时屏幕录制能力，可在受害者无感知的情况下后台托管目标金融应用会话。
  2. 配合 `a11y_dispatch_gesture`（模拟手势点击）、`a11y_global_action`（全局返回/回桌面拦截操作）以及 `PackageInstaller$Session` 静默/半静默装包原语，可进一步实现自动化转账操作与二阶段恶意载荷投递，同时依托 `READ_CONTACTS` 等权限扩大窃密范围。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段交互话术。

---

### 真实样本静态逆向与代码对抗特征

* **7× `U+200E` + `U+00A0` 零宽字符逐字混淆**：
  * 应用名称 `'D\u200eE\u200eH\u200eA\xa0M\u200eü\u200ez\u200ei\u200ek'` 在字符间密集插入 7 枚 `Cf` 类零宽控制符 `U+200E` 与不间断空格 `U+00A0`，在 Android 桌面渲染为常规字符串 `DEHA Müzik`，但原始字节串可干扰未做 Unicode 规范化的品牌名检索与关键字规则。
* **跨品牌包名与组件分裂伪装**：
  * APK 包名冒充国产播放器 `com.hiby.music`，内部无障碍服务组件却跨品牌命名为 `com.viber.voip.InputService`，并携带原生库 `libviber.so` 与 `libjson.so`，同时使用公开泄露的 AOSP 测试证书（`android@android.com`）完成签名。
* **全套银行劫持与虚拟化原语集成**：
  * 未加壳单 DEX（`4,552,640` 字节）在字节层同时命中十大高危能力原语：`a11y_dispatch_gesture`、`a11y_find_by_id/text`、`a11y_global_action`、`a11y_window_content`、`KeyguardManager`、`MediaProjection`（`createScreenCaptureIntent`）、`createVirtualDisplay`、`TYPE_ACCESSIBILITY_OVERLAY`、`PackageInstaller$Session` 及 `SYSTEM_ALERT_WINDOW`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 关联事件档案：[[事件] GodFather虚拟化宿主与Herodotus与Sturnus与PromptSpy覆盖层木马](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/wiki/[密码框诱导] Credential Phishing/[事件] GodFather虚拟化宿主与Herodotus与Sturnus与PromptSpy覆盖层木马.md)
* **真实下载样本**：
  * 来源池：`MalwareBazaar_Live_2026`（首次捕获日期 `2023-01-17`）
  * 解包 APK `SHA-256: 3bbef6f36e2e673df2620a01463f9b598d0f70c76f450601ec29873d8eba5b7a`
  * 原始归档 ZIP `SHA-256: fed2c229c9f25858c4c5ddf39bc9f3e12f5c5d9bc5bece9690472d10d6b6c543`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/GodFather_3bbef6f36e2e673d.apk` ｜ `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/GodFather_3bbef6f36e2e_3bbef6f36e2e673df2620a01463f9b598d0f70c76f450601ec29873d8eba5b7a.zip`
  * 原始解包与归档路径：[3bbef6f36e2e673df2620a01463f9b598d0f70c76f450601ec29873d8eba5b7a.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/3bbef6f36e2e673d/3bbef6f36e2e673df2620a01463f9b598d0f70c76f450601ec29873d8eba5b7a.apk) ｜ [3bbef6f36e2e673df2620a01463f9b598d0f70c76f450601ec29873d8eba5b7a.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/3bbef6f36e2e673df2620a01463f9b598d0f70c76f450601ec29873d8eba5b7a.zip)
