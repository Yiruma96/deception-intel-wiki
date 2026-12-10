# [sample] Android 2025-09 Coper 仿冒 Chrome 银行木马（30 权限三冠组件与动态 DEX 加载实样）

* **攻击类型**：高危权限诱导 / Android 银行木马（`Coper` / `Octo` 家族；仿冒浏览器更新侧载 + 无障碍/设备管理/通知监听三冠滥用 + 多架构原生库加壳与动态 DEX 加载）
* **活跃时间与地区**：2025-09-20（首次捕获归档） · 全球在野移动银行木马样本 · 原始归档文件名为 `Chrome .apk`（体积 `297,299` 字节）
* **涉事软件与样本**：伪装应用 `Chrome`；包名 `com.nameown12`（`targetSdk=28`、`minSdk=21`、主入口 `com.nameown12.p045l`）；恶意家族 `Coper-Banker`（`Coper / Octo`）；签名证书主体 `Common Name: np, Organizational Unit: np, Organization: np, Locality: 南京, State/Province: 江苏, Country: 中国`（证书 SHA-256 `492682F877607EE99DF2DDD2BD5953FD727BDF6E19D397DE9DBBAFD582BCAD75`，有效期 `2021–3020`）；多架构原生载荷库 `libvixt.so`（覆盖 `arm64-v8a`、`armeabi-v7a`、`x86`、`x86_64`）；高危权限共 30 项（含 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`CALL_PHONE`、`READ_PHONE_STATE`、`USES_POLICY_FORCE_LOCK`、`ACCESS_NOTIFICATION_POLICY`、`USE_FINGERPRINT`、`REQUEST_DELETE_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`REQUEST_COMPANION_RUN_IN_BACKGROUND`、`RECEIVE_BOOT_COMPLETED`、`WRITE_SETTINGS` 等）及三项核心系统服务（`BIND_ACCESSIBILITY_SERVICE`、`BIND_NOTIFICATION_LISTENER_SERVICE`、`BIND_DEVICE_ADMIN`）；样本 SHA-256 `4256c320578bdf2d3a60bf991313dd0156933560a1d5e79ae21ca3f37e4348ed`；本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Coper-Banker_4256c320578b_4256c320578bdf2d3a60bf991313dd0156933560a1d5e79ae21ca3f37e4348ed.zip` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Coper-Banker_4256c320578bdf2d.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒 Chrome 更新名义诱导侧载

* **行为序列与强迫交互**：
  1. 攻击者以浏览器升级或安全更新的名义，诱导用户下载并侧载名为 `Chrome .apk` 的仿冒安装包（包名 `com.nameown12`）。
  2. 在涉及安装器拦截的场景中，配合诱导用户开启系统「允许安装未知应用」权限完成落盘安装。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（仅记录以浏览器升级名义诱导侧载假 `Chrome`）。

![阶段 1 实景（本机实拍 · 同序列机制参照）：8 步真机 UTG 流转，展示假更新页诱导点击 Update 并引导用户进入系统“Install unknown apps”放行“Allow from this source”开关的典型拆盾流程](../../../../assets/samples/android/44f9d5c684fb_utg_storyboard.png)

#### 阶段 2：动态解密二阶段 DEX 并请求高敏运行时权限

* **行为序列与强迫交互**：
  1. 受害者启动仿冒 `Chrome` 后，297 KB 的精简外层壳体通过 `DexClassLoader` 与原生库 `libvixt.so` 在运行期解密加载真正的银行劫持与远控二阶段 DEX 载荷。
  2. 应用随即在桌面前端弹出系统敏感权限请求弹窗，申请拨打和管理电话（`CALL_PHONE` / `READ_PHONE_STATE`）等高危能力。
* **真实诱骗原话 / 界面文案**：

> **【本样本真机实测系统权限弹窗文案】**
> * `"Allow Chrome to make and manage phone calls?"`（允许“Chrome”拨打和管理电话吗？——选项：`Allow` / `Deny`）

![阶段 2 实景（本机实拍 · 本样本真机截图）：SHA-256 前缀 `4256c320578b` 在模拟器运行期实采画面，桌面居中弹出“Allow Chrome to make and manage phone calls?”系统权限弹窗](../../../../assets/samples/android/4256c320578b_emu_step1.png)

#### 阶段 3：诱开无障碍服务、设备管理器与通知监听

