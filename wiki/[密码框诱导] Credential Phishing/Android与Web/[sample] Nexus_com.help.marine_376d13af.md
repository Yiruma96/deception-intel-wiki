# [sample] Nexus MaaS 伪装 Chrome 借离线四语种引导页诱导无障碍并实施金融覆盖层窃密样本剖析

* **攻击类型**：Android 密码框诱导 · 仿冒浏览器更新结合离线 HTML/四语种无障碍催权、设备管理器锁死与 450+ 金融/加密钱包 WebView 覆盖层窃密
* **活跃时间与地区**：2023 年 3 月 21 日 16:43:40 在野捕获 · 覆盖英/波/法/土多语种受众群体（依托 Nexus MaaS 租赁平台面向 450+ 金融与加密钱包目标；本地归档实样，未披露具体感染规模与涉案金额）
* **涉事软件与样本**：
  * **伪装应用与包名**：桌面及引导页均伪装为 `Chrome`，包名 `com.help.marine`（`minSdk=24`、`targetSdk=32`），内部仍复用 SOVA 同源的仿冒汉堡王组件骨架 `com.tapston.burgerking.ui.LauncherActivity`、`com.tapston.burgerking.service.AppAccessibilityService`、`MyAdminReceiver` 与 `NotificationService`
  * **恶意家族**：`Nexus`（Nexus MaaS，与脱壳态 `SOVA` 样本 `724a5617` 共享同一包名、组件骨架与离线 UI 资产）
  * **签名证书**：`CN=Android Debug, OU=Android, O=Unknown, C=US`（SHA-256 `FA:C6:17:45:DC:09:03:78...`，有效期 `2013–2052` 的公开 Android 默认调试证书）
  * **外链诱饵（已去活）**：`hxxps://www[.]gbwhatsapp[.]download/app/android/apk/GBWhatsApp.apk`、`hxxps://www[.]gbwhatsapp[.]download/gbwhatsapp.html`
  * **高危权限与组件**：Manifest 声明 35 项权限，明文命中 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_INSTALL_PACKAGES`
  * **样本哈希与体积**：SHA-256 `376d13affcbfc5d5358d39aba16b814f711f2e81632059a4bce5af060e038ea4`（APK 体积 `4,792,032` 字节，内含 2 个未加壳 DEX 共 `1,793,412` 字节，外层另结合 `dynamic_dex_loader` 动态加载机制与 4 份明文 HTML/JS 资产）
  * **本地样本路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Nexus_376d13affcbf_376d13affcbfc5d5358d39aba16b814f711f2e81632059a4bce5af060e038ea4.zip`；`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Nexus_376d13affcbfc5d5.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（第三方下载页侧载伪装 Chrome / GBWhatsApp）

* **行为序列与强迫交互**：
  1. 受害者通过钓鱼站点或类似 `gbwhatsapp[.]download` 的第三方改装应用下载页，侧载安装使用公开 `Android Debug` 调试证书签发、伪装为 `Chrome` 的恶意 APK（包名 `com.help.marine`）。
  2. 样本外层入口为 `com.tapston.burgerking.ui.LauncherActivity`，运行时可配合 `dynamic_dex_loader` 动态解密加载核心金融窃密载荷，同时包内亦包含 `GBWhatsApp` 外链作为二级社工传播诱饵。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段外链投放页面完整原话。

#### 阶段 2：离线假更新与四语种催权引导页突破无障碍防线

* **行为序列与强迫交互**：
  1. 应用启动后展示离线内置的 `assets/chrome.html` 假「Chrome 浏览器更新成功」欢迎页（真机实测 `AccessibilityGuideAc` 页面），同时顶部弹出通知横幅催促激活。
  2. 引导页采用三步/四步清单明确指示用户打开系统设置、选择「Accessibility」并滑动开关启用「Chrome」服务，点击底部蓝色 `CONTINUE` 按钮直接跳转至系统无障碍设置列表。
  3. 样本内置 `assets/unique.html`（含模板占位符 `AC_NAME_HERE` 与 `View training` 系统路径交互演示）及英/波/法/土 4 语种 `strings.xml`（包含针对 MIUI 的 `Allow pop-ups` 专项引导），持续向不同地区用户施压。
  4. 若用户在系统设置中拒绝授权或返回，真机实测显示应用会将其重新锁定回 `Welcome to Chrome` 诱导页面并继续展示催权通知，形成循环逼权。
* **真实诱骗原话 / 界面文案**：

> **【离线假 Chrome 更新引导页原文（`assets/chrome.html` 及真机实拍）】**
> * `"Welcome to Chrome"`（欢迎使用 Chrome）
> * `"Browser updated successfully"`（浏览器已成功更新）
> * `"To use this application, click the \"Continue\" button and then enable Chrome services."`（要使用此应用程序，请点击“Continue”按钮，然后启用 Chrome 服务。）
> * 步骤清单：`"1 Open settings"`（1 打开设置）/ `"2 Select Accessibility"`（2 选择无障碍）/ `"3 Slide the switch to enable"`（3 滑动开关以启用）/ 按钮 `"CONTINUE"`（继续）
>
> **【通知横幅与多语种催权提示（`strings.xml` 及真机实拍）】**
> * `"Update app accesses"`（更新应用访问权限）
> * `"Enable access for \"Chrome \""`（为“Chrome ”启用访问权限）
> * `"Activate"`（激活）
> * `"Accessibility service must be enabled to protect your data!"`（必须启用无障碍服务以保护您的数据！）
> * `"Checking system"`（正在检查系统）/ `"Allow pop-ups"`（允许弹窗，针对 MIUI）
>
> **【系统无障碍详情页与模板引导页原文（`res/xml/accessibilityservice.xml` & `assets/unique.html`）】**
> * 服务说明：`"Service allows Accessibility for Android to scan your device for accessibility issues."`（服务允许 Android 无障碍功能扫描您的设备以排查无障碍问题。）
> * 模板页：`Get Accessibility` / `"To work correctly, your application requires Accessibility rights. See how to make them."`（为正常运行，您的应用需要无障碍权限。查看如何设置。）/ `"View training"`（查看教程）/ `"Installed services AC_NAME_HERE Turned off"`（已安装的服务 AC_NAME_HERE 已关闭）

![阶段 2 实景（本样本真机 UTG 多步流转实测）：呈现 Welcome to Chrome 假更新引导页、系统 Accessibility 列表中 Chrome Off、服务详情页说明，以及拒权返回后仍被困在诱导页的全过程](../../assets/samples/android/376d13affcbf_utg_storyboard.png)

![阶段 2 实景（本样本真机单帧高清画面）：顶部显示 Update app accesses / Enable access for "Chrome " 通知横幅，主体为 Welcome to Chrome 与三步开启无障碍引导及蓝色 CONTINUE 按钮](../../assets/samples/android/376d13affcbf_raw_frame.png)

#### 阶段 3：锁屏凭据探测与无障碍自授设备管理器 / 通知监听

* **行为序列与强迫交互**：
  1. 明文载荷层先调用 `keyguard_pin_check` 探测设备锁屏安全状态，为后续锁屏或凭据拦截做准备。
  2. 一旦受害者在阶段 2 开启无障碍服务 `AppAccessibilityService`，恶意代码即可借助 `canPerformGestures=true` 自动点击勾选设备管理器配置 `res/xml/admin.xml`（声明 `force-lock`、`set-global-proxy`、`encrypted-storage` 权限），并激活 `NotificationService` 监听系统通知。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（开启无障碍后由手势自动完成）。

#### 阶段 4：金融与加密钱包覆盖层注入及 OTP 规则窃密

* **行为序列与强迫交互**：
  1. 依托 Nexus MaaS 平台预置的 450 余家金融与加密钱包覆盖层模板，当受害者打开目标银行或加密货币钱包应用时，木马瞬时渲染高仿 WebView 登录或助记词/卡密核验表单，诱导受害者提交账户口令与资金验证信息。
  2. 同步调用内置规则文件 `assets/npci/npci_otp_rules.json`（匹配 `OTP`、`one time password`、`Your Transaction Password` 等关键词）配合 `NotificationService` 与 `READ_SMS` / `RECEIVE_SMS` 权限双路截获交易动态验证码，完成资金盗刷。
* **真实诱骗原话 / 界面文案**：

> **【同行为序列通用 WebView 登录与卡密核验覆盖层参考文案】**
> * 登录覆盖层参照：`"Hey, Login Now"`（嘿，立即登录）/ `"Employee ID"`（账号输入框）/ `"Next"`（下一步）/ `"Forgot password?"`（忘记密码？）
> * 二阶段卡密覆盖层参照：`"Enter card details"`（输入银行卡详细信息）/ `"Card number"`（卡号）/ `"Continue"`（继续）

![阶段 4 实景（同行为序列 WebView 登录覆盖层参照）：仿制账号登录表单页面，展示 Hey, Login Now 标题、输入框与蓝色 Next 按钮](../../assets/samples/android/b8ea74902684_utg_storyboard.png)

![阶段 4 实景（同行为序列二阶段银行卡核验覆盖层参照）：白底 WebView 显示 Enter card details、各卡组织标识、Card number 输入框与蓝色 Continue 按钮](../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **与 SOVA 的同源谱系与签名异常**：
  * 与脱壳态 SOVA 样本（`724a5617`）共享完全一致的包名 `com.help.marine`、组件命名空间（`com.tapston.burgerking.service.AppAccessibilityService`、`MyAdminReceiver`、`NotificationService`）、离线 HTML 资产（`chrome.html`、`unique.html`、`nointernet.html`）、`npci_otp_rules.json` 及 4 语种 `strings.xml`，实证 Nexus MaaS 源自 SOVA 代码分支。
  * 签名证书直接采用公开默认的 `CN=Android Debug, OU=Android, O=Unknown, C=US`（SHA-256 `FA:C6:17:45:DC:09:03:78...`）签发并伪装为 `Chrome`。
* **代码遮蔽 vs 明文 UI 资产的静态对照**：
  * **DEX 代码层面**：外层保留 `dynamic_dex_loader` 与 `keyguard_pin_check` 对核心敏感逻辑做动态加载遮蔽；同时本地取证可见 2 个 DEX（`1,793,412` 字节）与 35 项 Manifest 权限（含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_INSTALL_PACKAGES`）。
  * **明文资产层面**：4 份内嵌 HTML/JS 与 XML/JSON 配置保持 100% 明文，包含 `assets/chrome.html`、`assets/unique.html`（含 `AC_NAME_HERE` 模板标记）、`assets/nointernet.html`、`assets/npci/npci_otp_rules.json`（匹配 `OTP` / `one time password` / `Your Transaction Password`）、`res/xml/accessibilityservice.xml` 及 `res/xml/admin.xml`（含 `force-lock` / `set-global-proxy` / `encrypted-storage`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为本地实样独立逆向档案，暂无外部权威网页报告链接（关联事件档案见同目录 `[事件] Nexus_MaaS仿冒YouTube_Vanced与450家金融覆盖层及助记词木马.md`）。
* **真实下载样本**：
  * **来源平台**：本地实测恶意样本归档
  * **完整 SHA-256**：`376d13affcbfc5d5358d39aba16b814f711f2e81632059a4bce5af060e038ea4`
  * **本地样本总库路径**：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Nexus_376d13affcbf_376d13affcbfc5d5358d39aba16b814f711f2e81632059a4bce5af060e038ea4.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Nexus_376d13affcbfc5d5.apk`
