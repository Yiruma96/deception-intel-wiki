# [sample] Android 2026-12 俄语投票 GolosRu（四冠权限 + 14 项全栈 DEX 原语 + 假白域 API 混淆实样）

* **攻击类型**：高危权限诱导 · 四冠系统组件（无障碍 + 设备管理器 + 通知监听 + VPN）全权控制 + 虚拟屏/无线 ADB 持久化远控（Aether SpyRAT）
* **活跃时间与地区**：首次捕获日期 `2026-12-06` · 俄语投票主题传播载体（`GolosRu`）
* **涉事软件与样本**：
  * **伪装应用与包名**：`GolosRu`（包名 `com.softlab.sync`，`targetSdk=34`，`minSdk=26`，`Launchers=0` 零桌面入口）
  * **恶意家族与原始文件**：`GolosRu-Aether-SpyRAT`；原始交付文件 `aether_s4_ZaPOzQUOun_e33e0e623528.apk`（`8,526,212` 字节，情报标签 `Aether, Android, apk, RAT`）
  * **外联混淆/噪声 URL（已去活）**：`hxxps://api[.]adobe[.]io/creative/v1/assets`、`hxxps://api[.]airtable[.]com/v0/appXXXXXXXX/Table`、`hxxps://api[.]alchemy[.]com/v2/getNFTs`、`hxxps://api[.]algolia[.]com/1/indexes`
  * **高危权限与组件**：核心档案记录总计 43 项权限（Manifest 确定性解析实测声明 35 项权限，包含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`MediaProjection`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS` 等）；同时集齐 `AccessibilityService`（`a11y=1`）、`DeviceAdminReceiver`（`admin=1`）、`NotificationListenerService`（`notif=1`）、`VpnService`（`vpn=1`）四大系统高权组件
  * **SHA-256**：`e33e0e623528c21c0e8271495b03c3e730943765167e3a8e261c489e99086897`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/GolosRu-Aether-SpyRAT_e33e0e623528_e33e0e623528c21c0e8271495b03c3e730943765167e3a8e261c489e99086897.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/GolosRu-Aether-SpyRAT_e33e0e623528c21c.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（俄语投票主题前端投放器分发）

* **行为序列与强迫交互**：
  1. 攻击者以俄语投票应用 `GolosRu` 为名义包装攻击载荷，通过前置俄语投票投放器向目标用户分发恶意安装包。
* **真实诱骗原话 / 界面文案**：原文未披露前置投放器前端引流话术。

#### 阶段 2：诱导进入与释放落地（Session 释放绕过受限设置 + 零图标潜伏）

* **行为序列与强迫交互**：
  1. 前置投放器通过 `PackageInstaller$Session` 释放本二阶段远控主体（`com.softlab.sync`，`targetSdk=34`），绕过 Android 系统对侧载来源应用的「受限设置（Restricted Settings）」限制。
  2. 样本配置 `Launchers=0`，落盘安装后不在系统桌面生成可见图标，进入静默潜伏状态。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：端内强迫交互与权限授权（假 Google Play 服务强迫引导 + 四冠高权收编）

* **行为序列与强迫交互**：
  1. 恶意程序以“设备管理与任务自动化”及“必须启用 Google Play 服务才能正常运行”为由，弹出强迫授权提示框引导用户进入系统设置。
  2. 结合分步图文教学与「受限设置」跨页引导流程，诱使受害者逐项激活无障碍服务（`AccessibilityService`）、设备管理器（`DeviceAdminReceiver`）、通知使用权（`NotificationListenerService`）与 VPN 服务（`VpnService`）。
  3. 在同类功能强绑与拒权循环机制中，若用户在系统无障碍授权确认框点击拒绝（Deny）并返回应用，应用会在数秒内反复重弹诱导弹窗持续施压，迫使用户最终开启权限。
* **真实诱骗原话 / 界面文案**：

> **【样本 ARSC 混淆键硬编码文案（`r_btxabpzivual`、`r_psbhwgvuajgw`）】**
> * `"%1$s won't work unless you enable Google Play services"`（除非您启用 Google Play 服务，否则 %1$s 将无法正常工作。）
> * `"Accessibility service for convenient device management and task automation"`（用于便捷设备管理与任务自动化的无障碍服务）
>
> **【同类无障碍循环催权机制参照界面文案（图 1：`Streaming Video Optimization` 9 步真机流转）】**
> * `"Attention: To continue watching the video on your phone, you must enable Streaming Video Optimization (SVO), select it in the menu and turn it on!"`（注意：要在手机上继续观看视频，您必须启用流媒体视频优化（SVO），请在菜单中选择并开启它！）

![阶段 3 实景（同类无障碍循环催权机制参照）：9 步真机 UTG 流转展示以功能强绑弹窗诱导进入无障碍列表，点击 Deny 拒权返回后 2 秒内即反复重弹相同诱导弹窗持续施压](../../../../assets/samples/android/0a5a317859cc_utg_storyboard.png)

#### 阶段 4：窃密、盗刷与收割（14 项全栈远控、USSD 呼叫转移、虚拟屏黑屏操控与无线 ADB 持久化）

* **行为序列与强迫交互**：
  1. 获取四冠高危组件权限后，样本依托 14 项 DEX 高敏原语实现全方位端侧接管：通过无障碍节点检索与手势派发（`a11y_find_by_id`、`a11y_find_by_text`、`a11y_dispatch_gesture`、`a11y_global_action`、`a11y_window_content`）自动操作任意应用界面，并借助 `device_admin_lock` 锁屏及阻止用户卸载。
  2. 创建虚拟屏幕（`virtual_display`）实施黑屏静默操控，同时开启屏幕录制（`mediaprojection_capture`）与锁屏 PIN 检查（`keyguard_pin_check`）捕获屏幕内容与凭据。
  3. 利用短信读取（`READ_SMS`）、通讯录读取（`READ_CONTACTS`）、通知监听与 `vpn_service_prepare` 窃取验证信息并劫持流量；执行 `call_forwarding_ussd` 设置 USSD 呼叫转移拦截语音验证来电；结合 `webview_js_interface` 实施覆盖钓鱼，并通过 `wireless_adb_pair` 建立无线 ADB 持久化控制通道。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **未加壳单 DEX 与 14 项全栈高危原语**：落盘 APK（`8,526,212` 字节）为未加壳标准包，包含 1 个明文可读的 `classes.dex`（`9,839,304` 字节，无商业加壳特征）。Manifest 声明四冠系统组件（`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`NotificationListenerService`、`VpnService`）及 `MediaProjection`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`；DEX 字节码命中全部 14 项高危原语：
  * 无障碍操控类：`a11y_dispatch_gesture`、`a11y_find_by_id`、`a11y_find_by_text`、`a11y_global_action`、`a11y_window_content`
  * 屏幕与凭据窃取类：`mediaprojection_capture`、`virtual_display`、`keyguard_pin_check`、`webview_js_interface`
  * 通信与持久控制类：`call_forwarding_ussd`、`device_admin_lock`、`package_installer_session`、`vpn_service_prepare`、`wireless_adb_pair`
* **白域 API 稻草人反静态检测**：样本在 DEX 中批量填充占位符式合法云服务 API URL，包括 `hxxps://api[.]adobe[.]io/creative/v1/assets`、`hxxps://api[.]airtable[.]com/v0/appXXXXXXXX/Table`、`hxxps://api[.]alchemy[.]com/v2/getNFTs`、`hxxps://api[.]algolia[.]com/1/indexes`，用于稀释基于外联域名的传统静态检测异常评分。
* **混淆 ARSC 键与多语言强迫文案**：在 `resources.arsc` 中使用 `r_psbhwgvuajgw`、`r_btxabpzivual` 等随机化资源键名隐藏“启用 Google Play 服务”与“任务自动化无障碍服务”诱导字符串，并配合 `Launchers=0` 隐匿桌面入口。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无（本篇为本地在野捕获单包实样逆向分析档案，关联背景事件：`[事件] 2026年Q2至Q3安卓Mamont与Creduz银行木马大规模转向Dropper壳化分发绕过受限设置统计实证`）
* **真实下载样本**：
  * 情报来源：`live_malwarebazaar`（首次捕获日期 `2026-12-06`，情报标签 `Aether, Android, apk, RAT`）
  * 完整 SHA-256：`e33e0e623528c21c0e8271495b03c3e730943765167e3a8e261c489e99086897`
  * 本地 `样本总库_All_Samples` 路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/GolosRu-Aether-SpyRAT_e33e0e623528_e33e0e623528c21c0e8271495b03c3e730943765167e3a8e261c489e99086897.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/GolosRu-Aether-SpyRAT_e33e0e623528c21c.apk`
