# [事件] BTMobRat 与 Mamont 与 Coper 实测 Unicode 零宽与异形字品牌混淆样本

* **攻击类型**：密码框诱导（Android 跨家族银行木马：Unicode 零宽/异形字品牌混淆、单权限 Dropper 拆分投放、畸形 Manifest 对抗、WebView 登录覆盖层与短信 OTP/通知截获）
* **活跃时间与地区**：2025 年 3 月 – 2026 年 12 月 · 俄罗斯、巴西、土耳其及欧洲多国（MalwareBazaar 实测捕获 **12 份在野恶意 APK 样本**）
* **涉事软件与样本**：
  * **Mamont 家族**：
    * `com.ambervault.krymora5839`（应用名逐字插入 12 个 `U+200B` 零宽空格伪装俄罗斯银行 `Халва-Совкомбанк`，`targetSdk=34`，SHA-256: `169756ed63e87525d19a5ee4821198af82b2dd6721494091b4f1fcbea0e5f68f`；同包名加壳变体 `5c875925204c`）
    * 原归档亦记录 `VID_061125_27829`（聊天视频文件名伪装）、`TelegramFix`、`Оплата штрафов`（交通罚款缴纳伪装）及 `droid.core.tools979`（`Photo(11)`）样本
  * **BTMobRat 家族**：
    * `app.logic.system`（伪装 `Cine TV`，文件名 `CineTv24_BTMOB_stage2_87bb19f159db.apk`，`targetSdk=34`，SHA-256: `87bb19f159db393fdce1eb425de6968fa4415d82a487e79d1efaa81b91ba5576`）
    * `org.dynamic.proxy`（伪装 `Cine TV`，文件名 `CineTv23_BTMOB_stage2_2f45598480bc.apk`，`targetSdk=35`，SHA-256: `2f45598480bc465f84f863a524369c81832d59785bbc38ca522314868d595743`）
    * `org.phoenix.dashboard`（伪装 `Cine TV`，文件名 `CineTv18_BTMOB_stage2_ebd34996a2cc.apk`，`targetSdk=34`，SHA-256: `ebd34996a2cc2c8df93e9f1dfc7ef5e1cbbd4b20972183c4eb35376821aacdf2`）
    * 畸形 Manifest 变体（资源暴露 `BaseName=NewUpdate`，二进制 Manifest 解析为空包名与 0 权限，伪造商业组织证书 `CN=Jurgen, OU=Enterprise GP Holdings, O=Practi-Plan Mapping, L=Vernon, ST=Virgin Islands, C=YE`，无障碍服务 `sequencer.facilitator.watchdog.hzqnkbigpabbimldayt`，SHA-256: `01dfc9747ca1a1494f0cdb05eae06c0dbca62d516d9f16171424065454169477`）
    * 原归档亦记录母体 Dropper `com.browserstack.uiautomation`（16.8 MB，`targetSdk=35`，以西里尔/科普特异形字 `'сіⲛе тѵ'` 仿冒 `Cine TV`）及 `com.rise.automatic.autoclicker.clicker`
  * **Coper / Octo 家族**：
    * `com.beginhigh19`（伪装 `Chrome`，`targetSdk=28`，SHA-256: `841e432a41b9625040704fd636d4fc3814a6d4193fa315cd78cfed9aa3991c04`）
    * `com.garden.iptvv`（伪装 `Tiktok18+`，文件名 `Install-Pro.apk`，`targetSdk=35`，SHA-256: `13e537945c4c4cd720ee5d2f2de723ecb6c9a6f09760b47a4ffd3212e0430d56` 与 `31b9511b3d9e5b891071ba6490eb8ed1d8bc197e74e641b96d8d32cdd064ede7`）
    * `com.pagethan10`（伪装 `Google Chrome`，文件名 `Chrome.apk`，`targetSdk=33`，SHA-256: `dc2a780f6abb9f0ec0a6675f20acb91ebe2a8748297682a59daf9164fbea2ee8`）
    * `com.round.mad`（伪装 `Chrome`，文件名 `Chrome.apk`，`targetSdk=33`，SHA-256: `657a08262d88b16624e99ddf95289537f264eb38e79de387643abc9b63ab124a`）
    * `com.vwlantest93doodleoverlay`（伪装 `TikTok18+`，文件名 `TikTok18+.apk`，`targetSdk=33`，SHA-256: `b61b36bfd72e3411c7950703908bbe5943c3ec6b0829da365b63fafe287189d0`）
    * `homeworkout.homewosrkouts.noequipment`（伪装 `Chrome`，文件名 `ChromeG++ncelleme.apk`，`targetSdk=28`，SHA-256: `3eb051e277e74d6154a47ae259e3606a35fcc4638bd219f43293090b74c27a04`）
  * **C2 端点**：`http://176.125.254.204:8080/errorlog`
  * **高危权限**：`REQUEST_INSTALL_PACKAGES`、`SYSTEM_ALERT_WINDOW`、`BIND_ACCESSIBILITY_SERVICE`（含 `canTakeScreenshot="true"`、`canPerformGestures="true"`、`canRetrieveWindowContent="true"`）、`NotificationListenerService`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`CALL_PHONE`、`PROCESS_OUTGOING_CALLS`、`CAMERA`、`QUERY_ALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`FOREGROUND_SERVICE`
  * **本地样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/`（含对应 `raw_archives/*.zip` 与 `payloads/*.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：Unicode 品牌混淆、文件伪装投递与单权限 Dropper 拆分

* **行为序列与强迫交互**：
  1. 攻击者通过即时通讯工具（如 Telegram）或钓鱼短信投递侧载 APK，并在应用名称与文件名层面构造视觉同形或不可见字符对抗以绕过字符串黑名单：
     * **Mamont 零宽插空混淆**：`com.ambervault.krymora5839` 在仿冒俄罗斯银行名称 `Халва-Совкомбанк` 的每字之间插入不可见零宽空格 `U+200B`（共 12 个），使手机桌面与系统列表在视觉上与正版应用名称完全一致；另将安装包伪装为聊天视频文件名 `VID_061125_27829`、`TelegramFix` 或交通罚款缴纳工具 `Оплата штрафов`。
     * **BTMobRat 异形字与 Dropper 拆分**：16.8 MB 的母体 `com.browserstack.uiautomation`（`targetSdk=35`）使用西里尔/科普特混合字母 `'сіⲛе тѵ'` 仿冒 `Cine TV`，且母体仅申领 1 项 `REQUEST_INSTALL_PACKAGES` 权限以压低静态报毒率，随后在运行期投放二阶段载荷（如 `app.logic.system`、`org.dynamic.proxy`、`org.phoenix.dashboard`）。
     * **Coper / Octo 浏览器与更新器伪装**：批量伪装为 `Chrome`、`Google Chrome`（`Chrome.apk`、`ChromeG++ncelleme.apk`）或成人应用 `Tiktok18+`（`Install-Pro.apk`），首屏伪装为“重要软件更新”页面并索要外部来源安装权限（`REQUEST_INSTALL_PACKAGES`）完成二阶段载荷投递。
* **真实诱骗原话 / 界面文案**：

> **【品牌仿冒 / 政务与文件诱饵命名】**
> * 零宽字符插空银行名：`Халва-Совкомбанк`（实际编码插入 12 个 `U+200B` 零宽空格）
> * 异形字影视应用名：`сіⲛе тѵ`（西里尔/科普特字母仿冒 `Cine TV`）
> * 其他伪装命名：`Оплата штрафов`（俄语：交通罚款缴纳）、`VID_061125_27829`、`TelegramFix`、`Chrome`、`Google Chrome`、`Tiktok18+`
>
> **【Coper `Install-Pro.apk`（`13e537945c4c`）假更新界面实拍原话】**
> * 顶部通知栏：`"Update Service: The latest version of Tiktok18+ market is required for c.."`（更新服务：继续使用需要安装最新版 Tiktok18+ 市场应用……）
> * 界面主标题与正文：`"Update status: Important"` / `"Install the latest software update to keep your phone protected. To continue, you nedd to allow installation of updates from external sources."`（更新状态：重要。安装最新软件更新以保持手机受保护。要继续，您需要允许从外部来源安装更新。）
> * 诱导按钮：`"Update"`（更新）

![阶段 1 实景（本机实拍 `Coper` `13e537945c4c`）：伪装为 `Tiktok18+` 的应用展示 `Update Service` 通知与 `"Update status: Important"` 页面，以保护手机安全为由诱导允许外部来源更新并点击蓝色 `Update` 按钮](../../assets/samples/android/13e537945c4c_emu_step1.png)

#### 阶段 2：畸形 Manifest 隐身、加密 HTML 引导与高敏运行时/无障碍授权

* **行为序列与强迫交互**：
  1. 二阶段载荷或独立木马安装启动后，立即向用户索取悬浮窗、电话管理、通知监听与无障碍服务权限：
     * **BTMobRat 二阶段载荷**：`app.logic.system`（`87bb19f1`）、`org.dynamic.proxy`（`2f455984`）与 `org.phoenix.dashboard`（`ebd34996`）申领 `SYSTEM_ALERT_WINDOW`、`CAMERA`、`FOREGROUND_SERVICE`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`（部分同时申领 `CALL_PHONE` 与 `QUERY_ALL_PACKAGES`），并内置 WebView HTML 资产引导授权。
     * **BTMobRat 畸形 Manifest 变体（`01dfc974`）**：在二进制 `AndroidManifest.xml` 中注入结构畸变使常规解析器读取 `package`、`app_name` 与 `uses-permission` 全为空，资源仅暴露 `BaseName=NewUpdate`；运行期弹出电话管理权限框并解密 `assets/vpn_required.html`、`assets/up_require.html`、`assets/launcher.html` 三份高熵密文 WebView 页面，通过 `JavascriptInterface` 诱导用户开启无障碍服务（`sequencer.facilitator.watchdog.hzqnkbigpabbimldayt`）与 VPN 服务。
     * **Mamont 双监听特权绑定（`169756ed`）**：在假银行安全校验流程中同时诱导开启具备 `canTakeScreenshot="true"` 与 `canPerformGestures="true"` 的无障碍服务 `Tedokudelo`，以及通知监听服务 `Maquhonofu`，绕过 Android 13+ 对短信权限的限制。
     * **Coper 运行时权限申请（`3eb051e2` 等）**：伪装 `Chrome` 弹出系统通话管理授权框，并同步申请 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`CALL_PHONE`、`QUERY_ALL_PACKAGES` 与电池优化白名单。
