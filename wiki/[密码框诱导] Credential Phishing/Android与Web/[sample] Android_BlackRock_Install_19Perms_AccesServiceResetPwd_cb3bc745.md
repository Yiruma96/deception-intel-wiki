# [sample] BlackRock 覆盖 337 款金融与社交应用木马实样 Install（包名 leg.tilt.rocket · 19 项权限 · AccesService 与黑屏改密）

* **攻击类型**：密码框诱导（Android 移动网银 WebView 覆盖层窃密 + 无障碍服务劫持 + 设备管理器黑屏改密锁机）
* **活跃时间与地区**：2021 年 5 月 14 日首次捕获归档（MalwareBazaar 来源池） · 跨国多语种目标覆盖（内置俄语银行报表诱饵模板与多语种银行卡采集表单） · 隶属以覆盖 337 款金融、社交与约会应用登录界面闻名的 `BlackRock` 家族在野分支
* **涉事软件与样本**：伪装应用名 `Install` · 三英文词自然包名 `leg.tilt.rocket`（`minSdk=16` / `targetSdk=28`，文件大小 `3,830,677` 字节） · 签名证书（泄露 AOSP 测试密钥）：`Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: California, Country: US` · 恶意家族：`BlackRock`（无障碍服务组件 `north.snap.AccesService` 与 `LokiBot` / `Xerxes` / `ERMAC` 家族共享标志性拼写错误） · 核心组件：`north.snap.MainActivity`、`north.snap.KRzDdSkZdJu`（标签 `serlpxsocqlalcrhumciiangpxbswiihkxrkabyigtjznktacfflt`）、`north.snap.AccesService`、`north.snap.Admins`、`north.snap.JobSchedulerService`、`north.snap.SmsBroadcast`、`north.snap.Smsmnd.*` · 高危权限（Manifest 声明核心 19 项，扩展声明共 28 项）：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`WRITE_CONTACTS`、`DISABLE_KEYGUARD`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`RECEIVE_BOOT_COMPLETED`、`QUICKBOOT_POWERON`、`GET_ACCOUNTS`、`READ_PHONE_STATE` · 实样 SHA-256：`cb3bc74583a9db083753ad994ad7b99a26e584dcb12adc6efc8699dcefdc7051`（原始加密归档 SHA-256：`959265063e527f637e4653bb7f2ab63f30d0aa3385b119579b286d14af46bb19`） · 本地样本总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/BlackRock_cb3bc74583a9db08.apk`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/BlackRock_cb3bc74583a9_cb3bc74583a9db083753ad994ad7b99a26e584dcb12adc6efc8699dcefdc7051.zip`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：泛化安装名伪装与混杂资产落地

* **行为序列与强迫交互**：
  1. 攻击者将木马桌面显示名设为极具迷惑性的泛化系统词汇 `Install`，并采用随机三英文词组合包名 `leg.tilt.rocket` 与系统默认绿色机器人图标，以降低用户安装前的警惕性。
  2. 安装包内除恶意加载器外，还混杂塞入大量看似正常业务或金融工具的 HTML/图片/PDF SDK 资产（包括俄语服务协议 `assets/offer.html`、`assets/privacy_policy.html`、仿制俄罗斯储蓄银行账单模板 `assets/report/bank_report_for_card_template.html` 以及 `com.pdftron` / `iked` 等第三方库类），用于混淆静态资源画像并规避基础包体检出。
  3. 样本冷启动入口 `north.snap.MainActivity` 启动后，通过 `DexClassLoader` 动态加载后续控制逻辑与覆盖层载荷，并注册 `JobSchedulerService` 与 `RECEIVE_BOOT_COMPLETED` / `QUICKBOOT_POWERON` 接收器确保持久驻留。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段独立对话弹窗话术，应用在桌面及系统服务列表中仅以 `Install` 名称呈现。

#### 阶段 2：诱导开启无障碍服务与设备管理器权限

