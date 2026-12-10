# [sample] Android TrickMo 伪造 Google Play Services 诱导无障碍窃密木马样本（04cb1225：伪造 isAccessibilityTool 与省电描述掩盖截屏手势能力）

* **攻击类型**：Android 银行覆盖层木马与无障碍权限诱导窃密（`TrickMo` 家族 · 伪装 `Google Play Services` 本地 WebView 分步教学诱导开启全局无障碍服务 + 伪造 `isAccessibilityTool="true"` 弱化系统警告 + 通知监听与短信拦截）
* **活跃时间与地区**：2025 年活跃 · 引导页内置西班牙语（`es`）、法语（`fr`）、德语（`de`）、英语（`en`）四语种自动切换及波兰语（`pl`）弹窗提示，面向多国移动网银用户（本档案为单体在野 APK 静态与动态实测实样，未披露该单包独立感染量与涉案金额）
* **涉事软件与样本**：
  * 伪装应用与桌面名：`Google Play Services`（桌面启动图标、启动页及系统无障碍服务列表项均显示 `Google Play Services`）
  * 包名与基础信息：`monger.discard.wheneer52`（`targetSdkVersion` 31，体积 `7,470,044` 字节；壳 `classes.dex` 体积 `49,796` 字节，仅含 1 个壳包 `com.tlraljjy.uvsrucinvtsb.Fezxfaprhxzidvoe`）
  * 恶意家族：`TrickMo`
  * 签名证书主体：`Common Name: Prague Corp 1582, Organizational Unit: Technology Division, Organization: Oppo, Locality: New York, State/Province: FL, Country: FR`（多国地名与厂商名称杂糅拼凑的伪造签名证书）
  * 无障碍服务组件：`monger.discard.wheneer52.wF3Ecy`（`exported="false"`，配置 `res/xml/accessibilityservice.xml`：`isAccessibilityTool="true"`、`typeAllMask`、`canRetrieveWindowContent="true"`、`canPerformGestures="true"`、`canTakeScreenshot="true"`、`canRequestFilterKeyEvents="true"`，监听范围全局通配）
  * 权限与关键组件：`AndroidManifest.xml` 实测含 21 项 `android.permission.*` 声明（含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_NOTIFICATION_LISTENER_SERVICE`、`BROADCAST_SMS`、`BROADCAST_WAP_PUSH`、`CAMERA`、`RECORD_AUDIO`、`DUMP`、`POST_NOTIFICATIONS`、`READ_EXTERNAL_STORAGE`、`WRITE_EXTERNAL_STORAGE`、`READ_PHONE_STATE`、`RECEIVE_BOOT_COMPLETED`、`SCHEDULE_EXACT_ALARM`、`SEND_RESPOND_VIA_MESSAGE` 等；按 `<uses-permission>` 口径计 15 项）；内置通知监听服务 `FlD_es5loUXSIYaLs42` 及前台/保活服务 `Q9NSNrJMVUUwVHwbs`、`PushService`；内置 `assets/www/index.html` 与 `assets/www/inject.js`（外部引用仅见 Google Fonts 与 jQuery CDN）
  * 样本哈希与本地归档：`SHA-256: 04cb1225b4a5a0c256234a9b027408994c45911041766fe0b7e691c44a29389d`（本地样本总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/TrickMo_04cb1225b4a5a0c2.apk`；原样本路径：`无障碍权限诱导攻击/datasets/android/样本库/恶意样本/TrickMo__04cb1225b4.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装系统组件冷启动与加密 DEX 反射装载

* **行为序列与强迫交互**：
  1. 攻击者将恶意 APK 桌面名称与启动标题均伪装为 `"Google Play Services"`，诱骗用户安装并从桌面点击启动入口 `Activity` `monger.discard.wheneer52.wKjSMJm`（`exported="true"`，设置 `excludeFromRecents="true"`、`noHistory="true"`、`launchMode="singleInstance"` 且置空 `taskAffinity` 以减少最近任务栏留痕）。
  2. 进程冷启动时，系统回调壳 `Application` 类 `com.tlraljjy.uvsrucinvtsb.Fezxfaprhxzidvoe.attachBaseContext()`；该类先以 `System.currentTimeMillis() % 2` 执行无意义分支并输出 `"Loader / Junk check passed"` 日志干扰分析，随后调用 `zawslaozq(...)`（XOR/Base64 字符串解密）解密 `assets/` 目录下的加密载荷条目，再经 `jyvcorrjsxgi(ClassLoader, List<File>)` 动态装载并通过 `Class.forName(mRealApp)` 反射实例化真实 `Application`。
  3. 资源文件 `res/values/strings.xml` 内同时嵌入了大量 Google Play 服务官方提示语模板，用于强化其“Google 官方后台系统服务”的身份错觉。
* **真实诱骗原话 / 界面文案**：

> **【桌面应用名、启动标题与 `strings.xml` 品牌伪装提示】**
> * `"Google Play Services"`（Google Play 服务）
> * `"%1$s won't work unless you enable Google Play services."`（除非您启用 Google Play 服务，否则 %1$s 将无法运行。）
> * `"Enable Google Play services"`（启用 Google Play 服务）
> * `"Google Play services error"`（Google Play 服务错误）

![阶段 1 实景（本样本真机/模拟器实采 UTG 序列）：从桌面应用抽屉搜索并启动伪装为“Google Play Services”的样本 `04cb1225b4a5`，点击后进入空白过渡 Activity `Bd`（`flTFHc`、`h76v`）执行初始化流转](../../../../assets/samples/android/04cb1225b4a5_utg_storyboard.png)

#### 阶段 2：本地 WebView 白色转圈假自检与按厂商定制三步教学引导

* **行为序列与强迫交互**：
  1. 加密 DEX 装载的宿主 `Activity` 拉起全屏 `WebView` 加载本地网页 `file:///android_asset/www/index.html`。页面首先展示全屏白色加载转圈容器 `#spinner-container` 并隐藏主内容 `#main-content`，模拟“系统服务自检中”的假象。
  2. 随后显示提示界面，主标题硬编码 `app_title = 'Google Play Services'`，并根据浏览器语言 `navigator.language` 前两位自动切换西班牙语（`es`）、法语（`fr`）、德语（`de`）或默认英语（`en`），用“必须启用无障碍服务才能使应用正常运行”的功能胁迫话术施压。
  3. 界面紧接列出 `step_1`、`step_2`、`step_3` 三步操作教学，并预留 `%IS_XIAOMI%` 与 `%IS_SAMSUNG%` 分支，针对不同手机品牌分别展示 `"Downloaded Services"`、`"Downloaded apps"`（小米）或 `"Installed apps"`（三星）系统菜单路径。页面底部仅提供单一正向按钮 `btn1`（`"Go to Settings"`），全程无“取消”“跳过”或“稍后”出口。