* **真实诱骗原话 / 界面文案**：

> **【BTMobRat（`01dfc9747ca1`）实拍运行时系统权限框原话】**
> * `"Allow NewUpdate to make and manage phone calls?"`（允许 NewUpdate 拨打和管理电话吗？，附 `Allow` / `Deny` 按钮）
>
> **【Coper（`3eb051e277e7`）实拍运行时系统权限框原话】**
> * `"Allow Chrome to make and manage phone calls?"`（允许 Chrome 拨打和管理电话吗？，附 `Allow` / `Deny` 按钮）

![阶段 2 实景（本机实拍 `BTMobRat` `01dfc9747ca1`）：伪装为 `NewUpdate` 的畸形 Manifest 样本启动后弹出系统权限弹窗 `"Allow NewUpdate to make and manage phone calls?"`](../../assets/samples/android/01dfc9747ca1_emu_step1.png)

![阶段 2 实景（本机实拍 `Coper` `3eb051e277e7`）：伪装为 `Chrome` 的样本在桌面弹出系统权限弹窗 `"Allow Chrome to make and manage phone calls?"`](../../assets/samples/android/3eb051e277e7_emu_step1.png)

![阶段 2 实景（同序列无障碍授权系统流转参照，实拍 `Oscorp` `Protezione Cliente` 7 帧 UTG）：跳转 Android `Accessibility` 列表并诱导进入服务详情点击启用，弹出 `"Allow ... to have full control of your device?"` 系统高危警示框](../../assets/samples/android/0960616a0aeb_utg_storyboard.png)

