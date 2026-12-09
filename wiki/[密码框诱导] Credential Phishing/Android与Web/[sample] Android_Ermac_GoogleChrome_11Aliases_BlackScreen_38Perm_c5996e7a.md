# [sample] Android Ermac 仿 Google Chrome 银行覆盖木马（38 权限与 11 桌面别名黑屏掩护实样）

* **攻击类型**：移动银行与加密钱包覆盖木马（Mobile Banking Overlay Trojan）· 伪造浏览器更新侧载、高仿系统无障碍设置页诱导授权、11 桌面别名动态换标隐身、屏幕亮度归零黑屏掩护及 WebView 网银/钱包覆盖层凭据窃取
* **活跃时间与地区**：`2023-01-21` 首次捕获归档（MalwareBazaar 在野样本池） · 面向全球数百款银行与加密货币钱包用户的租用制（MaaS）覆盖层攻击活动 · 原有档案未披露本单包具体感染量或涉案金额
* **涉事软件与样本**：伪装应用名 `Google Chrome`（包名 `com.lojibiwawajinu.guna`，`targetSdk=28`、`minSdk=27`，体积 `3,448,133` 字节）；恶意家族 `Ermac`；签名证书 `META-INF/TESTKEY.RSA`（泄露的 AOSP 测试密钥，`Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: California, Country: US`，SHA-256 `A4:0D:A8:0A:59:D1:70:CA:A9:50:CF:15:C1:8C:45:4D:47:A3:9B:26:98:9D:8B:64:0E:CD:74:5B:A7:1B:F5:DC`）；高危组件与权限：AndroidManifest 声明 38 项权限（含无障碍服务 `com.fugoboxadepiga.vinarade.xifilegofiteme.zikime` / `BIND_ACCESSIBILITY_SERVICE`、设备管理器 `com.fugoboxadepiga.vinarade.goha.pojanofemecefe` / `BIND_DEVICE_ADMIN`、通知监听 `com.fugoboxadepiga.vinarade.wudu.lire` / `BIND_NOTIFICATION_LISTENER_SERVICE`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS` 等）及 10 个 `activity-alias`（与主入口共 11 个桌面启动别名）；样本 SHA-256 `c5996e7a701f1154b48f962d01d457f9b7e95d9c3dd9bbd6a8e083865d563622`；本地样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Ermac_c5996e7a701f_c5996e7a701f1154b48f962d01d457f9b7e95d9c3dd9bbd6a8e083865d563622.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Ermac_c5996e7a701f1154.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冒充 Google Chrome 更新引流与侧载安装

* **行为序列与强迫交互**：
  1. 攻击者通过仿冒浏览器升级或第三方分发渠道，诱导受害者下载并侧载安装应用名与图标均伪装为 `Google Chrome`、实则采用无意义随机包名 `com.lojibiwawajinu.guna` 的 `Ermac` 木马安装包。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 样本以伪造的 `Google Chrome` 浏览器更新为名诱骗用户侧载安装（原档案未收录具体落地页或短信引流逐字原话）。

#### 阶段 2：高仿系统无障碍设置页与常驻通知诱导开启授权

* **行为序列与强迫交互**：
  1. 安装并启动后，应用弹出顶部通知横幅提示启用 `Google Chrome`，同时在端内渲染一张高度仿制 Android 系统 `Accessibility Service`（无障碍服务）的引导页面。
  2. 伪造页面按系统设置风格列出 `DOWNLOADED SERVICES`（已下载的服务）条目，包含 `Switch Access`（`OFF`）、`TalkBack`（`OFF`）以及与系统无障碍组件混排的 `Google Chrome`（`OFF`），并在 `Google Chrome` 行下方叠放带点击辐射线的手形引导光标及底部醒目的蓝色 `"Open Settings"` 按钮。
  3. 用户点击 `"Open Settings"` 跳转至真实系统无障碍设置页后，系统条目展示专门编写的无障碍说明文案，诱导用户即便看到开关已开启也需先关闭再重新打开，同时请求激活设备管理员权限。
* **真实诱骗原话 / 界面文案**：

> **【实测运行伪造无障碍引导页与通知横幅原话（提取自本样本实拍画面）】**
> * 顶部通知横幅：`"Google Chrome"` / `"Enable Google Chrome"`（Google Chrome / 启用 Google Chrome）
> * 伪造设置页标题与列表：`"Accessibility Service"` / `"DOWNLOADED SERVICES"` / `"Switch Access"` (`OFF`) / `"TalkBack"` (`OFF`) / `"Google Chrome"` (`OFF`)
> * 底部引导按钮：`"Open Settings"`（打开设置）
>
> **【APK 资源内无障碍与设备管理器说明原文（提取自本样本 ARSC 资源）】**
> * 无障碍服务说明（`android:description`）：`"If accessibility permission has been on, please turn off then turn on."`（如果无障碍权限已开启，请先关闭再重新开启。）
> * 设备管理器说明：`"Add application to admin"`（将应用添加到管理员）

![阶段 2 实景（本样本实测画面）：顶部弹出 Enable Google Chrome 通知横幅，主界面伪造系统 Accessibility Service 列表列出 Switch Access、TalkBack 与 Google Chrome 开关，并以手形光标与蓝色 Open Settings 按钮诱导授权](../../assets/samples/android/c5996e7a701f_emu_step1.png)

#### 阶段 3：11 桌面别名隐身、设备管理员防卸载与黑屏静默控制

* **行为序列与强迫交互**：
  1. 获得无障碍与设备管理器权限后，木马借助 Manifest 注册的 10 个 `activity-alias`（与主入口共 11 个桌面启动别名）动态切换桌面图标与名称（如切换为 `Facebook`、`Google Play`、`Gmail`、`WhatsApp`、`TikTok` 等），防止用户通过桌面图标识别并卸载。
  2. 同时绑定 `DeviceAdminReceiver`（策略含 `force-lock` 与 `reset-password`）及通知监听服务，并通过 `dynamic_dex_loader` 动态加载载荷、利用 `screen_brightness_zero` 将屏幕调至全黑以掩护后台静默窃密或资金操作。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：监测金融应用切前台并弹出 WebView 覆盖层窃取账密与卡密

* **行为序列与强迫交互**：
  1. 木马依托无障碍服务与 `QUERY_ALL_PACKAGES` 权限持续监控前台应用切换，一旦检测到目标银行或加密货币钱包 App 启动，立即从 `Ermac` 模板池加载对应高仿 HTML/WebView 覆盖层压栈显示于原应用之上。
  2. 受害者在覆盖层表单中输入的网银账号密码、钱包凭据或银行卡号与 CVV 信息被实时回传，同时木马利用 `READ_SMS`、`RECEIVE_SMS` 与通知监听服务截获短信及推送 OTP 验证码，配合黑屏控制完成后台盗转。
* **真实诱骗原话 / 界面文案**：原文未披露本样本远端下发银行覆盖层内的具体逐字文案；主流网银二阶段银行卡核验覆盖层交互形态参见下方参照图。

![阶段 4 实景（同行为序列通用绑卡覆盖层参照，非本样本品牌 UI）：移动网银覆盖层二阶段银行卡信息填写表单（白底网页显示 Enter card details 标题、卡组织图标、Card number 输入框与蓝色 Continue 按钮）](../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **未加壳三 DEX 结构与黑屏/动态加载特征**：APK 体积 `3,448,133` 字节，未检测出商用加壳特征，包含 3 个明文 DEX（总计 `2,623,520` 字节）；DEX 内命中 `DexClassLoader` 动态加载、`screen_brightness_zero` 黑屏遮罩及 1 份内嵌 HTML/JS 资产（`assets/vpaid_html_template.html`）。
* **AndroidManifest 三大高危组件与权限配置**：
  * Manifest 声明 38 项权限（核心运行时权限取证统计 35 项），并同时集成无障碍服务（`com.fugoboxadepiga.vinarade.xifilegofiteme.zikime`，`android:label="Google Chrome "`）、设备管理器（`com.fugoboxadepiga.vinarade.goha.pojanofemecefe`，`android:label=" "` 空白标签混淆）与通知监听服务（`com.fugoboxadepiga.vinarade.wudu.lire`）。
  * 无障碍服务配置（`res/xml/gugacibedefije.xml`）：
    ```xml
    <accessibility-service xmlns:android="http://schemas.android.com/apk/res/android"
        android:description="@7F0D0030"
        android:accessibilityEventTypes="0xFFFFFFFF"
        android:accessibilityFeedbackType="0xFFFFFFFF"
        android:notificationTimeout="1000"
        android:accessibilityFlags="0x0000007A"
        android:canRetrieveWindowContent="true"
        android:canRequestTouchExplorationMode="true"
        android:canRequestEnhancedWebAccessibility="true"
        android:canRequestFilterKeyEvents="true"
        android:canPerformGestures="true"/>
    ```
  * 设备管理器策略配置（`res/xml/tepedo.xml`）：
    ```xml
    <device-admin>
      <uses-policies>
        <force-lock/>
        <reset-password/>
      </uses-policies>
    </device-admin>
    ```
* **11 入口 `activity-alias` 多形态伪装矩阵**：除主入口 `com.lojibiwawajinu.guna.vuboceseyatote` 外，Manifest 声明以下 10 个桌面别名：
  * `com.lojibiwawajinu.guna.Facebook`（`Facebook`）
  * `com.lojibiwawajinu.guna.Play`（`Google Play`）
  * `com.lojibiwawajinu.guna.Gmail`（`Gmail`）
  * `com.lojibiwawajinu.guna.Contacts`（`Contacts`）
  * `com.lojibiwawajinu.guna.Whatsapp`（`WhatsApp`）
  * `com.lojibiwawajinu.guna.Youtube`（`Youtube`）
  * `com.lojibiwawajinu.guna.Chrome`（`Chrome`）
  * `com.lojibiwawajinu.guna.Instagram`（`Instagram`）
  * `com.lojibiwawajinu.guna.TikTok`（`TikTok`）
  * `com.lojibiwawajinu.guna.Telegram`（`Telegram`）
* **泄露 AOSP 测试签名证书**：使用 `META-INF/TESTKEY.RSA`（`android@android.com` / `Android` / `Mountain View`）签署，与 `4ccf02c8` 样本证书指纹完全一致。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本案无新增独立外部网页报告（本档案基于 MalwareBazaar 捕获实样与本地静态/实机取证整理，关联父级背景事件：`[事件] ERMAC v3.0 源码泄露与700+银行加密应用覆盖木马`）。
* **真实下载样本**：
  * MalwareBazaar 归档：[c5996e7a701f1154b48f962d01d457f9b7e95d9c3dd9bbd6a8e083865d563622](https://bazaar.abuse.ch/sample/c5996e7a701f1154b48f962d01d457f9b7e95d9c3dd9bbd6a8e083865d563622/)
  * 完整 SHA-256：`c5996e7a701f1154b48f962d01d457f9b7e95d9c3dd9bbd6a8e083865d563622`
  * 本地 `样本总库_All_Samples` 路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Ermac_c5996e7a701f_c5996e7a701f1154b48f962d01d457f9b7e95d9c3dd9bbd6a8e083865d563622.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Ermac_c5996e7a701f1154.apk`（解包副本：`诱骗类调研wiki/corpus/samples/unpacked/c5996e7a701f1154/c5996e7a701f1154b48f962d01d457f9b7e95d9c3dd9bbd6a8e083865d563622.apk`）
