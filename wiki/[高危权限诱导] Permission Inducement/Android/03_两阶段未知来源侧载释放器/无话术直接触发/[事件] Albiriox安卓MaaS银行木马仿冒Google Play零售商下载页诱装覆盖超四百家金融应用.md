# [事件] Albiriox安卓MaaS银行木马仿冒Google Play零售商下载页诱装覆盖超四百家金融应用

* **攻击类型**：高危权限诱导 · MaaS 远控银行木马（RAT + ODF 同机实时欺诈 + 假 Google Play 商店滴管侧载 + 无障碍滥用与黑屏遮罩）
* **活跃时间与地区**：2025 年 9 月启动 MaaS 招募，2025 年 11–12 月集中披露，关联在野样本持续活跃至 2026 年 7 月 · 首发波次主攻奥地利并迅速扩展至欧美及全球多国 · 内部应用监控数据库覆盖超 400 款银行、金融科技、支付与加密货币应用
* **涉事软件与样本**：
  * **恶意家族与运营模式**：Albiriox（Android RAT & Banking Trojan，MaaS 恶意软件即服务）
  * **伪装应用与实测样本包名**：虚假零售商促销应用（高仿 Google Play 下载页）、通用名称伪装（包含 `"utility"`、`"security"`、`"retailer"`、`"investment"` 等词汇）；实测在野样本 `com.nmz.nmz`（显示名 `TikTok 18+`，原始文件名 `dexopt.sssgf.apk`，无障碍服务 `com.nmz.nmz.AccessService`）及 `net.nccjus.kedkgbv`（显示名 `System Service` / 清单标签 `archive`，原始文件名 `0d.apk`，无障碍服务 `net.nccjus.kedkgbv.PuPr2h8dJCWA`）
  * **高危权限与系统能力**：未知来源应用安装权限、`AccessibilityService`（`0xFFFFFFFF` 全事件监听、窗口内容读取、手势模拟 `dispatchGesture` 与全局操作 `performGlobalAction`）、后台常驻与电池优化白名单、`MediaProjection` / `VirtualDisplay` 屏幕采集与黑屏遮罩、`KeyguardManager` 锁屏监测
  * **报告披露 MD5 IOCs**：`b6bae028ce6b0eff784de1c5e766ee33`（`Android/Trojan.Agent.ACR3A2DCCDFH18`）、`61b59eb41c0ae7fc94f800812860b22a`（`Android/Trojan.Dropper.ACR9B7ECE83D1`）、`f09b82182a5935a27566cdb570ce668f`（`Android/Trojan.Banker.ACRD716BEE9D2`）、`f5b501e3d766f3024eb532893acc8c6c`（`Android/Trojan.Agent.ACRFE97438AC5`）
  * **本地关联样本 SHA-256 与总库路径**：
    * `3269a0116ce0915afdd32e8d87b05ae9f5c00fcf0a6729add39a6a87aaf30089`（`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Albiriox_3269a0116ce0_3269a0116ce0915afdd32e8d87b05ae9f5c00fcf0a6729add39a6a87aaf30089.zip`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Albiriox_3269a0116ce0915a.apk`）
    * `8703ee8685a47d4085b737b29aaa0f6f7898985b41963bd15d7027c75a609a3e`（`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Albiriox_8703ee8685a4_8703ee8685a47d4085b737b29aaa0f6f7898985b41963bd15d7027c75a609a3e.zip`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Albiriox_8703ee8685a47d40.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：短信钓鱼引流与高仿 Google Play 零售商页面接触

* **行为序列与强迫交互**：
  1. 自 2025 年 9 月启动 MaaS 招募后，不同租户操作者通过短信钓鱼（Smishing）或冒充知名品牌、应用商店的推广链接向受害者投递入口（早期波次主要面向奥地利，随后扩展至多地区）。
  2. 在至少一起公开披露的攻击活动中，受害者点击短信链接后被导向一个高仿 Google Play 下载页的虚假零售商应用页面；在后续在野投递变体中，攻击者亦使用 `TikTok 18+`（`com.nmz.nmz`）等热门娱乐诱饵或 `System Service`（`net.nccjus.kedkgbv`）等通用系统名称降低警惕。
* **真实诱骗原话 / 界面文案**：

> **【伪装应用与零售商诱饵标签（Malwarebytes 报告披露）】**
> * 报告披露攻击者常使用包含 `"utility"`（「实用工具」）、`"security"`（「安全」）、`"retailer"`（「零售商」）或 `"investment"`（「投资」）等通用词汇的应用名称，并伪造高仿 Google Play 商店下载页的虚假零售商应用页面诱使下载。

#### 阶段 2：两阶段释放器侧载与加密主载荷落地

* **行为序列与强迫交互**：
  1. 受害者在仿冒下载页上点击下载并安装首个应用——通常是一个体积较小、看似无害的一阶段释放器（Dropper / Loader）。
  2. 释放器在取得额外权限（如允许安装未知来源应用）后，从远端拉取并安装经过加密加壳（Obfuscation and Crypting Services）的 Albiriox 主木马载荷，以此绕过应用商店与终端静态扫描检测。
  3. 实测在野样本亦采用对抗打包与资源混淆手法（如 `8703ee86` 利用畸形 ZIP 扩展头使常规解析工具失败，而 Android 系统仍可正常安装）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（同序列系统机制参照）：Android 系统「允许来自此来源的应用（Allow from this source）」未知来源安装拆盾授权及二阶段 APK 释放流转参照](../../../../assets/samples/android/545fb5d571ca_utg_storyboard.png)

#### 阶段 3：端内后台保活、高仿无障碍图文引导与 OEM 专项拆盾

* **行为序列与强迫交互**：
  1. **后台运行与电池优化白名单申请**：在实测样本 `TikTok 18+`（`com.nmz.nmz`）与 `System Service` / `archive`（`net.nccjus.kedkgbv`）启动期，应用弹出系统级后台运行许可对话框，要求始终在后台运行并忽略电池限制。
  2. **高仿系统无障碍分步图文教程与 OEM 专项保活引导**：在 `net.nccjus.kedkgbv` 样本分析中记录其内置多语种本地引导页 `assets/index.html`（支持俄语、英语、乌克兰语、乌兹别克语、西班牙语），模拟系统无障碍菜单样式并配以编号步骤标签与「Go to Settings」跳转按钮，同时针对华为/荣耀（加入电池「受保护应用」）与小米（关闭电池优化）给出专门提示。
  3. **系统无障碍页引导与防关闭恐吓**：在 `com.nmz.nmz` 样本中，应用跳转至 Android 系统无障碍设置列表并弹出引导提示要求开启服务；同时在其 `res/xml/accessibility_service_config.xml` 描述字段中写入冒充系统巡检的警告语句，在用户查看详情或企图关闭权限时施加心理阻吓。
  4. **自动扩权与控屏准备**：一旦获得无障碍服务权限，Albiriox 自动完成后续点击、读取屏幕内容、绕过安全确认提示，并拉起 `MediaProjection` / `VirtualDisplay` 屏幕共享与手势注入能力。
* **真实诱骗原话 / 界面文案**：

> **【实测样本后台运行权限弹窗原话（`com.nmz.nmz` / `net.nccjus.kedkgbv` 真机实采）】**
> * `"Let app always run in background?"`（「是否允许应用始终在后台运行？」）
> * `"Allowing TikTok 18+ to always run in the background may reduce battery life."`（「允许 TikTok 18+ 始终在后台运行可能会缩短电池续航。」）
> * `"Allowing archive to always run in the background may reduce battery life."`（「允许 archive 始终在后台运行可能会缩短电池续航。」）
> * `"You can change this later from Settings > Apps & notifications."`（「您稍后可以在“设置 > 应用和通知”中更改此设置。」）
>
> **【实测样本系统无障碍设置页底部引导提示（`com.nmz.nmz` 真机实采）】**
> * `"Please enable Accessibility Service for this app"`（「请为此应用开启无障碍服务」）
>
> **【实测样本无障碍详情页防撤权恐吓原话（`com.nmz.nmz` `accessibility_service_description`）】**
> * `"An inspection is in progress, please do not turn off."`（「正在进行安全检查，请勿关闭。」）
>
> **【实测样本内置多语种引导页与 OEM 专项话术（`net.nccjus.kedkgbv` `assets/index.html`）】**
> * `"Find and enable"`（「查找并启用」）
> * `"We opened Accessibility settings. Follow the steps below."`（「我们已打开无障碍设置。请按以下步骤操作。」）
> * `"Tap"` → `"Downloaded apps"` / `"Installed apps"` → `"Find"` → `"and tap on it"` → `"Turn on the toggle"` → `"and confirm"`（「点击」→「已下载的应用 / 已安装的应用」→「找到」→「并点击它」→「打开开关」→「并确认」）
> * `"Scroll down if you don't see it"`（「如果未看到，请向下滚动」）
> * `"Go to Settings"`（「前往设置」）
> * 俄语主投版本：`"Мы открыли настройки доступности. Следуйте инструкции ниже."`（「我们已打开无障碍设置。请按以下指引操作。」）
> * 华为/荣耀专项提示：`"Huawei/Honor: add the app to \"Protected apps\" in battery settings."`（俄语：`"Huawei/Honor: добавьте приложение в «Защищённые» в настройках батареи."`，「华为/荣耀：请在电池设置中将该应用添加到“受保护应用”。」）
> * 小米专项提示：`"Xiaomi may disable the service. Turn off battery optimization for this app."`（俄语：`"Xiaomi может отключать службу. Отключите оптимизацию батареи для приложения."`，「小米可能会停用该服务。请关闭此应用的电池优化。」）

![阶段 3 实景（本机实拍）：`TikTok 18+`（`com.nmz.nmz`）弹出后台常驻运行电池白名单请求框](../../../../assets/samples/android/3269a0116ce0_emu_step1.png)

![阶段 3 实景（本机实拍）：系统无障碍列表展示 `TikTok 18+` 关闭状态并弹出「Please enable Accessibility Service for this app」诱导提示](../../../../assets/samples/android/3269a0116ce0_emu_step2.png)

![阶段 3 实景（本机实拍）：`System Service` / `archive`（`net.nccjus.kedkgbv`）弹出后台常驻运行授权对话框](../../../../assets/samples/android/8703ee8685a4_emu_step1.png)

#### 阶段 4：覆盖层钓鱼、黑屏遮罩与同机实时远控盗刷

* **行为序列与强迫交互**：
  1. **覆盖层凭据与验证码窃取**：Albiriox 监控内部超 400 款银行、支付与加密货币应用列表；当目标应用处于前台时，可弹出伪造的登录或验证覆盖层（在 `com.nmz.nmz` 实样中内置英语与德语双语密码输入提示模板），窃取账户密码与动态验证码。
  2. **实时屏幕流与远程操控（RAT）**：木马将受害者手机屏幕实时回传至控制端，攻击者在远程如亲自手持设备般执行点击、滑动、输入与页面导航操作。
  3. **黑屏/假界面遮罩（Black-screen Masking）**：远程操作期间，木马在设备前端展示黑屏或伪造界面掩盖真实交互，使受害者无法察觉后台正在进行的转账操作。
  4. **同机实时欺诈（On-Device Fraud）**：攻击者直接利用受害者本机与已认证的银行/加密钱包会话发起并批准转账，借此绕过传统多因素认证（MFA）与设备指纹风控校验，直接转空账户资金。
* **真实诱骗原话 / 界面文案**：

> **【实测样本假密码覆盖框多语种模板（`com.nmz.nmz` `enter_password_for`）】**
> * 英语默认：`"Enter password for %1$s"`（「请输入 %1$s 的密码」）
> * 德语定向（`de`）：`"Passwort eingeben für %1$s"`（「请输入 %1$s 的密码」）

---

### 真实样本静态逆向与代码对抗特征

* **`com.nmz.nmz`（`3269a0116ce0915afdd32e8d87b05ae9f5c00fcf0a6729add39a6a87aaf30089`）静态结构与无障碍配置**：
  * **基础信息**：包名 `com.nmz.nmz`，显示名 `TikTok 18+`，原始文件名 `dexopt.sssgf.apk`，`minSdk=26` / `targetSdk=33`，APK 含 975 个条目与 7 个 DEX（`classes.dex` 及 `classes2–7.dex`），无原生 `.so` 库。
  * **极端路径与资源噪声混淆**：`assets/` 下构造长达 1,000+ 字符、混杂西里尔与不可打印字符的深层嵌套目录（如 `assets/xrciqcyspgЫ¦Ы–.../faq.html`），诱发 Windows `MAX_PATH` 异常与常规静态解包工具崩溃，同时混入大量前端 JS（如 `toastify.js`、`1695.js`）与壁纸资源稀释静态特征。
  * **无障碍 XML 配置（`res/xml/accessibility_service_config.xml`，绑定 `com.nmz.nmz.AccessService`）**：
```xml
<accessibility-service
    android:description="@7F12001B /* An inspection is in progress, please do not turn off. */"
    android:settingsActivity=".MainActivity"
    android:accessibilityEventTypes="0xFFFFFFFF"
    android:accessibilityFeedbackType="0x00000010"
    android:notificationTimeout="100" />