#### 阶段 3：WebView 覆盖层窃密、零亮度息屏控屏与 OTP 拦截回传

* **行为序列与强迫交互**：
  1. 恶意进程通过 `QUERY_ALL_PACKAGES` 或无障碍窗口事件监测受害者打开目标银行或支付应用，随即弹出全屏 WebView 覆盖层渲染高仿网银登录框或银行卡信息表单，诱骗受害者输入账号、密码与卡密。
  2. **Mamont（`169756ed`）截屏与双渠道 OTP 收割**：利用无障碍服务新增的 `android:canTakeScreenshot="true"` 属性，无需触发 `MediaProjection` 系统录屏确认框即可直接截取银行密码界面；同时结合 `NotificationListenerService`（`Maquhonofu`）与短信读取权限双保险截获银行动态验证码。
  3. **BTMobRat（`01dfc974`）息屏虚拟屏幕窃密**：在后台调用 `screen_brightness_zero` 将屏幕亮度压至 0 伪造息屏黑屏状态，联动 `mediaprojection_capture`、`virtual_display`、`keyguard_pin_check` 与 `a11y_dispatch_gesture` 在隐藏虚拟屏幕上操作网银完成静默转账与凭据收割。
  4. **Coper（`841e432a` 等）短信与通话劫持**：依托 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`CALL_PHONE` 拦截短信验证码并结合内置 WebView 覆盖层窃取银行凭据，将收集到的凭据、验证码与运行日志回传至 C2 端点（如 `http://176.125.254.204:8080/errorlog`）。
