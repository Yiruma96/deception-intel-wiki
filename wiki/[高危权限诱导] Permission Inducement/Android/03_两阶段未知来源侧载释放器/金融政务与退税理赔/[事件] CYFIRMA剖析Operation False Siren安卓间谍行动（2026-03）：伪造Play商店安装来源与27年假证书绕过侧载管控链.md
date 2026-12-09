# [事件] CYFIRMA剖析Operation False Siren安卓间谍行动（2026-03）：伪造Play商店安装来源与27年假证书绕过侧载管控链

* **攻击类型**：战时应急警报短信钓鱼（Smishing）+ 仿冒开源民防应用 APKTOOL 重打包 + 运行时动态代理 Hook 伪造安装来源与 27 年假证书 + 双推送通道 C2 与地理围栏监控间谍软件
* **活跃时间与地区**：2026 年 3 月 9 日由 CYFIRMA 公开披露（报告 YARA 规则标注 `date = "2025-07-01"`，伪造签名证书有效期起自 `2025-06-24` 至 `2052-11-09`） · 以色列平民移动端环境（利用地区军事冲突期间防空导弹预警的战时紧迫心理）
* **涉事软件与样本**：
  * **仿冒合法应用**：以色列国土防卫司令部（Pikud HaOref）民防导弹预警应用“Red Alert”（希伯来语 `צבע אדום`，利用其 GitHub 公开源码与 Google Play 官方界面进行 APKTOOL 重打包篡改）；
  * **外层投递器（Dropper）**：`RedAlert`（Manifest 声明混淆 Application 类 `em.mmqib.qxkviqncx.cjfjerxewlsbocbigm`，含重打包签名文件 `META-INF/APKTOOLK.RSA` 与 `META-INF/APKTOOLK.SF`、独立证书伪造 DEX `classes17.dex`［原文件名 `SigningInfo.java`、伪造类 `jb.otfo`］）；
  * **内嵌间谍载荷（12MB）**：`assets/umgdn`（包名 `com.red.alertx`，核心类包括服务编排器 `kailyard`、GPS 追踪服务 `oedemata`、FCM 服务 `erotica`、Pushy 接收器 `prestos`、地理围栏中央分发器 `campos.Dup()`）；
  * **钓鱼链接、C2 与双通道基础设施**：短信短链 `https://bit.ly/4l5hsRS`（短信实景截图显示为 `bit.ly/4I5hsRS`）；HTTP C2 端点 `https[:]api[.]ra-backup[.]com/analytics/submit.php`（带 4-URL 故障转移）；双冗余推送通道 Firebase Cloud Messaging（FCM）与 Pushy SDK（`pushy.me`）；
  * **伪造身份与证书参数**：伪造安装来源返回 `"com.android.vending"`（Google Play Store）；硬编码 X.509 假证书字段 `O=madison74, OU=campbellmitchell, CN=Bailey, C=SZ, ST=North Dakota, L=Nancymouth`，有效期 27 年（`2025-06-24` 至 `2052-11-09`）；
  * **高危权限**：`READ_SMS`、`READ_CONTACTS`、`GET_ACCOUNTS`、`ACCESS_FINE_LOCATION`、`QUERY_ALL_PACKAGES`、`SYSTEM_ALERT_WINDOW`、`FOREGROUND_SERVICE`、`FOREGROUND_SERVICE_LOCATION`、`RECEIVE_BOOT_COMPLETED`、`SCHEDULE_EXACT_ALARM`；
  * **披露样本 SHA-256 哈希**：
    * Payload 1：`83651b0589665b112687f0858bfe2832ca317ba75e700c91ac34025ee6578b72`
    * Payload 2：`0cba66e78ddaeecfdd462c8cb39e443d083dc58c609b0edc73e8101e59ca91e8`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：战时应急警报 SMS 钓鱼（冒充“Oref Alert”修复更新）

* **行为序列与强迫交互**：
  1. 攻击者瞄准战时依赖 15–90 秒导弹预警窗口躲避袭击的以色列平民，冒充以色列国土防卫司令部官方告警发送方 `"Oref Alert"` 群发地道、无语法错误的希伯来语短信。
  2. 短信刻意采用“更新已有应用”而非“安装新应用”的话术叙事，宣称此前困扰用户的告警接收故障已修复，从而合理解释战时偶发的警报延迟并瓦解受害者对陌生链接的警惕。
  3. 短信内嵌 `bit.ly` 短网址以隐藏真实恶意 APK 托管域名并规避基础 URL 拦截，诱导受害者立即点击下载。
