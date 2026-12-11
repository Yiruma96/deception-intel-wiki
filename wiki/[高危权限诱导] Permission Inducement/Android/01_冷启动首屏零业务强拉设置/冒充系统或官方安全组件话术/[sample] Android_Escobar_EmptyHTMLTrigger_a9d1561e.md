# [sample] Android Escobar 伪装 McAfee 借空 HTML 信号跳转无障碍与信用卡窃密实样

* **攻击类型**：移动银行覆盖木马（Mobile Banking Overlay Trojan）· 安全软件品牌冒充、本地 HTML 高仿系统无障碍设置页、空 HTML 信号隐蔽跳转、运行时字符串拼接规避与信用卡/OTP 凭据窃取
* **活跃时间与地区**：`2022` 年捕获归档（MalwareBazaar 2022–2026 在野样本池） · 原有档案未披露具体受害地区、感染数量或涉案金额
* **涉事软件与样本**：伪装应用名 `McAfee`（包名 `com.escobar.pablo`，`2022` 年，`targetSdk=30`，体积 `2,147,865` 字节）；恶意家族 `Escobar`（Aberebot 演进家族）；伪造签名证书主体 `Common Name: Google, Organizational Unit: Google, Organization: Google, Locality: San Francisco, State/Province: US, Country: US`；无障碍服务类 `com.example.pablo.AccessibilityService`（无障碍列表服务名继承应用名 `McAfee`）；远端控制与钓鱼面板 `http://melanieparker.42web.io/index2.php`；Manifest 实测声明 29 项权限（核心功能统计口径 25 项），含 `BIND_ACCESSIBILITY_SERVICE`、`CALL_PHONE`、`CAMERA`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`RECORD_AUDIO`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`SEND_SMS`；SHA-256 `a9d1561ed0d23a5473d68069337e2f8e7862f7b72b74251eb63ccc883ba9459f`；本地样本路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Escobar_a9d1561ed0d23a54.apk`、`无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Escobar__a9d1561ed0.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冒充 McAfee 侧载与冷启动 Toast/常驻通知引流

* **行为序列与强迫交互**：
  1. 攻击者将 `Escobar` 木马伪装为知名安全厂商杀毒应用 `McAfee`（桌面图标与显示名均为 `McAfee`，包名却带有作者署名 `com.escobar.pablo`，且自签名证书冒充 `Google`）。
  2. 用户安装启动 `com.example.pablo.MainActivity` 后，`onCreate` 立即读取 `SharedPreferences("setup")` 与系统 `Settings.Secure` 中的 `enabled_accessibility_services`；判定自身无障碍服务尚未开启且未处于模拟器环境时，立刻将字符串资源 `activate_accessibility` 与 `app_name` 拼接为完整引导句，连续弹出 3 次原生 `Toast` 提示。
  3. 同步在通知栏创建常驻通知（频道 `Channel 1` / `channel1`），其 `PendingIntent` 直接指向系统无障碍设置页 `android.settings.ACCESSIBILITY_SETTINGS`，不提供取消或跳过选项。
* **真实诱骗原话 / 界面文案**：

> **【冷启动 Toast 与通知栏拼接提示原文】**
> * `"Please enable Accessibility for McAfee"`（请为 McAfee 开启无障碍——由 `res/values/strings.xml` 中的 `activate_accessibility="Please enable Accessibility for "` 与 `app_name="McAfee"` 运行时拼接生成）

#### 阶段 2：本地 HTML 高仿系统无障碍设置页与空 HTML 信号隐蔽跳转