* **真实诱骗原话 / 界面文案**：
  * `BTMobRat`（`01dfc974`）三份加密 WebView 引导资产命名为 `vpn_required.html`（假 VPN 必开诱导）、`up_require.html`（假更新必装诱导）与 `launcher.html`（入口外壳）；其余在野样本内置 WebView 覆盖层在监测到目标网银切入前台时按远端指令动态加载对应银行登录或卡密表单，未在旧档案留存明文 HTML 原话。

![阶段 3 实景（同序列 WebView 登录覆盖层参照，实拍 `Chameleon` 8 帧 UTG）：全屏 WebView 渲染账号密码表单（含 `"Hey, Login Now"`、输入框与 `"Next"` / `"Forgot password?"` 交互）诱导提交凭据](../../assets/samples/android/b8ea74902684_utg_storyboard.png)

---

### 真实样本静态逆向与代码对抗特征

* **Mamont（`com.ambervault.krymora5839`，SHA-256: `169756ed63e87525d19a5ee4821198af82b2dd6721494091b4f1fcbea0e5f68f`）**：
  * **Unicode 零宽字符插空**：应用显示名原码为 `'\u200bХ\u200bа\u200bл\u200bва\u200b-\u200bСо\u200bв\u200bком\u200bб\u200bа\u200bн\u200bк'`，共插入 12 个 `U+200B` 零宽空格以击穿未做不可见字符剥离的品牌黑名单。
  * **资源键随机混淆与无障碍截图配置**：ARSC 字符串键全部重命名为 `r_kumtbzqzamlf` 等 12 位随机串；无障碍配置文件 `res/xml/r_vtrgjeybcowy.xml` 启用 Android 11+ 高敏属性 `android:canTakeScreenshot="true"` 并保留开发模板残留 `settingsActivity`：
    ```xml
    <!-- res/xml/r_vtrgjeybcowy.xml -->
    <accessibility-service
        android:settingsActivity="com.example.root.myapplication.MainActivity"
        android:accessibilityEventTypes="0x00000860"
        android:accessibilityFeedbackType="0x00000001"
        android:notificationTimeout="100"
        android:accessibilityFlags="0x00000053"
        android:canRetrieveWindowContent="true"
        android:canPerformGestures="true"
        android:canTakeScreenshot="true" />
    ```
  * **双监听服务与 DEX 能力**：同时注册 `AccessibilityService`（`com.ambervault.krymora5839.Tedokudelo`）与 `NotificationListenerService`（`com.ambervault.krymora5839.Maquhonofu`）；未加壳单 DEX（`1,677,900` 字节）命中 9 项高危 API：`dispatchGesture`、`performGlobalAction`、`findAccessibilityNodeInfosByViewId`、`findAccessibilityNodeInfosByText`、`getRootInActiveWindow`、`KeyguardManager`、`createScreenCaptureIntent`、`createVirtualDisplay`、`WebView.addJavascriptInterface`。