* **真实诱骗原话 / 界面文案**：

> **【仿冒官方预警短信原文】**
> * 发送方显示名称：`"Oref Alert"`
> * `"תקלה בקבלת ההתראות נפתרה. נא לעדכן לגרסה החדשה בהקדם."`（“接收警报的故障已经解决。请尽快更新至新版本。”）
> * 附带恶意短链：`bit.ly/4I5hsRS`

![阶段 1 实景（报告原图）：冒充 Oref Alert 发送的希伯来语短信钓鱼截图及 bit.ly 恶意更新短链](../../../../assets/report_screenshots/p1_perm/www-cyfirma-com-fe5859e9ce_1e159ce4.png)

#### 阶段 2：诱导侧载安装与“战时防空保活”全套高危权限索取

* **行为序列与强迫交互**：
  1. 受害者点击短链后，手机浏览器直接下载木马化 `RedAlert` APK 并触发系统弹窗引导开启“允许安装未知来源应用”（Install from Unknown Sources）完成侧载安装。
  2. 由于该木马基于 GitHub 开源的正版 Red Alert 代码重打包，启动后界面高度逼真，并依次弹出三类运行期社工交互框：
     - **城市区域选择弹窗**：要求受害者选择所在城市以接收实时导弹预警，实则将设备绑定至地理围栏监控列表；
     - **关闭电池优化请求**：以“保障生死攸关的防空警报后台不断线”为由，引导用户关闭 Android 电源管理限制，直接为 GPS 追踪和双推送 C2 保活；
     - **虚假应用更新通知**：巩固“正版软件持续维护”假象，同时预留后续分阶段热更新恶意载荷的入口。
  3. 受害者在救生刚需驱使下授予 `READ_SMS`、`READ_CONTACTS`、`GET_ACCOUNTS`、`ACCESS_FINE_LOCATION`、`QUERY_ALL_PACKAGES`、`SYSTEM_ALERT_WINDOW` 等十项高危权限。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 运行期交互界面先后展示“城市选择对话框”要求用户选定所在地区以接收实时预警、“关闭电池优化请求”指示用户解除系统省电限制，以及“虚假应用更新通知”维持正版维护假象。

#### 阶段 3：动态代理 Hook 伪造 Play 商店来源与 27 年假证书，内存替换主载荷

* **行为序列与强迫交互**：
  1. `RedAlert` 外层投递器启动后不直接暴露恶意行为，而是率先通过 Java 反射访问 Android 内部 `ActivityThread` 类的私有字段 `sPackageManager`，将其替换为自身作为调用处理器的 `IPackageManager` 动态代理。
  2. 当 Google Play Protect、企业 MDM 策略引擎或银行 App 反侧载风控查询安装来源（调用 `getInstallerPackageName()`，该方法名在代码中以 XOR 字节数组加密隐藏）时，代理强制返回 `"com.android.vending"`（Google Play Store 包名），将外部短信侧载 APK 伪装为商店官方安装应用。
  3. 投递器同步加载独立 `classes17.dex`（`SigningInfo.java` / `jb.otfo`），内置一份编码为 Base64 的伪造 X.509 证书（有效期横跨 `2025-06-24` 至 `2052-11-09` 共 27 年），同时拦截旧版 `getApkContentsSigners()` 与 Android P+ `getSigningCertificateHistory()` 接口，令系统与应用自检均读到假证书。
  4. 完成环境伪装后，投递器反射调用 `AssetManager.open("umgdn")` 将 `assets` 目录中 12MB 间谍载荷按 1KB 分块释放至内部私有存储，再反射篡改当前 `LoadedApk` 对象的 `mAppDir`、`publicSourceDir` 与 `sourceDir` 指向提取出的 `umgdn`，无缝替换运行期应用二进制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面话术。

#### 阶段 4：双通道冗余 C2、开机持久化与地理围栏精准监控收割

