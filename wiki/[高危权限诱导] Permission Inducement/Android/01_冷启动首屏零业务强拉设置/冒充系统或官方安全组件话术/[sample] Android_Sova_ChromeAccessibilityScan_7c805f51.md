# [sample] Android_Sova_ChromeAccessibilityScan_7c805f51（Sova 仿 `Chrome` 无障碍诊断漂白与加密载荷窃密木马实样剖析）

* **攻击类型**：密码框诱导 · 仿冒 `Chrome` 浏览器的 Android 银行覆盖、Cookie 窃取与双因素认证（2FA）拦截木马（“无障碍健康扫描”语义漂白 + `excludeFromRecents` 透明引导 + `DexClassLoader` 加密二阶段载荷）
* **活跃时间与地区**：`2022` 年（MalwareBazaar 捕获归档） · 面向全球多国移动网银用户群体 · 关联定量指标为单包实样 `4,146,369` 字节（约 4.15 MB），Manifest 声明 `35`–`42` 项权限（含全套高危组件面），内置 `2.3` MB 加密二阶段载荷与 `7` 份 HTML/JS 资产
* **涉事软件与样本**：
  * **伪装标识与家族**：桌面显示名与无障碍服务标签均伪装为 `Chrome`（`res/values/strings.xml#app_name`），但内部组件命名空间暴露俄语背景痕迹 `com.devapprove.a.ru.news.*` · 所属家族 `Sova`
  * **包名与签名证书**：`com.bean.cousin`（`targetSdk=32`） · 由泄露 AOSP 测试密钥签发（`Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View`）
  * **核心组件与加密载荷**：无障碍服务 `com.devapprove.a.ru.news.service.AppAccessibilityService`（`canRetrieveWindowContent=True`、`canPerformGestures=True`、`flagRequestTouchExplorationMode`、全局通配监听）、通知监听 `NotificationService`、悬浮窗 `OverlayService`、设备管理器 `AdminActivity` / `MyAdminReceiver`、隐藏引导页 `LauncherActivity` / `AccessibilityGuideActivity` / `AccessibilityActivity` / `PermissionsActivity` / `BlankActivity` / `XiaomiLoadActivity`；DEX 仅含 `com.bean.*` 壳层代码与 `DexClassLoader` 引用，业务类封装于 `2.3` MB 非文本加密资产 `assets/CtaDwII.json`（魔数 `71 66 57 5c`）；明文引导资源含 `assets/chrome.html`（207 KB）与 `assets/unique.html`（21 KB）
  * **样本哈希**：SHA-256 `7c805f51ee3b2994e742d73954e51d7c2c24c76455b0b9a1b44d61cb4e280502`
  * **关联归档与本地路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Sova_7c805f51ee3b2994.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（仿冒 `Chrome` 浏览器分发与透明冷启动）

* **行为序列与强迫交互**：
  1. 攻击者将恶意 APK 包装成 `Chrome` 浏览器（桌面名 `Chrome`、包名 `com.bean.cousin`）诱使受害者下载安装。
  2. 用户点击图标冷启动透明全屏页 `com.devapprove.a.ru.news.ui.LauncherActivity`（`Theme.Translucent.NoTitleBar.Fullscreen`）后，壳层通过 `DexClassLoader` 在运行期解密加载 `assets/CtaDwII.json` 中的二阶段核心代码，随即无缝切入无障碍授权引导链。
* **真实诱骗原话 / 界面文案**：

> **【应用图标与桌面展示标签】**
> * `"Chrome"`（Chrome 浏览器）

#### 阶段 2：端内强迫交互（双套 WebView 教学页 + “更新应用访问”无取消弹窗）

