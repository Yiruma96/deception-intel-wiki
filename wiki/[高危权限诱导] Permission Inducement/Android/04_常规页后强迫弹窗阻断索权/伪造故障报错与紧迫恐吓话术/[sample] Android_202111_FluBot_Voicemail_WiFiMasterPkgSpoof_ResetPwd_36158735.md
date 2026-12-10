# [sample] Android 2021-11 FluBot 语音留言诱饵 Voicemail（无障碍与通知监听短信蠕虫实样）

* **攻击类型**：高危权限诱导 · 假冒语音留言短信钓鱼（Smishing）诱骗侧载与 Android 无障碍/通知监听短信蠕虫
* **活跃时间与地区**：2021-11-26 捕获 · 面向欧美用户分发
* **涉事软件与样本**：
  * **伪装应用名**：`Voicemail`
  * **恶意家族**：`FluBot`（`FluBot-SmsWorm`）
  * **原始样本文件名 / 大小**：`Voicemail52.apk` / `5,259,300` bytes
  * **早先元数据标注与磁盘核验说明**：早先元数据字段曾标注包名为 `com.snda.wifilocating`（国内“WiFi 万能钥匙”官方包名）、AOSP 测试钥签名（`android@android.com`）及 `device_admin_reset_pwd` / `dynamic_dex_loader` / `keyguard_pin_check`；经本地 APK 磁盘实测核验，实际签名证书为 `META-INF/APKEASYT.RSA`（APK Easy Tool 重打包签名），APK 为单 `classes.dex` 无壳结构且包名冒用与改密原语未获磁盘实测字段证实
  * **磁盘实测高危权限**：`BIND_ACCESSIBILITY_SERVICE`、`BIND_NOTIFICATION_LISTENER_SERVICE`、`QUERY_ALL_PACKAGES`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SMS`（元数据统计共 16 项权限，`targetSdk=28`、`minSdk=24`）
  * **SHA-256**：`36158735c5442bb6a2f5432226403905551f360d7ce99fa51e9d2b54b7cd02e7`
  * **本地归档路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/FluBot-SmsWorm_36158735c544_36158735c5442bb6a2f5432226403905551f360d7ce99fa51e9d2b54b7cd02e7.zip`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/FluBot-SmsWorm_36158735c5442bb6.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：语音留言短信钓鱼引流

* **行为序列与强迫交互**：
  1. 攻击者面向欧美手机用户发送冒充语音留言通知的钓鱼短信，谎称收件人有一条新的语音留言待查收，并在短信中附带恶意安装包下载链接。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 短信钓鱼以“您有一条新语音留言”为由诱导收件人点击链接下载语音留言应用。

#### 阶段 2：诱导侧载安装 `Voicemail52.apk`

* **行为序列与强迫交互**：
  1. 用户点击短信链接后被引导侧载并安装伪装为 `Voicemail` 的安装包 `Voicemail52.apk`（5.26 MB）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：端内强迫交互与无障碍服务诱导授权

* **行为序列与强迫交互**：
  1. 启动 `Voicemail` 后，应用在灰色背景界面上弹出白色强制提示对话框（`Action Required ( 1/2 )`），将“完成安装”与开启无障碍服务强行绑定。
  2. 对话框给出分步操作路径，指导用户点击 `OK` 跳转系统设置页面，在列表中寻找或进入「已下载/已安装的服务」（`Downloaded / Installed services`）并开启 `Voicemail` 无障碍服务；进入设置页后还会在顶部压栈叠加跨窗通知提示并阻断返回，获权后进一步寻求后台常驻。
* **真实诱骗原话 / 界面文案**：

> **【本样本实机运行弹窗原文（Voicemail）】**
> * Title: `"Action Required ( 1/2 )"`（需要操作 ( 1/2 )）
> * Body: `"To install you must turn on the accessibility service for \"Voicemail\"."`（要完成安装，您必须为“Voicemail”开启无障碍服务。）
> * Body: `"Click \"OK\" to go to the settings and then scroll until you find \"Voicemail\" and click to turn on the accessibility service."`（点击“OK”前往设置，向下滚动直到找到“Voicemail”并点击开启无障碍服务。）
> * Body: `"If you do not find it click on \"Downloaded / Installed services\" and then click on \"Voicemail\"."`（如果未找到，请点击“Downloaded / Installed services”，然后点击“Voicemail”。）
> * Button: `"OK"`

