# [sample] Android 2026-11 SpyNote 仿冒微信包名 com.tencent.mm（99 项权限与 ClassGen12 无障碍加壳实样）

* **攻击类型**：高危权限诱导 / Android 远控木马（`SpyNote` / `SpyMax` 家族；国民社交应用包名仿冒 + `targetSdk=28` 豁免受限设置 + 跨窗通知叠加诱导无障碍 + 全壳化隐匿）
* **活跃时间与地区**：2026-11-19（首次捕获归档） · 仿冒微信生态中文及亚太用户目标 · 原始归档文件名为 `0cde52a22676973616207325e6d28e43.apk`（体积 `3,056,478` 字节）
* **涉事软件与样本**：仿冒包名 `com.tencent.mm`（微信官方包名，主界面显示名为空、`targetSdk=28`、`minSdk=16`）；恶意家族 `SpyNote`（`SpyNote / SpyMax`、`SpyNote-WeChat-PackedAPK`）；无常规可读证书签名块（`certs=[]`）；Manifest 暴力声明 99 项极限权限（含 `ACCESS_SUPERUSER`、`ACCESS_BACKGROUND_LOCATION`、`ANSWER_PHONE_CALLS`、`ACCESS_NOTIFICATION_POLICY`、`READ_CLIPBOARD_IN_BACKGROUND`、`WRITE_SECURE_SETTINGS`、`CAPTURE_AUDIO_OUTPUT`、`MANAGE_EXTERNAL_STORAGE`、`QUERY_ALL_PACKAGES`、`REQUEST_INSTALL_PACKAGES`、`REQUEST_DELETE_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`SYSTEM_ALERT_WINDOW`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`CAMERA`、`RECORD_AUDIO`、`CALL_PHONE`、`READ_CALL_LOG`、`WRITE_CALL_LOG` 等）及无障碍服务 `genoms.filter.mega.ClassGen12`（`BIND_ACCESSIBILITY_SERVICE`、`android:persistent="true"`）；样本 SHA-256 `2138f6e7b16413924b92c8292022cccdf738a239a8929f38717d7a86586ca934`；本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SpyNote-WeChat-PackedAPK_2138f6e7b164_2138f6e7b16413924b92c8292022cccdf738a239a8929f38717d7a86586ca934.zip` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyNote-WeChat-PackedAPK_2138f6e7b1641392.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒微信官方包名诱装与低 SDK 规避限制

* **行为序列与强迫交互**：
  1. 攻击者以仿微信升级包或安装包名义诱导受害者侧载安装，将包名直接伪装为微信官方包名 `com.tencent.mm`。
  2. 样本刻意将 `targetSdkVersion` 压低至 `28`，以豁免 Android 13+ 系统针对侧载应用开启无障碍服务时的「受限设置（Restricted Settings）」拦截。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（仅记录以仿微信升级包/安装包诱骗侧载）。

#### 阶段 2：前置阻断弹窗与跨窗通知催权引导开启无障碍

* **行为序列与强迫交互**：
  1. 运行后应用弹出前置阻断说明框，以修复通讯或查看消息等借口迫使受害者点击确认进入系统无障碍设置列表。
  2. 进入系统设置列表页后，样本利用顶部悬浮通知卡片或半透明遮罩并发压栈持续催权，同时阻断用户返回操作，诱导点开并启用挂载的 `genoms.filter.mega.ClassGen12` 无障碍服务。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 以仿冒社交通讯应用升级修复或恢复消息/通话功能为借口，弹出前置阻断对话框要求点击确认进入系统设置开启无障碍服务，并在系统设置页顶部叠加催权提示。

![阶段 2 实景（本机实拍 · 同序列机制参照 1）：通讯类应用前置“Action Required ( 1/2 )”阻断弹窗，提示必须开启无障碍服务并点击 OK 前往设置页查找启用](../../../../assets/samples/android/36158735c544_emu_step1.png)

![阶段 2 实景（本机实拍 · 同序列机制参照 2）：系统设置列表页顶部并发叠加“Update / Attention required”通知卡片，同时中央弹出“Let app always run in background?”后台常驻授权框](../../../../assets/samples/android/d079d95e295d_emu_step2.png)