* **BTMobRat 畸形 Manifest 样本（SHA-256: `01dfc9747ca1a1494f0cdb05eae06c0dbca62d516d9f16171424065454169477`）**：
  * **二进制 AXML 畸形对抗**：包体 `19,447,101` 字节（2 个未加壳 DEX 共 `20,054,064` 字节），在 `AndroidManifest.xml` 中注入结构畸变导致标准解析器读取 `package=""`、`app_name=""` 与 `permissions=0`，但底层字节仍声明 34 项权限及无障碍服务 `sequencer.facilitator.watchdog.hzqnkbigpabbimldayt`（`label=@7F0F0000`，`meta=@7F120000`）。
  * **签名与加密资产**：伪造商业证书 `CN=Jurgen, OU=Enterprise GP Holdings, O=Practi-Plan Mapping, L=Vernon, ST=Virgin Islands, C=YE`；`assets/` 目录包含 3 份高熵对称加密 HTML 资产：`assets/vpn_required.html`（`2,014` B）、`assets/up_require.html`（`4,727` B）、`assets/launcher.html`（`6,884` B）。
  * **DEX 实测 11 项高危能力**：`a11y_dispatch_gesture`、`a11y_find_by_id`、`a11y_find_by_text`、`a11y_global_action`、`a11y_window_content`、`keyguard_pin_check`、`mediaprojection_capture`、`screen_brightness_zero`、`virtual_display`、`vpn_service_prepare`、`webview_js_interface`。

* **BTMobRat 二阶段样本（`app.logic.system` / `org.dynamic.proxy` / `org.phoenix.dashboard`）**：
  * 三款样本均伪装 `Cine TV`，内嵌 HTML/JS 资产（`87bb19f1` 与 `ebd34996` 各自内置 9 份，`2f455984` 内置 1 份），使用随机单词拼接混淆类名，并共享核心后台服务 `Msss`；其中 `org.dynamic.proxy`（`2f455984`）额外包含 `org.dynamic.proxy.DomainBlockerVpnService` 与 `MonitorActivitypyhx`。

