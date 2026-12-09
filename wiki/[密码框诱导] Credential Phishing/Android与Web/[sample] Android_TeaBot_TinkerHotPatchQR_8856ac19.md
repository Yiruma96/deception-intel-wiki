# [sample] Android_TeaBot_TinkerHotPatchQR_8856ac19（TeaBot/Anatsa 二维码插件马甲：复用 Tinker 热修复机制注入加密银行 DEX 实样）

* **攻击类型**：密码框诱导 · 伪装为二维码扫描附加组件的 Android 银行木马（滥用 Tinker 热修复装载链注入加密二阶段 DEX，通过无标签无障碍服务与远程 WebView 覆盖层窃取网银凭据与短信验证码）
* **活跃时间与地区**：2022 年（MalwareBazaar 归档） · 面向 Android 移动用户 · 关联定量指标为单包实样 `3,375,300` 字节（约 3.38 MB），含 1 个主 `classes.dex`（`7,143,268` 字节）及 `262,681` 字节加密载荷 `assets/TUIGGay/hetGedjgF1.ff7`
* **涉事软件与样本**：
  * **伪装应用与标识**：桌面显示名 `QR Code Scanner: Add-On` · 包名 `com.akbjmrnec.wiuvhfydb`（`targetSdkVersion=28`） · 所属恶意家族 `TeaBot / Anatsa`
  * **签名证书主题**：南京默认调试证书（`Common Name: np, Organizational Unit: np, Organization: np, Locality: 南京, State/Province: 江苏, Country: 中国`）
  * **高危权限与关键组件**：`AndroidManifest.xml` 声明 30 项权限（含 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SMS`、`RECEIVE_MMS`、`QUERY_ALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`USE_FULL_SCREEN_INTENT`、`REQUEST_PASSWORD_COMPLEXITY`）及优先级 `999` 的 `SMS_RECEIVED`/`SMS_DELIVER` 接收器；加载壳类 `com.honey.wine.e` / `com.honey.wine.f` 与 `com.mi.MiApplication`；入口 `com.akbjmrnec.wiuvhfydb.WNiudwabNUDIba`；无障碍服务 `com.akbjmrnec.wiuvhfydb.UIDNwaidobaWIODb`（配置 `res/xml/asclllservizio.xml`）；5 个空标签 `Theme.NoTitleBar` Activity（`util.AUInawiOBFA`、`nawIODnaiowdna`、`util.nidwoanAIOWDbwaiuBa`、`util.uaiwdBuaiwbdaD`、`inject.uibwduIABuIaw`）与远程脚本注入壳 `assets/aigames/sConsole.html`
  * **样本哈希**：SHA-256 `8856ac19f179461c4008249c342c8dadbd17118f80f43ce0229ddb1cda33bd67`
  * **本地归档路径**：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/TeaBot-Anatsa_8856ac19f179_8856ac19f179461c4008249c342c8dadbd17118f80f43ce0229ddb1cda33bd67.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/TeaBot-Anatsa_8856ac19f179461c.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：扫码工具插件伪装分发

* **行为序列与强迫交互**：
  1. 攻击者将木马伪装为轻量化实用工具 `QR Code Scanner: Add-On`（包名 `com.akbjmrnec.wiuvhfydb`），借助低敏感扫码附加组件身份降低用户与分发渠道的审查警惕。
  2. 样本在 `AndroidManifest.xml` 中将真实业务入口及辅助服务类名全部采用随机大小写字符拼接（如 `WNiudwabNUDIba`、`UIDNwaidobaWIODb`、`iaoWNDoianwdoIAWND`），并将多个无标题 Activity 的 `android:label` 置为空串。
* **真实诱骗原话 / 界面文案**：原文未披露分发引流阶段的具体文案（仅可见应用桌面显示名 `"QR Code Scanner: Add-On"`）。

#### 阶段 2：滥用 Tinker 热修复机制在 Application 初始化期注入 DEX

* **行为序列与强迫交互**：
  1. 进程启动回调 `android.app.Application` 子类 `com.honey.wine.e#attachBaseContext` 时，立即调用 `com.honey.wine.f#a(Context)` 执行复刻自微信开源热修复框架 Tinker 的补丁装载逻辑。
  2. 加载器通过 `RandomAccessFile`/`FileLock` 处理 `assets/TUIGGay/hetGedjgF1.ff7`（`262,681` 字节，zlib 解压后 `262,633` 字节，高熵密文 `7.995`），利用反射向 `BaseDexClassLoader.pathList` 注入二阶段 DEX，并在 `e#onCreate` 切换至 `com.mi.MiApplication`，规避传统 `DexClassLoader` 路径检测。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：引导开启无标签无描述的高危无障碍服务

* **行为序列与强迫交互**：
  1. 二阶段载荷接管后，由启动页触发无障碍权限申请并跳转至系统 `Accessibility` 设置界面，顶部标题栏显示 `"QR Code Scanner: Add-On"`，底部弹出红色提示框催促用户开启无障碍服务。
  2. 无障碍服务 `com.akbjmrnec.wiuvhfydb.UIDNwaidobaWIODb` 对应的 `res/xml/asclllservizio.xml` 既未声明 `android:description` 也未设置 `android:settingsActivity` 或服务标签，使系统无障碍列表中仅呈现由随机类名派生的空白或无意义条目，隐去真实用途说明。
  3. 同时样本配备 `5` 个 `Theme.NoTitleBar` 空标签 Activity（其中 `inject.uibwduIABuIaw` 配置了 `singleTask` 与 `excludeFromRecents`）及 `SYSTEM_ALERT_WINDOW` 权限，用于在设置页上方无痕叠放引导遮罩或注入界面。