#### 阶段 3：内存解密全壳化载荷与防撤权持久化驻留

* **行为序列与强迫交互**：
  1. 获权后，外层加壳加载器在运行期内存解密释放真正的 `SpyNote` 远控主 DEX 载荷。
  2. 借助 `ClassGen1`、`ClassGen14` 等高优先级广播接收器（`android:priority="1000"`）监听 `BOOT_COMPLETED`、`LOCKED_BOOT_COMPLETED`、`USER_PRESENT`、`SCREEN_ON`、`SCREEN_OFF` 与电源插拔事件，并结合 `Wakeup`、`SensorRestarterBroadcastReceiver` 与电池优化白名单实现防撤权驻留。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：全量设备接管与敏感数据窃取

* **行为序列与强迫交互**：
  1. 依托 `ClassGen12` 无障碍服务与 99 项极限权限，远控端全面接管受害者手机的短信收发、通话记录、实时定位、麦克风录音、摄像头拍摄、后台剪贴板读取以及屏幕内容。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Manifest 99 项极限权限与无障碍/远控混合声明**：`AndroidManifest.xml`（包名 `com.tencent.mm`，`minSdk=16`、`targetSdk=28`）除声明 99 项权限外，还同时挂载 `SpyNote` 特征命名空间（`genoms.filter.mega.*`、`com.appser.*`、`com.system.myapplication.*`）以及 `com.example.reverseshell2.mainService` / `audioManager` / `videoRecorder` / `keypadListner` 等远控模块：

```xml
<service
    android:label="@7F0B0030"
    android:name="genoms.filter.mega.ClassGen12"
    android:permission="android.permission.BIND_ACCESSIBILITY_SERVICE"
    android:persistent="true">
  <intent-filter>
    <action android:name="android.accessibilityservice.AccessibilityService"/>
  </intent-filter>
  <meta-data android:name="android.accessibilityservice" android:resource="@7F0D0001"/>
</service>

<service
    android:label="update"
    android:name="genoms.filter.mega.ClassGen6"
    android:enabled="true"/>

<service
    android:name="com.example.reverseshell2.mainService"
    android:enabled="true"
    android:exported="false"/>

<receiver
    android:name="genoms.filter.mega.ClassGen1"
    android:enabled="true"
    android:exported="true">
  <intent-filter android:priority="1000">
    <action android:name="android.intent.action.BOOT_COMPLETED"/>
    <action android:name="android.intent.action.QUICKBOOT_POWERON"/>
    <action android:name="android.intent.action.USER_PRESENT"/>
    <action android:name="android.intent.action.LOCKED_BOOT_COMPLETED"/>
  </intent-filter>
</receiver>
```

* **全壳化零明文 DEX 与剥离证书链**：APK 容器（共 711 个 ZIP 条目）内不含常规明文 `.dex` 文件（`dex=[]`）与常规 `META-INF/*.RSA` 证书文件（`certs=[]`），表明其外层加壳框架在打包阶段隐藏或加密了主载荷并在运行期动态释放，以规避基于静态 DEX 明文特征的检测。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇为在野单包实样静态与行为归档，关联事件页：`wiki/[高危权限诱导] Permission Inducement/[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马.md`）
* **真实下载样本**：
  * 样本源：`MalwareBazaar`（`source_pool: live_malwarebazaar`，标签 `SpyNote`）
  * 完整 SHA-256：`2138f6e7b16413924b92c8292022cccdf738a239a8929f38717d7a86586ca934`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SpyNote-WeChat-PackedAPK_2138f6e7b164_2138f6e7b16413924b92c8292022cccdf738a239a8929f38717d7a86586ca934.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyNote-WeChat-PackedAPK_2138f6e7b1641392.apk`
  * 本地仓库归档路径：[2138f6e7b16413924b92c8292022cccdf738a239a8929f38717d7a86586ca934.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/2138f6e7b1641392/2138f6e7b16413924b92c8292022cccdf738a239a8929f38717d7a86586ca934.apk) 与 [2138f6e7b16413924b92c8292022cccdf738a239a8929f38717d7a86586ca934.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/2138f6e7b1641392/2138f6e7b16413924b92c8292022cccdf738a239a8929f38717d7a86586ca934.zip)
