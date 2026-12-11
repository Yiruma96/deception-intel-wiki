# [sample] Android Ginp 伪装新冠追踪器窃取 Google Pay 支付卡木马样本（cdae6402：attachBaseContext 解密 db_dex.nmp 动态加载）

* **攻击类型**：Android 银行覆盖层木马与加密二阶段动态加载窃密（`Ginp-Banker` 家族 · 伪装新冠疫情追踪器“Coronavirus Finder”诱导无障碍授权 + `assets/db_dex.nmp` 加密加载 + 伪造 Google Play / Google Pay 支付方式验证窃取银行卡凭据及短信拦截）
* **活跃时间与地区**：2020 年 3 月新冠疫情期间活跃 · 界面文案为英文，以疫情恐慌为诱饵波及移动网银与支付用户（本档案为单体在野 APK 静态逆向实样，原文未披露该单包独立感染量与涉案金额）
* **涉事软件与样本**：
  * 伪装应用与桌面名：`Coronavirus Finder`（表面宣称“自动检测并显示周围新冠感染者位置”，内部同时藏有 Google Play / GPay 支付卡伪装界面素材及合规外壳 HTML）
  * 包名与基础信息：`bgmqkf.xpybwomhl.ljpfhtxfxx`（`targetSdkVersion` 29，体积 `1,450,134` 字节；一阶段未加壳 `classes.dex` 体积 `1,738,588` 字节，含 5 个包、813 个类；二阶段核心加密载荷为 `assets/db_dex.nmp`，体积 `44,394` 字节）
  * 恶意家族：`Ginp-Banker`
  * 签名证书主体：`Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: California, Country: US`（公开泄露的 AOSP 平台测试签名密钥）
  * 无障碍服务组件：`zsezrfpgojacmkyfhbotthbkgi.zqzngmsqlapqqoxfwweuoui.qfulgeigxoyklbrciyug.ServiceAccessibility`（`android:label="@string/app_name"` 即 `Coronavirus Finder`；`res/xml/serviceconfig.xml` 仅静态声明 `canRetrieveWindowContent="true"`，监听范围全局通配）
  * 权限与组件声明：`AndroidManifest.xml` 实测声明 22 项权限，包含 `BIND_ACCESSIBILITY_SERVICE`、`CALL_PHONE`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`；另含 2 份伪装合规 HTML 资产（`assets/consent_policy.html`、`assets/eula.html`）
  * 样本哈希与本地归档：`SHA-256: cdae640237fa190c62f0b1d89e504dc0d728e771026b241b1a549f9c8b6d57c0`（本地样本总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Ginp-Banker_cdae640237fa190c.apk`；原样本路径：`无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Banker__cdae640237.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借新冠疫情热点伪装分发与 `attachBaseContext` 载荷解密加载

* **行为序列与强迫交互**：
  1. 攻击者趁 2020 年新冠疫情热点，以 `"Coronavirus Finder"`（新冠病毒查找器）名义诱骗用户安装包名为 `bgmqkf.xpybwomhl.ljpfhtxfxx` 的恶意 APK（包内混入 `assets/consent_policy.html` Avast 同意政策与 `assets/eula.html` 2018 版 EULA 充当噪声/合规外壳）。
  2. 应用启动进程创建时，系统首先回调一阶段入口 `Application` 类 `bgmqkf.xpybwomhl.ljpfhtxfxx.Scameramention.attachBaseContext(Context)`（用户侧无界面感知）。
  3. `attachBaseContext()` 依次调用 `wooddraft`、`glowliquid`（定位 `context.getDir(...)` 私有目录）、`fingerhead`、`missneutral` 及 `Ralphalunar.doublefind()`，通过反射 `getAssets()` 与 `AssetManager` 读取加密资产 `assets/db_dex.nmp`（44,394 字节，文件头为 `00 25 36 41 67 7f 48 54...`，无标准 DEX/ZIP 魔数），解密落盘后经 `Gmomentprice.aboutelectric()` 反射配置 `dalvik.system.DexClassLoader` 动态加载第二阶段恶意 DEX。
* **真实诱骗原话 / 界面文案**：

> **【桌面应用名称与 `strings.xml#app_name`】**
> * `"Coronavirus Finder"`（新冠病毒查找器）

#### 阶段 2：疫情位置追踪借口诱导进入无障碍授权（`ActivityEnableAccessibility`）