* **真实诱骗原话 / 界面文案**：

> **【WebView 引导页功能胁迫与三步教学文案（`assets/www/index.html#L59-L65` 英语默认分支）】**
> * `"Activate Accessibility services for the correct application work."`（请启用无障碍服务，以保证应用正常运行。）
> * `"Step 1. - Go to Settings"`（第 1 步 - 进入设置）
> * `"Step 2. - Open \"Downloaded Services\""`（第 2 步 - 打开“已下载的服务”；小米分支为 `"Step 2. - Open \"Downloaded apps\""`，三星分支为 `"Step 2. - Open \"Installed apps\""`）
> * `"Step 3. - Activate services for the Google Play Services"`（第 3 步 - 为“Google Play Services”启用服务）
> * `"Go to Settings"`（前往设置）
>
> **【多语言自动切换分支（`assets/www/index.html#L28-L55` 西/法/德语）】**
> * 西班牙语：`Activar los servicios de accesibilidad para el correcto funcionamiento de la aplicación.` / `"Aceptar y continuar"`（请启用无障碍服务，以保证应用正常运行。 / 接受并继续）
> * 法语：`Activez les services d'accessibilité pour les travaux d'application corrects.` / `"Aller aux paramètres"`（请启用无障碍服务，以保证应用正常工作。 / 前往设置）
> * 德语：`Aktivieren Sie Barrierefreiberdienste für die richtige Anwendungsarbeit.` / `"Gehe zu den Einstellungen"`（请启用无障碍服务，以保证应用正常工作。 / 前往设置）

