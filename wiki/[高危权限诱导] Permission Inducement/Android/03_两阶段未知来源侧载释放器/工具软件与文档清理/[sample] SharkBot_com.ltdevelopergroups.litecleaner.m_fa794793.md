# [sample] SharkBot 伪装清理应用「LiteCleaner M」一阶段投放器与多模块嵌套样本剖析（fa794793）

* **攻击类型**：Android 高危权限诱导 · 假清理应用一阶段投放器（Manifest 零无障碍声明）+ 通知监听与未知来源安装释放载荷（SharkBot）
* **活跃时间与地区**：2022-11-24 08:03:39 首次捕获（MalwareBazaar）· 面向英文 Android 用户群 · 单包实样独立剖析（原始文件名 `SharkBot (16).apk`，体积 `15,635,970` 字节，共 `1,036` 个条目，单 `classes.dex`，无加壳、无 `.so`/HTML 资产）
* **涉事软件与样本**：伪装应用名 `LiteCleaner M` · 包名 `com.ltdevelopergroups.litecleaner.m`（`minSdk=21` / `targetSdk=30`，与 `72512e7d`、`218c6e23` 为同包名多版本换壳变体） · 签名证书 `META-INF/BNDLTOOL.RSA` · 恶意家族 SharkBot · 核心服务组件 `com.ltdevelopergroups.litecleaner.m.service.NotificationListener`、`ServiceManager`、`LoadAppListService`、`LockService`、`com.security.applock.service.AntiTheftService`、`JobSchedulerService` · 高危权限（Manifest 共 `33` 项，不含 `BIND_ACCESSIBILITY_SERVICE`）含 `BIND_NOTIFICATION_LISTENER_SERVICE`、`REQUEST_INSTALL_PACKAGES`、`QUERY_ALL_PACKAGES`、`PACKAGE_USAGE_STATS`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`、`CAMERA`、`FOREGROUND_SERVICE`、`DUMP` · 包内提取外联 URL `https://github.com/vinc3m1`、`https://github.com/vinc3m1/RoundedImageView`、`https://github.com/vinc3m1/RoundedImageView.git`、`https://linkyourpage.com`、`https://play.google.com/store/apps/developer?id=your` · SHA-256 `fa7947933a3561b7174f1d94472dcf8633a03749c14342ce65dafe94db361140` · 本地样本总库 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SharkBot_fa7947933a35_fa7947933a3561b7174f1d94472dcf8633a03749c14342ce65dafe94db361140.zip` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SharkBot_fa7947933a3561b7.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：系统清理工具外壳伪装与主页交互展示

* **行为序列与强迫交互**：
  1. 样本以系统清理工具 `LiteCleaner M`（`com.ltdevelopergroups.litecleaner.m`）作为 SharkBot 一阶段投放器外壳分发，使用 `META-INF/BNDLTOOL.RSA` 签名（Bundletool 打包签名特征），未嵌入 Flutter `libapp.so`、UniApp 或内置 WebView 资产。
  2. 真机运行进入 `MainActivity` 后，应用在蓝色渐变盾牌主页展示内存占用 `56%`、存储占用 `6%`，下方排列 `Junk files`、`CPU Cooler`、`Phone boost`、`Antivirus`、`Power Saving`、`Game Booster` 功能按钮，并在 `Personal` 页展示 `"LiteCleaner M has protected your phone 1 day(s)"` 横幅及设置、反馈、升级、分享等常规菜单，树立专业清理应用假象。
* **真实诱骗原话 / 界面文案**：

> **【主界面与个人页伪装展示文案】**
> * `"HOME"` / `"Memory used"` / `"Storage used"`（“主页” / “已用内存” / “已用存储”）
> * `"Junk files"` / `"CPU Cooler"` / `"Phone boost"` / `"Antivirus"` / `"Power Saving"` / `"Game Booster"`（“垃圾文件” / “CPU 降温” / “手机加速” / “杀毒” / “省电” / “游戏加速”）
> * `"LiteCleaner M has protected your phone 1 day(s)"`（“LiteCleaner M 已保护您的手机 1 天”）

![阶段 1 实景 1（本样本实采）：LiteCleaner M 主界面实拍，展示 56% 内存占用、6% 存储占用及六项清理杀毒功能按钮](../../../../assets/samples/android/fa7947933a35_emu_step1.png)

![阶段 1 实景 2（本样本实采）：LiteCleaner M 个人中心页实拍，盾牌图标下方显示已保护手机 1 天，菜单包含 Settings、Feedback、Upgrade、Other application、Share、Like us on Facebook](../../../../assets/samples/android/fa7947933a35_emu_step2.png)

#### 阶段 2：通知监听与高危特权申请（零无障碍清单声明）