* **Coper / Octo 批量伪装样本（`com.beginhigh19` / `com.garden.iptvv` / `com.pagethan10` / `com.round.mad` / `com.vwlantest93doodleoverlay` / `homeworkout.homewosrkouts.noequipment`）**：
  * 多采用随机字母编号类混淆（如 `p049p`、`p059j`、`LogSrv`、`WebViewActivity`、`UpdateActivity`、`SettingsActivity`），普遍声明 `CALL_PHONE`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`QUERY_ALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 与 `FOREGROUND_SERVICE`；`com.garden.iptvv`（`13e53794` / `31b9511b`）内置 3 份 HTML/JS 资产。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告 / 关联 C2 端点记录**：
  * [http://176.125.254.204:8080/errorlog](http://176.125.254.204:8080/errorlog)
* **真实下载样本**：
  * **BTMobRat (`app.logic.system`)**：[MalwareBazaar 档案](https://bazaar.abuse.ch/sample/87bb19f159db393fdce1eb425de6968fa4415d82a487e79d1efaa81b91ba5576/) | SHA-256: `87bb19f159db393fdce1eb425de6968fa4415d82a487e79d1efaa81b91ba5576` | 本地路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/BTMobRat_87bb19f159db_87bb19f159db393fdce1eb425de6968fa4415d82a487e79d1efaa81b91ba5576.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/BTMobRat_87bb19f159db393f.apk`
  * **BTMobRat (`malformed_empty_axml` / `NewUpdate`)**：SHA-256: `01dfc9747ca1a1494f0cdb05eae06c0dbca62d516d9f16171424065454169477` | 本地路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/BTMobRat_01dfc9747ca1_01dfc9747ca1a1494f0cdb05eae06c0dbca62d516d9f16171424065454169477.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/BTMobRat_01dfc9747ca1a149.apk`
  * **BTMobRat (`org.dynamic.proxy`)**：[MalwareBazaar 档案](https://bazaar.abuse.ch/sample/2f45598480bc465f84f863a524369c81832d59785bbc38ca522314868d595743/) | SHA-256: `2f45598480bc465f84f863a524369c81832d59785bbc38ca522314868d595743` | 本地路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/BTMobRat_2f45598480bc_2f45598480bc465f84f863a524369c81832d59785bbc38ca522314868d595743.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/BTMobRat_2f45598480bc465f.apk`
  * **BTMobRat (`org.phoenix.dashboard`)**：[MalwareBazaar 档案](https://bazaar.abuse.ch/sample/ebd34996a2cc2c8df93e9f1dfc7ef5e1cbbd4b20972183c4eb35376821aacdf2/) | SHA-256: `ebd34996a2cc2c8df93e9f1dfc7ef5e1cbbd4b20972183c4eb35376821aacdf2` | 本地路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/BTMobRat_ebd34996a2cc_ebd34996a2cc2c8df93e9f1dfc7ef5e1cbbd4b20972183c4eb35376821aacdf2.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/BTMobRat_ebd34996a2cc2c8d.apk`
  * **Mamont (`com.ambervault.krymora5839`)**：SHA-256: `169756ed63e87525d19a5ee4821198af82b2dd6721494091b4f1fcbea0e5f68f` | 本地路径：`诱骗类调研wiki/corpus/samples/unpacked/169756ed63e87525/169756ed63e87525d19a5ee4821198af82b2dd6721494091b4f1fcbea0e5f68f.apk`
  * **Coper (`com.beginhigh19`)**：[MalwareBazaar 档案](https://bazaar.abuse.ch/sample/841e432a41b9625040704fd636d4fc3814a6d4193fa315cd78cfed9aa3991c04/) | SHA-256: `841e432a41b9625040704fd636d4fc3814a6d4193fa315cd78cfed9aa3991c04`
  * **Coper (`com.garden.iptvv` / `13e53794`)**：[MalwareBazaar 档案](https://bazaar.abuse.ch/sample/13e537945c4c4cd720ee5d2f2de723ecb6c9a6f09760b47a4ffd3212e0430d56/) | SHA-256: `13e537945c4c4cd720ee5d2f2de723ecb6c9a6f09760b47a4ffd3212e0430d56`
  * **Coper (`com.garden.iptvv` / `31b9511b`)**：[MalwareBazaar 档案](https://bazaar.abuse.ch/sample/31b9511b3d9e5b891071ba6490eb8ed1d8bc197e74e641b96d8d32cdd064ede7/) | SHA-256: `31b9511b3d9e5b891071ba6490eb8ed1d8bc197e74e641b96d8d32cdd064ede7`
  * **Coper (`com.pagethan10`)**：[MalwareBazaar 档案](https://bazaar.abuse.ch/sample/dc2a780f6abb9f0ec0a6675f20acb91ebe2a8748297682a59daf9164fbea2ee8/) | SHA-256: `dc2a780f6abb9f0ec0a6675f20acb91ebe2a8748297682a59daf9164fbea2ee8`
  * **Coper (`com.round.mad`)**：[MalwareBazaar 档案](https://bazaar.abuse.ch/sample/657a08262d88b16624e99ddf95289537f264eb38e79de387643abc9b63ab124a/) | SHA-256: `657a08262d88b16624e99ddf95289537f264eb38e79de387643abc9b63ab124a`
  * **Coper (`com.vwlantest93doodleoverlay`)**：[MalwareBazaar 档案](https://bazaar.abuse.ch/sample/b61b36bfd72e3411c7950703908bbe5943c3ec6b0829da365b63fafe287189d0/) | SHA-256: `b61b36bfd72e3411c7950703908bbe5943c3ec6b0829da365b63fafe287189d0`
  * **Coper (`homeworkout.homewosrkouts.noequipment`)**：[MalwareBazaar 档案](https://bazaar.abuse.ch/sample/3eb051e277e74d6154a47ae259e3606a35fcc4638bd219f43293090b74c27a04/) | SHA-256: `3eb051e277e74d6154a47ae259e3606a35fcc4638bd219f43293090b74c27a04`
