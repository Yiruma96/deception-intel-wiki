# [sample] 2024年9月 Cerberus 挑衅包名 GOOD.BYE.GOOGLE 实样：仿 Android Telegram 与 MT 管理器换皮重打包

* **攻击类型**：Android 银行木马 / 仿冒社交通讯应用诱导高危权限与无障碍服务滥用
* **活跃时间与地区**：2024-09-14 首次在野捕获（MalwareBazaar）；界面为英文社交通讯权限引导，资源表残留面向中文逆向生态的 MT 管理器指纹；具体地区分布、感染量与涉案金额未披露。
* **涉事软件与样本**：
  * **恶意家族**：`Cerberus`
  * **原始交付文件名 / 伪装显示名**：`Android Telegram.apk` / `'Android Telegram'`（ARSC 资源表同时残留历史换皮诱饵名称 `Android Covid`）
  * **包名与目标版本**：`GOOD.BYE.GOOGLE`（挑衅式包名，`targetSdk=22`）
  * **签名证书主题**：泄露的 AOSP 测试密钥（`Email: android@android.com, CN=Android, OU=Android, O=Android, L=Mountain View, ST=California, C=US`）
  * **无障碍组件与高危权限**：无障碍服务组件 `com.android.tester.C1`（缺失静态 `meta-data` XML 配置）；`AndroidManifest.xml` 实测声明 35 项权限（按权限及广播监控项统计总计 51 项），含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_SMS`、`RECEIVE_SMS`、`READ_CALL_LOG`、`PROCESS_OUTGOING_CALLS`、`READ_CONTACTS`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS` 及 4 项 `BROADCAST_PACKAGE_*` 监控；DEX 命中 `dynamic_dex_loader`
  * **文件体积与哈希**：APK 体积 `3,111,333` 字节（内含 1 个未加壳 `classes.dex`，`164,616` 字节）；APK SHA-256：`c19cf001efb893cfb4f3aedb1c4c3771ce8419d3838e1bc399e88a12b583b28c`；加密归档包 SHA-256：`499da99578146aa93cdcdd0e14f5a4f03dfa81d49e4e38a524089dddc2776656`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Cerberus_c19cf001efb893cf.apk`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Cerberus_c19cf001efb8_c19cf001efb893cfb4f3aedb1c4c3771ce8419d3838e1bc399e88a12b583b28c.zip`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒 Telegram 侧载投递与 MT 管理器换皮重打包

* **行为序列与强迫交互**：
  1. 攻击者使用移动端逆向工具 **MT 管理器** 对既有 `Cerberus` 木马进行换皮二次打包，将旧诱饵 `Android Covid` 替换为 `Android Telegram.apk`（保留 `GOOD.BYE.GOOGLE` 包名），并沿用泄露的 AOSP 测试签名证书重签。
  2. 样本通过非官方分发渠道向目标用户投递侧载安装。
* **真实诱骗原话 / 界面文案**：

> **【应用包名及重打包伪装身份】**
> * `"Android Telegram"`（桌面图标与交付文件名，伪装为官方 Telegram 客户端）

#### 阶段 2：端内集中索取 8 类隐私权限与动态二阶段加载

* **行为序列与强迫交互**：
  1. 样本安装启动后，利用 `targetSdk=22` 低版本兼容权限模型与系统集中权限页，以运行 `Android Telegram` 为由一次性列出并默认勾选开启 8 类高敏权限，涵盖相机（`Camera`）、文件与媒体（`Files and media`）、通话记录（`Call logs`）、通讯录（`Contacts`）、麦克风（`Microphone`）、短信（`SMS`）、电话（`Phone`）与定位（`Location`）。
  2. 同时在代码层调用 `dynamic_dex_loader` 动态加载机制在运行期释放或扩展恶意逻辑。
* **真实诱骗原话 / 界面文案**：

> **【真机运行时集中权限授权页文案（英文原文）】**
> * `"Choose what to allow Android Telegram to access"`（页面标题：选择允许 Android Telegram 访问的权限）
> * `"Camera - take pictures and record video"`（相机 - 拍照和录制视频）
> * `"Files and media - access photos, media, and files on your device"`（文件和媒体 - 访问设备上的照片、媒体和文件）
> * `"Call logs - read and write phone call log"`（通话记录 - 读取和写入通话记录）
> * `"Contacts - access your contacts"`（通讯录 - 访问您的联系人）
> * `"Microphone - record audio"`（麦克风 - 录制音频）
> * `"SMS - send and view SMS messages"`（短信 - 发送和查看短信）
> * `"Phone - make and manage phone calls"`（电话 - 拨打和管理通话）
> * `"Location - access this device's location"`（位置信息 - 访问此设备的位置）

