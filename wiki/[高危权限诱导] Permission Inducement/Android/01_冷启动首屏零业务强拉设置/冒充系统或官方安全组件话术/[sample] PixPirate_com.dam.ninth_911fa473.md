# [sample] PixPirate 武器化 Auto.js Rhino 引擎并借 TYPE_ACCESSIBILITY_OVERLAY 遮蔽窃密盗刷 PIX 案

* **攻击类型**：密码框诱导 · 无桌面图标隐身木马、国产 Auto.js 自动化引擎武器化、`TYPE_ACCESSIBILITY_OVERLAY` 银行登录覆盖层窃密与 `VirtualDisplay` 黑幕 PIX 自动转账
* **活跃时间与地区**：2023-02-08 捕获归档 · 巴西（拉美即时支付系统 PIX 目标用户）
* **涉事软件与样本**：二阶段载荷伪装名 `Revised Bonus Authenticator`（刻意移除 `LAUNCHER` 桌面图标入口）；包名 `com.dam.ninth`（`minSdk=21` → `targetSdk=28`，APK 体积 `6,361,267` 字节，未加壳单 DEX `8,838,308` 字节）；恶意家族 `PixPirate`；随机英文词典自签证书 `CN=kiss, OU=philosophy, O=dairy, L=royal, ST=scarce, C=settlement`；核心组件含无障碍服务 `com.drunk.disk.chairman`、设备管理器 `com.drunk.disk.reality` 及通知监听服务；Manifest 声明 25 项权限（含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`QUERY_ALL_PACKAGES`、`INSTALL_PACKAGES`、`READ_INSTALL_SESSIONS`、`REQUEST_INSTALL_PACKAGES`、`SYSTEM_ALERT_WINDOW`）；内含 34 份 JS 脚本与 15 份 HTML/JS 资产；APK SHA-256 `911fa473f75d48e28384023b4a008d6d0877ad0fa58f9ebf38da1b02a1481314`，样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/PixPirate_911fa473f75d_911fa473f75d48e28384023b4a008d6d0877ad0fa58f9ebf38da1b02a1481314.zip` 与 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/PixPirate_911fa473f75d48e2.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：一阶段 Dropper 投递与无桌面图标二阶段载荷静默安装

* **行为序列与强迫交互**：
  1. 攻击者通过一阶段 Dropper 诱骗用户下载安装后，利用 `PackageInstaller.Session`（声明 `INSTALL_PACKAGES`、`READ_INSTALL_SESSIONS`、`REQUEST_INSTALL_PACKAGES`）静默部署并拉起二阶段恶意载荷 `com.dam.ninth`（`Revised Bonus Authenticator`）。
  2. 该二阶段载荷在 `AndroidManifest.xml` 中彻底移除 `CATEGORY_LAUNCHER` 声明，使应用安装后不在手机桌面显示图标，从而在视觉上隐身并躲避受害者手动卸载排查。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导开启无障碍服务、设备管理器与通知监听权限

* **行为序列与强迫交互**：
  1. 二阶段载荷被一阶段 Dropper 唤起后，诱导受害者在系统无障碍设置中启用名为 `com.drunk.disk.chairman` 的无障碍服务，授予其读取屏幕窗口内容、执行手势点击与无障碍专属遮罩的完全控制权。
  2. 同步申请并激活设备管理器 `com.drunk.disk.reality`（防卸载锁定）及通知监听服务（截获短信与银行推送验证码）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（同行为序列真实系统/机制界面参照）：Android 引导跳转至系统 Accessibility 列表并弹出系统无障碍完全控制授权弹窗的 7 步真机流转过程](../../../../assets/samples/android/0960616a0aeb_utg_storyboard.png)

#### 阶段 3：监测银行 App 切前台并注入 `TYPE_ACCESSIBILITY_OVERLAY` 假登录/卡密覆盖层

* **行为序列与强迫交互**：
  1. 借助无障碍服务实时监听前台窗口包名切换，一旦侦测到受害者打开巴西目标移动网银或支付应用，即瞬时触发覆盖层劫持。
  2. 与常规需要单独引导开启悬浮窗权限的木马不同，`PixPirate` 直接利用已获得的无障碍权限调用 `TYPE_ACCESSIBILITY_OVERLAY` 压栈，叠加 `WebView`（含 `webview_js_interface`）渲染高仿银行登录超时重登或账号密码表单页面，窃取网银登录凭据与交易口令。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 3 实景（同行为序列真实系统/机制界面参照）：监测目标应用切前台后压栈的通用 WebView 登录表单流程示例，包含 Hey, Login Now 标题与输入框流转](../../../../assets/samples/android/b8ea74902684_utg_storyboard.png)

![阶段 3 实景（同行为序列真实系统/机制界面参照）：移动网银覆盖层木马常见串联的二阶段银行卡号与安全码核验 WebView 覆盖层界面，包含 Enter card details 与 Card number 输入框](../../../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

#### 阶段 4：Auto.js 脚本引擎驱动黑幕遮蔽下的 PIX 即时自动盗刷

* **行为序列与强迫交互**：
  1. 受害者完成真实银行登录或输入交易密码后，恶意应用调用内嵌国产开源自动化脚本框架 `Auto.js`（基于 Rhino JavaScript 引擎）的自动化模块执行远程下发的银行操作脚本，攻击者无需重新编译 APK 即可热更新不同巴西银行的界面适配脚本。
  2. 同时利用 `VirtualDisplay`（虚拟屏幕）与 `MediaProjection`（屏幕录制捕获）配合无障碍手势派发（`a11y_dispatch_gesture`）与屏幕遮罩，在受害者毫无察觉的黑幕或伪装等待界面掩护下，自动在后台完成巴西 PIX 即时转账盗刷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **国产开源 Auto.js 引擎武器化编译实证**：
  * APK 内置 `34` 份 JS 文件与 `15` 份 HTML/JS 资产，完整移植自中文 Android 自动化脚本引擎 Auto.js（Rhino JS 运行时），直接保留原版中文注释与模块目录：
    * `assets/init.js`（含原始中文注释 `//重定向importClass使得其支持字符串参数`）
    * `assets/modules/__RootAutomator__.js`
    * `assets/modules/__automator__.js`
    * `assets/modules/__app__.js`
  * 同时复用 Android Terminal Emulator 控件字符串（`Transcript from Terminal Emulator for Android`）。