* **行为序列与强迫交互**：
  1. 应用引导受害者跳转至 Android 系统「Accessibility（无障碍）」设置页面，在「DOWNLOADED APPS（已下载的应用）」列表中定位并开启名为 `Install` 的服务项（对应组件 `north.snap.AccesService`）。
  2. 样本配置的无障碍权限声明开启 `canRetrieveWindowContent="true"`，并监听窗口状态切换事件（`accessibilityEventTypes="0x00000820"`），以便实时感知前台应用包名变化并读取屏幕控件节点文本。
  3. 同时样本通过设备管理器接收器 `north.snap.Admins`（绑定 `BIND_DEVICE_ADMIN` 与 `res/xml/device_admin_sample.xml`）诱导授予管理员权限，为后续防卸载、强制锁屏与重置锁屏密码铺路。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体诱骗弹窗原话；系统无障碍设置页中该恶意服务直接显示为 `Install`（初始状态为 `Off`）。

![阶段 2 实景（本机实拍）：Android 系统无障碍设置页，「DOWNLOADED APPS」下可见伪装名称为 Install 的恶意服务项（初始状态 Off，使用系统默认 Android 机器人图标）](../../assets/samples/android/cb3bc74583a9_emu_step1.png)

#### 阶段 3：目标应用切前台监测与 WebView 表单/模板注入窃密

* **行为序列与强迫交互**：
  1. `north.snap.AccesService` 持续监测设备前台窗口切换；当受害者打开 `BlackRock` 预设覆盖列表中的银行、支付或社交约会应用时，木马瞬时在目标应用上方压栈渲染 WebView 覆盖层。
  2. 包内内置的通用银行卡采集表单 `assets/android/index.html` 结合多国语言脚本（`cards.i18n.js`、`botCountry` / `botLanguage` 动态适配），可向受害者索取信用卡/借记卡卡号（`cardNumber`）、有效期（`card-expiration`）、安全码（`cvcEntry`）与持卡人姓名（`nameOnCard`）等敏感金融凭据。
  3. 包内同时携带面向俄语银行的仿真 HTML 账单与证明模板（如 `assets/report/bank_report_for_card_template.html`、`assets/report/bank_report_for_card_template_no_operations.html`、`assets/escrow_open_notification.html` 等共计 17 份 HTML/JS 资产），可根据占位符动态填充卡号、户主、余额与日期信息进行交互式伪装。
* **真实诱骗原话 / 界面文案**：

> **【包内提取 WebView 模板与表单字段原文】**
> * 仿俄罗斯储蓄银行（СБЕРБАНК）账单模板抬头与字段：`СБЕРБАНК` / `ул. Вавилова, д. 19, Москва, 117997` / `www.sberbank.ru` / `Владелец — %OWNER%`（持卡人 — %OWNER%） / `Доступно на %CURRENT_DATE%`（截至 %CURRENT_DATE% 可用余额） / `ПЕРИОД СОВЕРШЕНИЯ ОПЕРАЦИЙ %PERIOD_FROM% — %PERIOD_TO%`（交易周期 %PERIOD_FROM% — %PERIOD_TO%） / `За выбранный период времени операций по карте не производилось`（选定时间段内该卡无交易记录） / `Сформировано в Сбербанк Онлайн`（由 Sberbank Online 生成）
> * 通用银行卡信息采集表单控件字段（`assets/android/index.html`）：`cardNumber`（卡号）、`card-expiration`（有效期）、`cvcEntry` / `CVC`（安全码）、`nameOnCard`（持卡人姓名）

![阶段 3 实景（包内提取 WebView 资产）：APK 内嵌的仿俄罗斯储蓄银行（СБЕРБАНК）HTML 模板界面，包含绿标 СБЕРБАНК 抬头、莫斯科地址以及 %TITLE%、%CARD_NUMBER%、Владелец — %OWNER%、%AMOUNT% %CURRENCY%、Сформировано в Сбербанк Онлайн 等动态占位符](../../assets/samples/android/cb3bc74583a9_apk_webview_overlay.png)

#### 阶段 4：黑屏遮蔽、改密锁机与短信 OTP 拦截收割

