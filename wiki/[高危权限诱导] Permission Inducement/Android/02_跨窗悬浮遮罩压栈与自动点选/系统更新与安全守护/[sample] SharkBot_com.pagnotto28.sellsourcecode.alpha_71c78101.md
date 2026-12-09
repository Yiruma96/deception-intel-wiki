# [sample] SharkBot 伪装安全清理应用 Alfa Antivirus, Cleaner 诱导存储与无障碍权限样本剖析（71c78101）

* **攻击类型**：高危权限诱导（Android 仿冒杀毒清理工具诱导授权 · 无障碍服务滥用 · 通知监听与悬浮窗覆盖）
* **活跃时间与地区**：首次捕获于 `2022-11-24 09:52:46`（MalwareBazaar 归档） · 样本内提取统计接口指向意大利税号统计域名（`statscodicefiscale.xyz`） · 单包在野恶意样本（`com.pagnotto28.sellsourcecode.alpha-5-apktada.com.apk`，体积 `14,243,578` 字节）
* **涉事软件与样本**：伪装应用名 `Alfa Antivirus, Cleaner` · 包名 `com.pagnotto28.sellsourcecode.alpha` · 恶意家族 `SharkBot` · `minSdk=26` / `targetSdk=30` · 外联统计 URL `http://statscodicefiscale.xyz/stats/` · 高危权限与组件包括 `BIND_ACCESSIBILITY_SERVICE`（服务类 `com.pagnotto28.sellsourcecode.alpha.service.ForceStopAccessibility`，配置 `res/xml/accessibility_service_config.xml`）、`NotificationListener`（`com.pagnotto28.sellsourcecode.alpha.api.NotificationListener`）、`SYSTEM_ALERT_WINDOW`、`REQUEST_INSTALL_PACKAGES`、`QUERY_ALL_PACKAGES`、`PACKAGE_USAGE_STATS`、`WRITE_SETTINGS`、`CAMERA`、`FOREGROUND_SERVICE`（Manifest 声明 32–35 项权限） · SHA-256 `71c78101f7792fe879a082e323fed89c5e4a43132d01d3f79ed02afd8db45497` · 样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SharkBot_71c78101f779_71c78101f7792fe879a082e323fed89c5e4a43132d01d3f79ed02afd8db45497.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SharkBot_71c78101f7792fe8.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒安全清理工具与伪造扫描结果诱导授权

* **行为序列与强迫交互**：
  1. 样本以安全清理应用 `Alfa Antivirus, Cleaner` 名义分发（原始文件名 `com.pagnotto28.sellsourcecode.alpha-5-apktada.com.apk`），冷启动经 `SplashActivity` 进入 `MainActivity`。
  2. 真机实测画面显示，主界面顶部提供清理、加速、降温、应用锁等快捷入口，中央展示蓝色盾牌安全仪表盘并标示内存已用 `41%`、存储已用 `7%`，下方排列 `Junk files`、`CPU Cooler`、`Phone boost`、`Antivirus`、`Power Saving`、`Game Booster` 六个功能磁贴与底部 `Home / Toolbox / Personal` 导航栏。
  3. 用户点击 `Antivirus` 磁贴后，应用弹出内置机器人图标引导框，要求授予设备外部存储访问权限并给出 `Grant Now` 按钮；点击后拉起系统文件媒体授权框 `Allow Alfa Antivirus, Cleaner to access photos and media on your device?`。
  4. 确认 `Allow` 后跳转至 `ResultActivity`（`SECURITY` 页），展示 `89%` 安全扫描动画，并在进度条下方将 `com.google.android.googlequicksearchbox` 等系统组件纳入扫描展示，随后切换为绿盾 `ANTIVIRUS` 结果页，提示所有风险已解决并列出清理、降温、加速、省电操作入口。
* **真实诱骗原话 / 界面文案**：

> **【仿冒清理工具主界面与诱导授权弹窗文案（本机实拍真机画面提取）】**
> * `"Alfa Antivirus, Cleaner"`（应用桌面与标题栏伪装名称：「Alfa 杀毒与清理工具」）
> * `"41% Memory used"` / `"7% Storage used"`（主界面伪造资源占用提示：「内存已使用 41% / 存储已使用 7%」）
> * `"Permission Needed: Grant access to the external storage memory in the device"` / `"Grant Now"`（内置权限引导弹窗：「需要权限：授予访问设备外部存储内存的权限 / 立即授予」）
> * `"Safety Scanning"` / `"com.google.android.googlequicksearchbox"` / `"SAFE! ALL RISKS ARE RESOLVED"`（伪造安全扫描与结果页文案：「安全扫描中 / …… / 安全！所有风险均已解决」）