* **行为序列与强迫交互**：
  1. 引导主载体 `AccessibilityGuideActivity` 配置了 `excludeFromRecents`、`singleInstance`、`noHistory` 与 `@style/DTheme`，使其完全不出现在系统「最近任务」列表，且返回时无法退回上一引导页。
  2. 引导页提供两套本地 HTML WebView 模板（`assets/unique.html` 与 `assets/chrome.html`）：前者以“为保证正常运行需要无障碍权限”并配 `.mouse` 鼠标/手指轨迹动画演示开启方法；后者以 Chrome 品牌样式列出 3 步教学与单一蓝色按钮 `GO TO SETTINGS`。
  3. 同时，应用在顶部推送标题为「Update app accesses（更新应用访问权限）」的系统风格通知横幅（含 `Activate` 激活入口），并在桌面或设置页面上方弹出仅有 Chrome 图标、3 步操作指引与 `OK` 按钮的白色引导卡片（无取消、稍后或跳过按钮）。
* **真实诱骗原话 / 界面文案**：

> **【本地 HTML 引导页 `assets/unique.html` 原文】**
> * `"Get Accessibility"`（获取无障碍权限）
> * `"To work correctly, your application requires Accessibility rights. See how to make them."`（为正常使用，你的应用需要无障碍权限。查看如何开启。）
>
> **【本地 HTML 引导页 `assets/chrome.html` 原文】**
> * `"1. Open accessibility settings"`（1. 打开无障碍设置）
> * `"2. Select Chrome"`（2. 选择 Chrome）
> * `"GO TO SETTINGS"`（前往设置）
>
> **【原生通知横幅与无取消引导卡片文案（`res/values/strings.xml` 及实测截屏）】**
> * 顶部通知条：`"Update app accesses / Enable access for \"Chrome\" / Activate"`（更新应用访问权限 / 为“Chrome”开启访问权限 / 激活）
> * 引导弹窗三步文案（`str1`–`str3`）：
>   * `"1. Open the Accessibility settings"`（1. 打开无障碍设置）
>   * `"2. Select Enable Accessibility Service"`（2. 选择启用无障碍服务）
>   * `"3. Slide the switch to enable"`（3. 滑动开关以启用）
> * 确认按钮：`"OK"`

![阶段 2 实景（本样本实采）：仿 Chrome 通知横幅催促与三步无障碍引导弹窗直接叠压系统设置页（画面实景：双帧轨迹图，顶部横幅均展示“Chrome / Update app accesses / Enable access for "Chrome" / Activate”；左帧桌面弹出白色无取消按钮卡片，列明“1. Open the Accessibility settings / 2. Select Enable Accessibility Service / 3. Slide the switch to enable”；右帧同一白色弹窗带“OK”按钮直接叠压在系统 Accessibility 设置列表上方）](../../../../assets/samples/android/7c805f51ee3b_utg_storyboard.png)

#### 阶段 3：语义漂白的系统无障碍授权与拒绝回环

* **行为序列与强迫交互**：
  1. 跳转进入系统「无障碍」设置页后，服务列表中出现名为 `Chrome` 的条目；其 `res/xml/accessibilityservice.xml` 实际声明了全事件监听（`typeAllMask`）、读取屏幕内容（`canRetrieveWindowContent=true`）、模拟手势点击（`canPerformGestures=true`）及触摸浏览标志，但 `accessibility_service_description` 文案却刻意漂白为「允许扫描设备无障碍问题的辅助检测服务」，彻底隐瞒读屏与自动化操控意图。
  2. 进入系统设置期间，`OverlayService` 悬浮窗与全屏透明引导页 `AccessibilityActivity` / `PermissionsActivity` 可在设置页上方叠层催促操作；若用户未开启即返回，伪系统自检界面（`Checking system` / `Checking`）立即接管并重拉授权，不提供任何降级跳过出口。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表“诊断漂白”说明文案（`strings.xml#accessibility_service_description`）】**
> * `"Service allows Accessibility for Android to scan your device for accessibility issues."`（该服务允许 Accessibility for Android 扫描您设备的无障碍问题。）
>
> **【伪系统检查界面拒权等待文案（`strings.xml#managing_service_title`）】**
> * `"Checking system"` / `"Checking"`（正在检查系统 / 检查中）