#### 阶段 3：伪造 `isAccessibilityTool` 弱化系统警告与遮罩卡片诱导开关

* **行为序列与强迫交互**：
  1. 用户点击 `"Go to Settings"` 后，页面通过加密 DEX 中的 JS Bridge 回调原生 `startActivity` 跳转至系统无障碍设置页（`Settings.ACTION_ACCESSIBILITY_SETTINGS`）。
  2. 在系统“已下载的服务”列表中，该无障碍服务 `monger.discard.wheneer52.wF3Ecy` 不仅将 `android:label` 伪装为 `"Google Play Services"`，还在 `res/xml/accessibilityservice.xml` 中显式声明 `android:isAccessibilityTool="true"` 冒充无障碍辅助工具以抑制高危风险提示，同时将 `android:description` 写成“优化隐私设置、同步个人数据、提升定位精度与省电”的温和系统级描述，彻底掩盖其全量读屏（`typeAllMask`、`canRetrieveWindowContent`）、模拟点击（`canPerformGestures`）、截屏（`canTakeScreenshot`）及按键监听（`canRequestFilterKeyEvents`）权限。
  3. 此外，`assets/www/index.html` 中还内置了全屏半透明黑色遮罩 `#wrap`（`rgba(1,1,1,0.725)`、`z-index: 100`）与红框提示卡片 `#window`（内含波兰语标识符校验提示与单个 `"Dalej"` 下一步按钮，无取消按键），可在往返引导与设置期间叠加遮挡。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务列表项伪装名称与温和描述（`strings.xml#accessibility_service_description`）】**
> * `"Google Play Services"`（系统无障碍列表服务名）
> * `"This background system module ensures your device runs smoothly by handling important tasks like login support, syncing personal data, optimizing privacy settings, and improving location accuracy while saving battery. It also boosts the performance of various apps, enabling quicker responses, better interactive content, and more reliable offline features."`（此后台系统模块通过处理登录支持、同步个人数据、优化隐私设置、提升定位精度并节省电量等任务，确保您的设备运行顺畅。它还能提升各类应用的性能，带来更快的响应、更好的交互内容和更可靠的离线功能。）
>
> **【HTML 内置红框遮罩弹窗 `#window`（`assets/www/index.html#L383-L397`）】**
> * `"Identyfikator"` / `"Identyfikator powinno zawierać: od 6 do 16 znaków."` / `"Dalej"`（标识符 / 标识符应包含 6 至 16 个字符。 / 下一步）

#### 阶段 4：获权后电池优化豁免保活与网银覆盖层/凭据窃取

* **行为序列与强迫交互**：
  1. 一旦用户在系统设置中开启 `"Google Play Services"` 无障碍开关，服务 `wF3Ecy` 立即获得全屏内容读取、手势模拟点击、截屏及按键监听权限，并配合通知监听服务 `FlD_es5loUXSIYaLs42` 与短信广播权限拦截银行验证码与通知消息。
  2. 同时，`assets/www/inject.js` 在 `DOMContentLoaded` 事件后检测当前页面 URL 是否包含 `"smartclickhub"`，命中后分别在 1 秒与 5 秒时两次调用 `android.requestIgnoreBatteryOptimizations()` 申请加入电池优化白名单以维持后台常驻。
  3. 结合实样 `assets/www/index.html` 内置 WebView 注入资产与 `cvv` 相关界面字符串，木马在目标网银或支付应用切前台或远端指令触发时，可在原应用上方渲染全屏仿冒登录与银行卡信息核验表单，窃取账号口令、银行卡号及 CVV 等敏感凭据。
* **真实诱骗原话 / 界面文案**：本阶段注入的银行覆盖层具体文案取决于远端下发内容或加密载荷，静态仅在 `assets/www/index.html` 中观察到与银行卡校验相关的 `cvv` 字段串。

![阶段 4 实景（同序列真机参照）：WebView 全屏账号登录覆盖层示例（来自 Chameleon 样本实采：画面显示“Hey, Login Now”标题、“Employee ID”输入框、蓝色“Next”按钮及“Forgot password?”链接，第 6 帧跳转至“Document”标题与蓝色三人图标页，用于对照说明目标应用切前台时压栈伪造表单的窃密形态）](../../../../assets/samples/android/b8ea74902684_utg_storyboard.png)