![阶段 1 实景（本机实拍）：Alfa Antivirus, Cleaner 主界面、存储权限引导框、系统媒体授权框与伪造扫描结果页 8 步 UTG 流转图](../../../../assets/samples/android/71c78101f779_utg_storyboard.png)

#### 阶段 2：多模块权限扩张、跨窗叠加引导与无障碍/通知监听驻留

* **行为序列与强迫交互**：
  1. 除表层清理与查杀壳（含 `SmartChargerBoostActivity`、`PhoneBoostActivity`、应用锁模块 `PasswordActivity` / `GuildPermissionActivity` 及重复文件清理 `DuplicateActivity`）外，Manifest 中注册了无障碍服务 `ForceStopAccessibility`（绑定 `res/xml/accessibility_service_config.xml`）、通知监听服务 `NotificationListener`、应用列表加载服务 `LoadAppListService`、`JobSchedulerService`、`AntiTheftService` 与 `ServiceManager`。
  2. 样本同步声明 `SYSTEM_ALERT_WINDOW`（悬浮窗）、`REQUEST_INSTALL_PACKAGES`（未知来源安装）、`QUERY_ALL_PACKAGES`（读取全量应用列表）、`PACKAGE_USAGE_STATS`（使用情况统计）与 `WRITE_SETTINGS`（修改系统设置），支持在系统设置页上方叠加悬浮通知卡片引导授权、持续驻留并监控前台应用切换。
* **真实诱骗原话 / 界面文案**：

> **【跨窗顶部通知引导文案（同机制实拍系统界面参照提取，画面源为 Install-app 样本 d079d95e295d）】**
> * `"Update"` / `"Attention required"`（悬浮于系统无障碍列表页顶部的催权通知卡片：「更新 / 需要注意」）

![阶段 2 实景（本机实拍机制参照）：同机制样本在系统无障碍设置页上方并发叠加顶部通知卡片（Update / Attention required）与后台运行权限请求框（Let app always run in background?）的真实界面参照](../../../../assets/samples/android/d079d95e295d_emu_step2.png)

#### 阶段 3：后台保活与金融凭据/统计外联准备

* **行为序列与强迫交互**：
  1. 样本依托 `WorkManager`（`SystemAlarmService`、`SystemJobService`、`SystemForegroundService`）与 `JobSchedulerService` 维持后台调度，并结合 `ForceStopAccessibility` 与 `NotificationListener` 监控通知与界面内容。
  2. DEX 字符串层包含与银行覆盖层及凭据窃取相关的语义关键词（`accessibility`、`update`、`password`、`pin`、`cvv`、`otp`、`seed`、`install`、`overlay`、`chrome`、`security`、`verify`、`bank`），并硬编码外联统计 URL `http://statscodicefiscale.xyz/stats/`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **包结构与壳层特征**：未加壳标准 APK（1 个 `classes.dex`，共 `3,152,940` 字节，全包体积 `14,243,578` 字节），`minSdk=26` / `targetSdk=30`，无 Flutter `libapp.so`、UniApp 或内置 WebView/HTML 资产。
* **高敏权限与无障碍声明**：
  * Manifest 声明 32–35 项权限，命中 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`REQUEST_INSTALL_PACKAGES`、`QUERY_ALL_PACKAGES`、`PACKAGE_USAGE_STATS`、`WRITE_SETTINGS`、`CAMERA`、`FOREGROUND_SERVICE`。
  * 无障碍 XML 配置文件：`res/xml/accessibility_service_config.xml`；服务类：`com.pagnotto28.sellsourcecode.alpha.service.ForceStopAccessibility`。