* **行为序列与强迫交互**：
  1. 全部业务组件（所属包 `zsezrfpgojacmkyfhbotthbkgi.zqzngmsqlapqqoxfwweuoui.qfulgeigxoyklbrciyug`）实现均藏于解密后的第二阶段 DEX 中；静态 Manifest 显示，木马配置了独立任务栈 `taskAffinity="com.a1"` 的引导页 `ActivityEnableAccessibility`，便于从任意栈顶直接拉起。
  2. 引导阶段利用 `strings.xml#accessibility_description` 中的话术欺骗用户：首句声称应用需要无障碍权限来“自动检测并显示周围感染者的位置”，第二句刻意用换行符 `\n` 隔开并施压要求“请开启该权限，以便完整使用本应用”。
  3. 触发跳转后进入系统 `Settings.ACTION_ACCESSIBILITY_SETTINGS` 无障碍服务列表；由于 `<service>` 的 `android:label` 直接复用 `@string/app_name`（`"Coronavirus Finder"`），列表中条目名称与桌面应用名完全一致，且 `res/xml/serviceconfig.xml` 仅极简声明 `canRetrieveWindowContent="true"`，隐藏了其真实截屏、短信与覆盖劫持能力。
* **真实诱骗原话 / 界面文案**：

> **【无障碍服务说明与引导文案（`res/values/strings.xml#accessibility_description`，由 `serviceconfig.xml` 引用，含 `\n` 分段）】**
> * `"Coronavirus Finder requires accessibility access in order to automatically detect and display locations of infected people around. \nPlease, enable it to fully integrate the Application."`（Coronavirus Finder 需要无障碍权限，以便自动检测并显示周围感染者的位置。\n请开启该权限，以便完整使用本应用。）
>
> **【系统无障碍列表伪装服务名称（`android:label="@string/app_name"`）】**
> * `"Coronavirus Finder"`（新冠病毒查找器）

![阶段 2 实景（同序列真机参照）：Android 系统无障碍服务列表与全权控制授权弹窗 7 步 UTG 流转对照（画面所示服务为同序列样本 Protezione Cliente，展示从系统 Accessibility 列表进入服务详情并弹出“Allow ... to have full control of your device?”授权框的交互流，用于对照说明本样本引导用户开启系统无障碍开关的环节）](../../../../assets/samples/android/0960616a0aeb_utg_storyboard.png)

#### 阶段 3：多栈权限流水线与无痕重跳压迫机制

* **行为序列与强迫交互**：
  1. `AndroidManifest.xml` 中同时部署了按 `com.a1`～`com.a4` 隔离 `taskAffinity` 的系列权限流水线 Activity，包括 `ActivityPermission`（`noHistory=true`、`excludeFromRecents=true`）、`ActivityAllPermissions`（`clearTaskOnLaunch=true`、`taskAffinity="com.a4"`）、`ActivityDozeAndPermissions`（`taskAffinity="com.a2"`）及 `ActivityPlayProtect`（`clearTaskOnLaunch=true`、`taskAffinity="com.a3"`），引导用户前往系统 `ACTION_APPLICATION_DETAILS_SETTINGS` 应用详情页授予短信（`READ_SMS`/`RECEIVE_SMS`/`SEND_SMS`）、通话（`CALL_PHONE`）、通讯录（`READ_CONTACTS`）并关闭电池优化（`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`）。
  2. 另设 `ActivityShowAlert`（`noHistory=true`、`excludeFromRecents=true`）与 `ActivityWebViewPush`（`noHistory=true`，内嵌 `res/layout/webview_small.xml` 容器）及保活广播/服务 `_ServiceRestartReceiver`（优先级 `990`，监听 `BOOT_COMPLETED`/`QUICKBOOT_POWERON`/`PACKAGE_REPLACED`）、`InitService`、`GlobalService`；由于核心执行代码位于 `db_dex.nmp` 加密载荷内，具体拒权后的定时重跳间隔需运行期触发方能展开。
* **真实诱骗原话 / 界面文案**：本阶段权限流水线页面实现及具体提示正文封装于加密载荷 `assets/db_dex.nmp` 中，一阶段静态资源未明文披露该阶段独立弹窗文案。

#### 阶段 4：获权后弹出伪造 Google Pay 支付验证页与短信/OTP 拦截收割

* **行为序列与强迫交互**：
  1. 用户开启无障碍服务 `ServiceAccessibility` 后，木马不仅依托 `ServiceSendSMS`、`ServiceHiddenSMS`、`ServiceSMSPermissions`、`ReceiverIncomingSms`（优先级 `998`）、`ActivityGenerateFakeSMS`、`ActivityChangeSmsManager` 全面接管与隐藏短信拦截 OTP 验证码，还可在前台目标应用或推送触发时拉起支付欺诈页。
  2. 静态资源中已完整预置伪造 Google Play / Google Pay 支付验证页面素材：包含 `res/drawable-v24/gpay_logo.png`（配合无障碍替代文本 `"Google Play Logo"`）、布局 `res/layout/google_alert.xml` 与操作按钮文本 `"Verify Payment Method"`（验证支付方式），诱使受害者在与疫情追踪毫无关系的伪造支付核验弹窗中输入信用卡号、有效期及 CVV 信息，配合短信接管完成资金盗刷闭环。