![阶段 3 实景（本机实拍）：FluBot 实样 Voicemail 运行期弹出 Action Required (1/2) 强迫开启无障碍服务对话框](../../../../assets/samples/android/36158735c544_emu_step1.png)

![阶段 3 实景（参考实景 · 同行为序列机制参照）：系统无障碍列表页顶部叠加跨窗通知提示与后台常驻权限请求对照画面（非本样本自身界面，展示 Install-app / media player 设置页顶部 Update / Attention required 通知卡及后台运行弹窗）](../../../../assets/samples/android/d079d95e295d_emu_step2.png)

#### 阶段 4：通讯录窃取、蠕虫短信扩散与金融凭据窃密

* **行为序列与强迫交互**：
  1. 获得无障碍服务、通知监听服务及全套短信读写收发权限（`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SMS`）与全量包查询权限（`QUERY_ALL_PACKAGES`）后，样本自动读取设备通讯录并向联系人批量群发带毒钓鱼短信，实现蠕虫式扩散。
  2. 同时在恶意行为链中针对手机银行与加密钱包应用实施界面监视与凭据窃密，并借助通知监听与短信拦截隐藏敏感动态验证信息。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **包体与签名实测结构**：
  * APK 共含 723 条目，仅包含单个未加壳 `classes.dex`，无 `.so` 原生库，`packer_hits` 为空。
  * 本地磁盘实测签名证书文件为 `META-INF/APKEASYT.RSA`（APK Easy Tool 重打包签名特征）；注：早先元数据曾记录 AOSP 测试密钥主体（`Email Address: android@android.com, Common Name: Android, Organization: Android`，SHA-256：`A4 0D A8 0A 59 D1 70 CA A9 50 CF 15 C1 8C 45 4D 47 A3 9B 26 98 9D 8B 64 0E CD 74 5B A7 1B F5 DC`）及 `dynamic_dex_loader` 标签，但磁盘实测确认为单 DEX 无壳结构且签名为 `APKEASYT.RSA`。
* **Manifest 权限与核心组件**：
  * 组件配置：`Accessibility=1`、`NotificationListener=1`、`DeviceAdmin=0`、`VpnService=0`、`HCE_NFC=0`、`Launchers=1`。
  * 磁盘实测权限命中：`BIND_ACCESSIBILITY_SERVICE`、`BIND_NOTIFICATION_LISTENER_SERVICE`、`QUERY_ALL_PACKAGES`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SMS`。
* **DEX 与内嵌资产特征**：
  * DEX 无障碍节点能力命中 `AccessibilityNodeInfo`；早先静态特征摘要另标注 `webview_js_interface`、`keyguard_pin_check`、`device_admin_reset_pwd`。
  * 包内 `html_assets` 仅包含 Flutter `InAppWebView` 与 `Appboy` 组件资源，未发现独立银行覆盖层 HTML 页面。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原存档未关联外部网页报告 URL（本档案依据本地捕获实样静态逆向与模拟器实拍取证整理）。
* **真实下载样本**：
  * MalwareBazaar 来源池（`live_malwarebazaar`，情报标签：`apk, FluBot, signed`）｜SHA-256：`36158735c5442bb6a2f5432226403905551f360d7ce99fa51e9d2b54b7cd02e7`
  * 本地样本总库原始归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/FluBot-SmsWorm_36158735c544_36158735c5442bb6a2f5432226403905551f360d7ce99fa51e9d2b54b7cd02e7.zip`
  * 本地样本总库解包载荷：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/FluBot-SmsWorm_36158735c5442bb6.apk`
  * 本地语料库索引：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\36158735c5442bb6\36158735c5442bb6a2f5432226403905551f360d7ce99fa51e9d2b54b7cd02e7.apk`
