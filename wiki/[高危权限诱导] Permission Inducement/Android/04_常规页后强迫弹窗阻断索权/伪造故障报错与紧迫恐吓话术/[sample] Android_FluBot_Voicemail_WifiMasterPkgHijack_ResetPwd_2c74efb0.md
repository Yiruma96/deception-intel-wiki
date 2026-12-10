# [sample] Android FluBot 语音信箱 Voicemail（劫持 WiFi 万能钥匙包名与锁屏/网银窃密实样）

* **攻击类型**：移动银行木马与短信蠕虫（Mobile Banking Trojan & SMS Worm）· 语音信箱钓鱼短信引流、劫持国内热门合法应用包名绕过检测、全屏模态指引开启极简命名无障碍服务、通讯录短信裂变及锁屏/网银凭据窃取
* **活跃时间与地区**：`2021-11-26` 首次捕获归档（MalwareBazaar 在野样本池） · `FluBot` 家族活跃于欧洲与亚太地区 · 原有档案未披露本单包具体感染量或涉案金额
* **涉事软件与样本**：伪装应用名 `Voicemail`（原始交付文件名 `Voicemail12.apk`，体积 `5,259,300` 字节）；劫持合法包名 `com.snda.wifilocating`（国内热门应用「WiFi 万能钥匙」官方包名，`targetSdk=28`、`minSdk=24`）；恶意家族 `FluBot`；重打包签名证书 `META-INF/APKEASYT.RSA`（主体为泄露的 AOSP 测试密钥 `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: California, Country: US`，SHA-256 `A4:0D:A8:0A:59:D1:70:CA:A9:50:CF:15:C1:8C:45:4D:47:A3:9B:26:98:9D:8B:64:0E:CD:74:5B:A7:1B:F5:DC`）；高危组件与权限：AndroidManifest 声明 16 项权限，包含无障碍服务（`com.snda.wifilocating.pd3135592` / `BIND_ACCESSIBILITY_SERVICE`，`android:description` 为 `"- Voicemail -"`）、通知监听服务（`com.snda.wifilocating.p91de6dcf` / `BIND_NOTIFICATION_LISTENER_SERVICE`）、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SMS`、`READ_CONTACTS`、`QUERY_ALL_PACKAGES`、`REQUEST_DELETE_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`CALL_PHONE`、`READ_PHONE_STATE`（注：实测 Manifest 未声明 `BIND_DEVICE_ADMIN` 与 `SYSTEM_ALERT_WINDOW`）；样本 SHA-256 `2c74efb0e8304948e56f4ccb1ced6c05734842ecdc95628decacfa74d06baf6c`；本地样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/FluBot_2c74efb0e830_2c74efb0e8304948e56f4ccb1ced6c05734842ecdc95628decacfa74d06baf6c.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/FluBot_2c74efb0e8304948.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：语音信箱钓鱼短信引流与包名劫持侧载安装

* **行为序列与强迫交互**：
  1. 攻击者通过短信群发渠道向受害者发送“您有一条未听语音信箱”钓鱼短信并附带下载链接，诱导用户点击下载并侧载安装 `Voicemail12.apk`。
  2. 为规避部分基于包名白名单的端侧检测，该样本刻意将 APK 包名设置为国内超高装机量合法应用「WiFi 万能钥匙」的官方包名 `com.snda.wifilocating`，桌面显示名却伪装为英文 `Voicemail`，呈现明显的“包名—应用名—签名证书”跨区域错配。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 短信以「您有一条未听语音信箱」为由诱骗收件人点击下载并安装 `Voicemail.apk`。

#### 阶段 2：端内模态指引框 `"Action Required ( 1/2 )"` 诱导开启极简命名无障碍服务

* **行为序列与强迫交互**：
  1. 启动 `Voicemail` 后，应用在紫色顶部标题栏下弹出一个带灰色信息图标的白色不可跳过对话框 `"Action Required ( 1/2 )"`，要求用户必须开启 `Voicemail` 的无障碍服务才能继续完成“安装”。
  2. 对话框分步手把手指示用户点击 `"OK"` 跳转系统设置，并提示若在首页未找到该服务，则继续点入 `"Downloaded / Installed services"`（已下载/已安装的服务）列表中找到 `Voicemail` 并开启开关。
  3. 界面右下角仅提供单一 `"OK"` 按钮，无取消或跳过选项；而在系统无障碍列表详情中，其 `android:description` 仅极简填写为 `"- Voicemail -"`，刻意回避对服务真实用途的任何功能说明。
* **真实诱骗原话 / 界面文案**：

> **【实测端内引导弹窗原文（提取自本样本实拍画面）】**
> * 弹窗标题：`"Action Required ( 1/2 )"`（需要操作 ( 1/2 )）
> * 正文第 1 段：`"To install you must turn on the accessibility service for \"Voicemail\"."`（要完成安装，您必须为“Voicemail”开启无障碍服务。）
> * 正文第 2 段：`"Click \"OK\" to go to the settings and then scroll until you find \"Voicemail\" and click to turn on the accessibility service."`（点击“OK”前往设置，然后向下滚动直到找到“Voicemail”并点击开启无障碍服务。）
> * 正文第 3 段：`"If you do not find it click on \"Downloaded / Installed services\" and then click on \"Voicemail\"."`（如果您没有找到它，请点击“Downloaded / Installed services”，然后点击“Voicemail”。）
> * 按钮：`"OK"`（确定）
>
> **【系统无障碍列表项说明原文（提取自本样本 ARSC 资源）】**
> * `android:description`：`"- Voicemail -"`

