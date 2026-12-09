# [sample] BTMobRat 畸形 Manifest 对抗解析、零亮度息屏控屏与三份加密 HTML 诱导页剖析（01dfc974）

* **攻击类型**：Android 远控银行木马（BTMobRat 家族）—— 畸形二进制 `AndroidManifest.xml` 对抗解析 + 加密 HTML 诱导页（假 VPN / 假更新） + 零亮度屏幕遮蔽与虚拟屏幕隐蔽控屏
* **活跃时间与地区**：2026 年 12 月（2026-12-02 首发） · 原文未披露具体发案数、感染量或涉案金额
* **涉事软件与样本**：资源表暴露名称 `NewUpdate`；恶意家族 `BTMobRat`；APK 体积 `19,447,101` 字节（内含 2 个未加壳 DEX，总计 `20,054,064` 字节）；伪造商业组织签名证书 `CN=Jurgen, OU=Enterprise GP Holdings, O=Practi-Plan Mapping, L=Vernon, ST=Virgin Islands, C=YE`；无障碍服务类 `sequencer.facilitator.watchdog.hzqnkbigpabbimldayt`（`label=@7F0F0000`，`meta=@7F120000`）；Manifest 字节实测声明 34 项权限（含 `BIND_ACCESSIBILITY_SERVICE`、`MediaProjection`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`）；DEX 命中 11 项高危原语（含 `screen_brightness_zero`、`virtual_display`、`mediaprojection_capture`、`keyguard_pin_check`、`vpn_service_prepare`、`webview_js_interface` 及全套无障碍手势/节点读取接口）；加密诱导资产 `assets/vpn_required.html`（`2,014` B）、`assets/up_require.html`（`4,727` B）、`assets/launcher.html`（`6,884` B）；SHA-256 `01dfc9747ca1a1494f0cdb05eae06c0dbca62d516d9f16171424065454169477`（样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/BTMobRat_01dfc9747ca1_01dfc9747ca1a1494f0cdb05eae06c0dbca62d516d9f16171424065454169477.zip` 与 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/BTMobRat_01dfc9747ca1a149.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：`NewUpdate` 伪装投放、畸形 Manifest 规避与系统权限申请

* **行为序列与强迫交互**：
  1. 样本以系统/应用更新器 `NewUpdate`（资源表 `BaseName=NewUpdate`）名义投递安装，并在二进制 `AndroidManifest.xml` 中注入畸变结构，导致常规 Androguard 解析器读出的 `package`、`app_name` 与 `uses-permission` 全为空，借此规避依赖 Manifest 包名与权限计数的静态查杀。
  2. 在真机启动运行后，画面显示黑色背景与地球感叹号图标，随后弹出系统运行时权限请求框索取拨打与管理电话权限。
* **真实诱骗原话 / 界面文案**：

> **【系统运行时权限请求框文案（本机实拍）】**
> * `"Allow NewUpdate to make and manage phone calls?"`（允许 NewUpdate 拨打和管理电话吗？）

![阶段 1 实景（本机实拍）：BTMobRat 样本（SHA-256 前缀 01dfc9747ca1）在模拟器运行首步弹出系统权限框，以 NewUpdate 名义请求电话管理权限](../../../../assets/samples/android/01dfc9747ca1_emu_step1.png)

#### 阶段 2：加密三联 HTML 诱导页解密与无障碍 / VPN 权限获取

* **行为序列与强迫交互**：
  1. 样本 `assets/` 目录内置 3 份经对称加密封装的 HTML 诱导页：`launcher.html`（`6,884` 字节，入口外壳）、`up_require.html`（`4,727` 字节，假更新必装诱导）与 `vpn_required.html`（`2,014` 字节，假 VPN 必开诱导）。
  2. 运行期解密后加载至开启 `webview_js_interface` 的 WebView 中展示诱导页面，驱动受害者通过 `vpn_service_prepare` 开启恶意 VPN 服务，并在系统无障碍设置中启用 `sequencer.facilitator.watchdog.hzqnkbigpabbimldayt` 服务。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（三份诱导 HTML 在包内均以高熵密文存储，需运行期动态解密渲染）。