![阶段 2 实景（本样本真机/模拟器实拍 · SHA-256 前缀 `c19cf001efb8`）：`Android Telegram` 权限授权确认页面，8 项高敏隐私权限（相机、文件媒体、通话记录、通讯录、麦克风、短信、电话、位置）默认全部开启，底部提供 `Cancel` 与 `Continue` 按钮](../../../../assets/samples/android/c19cf001efb8_emu_step1.png)

#### 阶段 3：诱导开启无障碍服务与设备管理器防卸载锁定

* **行为序列与强迫交互**：
  1. 样本在 `AndroidManifest.xml` 中注册无障碍服务 `com.android.tester.C1`，并故意省略静态 `<meta-data>` XML 配置文件，待服务绑定后在运行期通过代码动态配置无障碍事件与读屏能力，以此规避常规基于静态 XML 的检测。
  2. 随后引导受害者前往系统设置开启无障碍服务，并配合 `BIND_DEVICE_ADMIN`（设备管理器）与 `SYSTEM_ALERT_WINDOW`（悬浮窗）权限实现防卸载锁定和界面覆盖能力。
* **真实诱骗原话 / 界面文案**：本阶段未静态提取到硬编码诱骗弹窗逐字原话（动态配置及后续覆盖逻辑由动态加载代码下发）。

#### 阶段 4：短信拦截、通话监听与包安装全量监控

* **行为序列与强迫交互**：
  1. 获权后，木马全面接管设备短信收发（`READ_SMS`、`RECEIVE_SMS`）、通话记录与呼出电话监听（`READ_CALL_LOG`、`PROCESS_OUTGOING_CALLS`）及设备系统设置修改（`WRITE_SETTINGS`）。
  2. 借助声明的 4 项 `BROADCAST_PACKAGE_*` 安装/卸载广播监控及悬浮窗叠层能力，木马可在后台监测目标金融或社交应用状态，实施银行木马标准的界面覆盖窃密与短信双因素验证码截获。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **MT 管理器换皮重打包实证**：
  * `resources.arsc` 字符串表内检出国产 Android 逆向工具 **MT 管理器** 的典型重复资源键 **`MT_Bin_dup_0x7f0c0020`**。
  * 同一份 ARSC 表内同时残留两个不同时期的诱饵应用名称：`Android Telegram` 与疫情时期旧诱饵 `Android Covid`，直接暴露黑产使用低门槛手机端工具对历史木马进行快速换皮复用的流水线。
* **无障碍 XML 缺失与动态 DEX 装载**：
  * 宿主 APK 含 1 个未加壳 `classes.dex`（`164,616` 字节），DEX 中命中 `dynamic_dex_loader` 原语，并明文包含 `AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`。
  * 无障碍服务组件 `com.android.tester.C1` 在 `AndroidManifest.xml` 中未附带静态 `android.accessibilityservice` `<meta-data>` XML 文件，服务能力改为在 `onServiceConnected` 阶段动态设置，规避依赖静态 XML 解析权限位的扫描规则。
* **挑衅性包名与泄露 AOSP 签名**：
  * 包名直接设置为 `GOOD.BYE.GOOGLE`，目标 SDK 压低至 `targetSdk=22`（Android 5.1）以绕过后续版本的动态权限精细管控；签名证书为广泛泄露的 AOSP 测试公钥（`android@android.com`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：本篇为基于本地落盘实样静态逆向的独立样本档案，无外部独立网页报告。
* **真实下载样本**：
  * MalwareBazaar 在野样本归档（首次捕获：`2024-09-14`），APK SHA-256：`c19cf001efb893cfb4f3aedb1c4c3771ce8419d3838e1bc399e88a12b583b28c`；加密归档 SHA-256：`499da99578146aa93cdcdd0e14f5a4f03dfa81d49e4e38a524089dddc2776656`
  * 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Cerberus_c19cf001efb893cf.apk`
  * 本地加密归档包：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Cerberus_c19cf001efb8_c19cf001efb893cfb4f3aedb1c4c3771ce8419d3838e1bc399e88a12b583b28c.zip`
  * 本地解包副本：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c19cf001efb893cf\c19cf001efb893cfb4f3aedb1c4c3771ce8419d3838e1bc399e88a12b583b28c.apk`
