# [sample] Hook（`com.xcytrjoux.cqhfynogu` / `9ba6ece1`）2025-01 Chrome Update 三联特权服务与 ZIP 伪加密多 DEX 载荷案

* **攻击类型**：高危权限诱导 · Android 浏览器更新仿冒、三联特权服务声明（无障碍/设备管理器/通知监听）与 ZIP 伪加密路径欺骗对抗分析
* **活跃时间与地区**：2025 年 1 月（2025-01-17 样本）· 面向全球 Android 用户（仿冒 `Chrome Update` 及 10 个主流应用图标）· 单包在野实测样本（未披露具体感染规模与涉案金额）
* **涉事软件与样本**：伪装应用与无障碍服务名 `Chrome Update`（服务类名 `com.mutuyapisomika.fapaxo.boredecifuxuda.zarito`），同时在 Manifest 声明 10 个大厂 `activity-alias`（`Chrome`、`Contacts`、`Facebook`、`Gmail`、`Instagram`、`Play`、`Telegram`、`TikTok`、`Whatsapp`、`Youtube`）；包名 `com.xcytrjoux.cqhfynogu`（`minSdk=27` / `targetSdk=28`）；恶意家族 `Hook`；签名证书 `META-INF/ANDROIDD.RSA`（`CN=Android Debug, O=Android, C=Unknown` AOSP 调试证书）；设备管理器 `com.mutuyapisomika.fapaxo.pizazizomo.dane`（单空格 `label=" "`）及 `NotificationListenerService`；高危权限声明（Manifest 含 40 项权限字符串，覆盖 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`BIND_NOTIFICATION_LISTENER_SERVICE`、`SYSTEM_ALERT_WINDOW`、`ACTION_MANAGE_OVERLAY_PERMISSION`、`REQUEST_DELETE_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`QUERY_ALL_PACKAGES`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`BROADCAST_SMS`、`READ_CALL_LOG`、`CALL_PHONE`、`CAMERA`、`READ_CONTACTS`、`WRITE_CONTACTS`、`GET_CLIPS`、`READ_CLIPS`、`WRITE_CLIPS` 等）；SHA-256 `9ba6ece1a921ccf5dd5a13e4fcbf4fa64601d3503a5995ea30f6826eff94afa1`（APK 大小 `5,052,990` 字节，归档于 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hook_9ba6ece1a921ccf5.apk`，原始加密归档 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Hook_9ba6ece1a921_9ba6ece1a921ccf5dd5a13e4fcbf4fa64601d3503a5995ea30f6826eff94afa1.zip`，解压密码 `infected`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒浏览器更新安装与静态抗分析封装

* **行为序列与强迫交互**：
  1. 样本以 `Chrome Update` 伪装身份投递安装，同时在 `AndroidManifest.xml` 中预埋 `Chrome`、`Contacts`、`Facebook`、`Gmail`、`Instagram`、`Play`、`Telegram`、`TikTok`、`Whatsapp`、`Youtube` 共 10 个大厂 `activity-alias`。
  2. 为规避常规静态解包工具，APK 对 `AndroidManifest.xml`、5 个 DEX 文件及资源条目全面设置 ZIP 伪加密标志位（general purpose bit 0 = 1），并批量制造以 `AndroidManifest.xml/`、`resources.arsc/`、`classes.dex/` 为目录前缀的同名路径欺骗条目（共 441 个 ZIP 条目）。
* **真实诱骗原话 / 界面文案**：

> **【应用与无障碍服务伪装名称】**
> * `"Chrome Update"`（Chrome 更新）

#### 阶段 2：浏览器更新诱导页跳转系统无障碍设置

* **行为序列与强迫交互**：
  1. 应用运行期解壳后弹出伪造 Chrome 浏览器更新完成提示页，告知用户浏览器已更新成功并要求点击继续以启用服务。
  2. 页面分步指引用户进入系统设置、选择无障碍服务并滑动开启开关，以此诱使受害者主动授予 `Chrome Update`（`com.mutuyapisomika.fapaxo.boredecifuxuda.zarito`）无障碍权限。
* **真实诱骗原话 / 界面文案（同序列仿冒 Chrome 更新引导界面参照）**：

> **【原文转述话术】**
> * 样本静态声明为 `Chrome Update` 无障碍诱导入口，外层 DEX 经加密处理屏蔽了静态字符串；同类仿冒 Chrome 更新引导流程通常以“浏览器更新成功，请点击 Continue 并按照 Open settings → Select Accessibility → Slide the switch to enable 步骤开启服务”诱导用户跳往系统设置。

![阶段 2 实景（本机实拍 · 同序列 Chrome 更新诱导页参照）：WebView 伪造 Chrome 更新提示页「Welcome to Chrome / Browser updated successfully」，分三步引导用户打开设置并开启无障碍开关](../../../../assets/samples/android/724a56172f40_apk_webview_overlay.png)

#### 阶段 3：三联特权收割与单空格设备管理器激活防卸载

* **行为序列与强迫交互**：
  1. 样本在 `AndroidManifest.xml` 中同时声明三联特权服务：无障碍服务 `zarito`、设备管理器 `dane`（`android:label=" "` 单空格隐匿）以及 `NotificationListenerService` 通知监听服务。
  2. 运行期在请求多项隐私权限后，进一步引导弹出系统「激活设备管理器」确认页面，索要擦除设备数据、更改锁屏密码、设置密码规则及监控解锁失败次数等高危管理权限，从而阻止用户从桌面直接卸载应用。
* **真实诱骗原话 / 界面文案**：原文未披露本包独立抓取的设备管理器诱导页正文，激活页系统权限项为 Android 系统「Activate device admin app?」标准提示。

![阶段 3 实景（本机实拍 · 同序列设备管理器激活流程参照）：8 步真机 UTG 序列展示请求运行时隐私权限后弹出「Activate device admin app?」确认页，索要擦除数据、修改锁屏与密码规则权限](../../../../assets/samples/android/0b16d4a64734_utg_storyboard.png)

#### 阶段 4：多 DEX 载荷释放与全量通信/剪贴板窃密

* **行为序列与强迫交互**：
  1. 样本内嵌 `classes.dex` 至 `classes5.dex` 共 5 个 DEX 文件，在运行期完成脱壳加载后，全面激活 40 项高敏权限能力面。
  2. 依托无障碍控屏、悬浮窗覆盖（`SYSTEM_ALERT_WINDOW` / `ACTION_MANAGE_OVERLAY_PERMISSION`）、通知监听与短信/通话/剪贴板读写（`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CALL_LOG`、`GET_CLIPS`、`READ_CLIPS`、`WRITE_CLIPS`）实施凭据窃取与通信劫持，并具备 `REQUEST_DELETE_PACKAGES` 卸载对抗能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段新增界面话术。

---

### 真实样本静态逆向与代码对抗特征

* **ZIP 伪加密与目录路径欺骗**：
  * 本地二进制核验确认，该 APK（`5,052,990` 字节，441 个条目，无原生 `.so`）对 `AndroidManifest.xml`（`36,624` 字节）及 `classes.dex`（`60,928` 字节）、`classes2.dex`（`1,077,244` 字节）、`classes3.dex`（`1,029,416` 字节）、`classes4.dex`（`1,105,968` 字节）、`classes5.dex`（`1,038,308` 字节）均设置了 ZIP 通用标志位 `bit 0 = 1`（伪加密），致使标准 `zipfile` 与部分静态分析工具报加密错误而无法直接解析。
  * 同时包内存在大量以 `AndroidManifest.xml/HA.xml`、`resources.arsc/qK.xml`、`classes.dex/gT.xml` 命名的干扰条目，与真实根文件形成路径混淆。
* **绕过伪加密后的 Manifest 实证锚点**：
  * 真实 `AndroidManifest.xml`（AXML 魔数 `03 00 08 00`）明文包含包名 `com.xcytrjoux.cqhfynogu`、10 个伪装 `activity-alias`（`.Chrome`、`.Contacts`、`.Facebook`、`.Gmail`、`.Instagram`、`.Play`、`.Telegram`、`.TikTok`、`.Whatsapp`、`.Youtube`）及服务类 `com.mutuyapisomika.fapaxo.boredecifuxuda.zarito`、`com.mutuyapisomika.fapaxo.pizazizomo.dane`。
  * 证书文件 `META-INF/ANDROIDD.RSA` 仅见标准 AOSP 调试签名主体 `Android Debug`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无新增外部网页报告（本篇为基于本地实测样本静态逆向与二进制取证的单包独立档案；关联母事件：[Hook v3 安卓木马假冒 Google Pay 与 NFC 及勒索覆盖层诱导输 PIN 卡密案](%5B事件%5D%20Hook%20v3安卓木马假冒Google%20Pay与NFC及勒索覆盖层诱导输PIN卡密.md)）。
* **真实下载样本**：
  * SHA-256：`9ba6ece1a921ccf5dd5a13e4fcbf4fa64601d3503a5995ea30f6826eff94afa1`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hook_9ba6ece1a921ccf5.apk`（加密原始包：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Hook_9ba6ece1a921_9ba6ece1a921ccf5dd5a13e4fcbf4fa64601d3503a5995ea30f6826eff94afa1.zip`）