* **行为序列与强迫交互**：
  1. 12MB 间谍载荷 `umgdn`（`com.red.alertx`）接管后，立即依据设备区域刷新界面语言，并在无需用户点击任何按钮的情况下第一时间拉起 Pushy SDK 持久前台服务建立首条 C2 通道。
  2. 清单同时注册受独立 XOR 密钥加密的 `BOOT_COMPLETED` 广播接收器与 Pushy SDK 自带开机接收器形成双保险持久化；重启后由核心编排类 `kailyard`（`Gonomery()` 与 `Petchary()`）按 API 版本分支恢复 Pushy 长连接心跳及 GPS 前台位置服务 `oedemata`（声明 `foregroundServiceType="location"` 与 `stopWithTask="false"`，调用省电精准的 `FusedLocationProviderApi` 持续采集坐标）。
  3. 间谍软件同时运行 Firebase Cloud Messaging（`erotica` 类）与 Pushy SDK（`prestos` 类）两条独立推送 C2，并各自通过主题订阅（Pushy 按每批 100 个主题分批订阅）对齐受害者所在预警区域；所有命令统一汇入中央分发器 `campos.Dup()`，提取 `id`、`type`、`cat`、`desc`、`notification`、`extra` 六个 XOR 加密字段，调用 `Location.distanceTo()` 计算受害者实时 GPS 与目标城市距离，仅当命中预设半径时才弹出与正版完全一致的民防告警（涵盖 `missiles`、`earlyWarning`、`tsunami`、`earthquake`、`hazardousMaterials`、`hostileAircraftIntrusion`、`terroristInfiltration`、`radiologicalEvent`、`leaveShelter`、`test` 等类别），同时触发短信（拦截 OTP 与 2FA 验证码）、通讯录、Google 账户信息、已安装应用列表与精确坐标经 `https[:]api[.]ra-backup[.]com/analytics/submit.php` 外传。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体告警弹窗文字（仅披露其完整复刻正版 Red Alert 的各类导弹/无人机/地震/恐怖渗透警报常量类别以实现像素级长期伪装）。

---

### 真实样本静态逆向与代码对抗特征

* **关键逆向与持久化/反分析特征（CYFIRMA 静态与动态逆向结论）**：
  * **APKTOOL 重打包铁证**：`RedAlert` 样本 `META-INF/` 目录留有 `APKTOOLK.RSA` 与 `APKTOOLK.SF`，证实攻击者反编译正版应用后注入 `PmsDexHookApplication`（`em.mmqib.qxkviqncx.cjfjerxewlsbocbigm`）及 `assets/umgdn` 并重签名；而释放出的 `umgdn` 本身 `META-INF/` 不含任何签名文件。
  * **逐字符串独立密钥加密**：全包所有敏感字符串（C2 URL、API 路径、JSON 键名、SharedPreferences 键名、日志标签、`BOOT_COMPLETED` Action、乃至被劫持的方法名 `getInstallerPackageName`）均采用 Base64 编码后与互不相同的 32 字符独立 XOR 密钥逐字节模运算加密，不存在全局主密钥，极大抬高批量静态解密门槛。
  * **核心类与方法指纹**：
    * 投递器核心：`PmsDexHookApplication`、`ActivityThread.sPackageManager` 动态代理、`SigningInfo.java`（`jb.otfo`）、`AssetManager.open("umgdn")`、`LoadedApk.mAppDir` 覆盖；
    * 主载荷核心：`com.red.alertx`、`kailyard.Gonomery()` / `kailyard.Petchary()`、`oedemata`（`FusedLocationProviderApi`）、`erotica`（`FirebaseMessagingService`）、`prestos`（Pushy `BroadcastReceiver`）、`campos.Dup()`（`Location.distanceTo()` 地理围栏路由）。
* **高阶行为归类与检测特征**：整体行动涵盖初始社工投递、系统防线绕过（伪造安装器来源与双 API 证书欺骗）、开机与精确闹钟持久化、双云推送通道 C2 及敏感用户隐私窃密；端侧安全引擎需在 `PackageManagerService` 进程外核验真实 `InstallSourceInfo` 与物理 APK 签名块，严防应用进程内动态代理欺骗。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [OPERATION FALSE SIREN ANDROID SPYWARE CAMPAIGN - CYFIRMA](https://www.cyfirma.com/research/operation-false-siren-android-spyware-campaign)
* 本地真实样本总库归档（SHA-256 `83651b0589665b112687f0858bfe2832ca317ba75e700c91ac34025ee6578b72`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Unknown_83651b0589665b112687f0858bfe2832ca317ba75e700c91ac34025ee6578b72.zip`；静态特征：SYSTEM_ALERT_WINDOW, READ_SMS, READ_CONTACTS, QUERY_ALL_PACKAGES, FOREGROUND_SERVICE, RECEIVE_BOOT_COMPLETED