* **行为序列与强迫交互**：
  1. 二阶段载荷就绪后，弹出伪造设置引导诱使用户开启无障碍服务（`com.nameown12.p024l`），并进一步激活通知监听服务（`com.nameown12.p092o`）与设备管理器（`com.nameown12.p078p`）。
  2. 同时通过声明 `android:priority="999"` 的高优先级广播接收器（`com.nameown12.p060d`）监听开机、屏幕点亮/熄灭、短信到达及应用安装卸载事件以确保持久驻留。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：通知 OTP 拦截与网银覆盖层窃密

* **行为序列与强迫交互**：
  1. 借助通知监听与短信读取权限，木马实时截获银行交易与登录所需的一次性短信验证码（OTP）。
  2. 结合无障碍窗口监测与动态加载的网银覆盖层，在受害者打开目标金融应用时弹出钓鱼页面窃取账户凭据，并利用 `USES_POLICY_FORCE_LOCK` 等能力配合远控收割。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Manifest 三冠系统服务与高优先级广播拦截**：`AndroidManifest.xml`（包名 `com.nameown12`，`minSdk=21`、`targetSdk=28`）集中声明了无障碍、通知监听与设备管理器三项敏感系统服务，并注册监听 `SMS_RECEIVED`、`USER_PRESENT`、`PACKAGE_ADDED` 等 13 类系统广播：

```xml
<service
    android:label="@7F030001"
    android:name="com.nameown12.p024l"
    android:permission="android.permission.BIND_ACCESSIBILITY_SERVICE"
    android:enabled="true"
    android:exported="false">
  <intent-filter>
    <action android:name="android.accessibilityservice.AccessibilityService"/>
  </intent-filter>
  <meta-data android:name="android.accessibilityservice" android:resource="@7F050001"/>
</service>

<service
    android:name="com.nameown12.p092o"
    android:permission="android.permission.BIND_NOTIFICATION_LISTENER_SERVICE"
    android:exported="false">
  <intent-filter>
    <action android:name="android.service.notification.NotificationListenerService"/>
  </intent-filter>
</service>

<receiver
    android:label="@7F030001"
    android:name="com.nameown12.p078p"
    android:permission="android.permission.BIND_DEVICE_ADMIN"
    android:exported="false">
  <meta-data android:name="android.app.device_admin" android:resource="@7F050000"/>
  <intent-filter>
    <action android:name="android.app.action.DEVICE_ADMIN_ENABLED"/>
    <action android:name="android.app.action.DEVICE_ADMIN_DISABLED"/>
  </intent-filter>
</receiver>
```

* **精简壳体与动态 DEX 加载**：整个 APK 仅含 16 个 ZIP 条目，`classes.dex` 体积仅 `99,312` 字节，在 DEX 中仅暴露 `DexClassLoader` 调用特征，配合 `lib/arm64-v8a`、`lib/armeabi-v7a`、`lib/x86`、`lib/x86_64` 四套 `libvixt.so` 原生库将真实银行木马模块延后至运行期解密。
* **跨家族复用千年壳签**：样本复用黑产商业加壳生态中高频出现的 `CN=np, OU=np, O=np, L=南京, ST=江苏, C=中国`（有效期 `2021–3020`、SHA-256 `492682F877607EE99DF2DDD2BD5953FD727BDF6E19D397DE9DBBAFD582BCAD75`）自签证书，该签名指纹亦在 `Coper`、`BestVPN` 等多个恶意样本家族中反复出现。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇为在野单包实样静态与行为归档，关联事件页：`wiki/[高危权限诱导] Permission Inducement/[事件] Coper银行木马仿冒应用弹出设置授权指引诱开无障碍窃密截码.md`）
* **真实下载样本**：
  * 样本源：`MalwareBazaar`（`source_pool: live_malwarebazaar`，标签 `apk, BankBot, banker, coper, malware, trojan`）
  * 完整 SHA-256：`4256c320578bdf2d3a60bf991313dd0156933560a1d5e79ae21ca3f37e4348ed`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Coper-Banker_4256c320578b_4256c320578bdf2d3a60bf991313dd0156933560a1d5e79ae21ca3f37e4348ed.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Coper-Banker_4256c320578bdf2d.apk`
  * 本地仓库归档路径：[4256c320578bdf2d3a60bf991313dd0156933560a1d5e79ae21ca3f37e4348ed.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/4256c320578bdf2d/4256c320578bdf2d3a60bf991313dd0156933560a1d5e79ae21ca3f37e4348ed.apk) 与 [4256c320578bdf2d3a60bf991313dd0156933560a1d5e79ae21ca3f37e4348ed.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/4256c320578bdf2d/4256c320578bdf2d3a60bf991313dd0156933560a1d5e79ae21ca3f37e4348ed.zip)
