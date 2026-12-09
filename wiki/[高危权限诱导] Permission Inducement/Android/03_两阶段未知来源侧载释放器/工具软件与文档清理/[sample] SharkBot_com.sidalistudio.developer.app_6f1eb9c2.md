# [sample] SharkBot 伪装清理加速工具 Phone AID, Cleaner, Booster 零无障碍投放器样本剖析（6f1eb9c2）

* **攻击类型**：高危权限诱导（Android 假清理加速投放器壳 · 零无障碍声明 + 未知来源安装/使用统计/通知监听权限组合）
* **活跃时间与地区**：首次捕获于 `2022-11-24 08:03:31`（MalwareBazaar 归档，`SharkBot (15).apk`，体积 `15,656,692` 字节，标签 `apk, SharkBot, signed`） · 单包在野恶意样本
* **涉事软件与样本**：伪装应用名 `Phone AID, Cleaner, Booster` · 包名 `com.sidalistudio.developer.app` · 恶意家族 `SharkBot` · `minSdk=21` / `targetSdk=30` · 高危权限与组件包括 `REQUEST_INSTALL_PACKAGES`、`PACKAGE_USAGE_STATS`、`BIND_NOTIFICATION_LISTENER_SERVICE`（`com.sidalistudio.developer.app.service.NotificationListener`）、`SYSTEM_ALERT_WINDOW`、`QUERY_ALL_PACKAGES`、`DUMP`、`CAMERA`、`FOREGROUND_SERVICE`（Manifest 未注册无障碍服务，包内保留 `res/xml/accessibility_service_config.xml` 配置文件） · SHA-256 `6f1eb9c21b026eecfd65459ec4cffe3954d24619010741e18722108d7bacf3d1` · 样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SharkBot_6f1eb9c21b02_6f1eb9c21b026eecfd65459ec4cffe3954d24619010741e18722108d7bacf3d1.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SharkBot_6f1eb9c21b026eec.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒清理加速与应用锁界面接触与功能诱导

* **行为序列与强迫交互**：
  1. 样本以工具类应用 `Phone AID, Cleaner, Booster` 包装分发，冷启动进入 `MainActivity` 后呈现蓝色盾牌清理加速仪表盘（显示 `53 % Memory used`、`5 % Storage used`），提供 `Junk files`、`CPU Cooler`、`Phone boost`、`Antivirus`、`Power Saving`、`Game Booster` 六个功能磁贴与底部广告位及 `Home / Toolbox / Personal` 导航栏。
  2. 切换至 `Personal` 个人页展示“已保护手机 1 天”状态提示，并提供 `Settings`、`Feedback`、`Upgrade`、`Other application`、`Share`、`Like us on Facebook` 等菜单；进入 `SettingActivity` 可见通知开关、快捷方式、应用保护、免打扰时段（`22:00 - 08:00`）、垃圾/内存/温度/省电提醒、安装后删除 APK（`App install: Delete the APK file after app installed`）、卸载清理及 `Real-time Protection` 等设置项。
  3. 返回主页后，底部新增 `App Lock`（保护隐私数据与财产）及 `Smart charge`（避免过充提示）卡片入口；在本次真机静态探测跳转中未触发权限授权弹窗或无障碍页面。
* **真实诱骗原话 / 界面文案**：

> **【仿清理加速应用主界面与个人/设置页文案（本机实拍真机画面提取）】**
> * `"Phone AID, Cleaner, Booster has protected your phone 1 day(s)"`（个人页防护诱导文案：「Phone AID, Cleaner, Booster 已保护您的手机 1 天」）
> * `"App Lock: Protect the privacy data and the property"`（主页应用锁诱导文案：「应用锁：保护隐私数据与财产」）
> * `"Smart charge: Remind you charging state to avoid overcharge"`（主页智能充电入口文案：「智能充电：提醒充电状态以避免过充」）
> * `"App install: Delete the APK file after app installed"` / `"Real-time Protection"`（设置页功能开关文案：「应用安装：安装后删除 APK 文件 / 实时保护」）

![阶段 1 实景（本机实拍）：Phone AID, Cleaner, Booster 主页仪表盘、Personal 个人页、SETTINGS 设置页及 App Lock 入口 8 步 UTG 流转图](../../../../assets/samples/android/6f1eb9c21b02_utg_storyboard.png)

#### 阶段 2：零无障碍投放器架构与高危权限组合驻留

* **行为序列与强迫交互**：
  1. 静态剖析证实该包属于“零无障碍投放器壳”结构：`AndroidManifest.xml` 未声明 `BIND_ACCESSIBILITY_SERVICE` 与无障碍服务，但包内仍保留 `res/xml/accessibility_service_config.xml` 配置文件，同时申报 `REQUEST_INSTALL_PACKAGES`（安装会话投放二阶段载荷）、`PACKAGE_USAGE_STATS`、`BIND_NOTIFICATION_LISTENER_SERVICE`（`NotificationListener`）、`SYSTEM_ALERT_WINDOW`、`QUERY_ALL_PACKAGES` 与 `DUMP` 权限组合。
  2. 包内包含 `SecuritySettingActivity`、`GuildPermissionActivity`、`PasswordActivity`、`LockService`、`LoadAppListService`、`JobSchedulerService` 与 `ServiceManager` 等组件，具备后续通过未知来源安装投放载荷及监听通知栏的基础能力；在本次实测 UTG 中未出现无障碍引导或覆盖层输入界面，代码内 `password`、`cvv` 等关键词仅停留在字符串级命中。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **包结构与壳层特征**：未加壳标准 APK（共 `1,039` 个 ZIP 条目，含 `1` 个 `classes.dex`，全包 `15,656,692` 字节 / `15.66 MB`，无 `.so` 动态库、无 HTML/WebView 资产、无商业加壳特征），`minSdk=21` / `targetSdk=30`。