![阶段 2 实景（本样本实测画面）：紫色 Voicemail 标题栏下弹出白色模态对话框“Action Required ( 1/2 )”，分三段引导用户在系统设置或 Downloaded / Installed services 中开启 Voicemail 无障碍服务，仅提供 OK 按钮](../../../../assets/samples/android/2c74efb0e830_emu_step1.png)

#### 阶段 3：通讯录窃取、短信蠕虫裂变与电池豁免保活

* **行为序列与强迫交互**：
  1. 一旦受害者开启无障碍授权，木马立即激活通知监听服务（`com.snda.wifilocating.p91de6dcf`）并申请电池优化白名单豁免（`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`）保持后台持久化存活。
  2. 随后调用 `READ_CONTACTS` 读取受害者全部本地通讯录联系人，并通过 `SEND_SMS` 向联系人批量发送同款语音信箱钓鱼短信链接，实现“一传十、十传百”的短信蠕虫式裂变传播。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：目标网银/加密应用覆盖层与锁屏 PIN/卡密窃取

* **行为序列与强迫交互**：
  1. 样本通过 `QUERY_ALL_PACKAGES` 与无障碍服务监控受害者启动金融或加密货币应用，触发内置 `WebView` JS 桥接覆盖层（静态 DEX 命中 `addJavascriptInterface` 以及 `password`、`passwd`、`login`、`signin`、`credit_card`、`cvv`、`bank`、`webview` 等网银与银行卡表单语义串），诱骗用户输入账号密码、银行卡号及 CVV。
  2. 同时 DEX 内集成 `resetPassword`、`KeyguardManager` 及 `screen_brightness` 等锁屏控制与屏幕亮度调节原语（因 Manifest 未声明 `BIND_DEVICE_ADMIN` 与 `SYSTEM_ALERT_WINDOW`，覆盖与交互劫持主要依托无障碍窗口能力实施），并结合 `READ_SMS`/`RECEIVE_SMS` 与通知监听截获银行短信 OTP 验证码。
* **真实诱骗原话 / 界面文案**：原文未披露本样本远端下发覆盖层表单内的具体逐字原话。

---

### 真实样本静态逆向与代码对抗特征

* **知名合法包名命名空间劫持与重打包签名**：
  * APK 体积 `5,259,300` 字节，包名直接劫持国内热门应用「WiFi 万能钥匙」的 `com.snda.wifilocating`（主入口 `com.snda.wifilocating.pa7640c99`），与英文语音信箱外壳 `Voicemail` 存在跨区域、跨品类的显著身份背离。
  * 签名文件为 `META-INF/APKEASYT.RSA`（APK Easy Tool 重打包常见证书路径），主体信息仍为泄露的 AOSP 测试密钥（`android@android.com` / `Android` / `Mountain View`）。
* **AndroidManifest 精简权限与极简无障碍描述**：
  * Manifest 共声明 16 项权限（含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_NOTIFICATION_LISTENER_SERVICE`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SMS`、`READ_CONTACTS`、`QUERY_ALL_PACKAGES`、`REQUEST_DELETE_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`CALL_PHONE`、`READ_PHONE_STATE` 等），未直接声明 `BIND_DEVICE_ADMIN` 与 `SYSTEM_ALERT_WINDOW`。
  * 无障碍服务 `com.snda.wifilocating.pd3135592` 关联配置 `res/xml/accessibility_service_config.xml`：
    ```xml
    <accessibility-service xmlns:android="http://schemas.android.com/apk/res/android"
        android:description="@7F0F001B"
        android:accessibilityEventTypes="0xFFFFFFFF"
        android:accessibilityFeedbackType="0x00000009"
        android:notificationTimeout="0"
        android:accessibilityFlags="0x00000053"
        android:canRetrieveWindowContent="true"/>
    ```
    其中 `@7F0F001B` 解析为极简字符串 `"- Voicemail -"`，以规避基于服务描述词典的文本规则匹配。
* **DEX 凭据覆盖与锁屏控制原语**：DEX 字节内明文命中 `addJavascriptInterface`、`DexClassLoader`、`resetPassword`、`KeyguardManager`、`screen_brightness`，以及 `password`、`passwd`、`login`、`signin`、`credit_card`、`cvv`、`bank`、`webview` 等网银与银行卡凭据表单关键串。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本案无新增独立外部网页报告（本档案基于 MalwareBazaar 捕获实样及本地静态/实机取证整理，关联父级背景事件：`[事件] Riltok与Copybara欧洲分类广告与银行令牌覆盖木马：假Play服务崩溃恐吓与运行期动态换标HTML`）。
* **真实下载样本**：
  * MalwareBazaar 归档：[2c74efb0e8304948e56f4ccb1ced6c05734842ecdc95628decacfa74d06baf6c](https://bazaar.abuse.ch/sample/2c74efb0e8304948e56f4ccb1ced6c05734842ecdc95628decacfa74d06baf6c/)
  * 完整 SHA-256：`2c74efb0e8304948e56f4ccb1ced6c05734842ecdc95628decacfa74d06baf6c`
  * 本地 `样本总库_All_Samples` 路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/FluBot_2c74efb0e830_2c74efb0e8304948e56f4ccb1ced6c05734842ecdc95628decacfa74d06baf6c.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/FluBot_2c74efb0e8304948.apk`（解包副本：`诱骗类调研wiki/corpus/samples/unpacked/2c74efb0e8304948/2c74efb0e8304948e56f4ccb1ced6c05734842ecdc95628decacfa74d06baf6c.apk`）