#### 阶段 4：配套提权防卸载与网银覆盖、Cookie/2FA 窃密收割

* **行为序列与强迫交互**：
  1. 取得无障碍权限后，样本进一步通过小米等厂商专属适配入口（`XiaomiLoadActivity` 与 `miuipopup` 提示「Allow pop-ups」）引导授予后台弹出界面与悬浮窗权限，并激活设备管理器（`AdminActivity` / `MyAdminReceiver`）、通知监听（`NotificationService`）与开机/定时自启（`RECEIVE_BOOT_COMPLETED` + `AlarmBroadcastReceiver`）巩固防撤权与防卸载能力。
  2. 随后由解密运行中的 `Sova` 二阶段载荷联动 `AppAccessibilityService` 监测目标银行及加密货币应用切前台，渲染 WebView 覆盖层窃取账户密码、银行卡信息与会话 Cookie，并配合 `READ_SMS` / `RECEIVE_SMS` 与通知监听截获 2FA 验证码完成盗刷。
* **真实诱骗原话 / 界面文案**：

> **【获权后厂商悬浮窗授权诱导提示（`strings.xml#miuipopup`）】**
> * `"Allow pop-ups"`（允许弹出窗口）

![阶段 4 实景（同序列机制参照）：银行卡信息 WebView 覆盖层实景参照（画面实景：白底网页显示“Enter card details”标题、American Express/Visa/MasterCard/Diners Club/Discover/JCB 卡组织图标、“Card number”输入框与蓝色“Continue”按钮，对应获权后二阶段加密载荷触发的网银/卡密覆写套取场景）](../../../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **明文诱导资源与加密核心载荷分离**：`AndroidManifest.xml`、`res/values/strings.xml`、`res/xml/accessibilityservice.xml`、`assets/chrome.html`（207 KB）与 `assets/unique.html`（21 KB，含 `.mouse` 轨迹动画）均以明文存储；但 `classes.dex`（`1,332,652` 字节）仅含 `com.bean.*` 壳层逻辑及 `Ldalvik/system/DexClassLoader` 引用，Manifest 中声明的全部核心组件（`com.devapprove.a.ru.news.ui.LauncherActivity`、`AccessibilityGuideActivity`、`AccessibilityActivity`、`PermissionsActivity`、`XiaomiLoadActivity`、`OverlayService`、`AppAccessibilityService`、`NotificationService`）均在 `classes.dex` 中零命中，实际逻辑加密藏于 `2.3` MB 非文本资产 `assets/CtaDwII.json`（魔数 `71 66 57 5c …`）中并在运行期解密加载。
* **身份错配与防最近任务暴露配置**：包名 `com.bean.cousin`、组件前缀 `com.devapprove.a.ru.news.*`、泄露 AOSP 测试密钥与宣称品牌 `Chrome` 严重冲突；核心引导页 `AccessibilityGuideActivity` 设置 `excludeFromRecents="true"`、`singleInstance`、`noHistory="true"` 与 `@style/DTheme`，避免出现在系统多任务切换界面。
* **无障碍与高敏权限矩阵**：Manifest 声明 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`CALL_PHONE`、`RECORD_AUDIO`、`REQUEST_INSTALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 与 `WRITE_SETTINGS`，包内共计内嵌 `7` 份 HTML/JS 资产。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：暂无新增独立外部网页报告（本篇为在野单包实样逆向剖析，关联母事件：`wiki/[密码框诱导] Credential Phishing/[事件] Sova_v5防卸载Cookie窃取与勒索加密Android银行木马.md`）。
* **真实下载样本**：
  * 来源池：`MalwareBazaar_2022_2026`（样本年份 `2022`）
  * 完整 SHA-256：`7c805f51ee3b2994e742d73954e51d7c2c24c76455b0b9a1b44d61cb4e280502`
  * 本地归档路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Sova_7c805f51ee3b2994.apk`