![阶段 4 实景（同序列实样提取参照）：银行卡信息窃取 WebView 覆盖层示例（画面显示白底网页“Enter card details”标题、American Express / Visa / MasterCard / Diners Club / Discover / JCB 卡组织图标、“Card number”输入框与蓝色“Continue”按钮，对应二阶段银行卡号与 CVV 核验覆盖层形态）](../../../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **壳入口加密加载与伪装杂糅证书**：
  * 明文 `classes.dex`（`49,796` 字节，561 个条目）仅保留壳 `Application` 类 `com.tlraljjy.uvsrucinvtsb.Fezxfaprhxzidvoe`，通过 `attachBaseContext()` 内的 `zawslaozq(...)` 解密 `assets/` 下的多目录混淆资产（如 `assets/audio/config_190561.old`、`assets/cache/content-190561.dat`、`assets/configs/settings-index.dat` 等）并经 `jyvcorrjsxgi(ClassLoader, List<File>)` 反射装载真实业务组件（`wKjSMJm`、`wF3Ecy`、`h76v`）。签名证书拼凑 `CN=Prague Corp 1582, OU=Technology Division, O=Oppo, L=New York, ST=FL, C=FR`。
* **伪造 `isAccessibilityTool="true"` 与无痕属性配置**：
  * `res/xml/accessibilityservice.xml` 显式配置 `android:isAccessibilityTool="true"`，同时开启 `typeAllMask`、`canRetrieveWindowContent="true"`、`canPerformGestures="true"`、`canTakeScreenshot="true"` 及 `canRequestFilterKeyEvents="true"`；`AndroidManifest.xml` 中全部启动类均开启 `excludeFromRecents="true"`、`noHistory="true"` 与 `launchMode="singleInstance"`。
* **本地 HTML 多语种教学与 JS 电池优化保活脚本（`assets/www/inject.js`）**：
```javascript
document.addEventListener('DOMContentLoaded', function() {
    if(window.location.href.includes("smartclickhub")) {

        setTimeout(function() {
            android.requestIgnoreBatteryOptimizations();
        }, 1000); 
        setTimeout(function() {
            android.requestIgnoreBatteryOptimizations();
        }, 5000); 
    }
});
```
* **核心代码与资源锚点**：
  * `com.tlraljjy.uvsrucinvtsb.Fezxfaprhxzidvoe.attachBaseContext`：壳入口解密并反射装载真实 `Application`。
  * `assets/www/index.html`（`#L14`、`#L28-L65`、`#L377-L397`）：硬编码 `Google Play Services` 标题、四语种 + 小米/三星分厂商无障碍教学、`#spinner-container`、`#wrap` 遮罩及 `#window` 弹窗。
  * `assets/www/inject.js`（`#L1-L11`）：命中 `smartclickhub` 后 1 秒/5 秒两次调用 `android.requestIgnoreBatteryOptimizations()`。
  * `res/xml/accessibilityservice.xml` & `AndroidManifest.xml`：无障碍服务 `monger.discard.wheneer52.wF3Ecy`、通知监听 `FlD_es5loUXSIYaLs42`、保活服务 `Q9NSNrJMVUUwVHwbs` 与 `PushService`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本档案为单体在野 Android APK 样本的静态逆向与运行期取证记录（无新增独立外网网页报道）；关联主事件档案：[[事件] TrickMo全屏仿冒系统锁屏窃PIN与TON网络远控银行木马](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/wiki/[密码框诱导] Credential Phishing/[事件] TrickMo全屏仿冒系统锁屏窃PIN与TON网络远控银行木马.md)
* **真实下载样本**：
  * `SHA-256: 04cb1225b4a5a0c256234a9b027408994c45911041766fe0b7e691c44a29389d`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/TrickMo_04cb1225b4a5a0c2.apk`
  * 原始样本与静态审计目录：[TrickMo__04cb1225b4.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/TrickMo__04cb1225b4.apk) ｜ [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/TrickMo__04cb1225b4/静态审计报告.md)