* **行为序列与强迫交互**：
  1. 在获取到用户账密与银行卡信息后，样本通过 DEX 中的 `screen_brightness_zero`（将屏幕亮度调零遮蔽操作画面）配合设备管理器 `resetPassword`、`force-lock`、`wipe-data` 原语，可重置设备锁屏密码或强制锁屏，阻断受害者察觉与干预。
  2. 依托 Manifest 中声明的全套短信与通讯录权限（`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`SMS_RECEIVED`、`SMS_DELIVER`、`WAP_PUSH_DELIVER`、`READ_CONTACTS`、`WRITE_CONTACTS`、`north.snap.SmsBroadcast`、`north.snap.Smsmnd.HeadlessSmsSendService`），木马静默截获银行下发的双因素短信验证码（OTP）并可向外转发或群发扩散，完成资金盗刷闭环。

---

### 真实样本静态逆向与代码对抗特征

* **家族同源基因（`AccesService` 拼写特征）**：样本 Manifest 中声明的无障碍服务类名为 `north.snap.AccesService`（少一个 `s` 的拼写错误），与 `LokiBot` / `Xerxes` / `ERMAC` 等同源银行木马家族完全一致。
* **包体与签名伪装特征**：未采用商用加壳（含 1 个未加壳 `classes.dex`，大小 `5,329,396` 字节），使用公开泄露的 AOSP 测试证书（`CN=Android, O=Android, emailAddress=android@android.com`）签名；同时在 `AndroidManifest.xml` 中定义超长随机标签 Activity（`north.snap.KRzDdSkZdJu`，`android:label="serlpxsocqlalcrhumciiangpxbswiihkxrkabyigtjznktacfflt"`），并通过 `DexClassLoader` 运行期加载核心恶意模块 `north.snap.*`。
* **`AndroidManifest.xml` 无障碍与设备管理核心配置**：

```xml
<!-- res/xml/accessibility_service_config.xml -->
<accessibility-service xmlns:android="http://schemas.android.com/apk/res/android"
    android:accessibilityEventTypes="0x00000820"
    android:accessibilityFeedbackType="0x00000010"
    android:notificationTimeout="50"
    android:accessibilityFlags="0x00000001"
    android:canRetrieveWindowContent="true" />

<!-- res/xml/device_admin_sample.xml -->
<device-admin xmlns:android="http://schemas.android.com/apk/res/android">
  <uses-policies>
    <limit-password/>
    <watch-login/>
    <reset-password/>
    <force-lock/>
    <wipe-data/>
  </uses-policies>
</device-admin>
```

* **内置多语种银行卡采集页面结构（`assets/android/index.html` 节选）**：

```html
<form id="card-data-block">
  <p class="cards_icons">
    <img src="images/mdpi/jcb.png" id="img_card_jcb" class="img_cards" />
    <img src="images/mdpi/amex.png" id="img_card_amex" class="img_cards" />
    <img src="images/mdpi/visa.png" id="img_card_visa" class="img_cards" />
    <img src="images/mdpi/mastercard.png" id="img_card_mastercard" class="img_cards" />
  </p>
  <input data-role="none" type="tel" name="cardNumber" class="card-number"/>
  <div class="month-year-cvc-block">
    <input data-role="none" type="tel" class="card-expiration"/>
    <input data-role="none" type="tel" onClick="$('.cvc-hint').show();"
           name="cvcEntry" class="card-cvc" placeholder="CVC"/>
    <input data-role="none" type="text" name="nameOnCard" maxlength="50" class="card-holder"/>
  </div>
</form>
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无独立外部网页报告（本档案基于本地永久留存实样与静态逆向取证构建；家族关联事件档案参见 [BlackRock 覆盖337款社交约会与金融应用Android木马](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/wiki/[密码框诱导]%20Credential%20Phishing/[事件]%20BlackRock%20覆盖337款社交约会与金融应用Android木马.md)）。
* **真实下载样本**：
  * 来源池：`MalwareBazaar_Live_2026`
  * 实样 SHA-256：`cb3bc74583a9db083753ad994ad7b99a26e584dcb12adc6efc8699dcefdc7051`
  * 样本总库路径（APK）：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/BlackRock_cb3bc74583a9db08.apk`
  * 样本总库路径（ZIP 归档，解压密码 `infected`）：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/BlackRock_cb3bc74583a9_cb3bc74583a9db083753ad994ad7b99a26e584dcb12adc6efc8699dcefdc7051.zip`
  * 本地语料解包路径：[cb3bc74583a9db083753ad994ad7b99a26e584dcb12adc6efc8699dcefdc7051.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/cb3bc74583a9db08/cb3bc74583a9db083753ad994ad7b99a26e584dcb12adc6efc8699dcefdc7051.apk)