#### 阶段 3：目标网银切前台监测、覆盖层索密与锁屏 PIN 窃取

* **行为序列与强迫交互**：
  1. 获权后，无障碍服务通过 `a11y_window_content`、`a11y_find_by_id` 与 `a11y_find_by_text` 实时感知前台应用与界面节点变化。
  2. 在检测到目标银行或金融应用切入前台时，结合 WebView 覆盖层注入网银登录凭据表单，并调用 `keyguard_pin_check` 窃取设备锁屏 PIN 码，为后续无人值守操控扫清解锁障碍。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 3 实景（本机实拍 · 同序列俄语网银 WebView 覆盖层参照）：展示同类移动银行木马渲染的 Сбербанк Онлайн 俄语网银登录钓鱼覆盖层（含绿色登录按钮 ВОЙТИ В СБЕРБАНК ОНЛАЙН 与注册按钮 ЗАРЕГИСТРИРОВАТЬСЯ）](../../../../assets/samples/android/9d767c415993_apk_webview_overlay.png)

#### 阶段 4：零亮度息屏遮蔽与虚拟屏幕后台转账收割

* **行为序列与强迫交互**：
  1. 在实施后台控屏与资金盗转时，DEX 调用 `screen_brightness_zero` 将设备屏幕亮度强行压至 `0`，使受害者误以为手机处于黑屏息屏待机状态。
  2. 随后木马结合 `mediaprojection_capture`（屏幕录制捕获）与 `virtual_display`（创建隐藏虚拟显示屏），在后台静默打开网银应用，并通过 `a11y_dispatch_gesture`、`a11y_global_action` 等无障碍手势注入能力自动化完成转账操作，同时借助 `READ_SMS`、`RECEIVE_SMS` 截获交易短信验证码。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **二进制 Manifest 畸形篡改**：
  * APK 内含 2 个未加壳 DEX（总计 `20,054,064` 字节），无商用加壳特征；但二进制 AXML 头部/标签存在刻意构造的结构畸变，导致标准静态工具读取 `package=""`、`app_name=""`、`permissions=0`，仅在底层字节解析中才暴露出 34 项权限声明与完整的无障碍服务定义。
* **高危 DEX 能力与加密资产清单**：
  * **11 项高危 DEX 原语**：`a11y_dispatch_gesture`、`a11y_find_by_id`、`a11y_find_by_text`、`a11y_global_action`、`a11y_window_content`、`keyguard_pin_check`、`mediaprojection_capture`、`screen_brightness_zero`、`virtual_display`、`vpn_service_prepare`、`webview_js_interface`。
  * **加密 HTML 资产**：`assets/vpn_required.html`（`2,014` B）、`assets/up_require.html`（`4,727` B）、`assets/launcher.html`（`6,884` B），包内均呈高熵密文态，规避静态关键字扫描。
  * **无障碍与伪造签名锚点**：无障碍服务类名 `sequencer.facilitator.watchdog.hzqnkbigpabbimldayt`（`label=@7F0F0000`、`meta=@7F120000`）；伪造签名 Subject `CN=Jurgen, OU=Enterprise GP Holdings, O=Practi-Plan Mapping, L=Vernon, ST=Virgin Islands, C=YE`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：暂无独立外部网页链接（本案基于本地归档实样静态字节逆向与模拟器实测整理）。
* **真实下载样本**：
  * SHA-256：`01dfc9747ca1a1494f0cdb05eae06c0dbca62d516d9f16171424065454169477`
  * 本地样本总库路径：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/BTMobRat_01dfc9747ca1a149.apk`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/BTMobRat_01dfc9747ca1_01dfc9747ca1a1494f0cdb05eae06c0dbca62d516d9f16171424065454169477.zip`
  * 本地原始归档路径：
    * `c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\01dfc9747ca1a149\01dfc9747ca1a1494f0cdb05eae06c0dbca62d516d9f16171424065454169477.apk`
    * `c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\01dfc9747ca1a1494f0cdb05eae06c0dbca62d516d9f16171424065454169477.zip`（解压密码 `infected`）