* **行为序列与强迫交互**：
  1. 冷启动未获权分支同时通过 `MainActivity` 内嵌 `WebView`（`R.layout.bank`，`id=webView`）加载本地离线网页 `file:///android_asset/welcome.html`（启用 JavaScript）。
  2. `assets/welcome.html` 在应用内全屏高度复刻 Android 系统「无障碍」设置界面，包含 `DOWNLOADED SERVICES`、`SCREEN READERS`、`DISPLAY` 三大系统分组及 `Select to speak`、`Switch Access`、`TalkBack`、`Text-to-speech output`、`Font size`、`Color inversion` 等仿真条目（状态均为 `OFF` / `Default`），并将伪装条目 `McAfee` 高亮置于列表中。
  3. 页面底部仅提供唯一伪造开关按钮 `div#btn`（无可见返回、取消或跳过出口），页脚展示 `"Please enable Accessibility for McAfee"`。
  4. 用户点击伪开关后，页面脚本 `ClickOK()` 执行 `location.replace("file:///android_asset/startaccessibility.html")`；由于 `startaccessibility.html` 内容仅为空白 `<html><body></body></html>`，用户肉眼完全无法察觉中转页面。
  5. `MainActivity$OooO0OO.onPageStarted` 监听到 URL 包含 `startaccessibility` 后，立即调用 `finishAndRemoveTask()` 清空自身任务栈并拉起真实系统无障碍设置页 `android.settings.ACCESSIBILITY_SETTINGS`，引导用户在真实系统列表中找到 `McAfee` 条目并开启开关。
* **真实诱骗原话 / 界面文案**：

> **【本地 HTML 高仿系统无障碍设置页原文（`assets/welcome.html`）】**
> * 仿真分组与条目：`"Accessibility"` / `"DOWNLOADED SERVICES"` / `"Accessibility Service"` / `"Select to speak"` / `"McAfee"` (`OFF`) / `"Switch Access"` / `"TalkBack"` / `"SCREEN READERS"` / `"Text-to-speech output"` / `"DISPLAY"` / `"Font size"` / `"Display size"` / `"Magnification"` / `"Color correction"` / `"Color inversion"` / `"OFF"` / `"Default"`
> * 页脚引导句：`"Please enable Accessibility for McAfee"`（请为 McAfee 开启无障碍）
>
> **【系统无障碍列表项说明原文（`strings.xml` `accessibility_service_description`）】**
> * `"McAfee needs to be enabled to work correctly."`（需要启用 McAfee 才能正常工作。）

![阶段 2 实景（本样本包内 HTML 提取画面）：assets/welcome.html 渲染高仿系统 Accessibility Service 设置页，将 McAfee 高亮混排在 Select to speak、Switch Access 与 TalkBack 之间，底部放置圆形箭头开关并显示 Please enable Accessibility for McAfee](../../../../assets/samples/android/a9d1561ed0d2_apk_webview_overlay.png)

#### 阶段 3：清空任务栈拒权死循环与获权后强行踢出设置页

* **行为序列与强迫交互**：
  1. 由于跳转前已调用 `finishAndRemoveTask()` 清空自身任务栈，用户若在系统设置页未开启无障碍直接按返回键，将无上一页可退，只能重新点击桌面图标触发 `MainActivity.onCreate` 未启用分支，配合常驻通知形成反复诱导闭环。
  2. 一旦用户开启 `McAfee` 无障碍开关，`com.example.pablo.AccessibilityService.onServiceConnected` 立即连续执行 2 次 `performGlobalAction(1)`（`GLOBAL_ACTION_BACK`）和 1 次 `performGlobalAction(2)`（`GLOBAL_ACTION_HOME`）将用户强行踢出系统设置页。
  3. 随后 `Timer.schedule(..., 750L)` 通过 `AccessibilityService$OooO00o.run` 在约 `750ms` 后重新 `startActivity(MainActivity)` 压回前台，并同步启动按键记录线程与 C2 通信线程；`onAccessibilityEvent` 则对 `settings`、`packageinstaller`、`permission` 等系统包名监测含 `"Enable"` 字样节点并自动调用 `performAction(16)` 点击确认（每 `3500ms` 定时复投，或按远程 `CommandListener` 指令连点 5 次），同时配合卸载防护逻辑阻止撤权。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段新增文案，拒权返回后重复呈现阶段 2 引导语。

#### 阶段 4：信用卡钓鱼页面与银行/身份验证应用凭据收割

* **行为序列与强迫交互**：
  1. 获权并在事件类型 `2048` 触发后，木马启动 `com.example.pablo.Bank` Activity 并加载远端控制/钓鱼面板 `http://melanieparker.42web.io/index2.php`，或弹出信用卡信息验证表单。
  2. 伪造表单要求受害者输入银行卡号、CVV 安全码及卡片有效期，若填写不完整则弹窗提示重新填写。
  3. 与此同时，无障碍服务在检测到 `authenticator` 类双因素验证应用切前台时连续执行 20 次点击操作窃取一次性验证码（OTP），并结合 `READ_SMS`、`RECEIVE_SMS`、`RECORD_AUDIO` 与按键记录能力外传全部敏感凭据。
