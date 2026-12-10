# [sample] Android 2025-01 Hook 银行木马仿冒 Chrome Update（33 权限三冠组件与零图标隐身实样）

* **攻击类型**：高危权限诱导 / Android 银行木马（`Hook` / `ERMAC` 演进分支；无障碍服务滥用 + 设备管理器锁定 + 通知监听拦截 + 加密加壳隐匿）
* **活跃时间与地区**：2025-01-09（首次捕获归档） · 全球在野移动银行木马样本（签名证书国家码标记为汤加 `C=TO`，由自动化构建框架生成） · 原始归档文件名为 `44.apk`（体积 `5,582,002` 字节）
* **涉事软件与样本**：伪装应用 `Chrome Update`；包名 `com.sobleuiac.ptskggnze`（`targetSdk=28`、`minSdk=27`）；恶意家族 `Hook-Banker`（`Hook`）；签名证书文件 `META-INF/TOMENTOS.RSA`（主体 `Common Name: tomentosethroughput, Organizational Unit: TO, Organization: tomentosethroughput, Locality: tomentosethroughput, State/Province: tomentosethroughput, Country: TO`，证书 SHA-256 `EFE95003B84CB2EDF435EE808DE59B69CED9757AE46745B7585EDE5FCFAB0282`，有效期 `2025–2052`）；高危权限共 33 项（含 `SYSTEM_ALERT_WINDOW`、`ACTION_MANAGE_OVERLAY_PERMISSION`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`WRITE_CONTACTS`、`CALL_PHONE`、`READ_CALL_LOG`、`READ_PHONE_NUMBERS`、`READ_PHONE_STATE`、`CAMERA`、`ACCESS_COARSE_LOCATION`、`GET_ACCOUNTS`、`QUERY_ALL_PACKAGES`、`REQUEST_DELETE_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`RECEIVE_BOOT_COMPLETED`、`QUICKBOOT_POWERON`、`DISABLE_KEYGUARD`、`READ_CLIPS`、`WRITE_CLIPS`、`GET_CLIPS` 等）及三项核心系统服务（`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`BIND_NOTIFICATION_LISTENER_SERVICE`）；样本 SHA-256 `c68ac554dc7b0c8fec61b7d5527a05e1ecb1c2eac904a460ae839c43c69c67df`；本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Hook-Banker_c68ac554dc7b_c68ac554dc7b0c8fec61b7d5527a05e1ecb1c2eac904a460ae839c43c69c67df.zip` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hook-Banker_c68ac554dc7b0c8f.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒浏览器更新诱装与零图标隐身

* **行为序列与强迫交互**：
  1. 攻击者以浏览器安全更新 `Chrome Update` 的名义诱导受害者下载并侧载安装 `44.apk`。
  2. 该样本在 `AndroidManifest.xml` 中未配置桌面主入口（`Launchers=0`），安装完成后不会在手机桌面生成常规可见图标，而是通过 `BOOT_COMPLETED`、`QUICKBOOT_POWERON` 等系统启动广播接收器在后台静默自启。
  3. 启动后，外层加壳加载器在运行期动态解密释放 `Hook` 银行木马主体逻辑。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（仅记录以 `Chrome Update` 浏览器安全更新名义诱骗安装）。

#### 阶段 2：高仿更新引导页诱导跳转系统设置

* **行为序列与强迫交互**：
  1. 载荷解密激活后，木马向用户展示伪造的 `Chrome Update` 更新成功或辅助功能配置引导界面，声称需完成相关服务启用步骤才能正常使用浏览器。
  2. 引导界面通过分步指引（打开设置、选择无障碍、开启服务开关）与显眼确认按钮，将受害者直接跳转至 Android 系统无障碍设置页面。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 以浏览器安全更新 `Chrome Update` 为名义，提示需在系统设置中开启无障碍服务开关后方可完成更新并正常使用。

![阶段 2 实景（本机实拍 · 同序列机制参照）：WebView 假 Chrome 更新引导页，顶部显示 Chrome 图标与“Welcome to Chrome”“Browser updated successfully”，正文列出 Open settings、Select Accessibility、Slide the switch 三步并配蓝色 CONTINUE 按钮](../../../../assets/samples/android/724a56172f40_apk_webview_overlay.png)

#### 阶段 3：诱导开启无障碍、设备管理器与通知监听权限

* **行为序列与强迫交互**：
  1. 受害者被跳转至系统 `Accessibility`（无障碍）服务列表后，按指引点选名为 `Chrome Update` 的无障碍服务并开启开关，在系统警告弹窗中确认授予屏幕读取与交互操作权限。
  2. 随后木马进一步诱导或借助已获取的无障碍自动点击能力，激活设备管理器（`BIND_DEVICE_ADMIN`）与通知监听服务（`BIND_NOTIFICATION_LISTENER_SERVICE`），并获得悬浮窗、短信、剪贴板、通话记录与通讯录等 33 项高危权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 3 实景（本机实拍 · 同序列机制参照）：7 步真机 UTG 授权流转，展示从系统 Accessibility 列表进入服务详情页并弹出“Allow ... to have full control of your device?”终态确认框的完整交互过程](../../../../assets/samples/android/0960616a0aeb_utg_storyboard.png)

#### 阶段 4：实时 VNC 远控与银行/加密钱包凭据窃取

* **行为序列与强迫交互**：
  1. 集齐无障碍、设备管理器与通知监听三项核心能力后，木马与远端控制端建立实时 VNC 会话。
  2. 借助无障碍界面读取与自动化点击、通知监听拦截短信与银行一次性验证码（OTP）以及剪贴板读写权限，持续窃取受害者的网银登录凭据与加密货币钱包信息。
  3. 同时依托设备管理器回调与 `REQUEST_DELETE_PACKAGES` 等权限维持持久化驻留并阻碍用户卸载。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **清单三冠系统服务与零桌面入口配置**：`AndroidManifest.xml`（包名 `com.sobleuiac.ptskggnze`，`minSdk=27`、`targetSdk=28`）在未声明桌面启动入口的同时，完整声明了无障碍服务、通知监听服务与设备管理器接收器：

```xml
<service
    android:label="Chrome Update"
    android:name="com.sogavusamuga.cejifo.lizajelocejivolo.woxocevazune"
    android:permission="android.permission.BIND_ACCESSIBILITY_SERVICE"
    android:exported="true">
  <intent-filter>
    <action android:name="android.accessibilityservice.AccessibilityService"/>
  </intent-filter>
  <meta-data android:name="android.accessibilityservice" android:resource="@7F100000"/>