* **Manifest 隐身与 25 项高危权限链**：
  * 未加壳单 DEX（`8,838,308` 字节），Manifest 移除 `CATEGORY_LAUNCHER` 隐藏桌面图标，声明 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`QUERY_ALL_PACKAGES`、`INSTALL_PACKAGES`、`READ_INSTALL_SESSIONS`、`REQUEST_INSTALL_PACKAGES`、`SYSTEM_ALERT_WINDOW` 等 25 项权限。
  * 无障碍服务类 `com.drunk.disk.chairman` 与设备管理器类 `com.drunk.disk.reality` 配合 `TYPE_ACCESSIBILITY_OVERLAY` 绕过独立的悬浮窗授权步骤。
* **DEX 12 项核心高危能力 API**：
  * 无障碍交互：`a11y_dispatch_gesture`、`a11y_find_by_id`、`a11y_find_by_text`、`a11y_global_action`、`a11y_window_content`、`type_accessibility_overlay`；
  * 虚拟屏与录屏劫持：`virtual_display`、`mediaprojection_capture`、`keyguard_pin_check`；
  * 静默安装与动态加载：`dynamic_dex_loader`、`package_installer_session`、`webview_js_interface`。
* **伪造随机英文词典签名证书**：`CN=kiss, OU=philosophy, O=dairy, L=royal, ST=scarce, C=settlement`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：本篇为基于本地实测样本（来源 MalwareBazaar）整理的独立逆向剖析档案，未附外部网页报告链接。
* **真实下载样本**：
  * 完整 SHA-256：`911fa473f75d48e28384023b4a008d6d0877ad0fa58f9ebf38da1b02a1481314`
  * 本地样本总库路径：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/PixPirate_911fa473f75d_911fa473f75d48e28384023b4a008d6d0877ad0fa58f9ebf38da1b02a1481314.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/PixPirate_911fa473f75d48e2.apk`