```
* **`net.nccjus.kedkgbv`（`8703ee8685a47d4085b737b29aaa0f6f7898985b41963bd15d7027c75a609a3e`）打包对抗与高危机制**：
  * **BadPack 畸形 ZIP 头对抗**：文件大小 `3,352,584` 字节，存在损坏的扩展字段（`Corrupt extra field 0x2822, size=23287`），导致标准 Python ZIP 库与部分静态解析工具无法读取清单与 DEX 结构，但 Android `libziparchive` 仍可正常安装。
  * **无障碍配置与交互能力（`net.nccjus.kedkgbv.PuPr2h8dJCWA`）**：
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
  * **核心控屏 API 组合（基于历史深度剖析记录）**：通过 `getRootInActiveWindow`、`findAccessibilityNodeInfosByViewId`、`findAccessibilityNodeInfosByText`、`dispatchGesture` 与 `performGlobalAction` 实现界面采集与防撤权回弹；配合 `MediaProjection.createScreenCaptureIntent` 与 `createVirtualDisplay` 实施远程控屏；利用 `KeyguardManager` 监测锁屏状态并通过 `WebView.addJavascriptInterface` 连接本地引导页与覆盖层交互。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Malwarebytes: Albiriox Android Malware Controls Phone and Drains Bank Account](https://www.malwarebytes.com/blog/news/2025/12/new-android-malware-lets-criminals-control-your-phone-and-drain-your-bank-account)
  * [Cleafy Labs Research Index: Albiriox Exposed](https://www.cleafy.com/labs)
* **真实下载样本**：
  * [MalwareBazaar: 3269a0116ce0915a](https://bazaar.abuse.ch/sample/3269a0116ce0915afdd32e8d87b05ae9f5c00fcf0a6729add39a6a87aaf30089/) | SHA-256: `3269a0116ce0915afdd32e8d87b05ae9f5c00fcf0a6729add39a6a87aaf30089` | 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Albiriox_3269a0116ce0_3269a0116ce0915afdd32e8d87b05ae9f5c00fcf0a6729add39a6a87aaf30089.zip`; `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Albiriox_3269a0116ce0915a.apk`
  * [MalwareBazaar: 8703ee8685a47d40](https://bazaar.abuse.ch/sample/8703ee8685a47d4085b737b29aaa0f6f7898985b41963bd15d7027c75a609a3e/) | SHA-256: `8703ee8685a47d4085b737b29aaa0f6f7898985b41963bd15d7027c75a609a3e` | 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Albiriox_8703ee8685a4_8703ee8685a47d4085b737b29aaa0f6f7898985b41963bd15d7027c75a609a3e.zip`; `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Albiriox_8703ee8685a47d40.apk`