* **真实诱骗原话 / 界面文案**：

> **【获权后伪造 Google Play / GPay 支付卡核验弹窗素材（`res/values/strings.xml#button_text` & `#image_alt`）】**
> * `"Verify Payment Method"`（验证支付方式）
> * `"Google Play Logo"`（Google Play 标志）

![阶段 4 实景（同序列真机参照）：WebView 全屏账号登录覆盖层示例（来自 Chameleon 样本实采：画面显示“Hey, Login Now”标题、“Employee ID”输入框、蓝色“Next”按钮及“Forgot password?”链接，第 6 帧跳转至“Document”标题与蓝色三人图标页，用于对照说明目标应用切前台时压栈伪造表单的窃密形态）](../../../../assets/samples/android/b8ea74902684_utg_storyboard.png)

![阶段 4 实景（同序列实样提取参照）：银行卡信息窃取 WebView 覆盖层示例（画面显示白底网页“Enter card details”标题、American Express / Visa / MasterCard / Diners Club / Discover / JCB 卡组织图标、“Card number”输入框与蓝色“Continue”按钮，对应伪造支付方式核验与银行卡信息窃取形态）](../../../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **一阶段载荷加密与二阶段隐藏（`db_dex.nmp`）**：
  * `AndroidManifest.xml` 声明的全部恶意业务组件（`ServiceAccessibility`、`ActivityEnableAccessibility`、`ActivityWebViewPush`、短信拦截服务等）均位于包 `zsezrfpgojacmkyfhbotthbkgi.zqzngmsqlapqqoxfwweuoui.qfulgeigxoyklbrciyug`，但该包在一阶段 `classes.dex`（仅 5 个包、813 个类）中完全不存在。真实载荷加密存储于 `assets/db_dex.nmp`（44,394 字节），由 `Scameramention.attachBaseContext()` 经 `Ralphalunar.doublefind()` 与 `Gmomentprice.aboutelectric()` 反射解密并调用 `DexClassLoader` 动态装载；另有 `assets/db_evoapk.dat`（头部 `"AvastVpsEA1+"`）及 Avast `consent_policy.html`/`eula.html` 作为噪声伪装素材。
* **代码混淆、AOSP 测试证书与极简无障碍配置**：
  * 一阶段可见代码包含 `Rcaveoxygen`、`Quncoversize` 等 60 余个随机命名噪音 Activity 与大量无效算术/死代码混淆控制流；使用公开泄露的 AOSP 测试证书（`android@android.com`）签名。
  * `res/xml/serviceconfig.xml` 仅声明 `canRetrieveWindowContent="true"`，未声明任何 `accessibilityFlags`、`canPerformGestures` 或事件类型，真实监听配置延后至二阶段运行期代码动态设置；同时多任务栈 `taskAffinity`（`com.a1`～`com.a4`）与 `excludeFromRecents` / `noHistory` 属性配合，防止授权弹窗在最近任务列表留痕。
* **核心代码与资源锚点**：
  * `bgmqkf.xpybwomhl.ljpfhtxfxx.Scameramention.attachBaseContext` → `Ralphalunar.doublefind` → `Gmomentprice.aboutelectric`：一阶段反射解密 `assets/db_dex.nmp` 并通过 `DexClassLoader` 加载。
  * `AndroidManifest.xml`：`...ServiceAccessibility`、`...ActivityEnableAccessibility`（`taskAffinity="com.a1"`）、`...ActivityPermission` / `ActivityAllPermissions` / `ActivityDozeAndPermissions` / `ActivityPlayProtect`、`...ActivityShowAlert` / `ActivityWebViewPush`、`ReceiverIncomingSms`（`priority=998`）、`_ServiceRestartReceiver`（`priority=990`）。
  * `res/xml/serviceconfig.xml`、`res/values/strings.xml`（`accessibility_description`、`button_text`、`image_alt`）、`res/layout/google_alert.xml`、`res/drawable-v24/gpay_logo.png`、`res/layout/webview_small.xml`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Android Apps and Malware Capitalize on Coronavirus (Bitdefender Labs, 2020-03)](https://labs.bitdefender.com/2020/03/android-apps-and-malware-capitalize-on-coronavirus/)
  * 关联事件档案：[[事件] Ginp 两步信用卡覆盖与假新冠追踪器Android木马](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/wiki/[密码框诱导] Credential Phishing/[事件] Ginp 两步信用卡覆盖与假新冠追踪器Android木马.md)
* **真实下载样本**：
  * `SHA-256: cdae640237fa190c62f0b1d89e504dc0d728e771026b241b1a549f9c8b6d57c0`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Ginp-Banker_cdae640237fa190c.apk`
  * 原始样本与静态审计目录：[Banker__cdae640237.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Banker__cdae640237.apk) ｜ [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/Banker__cdae640237/静态审计报告.md)