* **真实诱骗原话 / 界面文案**：

> **【应用内悬浮引导提示原话】**
> * `"Tooltip: You need enable Accessibility"`（提示：您需要启用无障碍功能）

![阶段 3 实景（本样本实拍）：伪装为二维码扫描附加组件的系统无障碍设置跳转引导页（画面实景：顶部标题栏显示“QR Code Scanner: Add-On”，页面列出 Screen reader、Visibility enhancements、Hearing enhancements、Interaction and dexterity、Advanced settings 与 Installed services 5 services，底部红色提示框显示“Tooltip: You need enable Accessibility”）](../../assets/samples/android/8856ac19f179_utg_storyboard.png)

#### 阶段 4：远程脚本 WebView 覆盖层窃密与短信拦截

* **行为序列与强迫交互**：
  1. 无障碍服务开启后，凭借 `typeAllMask`、`canRetrieveWindowContent=true`、`canPerformGestures=true` 与 `flagRetrieveInteractiveWindows` 获取全局界面读取与手势模拟能力，并利用 `QUERY_ALL_PACKAGES` 探测目标金融、支付与即时通讯应用。
  2. 当目标网银应用切入前台时，依托无标题注入 Activity 与内置远程脚本注入壳 `assets/aigames/sConsole.html`（含 `<script src="%s">` 占位）加载远端下发的网银登录/绑卡 WebView 覆盖层，窃取账密与银行卡信息。
  3. 同步通过优先级 `999` 的 `SMS_RECEIVED`/`SMS_DELIVER` 接收器与全套短信读写权限拦截银行一次性动态验证码，利用 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 维持后台持久化窃密。
* **真实诱骗原话 / 界面文案**：具体覆盖层表单内容随加密载荷与 `sConsole.html` 远端脚本下发，本单包静态分析未提取到独立银行页面逐字原话。

![阶段 4 实景（同序列参考 · 账密覆盖层）：侦测目标应用切前台瞬时压栈的通用 WebView 登录覆盖层参考（画面实景：8 帧流转，展示全屏白底网页“Hey, Login Now”标题、“Employee ID”输入框、蓝色“Next”按钮及“Forgot password?”链接与软键盘输入状态，第 6 帧为蓝色群组图标“Document”页）](../../assets/samples/android/b8ea74902684_utg_storyboard.png)

![阶段 4 实景（同序列参考 · 二阶段卡密核验）：银行覆盖层木马在窃取登录凭据后串联的仿制银行卡信息填写页参考（画面实景：白底网页显示“Enter card details”标题、American Express/Visa/MasterCard/Diners Club/Discover/JCB 卡组织图标、“Card number”输入框与蓝色“Continue”按钮）](../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **主 DEX 业务类抽离与 Tinker 反射注入链**：
  * 主 `classes.dex`（`7,143,268` 字节）中完全不存在 `com.akbjmrnec.*` 类描述符，也未出现 `ACTION_ACCESSIBILITY_SETTINGS` 或 `android.settings.*` 字符串引用。
  * 热补丁加载链锚点：`android:name="com.honey.wine.e"` → `com.honey.wine.e#attachBaseContext` → `com.honey.wine.f#a(Context)`（含 `patch_time`、`unzip_time`、`patchUrl` 字段，通过反射向 `BaseDexClassLoader.pathList` 注入解密 DEX）→ `com.honey.wine.e#onCreate` 切换至 `com.mi.MiApplication`。
* **无障碍与远程脚本注入配置**：
  * `res/xml/asclllservizio.xml` 关键声明如下（未配置 `android:description` 与 `android:settingsActivity`）：
    ```xml
    android:accessibilityEventTypes="typeAllMask"
    android:accessibilityFeedbackType="feedbackVisual"
    android:accessibilityFlags="flagDefault|flagIncludeNotImportantViews|flagReportViewIds|flagRetrieveInteractiveWindows"
    android:canRetrieveWindowContent="true"
    android:canPerformGestures="true"
    ```
  * 包内网页资产 `assets/aigames/sConsole.html` 为 `<script src="%s">` 远程脚本注入壳模板，配合 `inject.uibwduIABuIaw` 等 5 个空标签无标题栏 Activity 执行运行期页面覆盖。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：暂无独立外部网页报告（本篇为在野单包实样逆向剖析，关联母事件：`wiki/[密码框诱导] Credential Phishing/[事件] ERMAC v3.0 源码泄露与700+银行加密应用覆盖木马.md`）。
* **真实下载样本**：
  * 来源池：`MalwareBazaar`（2022 年捕获）
  * 完整 SHA-256：`8856ac19f179461c4008249c342c8dadbd17118f80f43ce0229ddb1cda33bd67`
  * 本地归档路径：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/TeaBot-Anatsa_8856ac19f179_8856ac19f179461c4008249c342c8dadbd17118f80f43ce0229ddb1cda33bd67.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/TeaBot-Anatsa_8856ac19f179461c.apk`
