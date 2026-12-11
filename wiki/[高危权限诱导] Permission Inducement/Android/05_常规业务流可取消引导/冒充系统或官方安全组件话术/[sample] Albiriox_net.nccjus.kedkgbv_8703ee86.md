# [sample] Albiriox 仿冒 System Service 结合 BadPack 与华为/小米电池保活话术诱导控屏实样（`net.nccjus.kedkgbv` / `8703ee86`）

* **攻击类型**：高危权限诱导 · Android 银行木马 BadPack 畸形封包、仿系统图文引导与同机控屏欺诈（ODF / hVNC）
* **活跃时间与地区**：2026-07-22（MalwareBazaar 首次捕获时间 `2026-07-22 11:26:17`）· 覆盖俄语（`ru`）、英语（`en`）、乌克兰语（`uk`）、乌兹别克语（`uz`）、西班牙语（`es`）等多语种受众 · 样本大小 `3,352,584` 字节
* **涉事软件与样本**：
  * **伪装应用与包名**：`System Service`（清单标签 `archive`，包名 `net.nccjus.kedkgbv`，曾用安装包名 `0d.apk`，`minSdk=24` / `targetSdk=34`）
  * **恶意家族**：`Albiriox`
  * **高危组件与能力**：注册无障碍服务 `net.nccjus.kedkgbv.PuPr2h8dJCWA`（`res/xml/accessibility_service_config.xml`）、`MediaProjection` 录屏与 `VirtualDisplay` 控屏、锁屏 PIN 探测、WebView JS 双向桥接
  * **SHA-256**：`8703ee8685a47d4085b737b29aaa0f6f7898985b41963bd15d7027c75a609a3e`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Albiriox_8703ee8685a4_8703ee8685a47d4085b737b29aaa0f6f7898985b41963bd15d7027c75a609a3e.zip`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Albiriox_8703ee8685a47d40.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假系统组件伪装侧载与后台运行豁免请求

* **行为序列与强迫交互**：
  1. 攻击者通过假商店或社交下载页投递伪装为系统组件 `System Service`（清单标签 `archive`）的 APK（`0d.apk`），并采用随机包名 `net.nccjus.kedkgbv` 与 BadPack 畸形 ZIP 扩展头绕过常规静态解析。
  2. 当由前置释放器或浏览器引导安装时，需先诱使用户在系统「允许安装未知应用（Install unknown apps）」页面手动打开「Allow from this source」开关放行安装。
  3. 应用启动后在黑色背景上弹出系统级后台运行豁免对话框，请求允许 `archive` 始终在后台运行，为后续跨页图文引导与驻留控制做准备。
* **真实诱骗原话 / 界面文案**：

> **【后台运行豁免弹窗文案（真机实拍提取）】**
> * `"Let app always run in background? Allowing archive to always run in the background may reduce battery life. You can change this later from Settings > Apps & notifications."`（“允许应用始终在后台运行吗？允许 archive 始终在后台运行可能会缩短电池续航。您稍后可以在“设置 > 应用和通知”中更改此设置。”）

![阶段 1 实景（本机实拍）：黑色背景上弹出“Let app always run in background?”系统权限对话框，请求允许 archive 始终在后台运行](../../../../assets/samples/android/8703ee8685a4_emu_step1.png)

![阶段 1 实景（本机实拍·同序列系统界面参照）：两阶段释放器在“Install unknown apps”页面诱导开启“Allow from this source”并确认安装内嵌 APK 的流转参照](../../../../assets/samples/android/545fb5d571ca_utg_storyboard.png)

#### 阶段 2：多语种高仿系统图文导航与 OEM 电池防杀话术诱导

* **行为序列与强迫交互**：
  1. 应用拉起内置本地 WebView 引导页 `assets/index.html`（标题 `<title>Enable Accessibility</title>`），支持俄语（`ru`）、英语（`en`）、乌克兰语（`uk`）、乌兹别克语（`uz`）、西班牙语（`es`）动态切换。
  2. 页面使用 CSS/HTML 绘制高仿安卓系统设置界面（`.mockup-container` 与 `.step-label` 编号气泡），以“已为您打开无障碍设置”的口吻配合分步编号卡片，手把手诱导用户点击「已下载的应用 / 已安装的应用」并打开开关、点击确认，底部放置强引导按钮 `Go to Settings`。
  3. 针对国产定制系统激进的后台查杀机制，引导页专门内置针对华为/荣耀（`warning_huawei`）与小米（`warning_xiaomi`）的专项警告文案，诱导用户将恶意应用手动加入电池「受保护应用」或关闭电池优化。
* **真实诱骗原话 / 界面文案**：

> **【分步无障碍导航英文版原话（提取自 `assets/index.html` · `i18n.en`）】**
> * `"Find and enable"`（“查找并启用”）
> * `"We opened Accessibility settings. Follow the steps below."`（“我们已打开无障碍设置。请按以下步骤操作。”）
> * `"Tap"` → `"Downloaded apps"` / `"Installed apps"` → `"Find"` → `"and tap on it"` → `"Turn on the toggle"` → `"and confirm"`（依次指示点击“已下载的应用 / 已安装的应用”→ 找到目标并点击 → 打开开关并确认）
> * `"Scroll down if you don't see it"`（“如果未看到请向下滚动”）
> * `"Go to Settings"`（“前往设置”）
>
> **【分步无障碍导航俄语主投版原话（提取自 `assets/index.html` · `i18n.ru`）】**
> * `"Мы открыли настройки доступности. Следуйте инструкции ниже."`（“我们已打开无障碍设置，请按以下指引操作。”）
> * `"Скачанные приложения"` / `"Установленные приложения"` → `"Включите переключатель"` → `"и подтвердите"` → `"Перейти в настройки"`
>
> **【华为/荣耀与小米 OEM 专项防杀保活原话（提取自 `assets/index.html`）】**
> * 华为/荣耀（`warning_huawei`）：`"Huawei/Honor: add the app to \"Protected apps\" in battery settings."`（“华为/荣耀：请在电池设置中将本应用添加到‘受保护应用’。”） / `"Huawei/Honor: добавьте приложение в «Защищённые» в настройках батареи."`
> * 小米（`warning_xiaomi`）：`"Xiaomi may disable the service. Turn off battery optimization for this app."`（“小米可能会停用该服务。请关闭本应用的电池优化。”） / `"Xiaomi может отключать службу. Отключите оптимизацию батареи для приложения."`

#### 阶段 3：获权后自扩权防撤权与隐蔽 VNC 录屏

* **行为序列与强迫交互**：
  1. 受害者开启无障碍服务 `net.nccjus.kedkgbv.PuPr2h8dJCWA` 后，木马获得 `canRetrieveWindowContent="true"` 与高级交互窗口读取能力（`accessibilityFlags="0x00000073"`）。
  2. 当受害者尝试进入设置页撤回无障碍权限或卸载应用时，恶意代码利用 `getRootInActiveWindow`、`dispatchGesture` 与 `performGlobalAction` 自动执行返回或点击阻断。
  3. 同时调用 `createScreenCaptureIntent` 触发系统录屏授权弹窗，并配合无障碍手势自动点击确认放行，随后创建 `VirtualDisplay` 实现远程隐蔽控屏（hVNC）。

* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：金融覆盖层劫持与同机资金收割

* **行为序列与强迫交互**：
  1. 利用 `KeyguardManager` 监测设备解锁状态并窃取锁屏 PIN 凭据。
  2. 持续监测前台启动的金融或加密钱包应用，通过 `WebView.addJavascriptInterface` 双向桥接注入伪造登录或 PIN 输入覆盖层，或直接借助 hVNC 通道在受害者设备本机静默完成同机欺诈转账（ODF）。

* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **无障碍服务核心配置（`res/xml/accessibility_service_config.xml`）**：
  ```xml
  <accessibility-service
      android:accessibilityEventTypes="0xFFFFFFFF"
      android:accessibilityFeedbackType="0x00000010"
      android:notificationTimeout="100"
      android:accessibilityFlags="0x00000073"
      android:canRetrieveWindowContent="true"
      android:canRequestTouchExplorationMode="false"
      android:canRequestEnhancedWebAccessibility="true" />
  ```
  配置订阅全量界面事件（`0xFFFFFFFF`）并开启窗口内容读取与标志位 `0x73`（含 `FLAG_RETRIEVE_INTERACTIVE_WINDOWS`、`FLAG_REPORT_VIEW_IDS`、`FLAG_INCLUDE_NOT_IMPORTANT_VIEWS`），用于精准定位金融应用输入框控件 ID 与余额/密码文本。
* **DEX 高危交互 API 链**：
  * 无障碍与防撤权：`getRootInActiveWindow`、`findAccessibilityNodeInfosByViewId`、`findAccessibilityNodeInfosByText`、`dispatchGesture`、`performGlobalAction`。
  * 远程隐蔽控屏：`createScreenCaptureIntent`（`MediaProjection`）、`createVirtualDisplay`。
  * 凭据与覆盖劫持：`KeyguardManager`、`WebView.addJavascriptInterface`。
* **BadPack ZIP 畸形头对抗**：
  * 容器 Magic 为 `504b0304`（ZIP/APK），但刻意构造畸形扩展字段 `Corrupt extra field 0x2822, size=23287`，导致标准 Python 及常规静态解析引擎报错无法枚举条目与清单，而 Android 系统底层 `libziparchive` 仍可正常安装与运行该包。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MalwareBazaar 样本记录（`8703ee8685a47d40`）](https://bazaar.abuse.ch/sample/8703ee8685a47d4085b737b29aaa0f6f7898985b41963bd15d7027c75a609a3e)
* **真实下载样本**：
  * SHA-256：`8703ee8685a47d4085b737b29aaa0f6f7898985b41963bd15d7027c75a609a3e`
  * 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Albiriox_8703ee8685a4_8703ee8685a47d4085b737b29aaa0f6f7898985b41963bd15d7027c75a609a3e.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Albiriox_8703ee8685a47d40.apk`