* **真实诱骗原话 / 界面文案**：

> **【伪造信用卡验证表单原文（`res/values/strings.xml`）】**
> * `"Please authenticate your credit card to proceed"`（请验证您的信用卡以继续）
> * `"CVV"` / `"Expiration date [MM/YY]"`（CVV 安全码 / 有效期 [月/年]）
> * `"Please fill all information correctly!"`（请正确填写所有信息！）

![阶段 4 实景（同行为序列通用绑卡覆盖层参照，非本样本品牌 UI）：移动网银与支付卡验证覆盖层通用表单形态（显示 Enter card details、卡组织图标、Card number 输入框与 Continue 按钮）](../../../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **未加壳明文 DEX 与本地 HTML 欺骗载体**：APK（`2,147,865` 字节）包含 1 个未加壳 `classes.dex`（`1,700,556` 字节），无商用加壳特征；内嵌 2 份 HTML 资产（`assets/welcome.html` 与 `assets/startaccessibility.html`）。
* **多维静态对抗与规避手法**：
  1. **字符串拆分拼接规避**：将完整诱导语拆分为 `activate_accessibility="Please enable Accessibility for "` 与 `app_name="McAfee"`，在 `MainActivity.onCreate` 中动态拼接后再弹 Toast 与通知。
  2. **空页面信号中转跳转**：`assets/welcome.html` 点击伪开关 `div#btn` 触发 `ClickOK()`，调用 `location.replace("file:///android_asset/startaccessibility.html")`，而该文件正文仅含 `<html><body></body></html>`，`MainActivity$OooO0OO.onPageStarted` 匹配 URL 关键字 `startaccessibility` 后先 `finishAndRemoveTask()` 再拉起 `android.settings.ACCESSIBILITY_SETTINGS`。
  3. **屏蔽服务设置页与三方身份背离**：`res/xml/accessibility_service_config.xml` 将 `settingsActivity` 指向不存在的 `com.example.android.accessibility.ServiceSettingsActivity` 屏蔽系统详情设置入口；包名 `com.escobar.pablo`、服务类 `com.example.pablo.AccessibilityService` 与 `McAfee` 毫无关联，签名证书却伪造为 `Common Name: Google, Organization: Google, Locality: San Francisco, Country: US`。
* **核心代码锚点**：
  * `com.example.pablo.MainActivity.onCreate`（无障碍状态检测、Toast/通知拼接提示、`welcome.html` 加载）
  * `com.example.pablo.MainActivity$OooO0OO.onPageStarted`（空 HTML 信号拦截、`finishAndRemoveTask()` 与设置页跳转）
  * `com.example.pablo.AccessibilityService.onServiceConnected` / `onAccessibilityEvent`（`GLOBAL_ACTION_BACK`/`HOME` 踢出设置页、`750ms`/`3500ms` 重启与自动点击授权、`authenticator` 20 次连点）
  * `com.example.pablo.Bank.onCreate`（`http://melanieparker.42web.io/index2.php` 远端面板与信用卡表单）

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本案无新增独立外部网页报告（本档案基于本地捕获实样 `Escobar__a9d1561ed0.apk` 静态逆向与字节取证整理）。
* **真实下载样本**：
  * MalwareBazaar 归档：[a9d1561ed0d23a5473d68069337e2f8e7862f7b72b74251eb63ccc883ba9459f](https://bazaar.abuse.ch/sample/a9d1561ed0d23a5473d68069337e2f8e7862f7b72b74251eb63ccc883ba9459f/)
  * 完整 SHA-256：`a9d1561ed0d23a5473d68069337e2f8e7862f7b72b74251eb63ccc883ba9459f`
  * 本地路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Escobar_a9d1561ed0d23a54.apk`、`无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Escobar__a9d1561ed0.apk`（静态审计报告：`无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/Escobar__a9d1561ed0/静态审计报告.md`）