</service>

<service
    android:name="com.sogavusamuga.cejifo.pedeniraji.menodole"
    android:permission="android.permission.BIND_NOTIFICATION_LISTENER_SERVICE"
    android:exported="true">
  <intent-filter>
    <action android:name="android.service.notification.NotificationListenerService"/>
  </intent-filter>
</service>

<receiver
    android:label=" "
    android:name="com.sogavusamuga.cejifo.pavuyakelosonu.pogica"
    android:permission="android.permission.BIND_DEVICE_ADMIN"
    android:exported="true">
  <meta-data android:name="android.app.device_admin" android:resource="@7F100002"/>
  <intent-filter>
    <action android:name="android.app.action.DEVICE_ADMIN_DISABLED"/>
    <action android:name="android.app.action.DEVICE_ADMIN_ENABLED"/>
    <action android:name="android.app.action.ACTION_DEVICE_ADMIN_DISABLE_REQUESTED"/>
    <action android:name="android.app.action.ACTION_PASSWORD_FAILED"/>
    <action android:name="android.app.action.ACTION_PASSWORD_SUCCEEDED"/>
  </intent-filter>
</receiver>
```

* **DEX 强壳加密对抗**：APK 容器（共 475 个 ZIP 条目）内部包含 `classes.dex` 至 `classes5.dex` 共 5 个 DEX 条目，在静态归档状态下均被加密保护（无法直接明文解压读取字节码），导致静态明文 API 扫描为空。
* **自动化构建器随机字典证书**：签名证书 `META-INF/TOMENTOS.RSA` 采用双词随机英文拼接主体 `CN=tomentosethroughput, OU=TO, O=tomentosethroughput, C=TO`（汤加国家码，有效期 `2025–2052`），与 `Hook` 家族其他波次自动化打包样本特征同源。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇为在野单包实样静态与行为归档，关联事件页：`wiki/[高危权限诱导] Permission Inducement/[事件] Coper银行木马仿冒应用弹出设置授权指引诱开无障碍窃密截码.md`）
* **真实下载样本**：
  * 样本源：`MalwareBazaar`（`source_pool: live_malwarebazaar`，标签 `apk, hook`）
  * 完整 SHA-256：`c68ac554dc7b0c8fec61b7d5527a05e1ecb1c2eac904a460ae839c43c69c67df`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Hook-Banker_c68ac554dc7b_c68ac554dc7b0c8fec61b7d5527a05e1ecb1c2eac904a460ae839c43c69c67df.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hook-Banker_c68ac554dc7b0c8f.apk`
  * 本地仓库归档路径：[c68ac554dc7b0c8fec61b7d5527a05e1ecb1c2eac904a460ae839c43c69c67df.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c68ac554dc7b0c8f/c68ac554dc7b0c8fec61b7d5527a05e1ecb1c2eac904a460ae839c43c69c67df.apk) 与 [c68ac554dc7b0c8fec61b7d5527a05e1ecb1c2eac904a460ae839c43c69c67df.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/c68ac554dc7b0c8f/c68ac554dc7b0c8fec61b7d5527a05e1ecb1c2eac904a460ae839c43c69c67df.zip)