* **核心组件拓扑**：
  * **Activities（前 12 个）**：`com.pagnotto28.sellsourcecode.alpha.screen.smartCharger.SmartChargerBoostActivity`、`com.security.applock.ui.password.PasswordActivity`、`com.security.applock.ui.guildPermission.GuildPermissionActivity`、`com.security.applock.ui.forgotpassword.ForgotPasswordActivity`、`com.pagnotto28.sellsourcecode.alpha.screen.splash.SplashActivity`、`com.testapp.duplicatefileremover.NoFileActiviy`、`com.pagnotto28.sellsourcecode.alpha.screen.main.MainActivity`、`com.testapp.duplicatefileremover.DuplicateActivity`、`com.pagnotto28.sellsourcecode.alpha.screen.setting.SettingActivity`、`com.testapp.duplicatefileremover.SettingActivity`、`com.pagnotto28.sellsourcecode.alpha.screen.phoneboost.PhoneBoostActivity`、`com.testapp.duplicatefileremover.MainActivity`。
  * **Services（前 10 个）**：`androidx.work.impl.background.systemalarm.SystemAlarmService`、`androidx.work.impl.background.systemjob.SystemJobService`、`androidx.room.MultiInstanceInvalidationService`、`com.security.applock.service.jobScheduler.JobSchedulerService`、`androidx.work.impl.foreground.SystemForegroundService`、`com.pagnotto28.sellsourcecode.alpha.service.ForceStopAccessibility`、`com.pagnotto28.sellsourcecode.alpha.api.NotificationListener`、`com.pagnotto28.sellsourcecode.alpha.lock.services.LoadAppListService`、`com.pagnotto28.sellsourcecode.alpha.service.ServiceManager`、`com.security.applock.service.AntiTheftService`。
* **DEX 语义关键词与外联 URL**：
  * 语义关键词：`accessibility`, `update`, `password`, `pin`, `cvv`, `otp`, `seed`, `install`, `overlay`, `chrome`, `security`, `verify`, `bank`。
  * 外联 URL 列表：`http://statscodicefiscale.xyz/stats/`、`https://github.com/ReactiveX/RxJava/wiki/Error-Handling`、`https://github.com/ReactiveX/RxJava/wiki/What`、`https://github.com/vinc3m1`、`https://github.com/vinc3m1/RoundedImageView`、`https://github.com/vinc3m1/RoundedImageView.git`、`https://linkyourpage.com`、`https://play.google.com/store/apps/developer?id=your`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**（含样本外联提取链接归档）：
  * [MalwareBazaar 样本档案（71c78101f7792fe879a082e323fed89c5e4a43132d01d3f79ed02afd8db45497）](https://bazaar.abuse.ch/sample/71c78101f7792fe879a082e323fed89c5e4a43132d01d3f79ed02afd8db45497)
  * 样本内提取外联 URL 原始记录：[http://statscodicefiscale.xyz/stats](http://statscodicefiscale.xyz/stats) · [https://github.com/ReactiveX/RxJava/wiki/Error-Handling](https://github.com/ReactiveX/RxJava/wiki/Error-Handling) · [https://github.com/ReactiveX/RxJava/wiki/What](https://github.com/ReactiveX/RxJava/wiki/What) · [https://github.com/vinc3m1](https://github.com/vinc3m1) · [https://github.com/vinc3m1/RoundedImageView](https://github.com/vinc3m1/RoundedImageView) · [https://github.com/vinc3m1/RoundedImageView.git](https://github.com/vinc3m1/RoundedImageView.git) · [https://linkyourpage.com](https://linkyourpage.com) · [https://play.google.com/store/apps/developer?id=your](https://play.google.com/store/apps/developer?id=your)
* **真实下载样本**：
  * MalwareBazaar：[https://bazaar.abuse.ch/sample/71c78101f7792fe879a082e323fed89c5e4a43132d01d3f79ed02afd8db45497/](https://bazaar.abuse.ch/sample/71c78101f7792fe879a082e323fed89c5e4a43132d01d3f79ed02afd8db45497/)
  * 关联事件档案：[Vultur 假 McAfee 与 Xenomorph 与 Mandrake 高危无障碍木马](<./[事件] Vultur假McAfee与Xenomorph与Mandrake高危无障碍木马.md>)
  * SHA-256：`71c78101f7792fe879a082e323fed89c5e4a43132d01d3f79ed02afd8db45497`
  * 样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SharkBot_71c78101f779_71c78101f7792fe879a082e323fed89c5e4a43132d01d3f79ed02afd8db45497.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SharkBot_71c78101f7792fe8.apk`
  * 本机持久化归档：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\71c78101f7792fe8\71c78101f7792fe879a082e323fed89c5e4a43132d01d3f79ed02afd8db45497.apk`、`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\71c78101f7792fe879a082e323fed89c5e4a43132d01d3f79ed02afd8db45497.zip`（密码 `infected`）
  * 真机 UTG 与审计目录：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\SharkBot__71c78101f7`
