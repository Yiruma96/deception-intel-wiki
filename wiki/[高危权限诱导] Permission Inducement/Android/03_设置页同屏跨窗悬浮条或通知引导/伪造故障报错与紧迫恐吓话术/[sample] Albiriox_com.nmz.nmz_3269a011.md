# [sample] Albiriox 仿冒 TikTok 18+ 借后台保活与巡检话术诱导无障碍授权及双语密码框窃密实样（`com.nmz.nmz` / `3269a011`）

* **攻击类型**：高危权限诱导 · Android 银行木马无障碍服务滥用与动态覆盖层凭据窃取
* **活跃时间与地区**：2025-12-10（MalwareBazaar 首次捕获时间 `2025-12-10 12:55:51`）· 面向英语区与德语区（`de`）金融及钱包用户 · 实样静态分析含 975 个 ZIP 条目与 7 个 DEX 分包
* **涉事软件与样本**：
  * **伪装应用与包名**：`TikTok 18+`（包名 `com.nmz.nmz`、原始文件名 `dexopt.sssgf.apk`、`minSdk=26` / `targetSdk=33`）
  * **恶意家族**：`Albiriox`
  * **高危组件与权限**：注册无障碍服务 `com.nmz.nmz.AccessService`（绑定 `res/xml/accessibility_service_config.xml`）、后台运行豁免请求、覆盖层凭据劫持
  * **SHA-256**：`3269a0116ce0915afdd32e8d87b05ae9f5c00fcf0a6729add39a6a87aaf30089`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Albiriox_3269a0116ce0_3269a0116ce0915afdd32e8d87b05ae9f5c00fcf0a6729add39a6a87aaf30089.zip`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Albiriox_3269a0116ce0915a.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：色情短视频诱饵伪装与后台保活授权

* **行为序列与强迫交互**：
  1. 攻击者将木马包装为成人/擦边短视频应用 `TikTok 18+`（安装包 `dexopt.sssgf.apk`，包名 `com.nmz.nmz`），借助成人应用噱头降低受害者侧载安装时的安全戒备。
  2. 应用首次运行后，在黑色背景上率先触发系统样式的后台运行权限弹窗，诱导用户放行应用在后台持续驻留，为后续无障碍监听与云控加载建立持久化驻留条件。
* **真实诱骗原话 / 界面文案**：

> **【应用后台保活弹窗文案（真机实拍提取）】**
> * `"Let app always run in background? Allowing TikTok 18+ to always run in the background may reduce battery life. You can change this later from Settings > Apps & notifications."`（“允许应用始终在后台运行吗？允许 TikTok 18+ 始终在后台运行可能会缩短电池续航。您稍后可以在“设置 > 应用和通知”中更改此设置。”）

![阶段 1 实景（本机实拍）：黑色背景上弹出后台保活权限框，提示允许 TikTok 18+ 始终在后台运行并提供 Deny 与 Allow 按钮](../../../../assets/samples/android/3269a0116ce0_emu_step1.png)

#### 阶段 2：跳转系统无障碍设置与「巡检进行中」防关闭诱导

* **行为序列与强迫交互**：
  1. 随后恶意应用将受害者引导至系统「无障碍（Accessibility）」设置列表页面，在已下载应用（`DOWNLOADED APPS`）中列出处于关闭状态（`Off`）的 `TikTok 18+`。
  2. 页面底部持续弹出悬浮提示（Toast）催促用户开启该应用的无障碍服务。
  3. 当用户点进 `TikTok 18+` 的无障碍服务详情页时，系统直接渲染恶意应用配置在 `android:description` 中的描述文本，以“系统巡检正在进行中”的伪装口吻误导用户开启权限，并在受害者后续试图查看或撤权时恐吓其不敢关闭。
* **真实诱骗原话 / 界面文案**：

> **【无障碍列表底部悬浮诱导提示（真机实拍提取）】**
> * `"Please enable Accessibility Service for this app"`（“请为此应用启用无障碍服务”）
>
> **【无障碍服务详情页描述原话（提取自 `resources.arsc` / `accessibility_service_description`）】**
> * `"An inspection is in progress, please do not turn off."`（“正在进行巡检，请勿关闭。”）

![阶段 2 实景（本机实拍）：深色主题系统 Accessibility 设置页中显示 TikTok 18+ 为 Off，底部弹出悬浮提示“Please enable Accessibility Service for this app”](../../../../assets/samples/android/3269a0116ce0_emu_step2.png)

#### 阶段 3：云控加载隐蔽载荷与多语种假密码框定向窃密

* **行为序列与强迫交互**：
  1. 取得无障碍全屏事件监听权限后，恶意程序在后台拉起云控加密载荷（主体 DEX 逻辑经加密隐藏）。
  2. 持续监控前台活动窗口包名，当检测到目标金融或数字钱包应用启动时，动态拼接前台目标应用名称 `%1$s`，弹出高仿系统或目标应用的双语假密码输入框覆盖层，窃取并回传受害者凭据。
* **真实诱骗原话 / 界面文案**：

> **【多语种假密码窃密弹窗模板（提取自 `resources.arsc` / `enter_password_for`）】**
> * 英语默认：`"Enter password for %1$s"`（“输入 %1$s 的密码”）
> * 德语定向（`de`）：`"Passwort eingeben für %1$s"`（“输入 %1$s 的密码”）

---

### 真实样本静态逆向与代码对抗特征

* **无障碍服务核心配置（`res/xml/accessibility_service_config.xml`）**：
  ```xml
  <accessibility-service
      android:description="@7F12001B /* An inspection is in progress, please do not turn off. */"
      android:settingsActivity=".MainActivity"
      android:accessibilityEventTypes="0xFFFFFFFF"
      android:accessibilityFeedbackType="0x00000010"
      android:notificationTimeout="100" />
  ```
  绑定服务类 `com.nmz.nmz.AccessService`，订阅全量无障碍事件（`0xFFFFFFFF`）以感知前台界面切换与输入状态。
* **极端长路径与资源树混淆对抗**：
  * APK 共含 975 个条目、7 个 DEX（`classes.dex` 与 `classes2`–`7.dex`），`so_files` 为空。
  * 在 `assets/` 目录中构造长达 1,000+ 字符、混杂西里尔字符与不可打印字节的嵌套目录名（如 `assets/xrciqcyspgЫ¦Ы–.../faq.html`），故意触发 Windows `MAX_PATH` 限制与常规反编译工具解包崩溃。
  * 在包内混入大量合法壁纸及前端 JS 资产（如 `toastify.js`、`1695.js`）以稀释静态特征，并将主业务逻辑置于加密/云控 DEX 中规避纯静态 DEX API 扫描。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MalwareBazaar 样本记录（`3269a0116ce0915a`）](https://bazaar.abuse.ch/sample/3269a0116ce0915afdd32e8d87b05ae9f5c00fcf0a6729add39a6a87aaf30089)
* **真实下载样本**：
  * SHA-256：`3269a0116ce0915afdd32e8d87b05ae9f5c00fcf0a6729add39a6a87aaf30089`
  * 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Albiriox_3269a0116ce0_3269a0116ce0915afdd32e8d87b05ae9f5c00fcf0a6729add39a6a87aaf30089.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Albiriox_3269a0116ce0915a.apk`