* **行为序列与强迫交互**：
  1. `AndroidManifest.xml` 实测共声明 `33` 项权限，刻意不注册 `BIND_ACCESSIBILITY_SERVICE` 或 `AccessibilityService`，而是以 `BIND_NOTIFICATION_LISTENER_SERVICE`（`NotificationListener`）、`PACKAGE_USAGE_STATS`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`、`QUERY_ALL_PACKAGES`、`DUMP` 等高危权限构建通知读取、应用枚举与悬浮窗覆盖基础能力。
  2. 尽管清单未声明无障碍服务，包内仍保留了 `GuildPermissionActivity` 引导页组件以及 `res/xml/accessibility_service_config.xml` 配置文件，且静态字符串命中 `accessibility`、`password`、`pin`、`cvv`、`otp`、`install`、`overlay`、`chrome`、`security` 等金融凭据与权限诱导语义关键词。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段独立弹窗对话原话。

#### 阶段 3：多模块嵌套掩护与未知来源安装释放

* **行为序列与强迫交互**：
  1. 样本在 `AndroidManifest.xml` 中同时嵌套 `com.testapp.duplicatefileremover.*`（重复文件清理模块）与 `com.security.applock.*`（应用锁与防盗服务 `AntiTheftService`、`ForgotPasswordActivity`）以及 `LoadAppListService`、`LockService`、`ServiceManager` 等多层组件，增强功能复杂度以掩盖投放器意图。
  2. 借助 `REQUEST_INSTALL_PACKAGES` 与 `SystemJobService` / `JobSchedulerService` 等后台调度服务，该一阶段投放器在诱导放行未知来源安装后，负责拉起或投递二阶段 SharkBot 载荷完成后续攻击（静态边界止于清单、组件拓扑与明文字符串层，二阶段载荷行为未在本样本静态字节中独立触发）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **包体与同源换壳关系**：APK 共 `1,036` 个条目，含 `1` 个未加壳 `classes.dex`，无 `.so` 或 HTML 资产，体积 `15,635,970` 字节（约 `15.64 MB`）；与 `72512e7d`（`15.6 MB`）及 `218c6e23`（`16.49 MB`）共享同一包名 `com.ltdevelopergroups.litecleaner.m` 与应用名 `LiteCleaner M`，属于同源多版本换壳变体。
* **核心组件拓扑（Activities & Services）**：
  * Activities：`com.ltdevelopergroups.litecleaner.m.screen.main.MainActivity`、`SettingActivity`、`PhoneBoostActivity`、`ResultAcitvity`、`GuildPermissionActivity`、`JunkFileActivity`；并行嵌套 `com.testapp.duplicatefileremover.NoFileActiviy / DuplicateActivity / SettingActivity / MainActivity / ResultActivity` 与 `com.security.applock.ui.forgotpassword.ForgotPasswordActivity`。
  * Services：`com.ltdevelopergroups.litecleaner.m.service.NotificationListener`、`ServiceManager`、`com.ltdevelopergroups.litecleaner.m.lock.services.LoadAppListService`、`LockService`、`com.security.applock.service.AntiTheftService`、`com.security.applock.service.jobScheduler.JobSchedulerService`，以及 `androidx.work` / `androidx.room` 系统调度服务。
* **包内提取外联 URL 与关键词**：外联字符串含第三方开源库引用 `https://github.com/vinc3m1`、`https://github.com/vinc3m1/RoundedImageView`、`https://github.com/vinc3m1/RoundedImageView.git`，以及模板占位 URL `https://linkyourpage.com`、`https://play.google.com/store/apps/developer?id=your`；无疑似 TRC-20 地址。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MalwareBazaar 样本档案（fa7947933a3561b7174f1d94472dcf8633a03749c14342ce65dafe94db361140）](https://bazaar.abuse.ch/sample/fa7947933a3561b7174f1d94472dcf8633a03749c14342ce65dafe94db361140)
  * [包内提取外联 URL：github.com/vinc3m1](https://github.com/vinc3m1)
  * [包内提取外联 URL：RoundedImageView](https://github.com/vinc3m1/RoundedImageView)
  * [包内提取外联 URL：RoundedImageView.git](https://github.com/vinc3m1/RoundedImageView.git)
  * [包内提取外联 URL：linkyourpage.com](https://linkyourpage.com)
  * [包内提取外联 URL：Google Play 开发者模板占位链接](https://play.google.com/store/apps/developer?id=your)
* **真实下载样本**：
  * MalwareBazaar 链接：https://bazaar.abuse.ch/sample/fa7947933a3561b7174f1d94472dcf8633a03749c14342ce65dafe94db361140
  * 完整 SHA-256：`fa7947933a3561b7174f1d94472dcf8633a03749c14342ce65dafe94db361140`
  * 本地 `样本总库_All_Samples` 路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SharkBot_fa7947933a35_fa7947933a3561b7174f1d94472dcf8633a03749c14342ce65dafe94db361140.zip` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SharkBot_fa7947933a3561b7.apk`