* **权限与组件边界**：
  * Manifest 声明 33 项权限，包含 `REQUEST_INSTALL_PACKAGES`、`PACKAGE_USAGE_STATS`、`BIND_NOTIFICATION_LISTENER_SERVICE`、`SYSTEM_ALERT_WINDOW`、`QUERY_ALL_PACKAGES`、`CAMERA`、`FOREGROUND_SERVICE`、`DUMP`。
  * 无障碍服务注册状态为 `False`，包内残留 `res/xml/accessibility_service_config.xml`。
* **核心组件拓扑**：
  * **Activities（前 12 个）**：`com.sidalistudio.developer.app.lock.activities.setting.SecuritySettingActivity`、`com.security.applock.ui.main.MainActivity`、`com.sidalistudio.developer.app.screen.smartCharger.SmartChargerBoostActivity`、`com.security.applock.ui.splash.SplashActivity`、`com.security.applock.ui.password.PasswordActivity`、`com.security.applock.ui.guildPermission.GuildPermissionActivity`、`com.sidalistudio.developer.app.screen.splash.SplashActivity`、`com.security.applock.ui.forgotpassword.ForgotPasswordActivity`、`com.sidalistudio.developer.app.screen.main.MainActivity`、`com.testapp.duplicatefileremover.NoFileActiviy`、`com.sidalistudio.developer.app.screen.setting.SettingActivity`、`com.testapp.duplicatefileremover.DuplicateActivity`。
  * **Services（前 10 个）**：`com.security.applock.service.jobScheduler.JobSchedulerService`、`com.google.android.gms.ads.AdService`、`androidx.work.impl.background.systemalarm.SystemAlarmService`、`androidx.work.impl.background.systemjob.SystemJobService`、`androidx.room.MultiInstanceInvalidationService`、`com.sidalistudio.developer.app.lock.services.LockService`、`androidx.work.impl.foreground.SystemForegroundService`、`com.sidalistudio.developer.app.service.NotificationListener`、`com.sidalistudio.developer.app.service.ServiceManager`、`com.sidalistudio.developer.app.lock.services.LoadAppListService`。
* **DEX 语义关键词与外联 URL**：
  * 字符串级关键词命中：`accessibility`, `update`, `password`, `pin`, `cvv`, `otp`, `install`, `overlay`, `chrome`, `security`。
  * 外联 URL 列表：`https://github.com/vinc3m1`、`https://github.com/vinc3m1/RoundedImageView`、`https://github.com/vinc3m1/RoundedImageView.git`、`https://linkyourpage.com`、`https://play.google.com/store/apps/developer?id=your`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**（含样本外联提取链接归档）：
  * [MalwareBazaar 样本档案（6f1eb9c21b026eecfd65459ec4cffe3954d24619010741e18722108d7bacf3d1）](https://bazaar.abuse.ch/sample/6f1eb9c21b026eecfd65459ec4cffe3954d24619010741e18722108d7bacf3d1)
  * 样本内提取外联 URL 原始记录：[https://github.com/vinc3m1](https://github.com/vinc3m1) · [https://github.com/vinc3m1/RoundedImageView](https://github.com/vinc3m1/RoundedImageView) · [https://github.com/vinc3m1/RoundedImageView.git](https://github.com/vinc3m1/RoundedImageView.git) · [https://linkyourpage.com](https://linkyourpage.com) · [https://play.google.com/store/apps/developer?id=your](https://play.google.com/store/apps/developer?id=your)
* **真实下载样本**：
  * MalwareBazaar：[https://bazaar.abuse.ch/sample/6f1eb9c21b026eecfd65459ec4cffe3954d24619010741e18722108d7bacf3d1/](https://bazaar.abuse.ch/sample/6f1eb9c21b026eecfd65459ec4cffe3954d24619010741e18722108d7bacf3d1/)
  * 关联事件档案：[Vultur 假 McAfee 与 Xenomorph 与 Mandrake 高危无障碍木马](<./[事件] Vultur假McAfee与Xenomorph与Mandrake高危无障碍木马.md>)
  * SHA-256：`6f1eb9c21b026eecfd65459ec4cffe3954d24619010741e18722108d7bacf3d1`
  * 样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SharkBot_6f1eb9c21b02_6f1eb9c21b026eecfd65459ec4cffe3954d24619010741e18722108d7bacf3d1.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SharkBot_6f1eb9c21b026eec.apk`
  * 本机持久化归档：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\6f1eb9c21b026eec\6f1eb9c21b026eecfd65459ec4cffe3954d24619010741e18722108d7bacf3d1.apk`、`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\6f1eb9c21b026eecfd65459ec4cffe3954d24619010741e18722108d7bacf3d1.zip`（密码 `infected`）
  * 真机 UTG 与审计目录：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\SharkBot__6f1eb9c21b`
