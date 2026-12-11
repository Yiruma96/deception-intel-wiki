# [sample] Android Pipe 冒用系统设置包名与 AOSP 测试密钥加载远端 DEX 实样（SHA-256: 11879714）

* **攻击类型**：高危权限诱导 · 冒用 Android 系统设置包名（`com.android.settings`）与 AOSP 公开测试密钥、通过定时调度从 C2 拉取加密二阶段 DEX 反射执行的插件加载器实样
* **活跃时间与地区**：样本年份 `2019`（源自 `MalRadar_2014_2021` 数据池，关联 Malwarebytes 2019 年 1 月预装恶意代码调研披露）；单个在野样本静态逆向档案未披露具体发案国家/省市、感染量与涉案金额
* **涉事软件与样本**：
  * **伪装应用名与包名**：桌面显示名 `Settings`（入口标签 `@string/settings_label_launcher`）、冒用系统包名 `com.android.settings`（声明 `original-package`、`sharedUserId="android.uid.system"`、`coreApp="true"`，`targetSdkVersion=19`，体积 `7,502,049` 字节）
  * **恶意家族**：`Pipe`
  * **签名证书**：泄露的 AOSP 公开平台测试密钥（原档案记录主体 `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: California`；容器内存在 `META-INF/CERT.RSA`）
  * **硬编码 C2 调度接口**：`http://www.dbdxyp.com/qaz.do`、`http://www.llectmre.com/wsx.do`（经 `StrUtils.deCrypt` 混淆，下发二阶段载荷 `up.dex`）
  * **高危权限与组件**：Manifest 声明 `63` 项系统及高危权限，包括 `MASTER_CLEAR`、`REBOOT`、`FORCE_STOP_PACKAGES`、`CLEAR_APP_USER_DATA`、`INSTALL_AS_USER`、`WRITE_SECURE_SETTINGS`、`BIND_NOTIFICATION_LISTENER_SERVICE`、`BLUETOOTH_PRIVILEGED`、`DISABLE_KEYGUARD`、`INTERACT_ACROSS_USERS_FULL`、`CALL_PHONE`、`PACKAGE_USAGE_STATS`、`READ_CONTACTS`、`WRITE_SETTINGS`
  * **样本 SHA-256**：`11879714f901affc81bcd739056f3854e1aedebebe2a10bdea6aaaf6187ea53a`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Pipe_11879714f901affc.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冒名系统设置伪装冷启动

* **行为序列与强迫交互**：
  1. 恶意 APK 直接冒用 Android 原生系统设置包名 `com.android.settings` 及桌面显示名 `Settings`（标签 `@string/settings_label_launcher`），入口组件为 `com.android.settings.Settings`（声明 `android.intent.action.MAIN / LAUNCHER`）。
  2. 用户点击桌面「Settings」图标或系统拉起 `android.settings.SETTINGS` 时，应用直接呈现基于 AOSP 原生实现修改的普通系统设置界面，包内自身不含任何显眼的恶意弹窗或第三方应用外衣，以系统身份降低用户戒备。
* **真实诱骗原话 / 界面文案**：

> **【包内伪装入口标签与 AOSP 原生设置界面文本】**
> * `"Settings"`（“设置”——`res/values/strings.xml` 中 `settings_label` / `settings_label_launcher`，与真实系统设置同名）
> * `"Accessibility settings"`（“无障碍设置”——`res/values/strings.xml` 键 `accessibility_settings_title`）
> * `"No description provided."`（“未提供说明。”——AOSP 默认无障碍描述串 `accessibility_service_default_description`）
> * `"TalkBack provides spoken feedback to help blind and low-vision users. Do you want to install it for free from Android Market?"`（“TalkBack 为盲人和低视力用户提供语音反馈。是否要从 Android Market 免费安装？”——`accessibility_service_no_apps_message`，属内嵌原生资源）

![阶段 1 实景（同序列系统安全告警前置诱导参照）：展示同序列恶意样本以系统风险告警与权限授予失败提示制造紧迫感并引导前往权限设置](../../../../assets/samples/android/282a4dcdc285_utg_storyboard.png)

#### 阶段 2：联网广播与精确闹钟后台周期唤醒

* **行为序列与强迫交互**：
  1. 无需用户任何额外交互，广播接收器 `com.android.service.nowadays.Trade` 监听 `android.net.conn.CONNECTIVITY_CHANGE` 以及自定义广播 `com.android.service.isolate.Intimate`、`com.android.service.nut.Palace`。
  2. `Trade.onReceive()` 先反射调用远端持久化配置的入口（`DexClassObject.invokeMethod`），随后在 `netChange()` 中调用 `Trade.setSchedulerAlarm()`，利用 `AlarmManager.set(0, now + 随机180~480s)` 定时唤醒服务 `com.android.service.chair.Chip` 与 `com.android.service.dreadful.Inflation`。
  3. 若执行失败，应用借助偏好标记 `PREF_EYU_SCHEDULERALERT_EXEFAILED` 将下次重试间隔缩短至仅 `100ms`，确保载荷调度器被周期性、不可阻止地唤起。
* **真实诱骗原话 / 界面文案**：本阶段为纯后台广播与闹钟调度，无可见界面文案。

#### 阶段 3：DES 加密请求 C2 拉取远端 DEX 并反射执行后自删

* **行为序列与强迫交互**：
  1. `Chip.onCreate()` 读取 `CompData` / `PrefUtils` 中持久化的远端类名与方法名，触发 `com.android.system.pipe.Scheduler.Scheduler.startScheduler()`。
  2. 调度器使用 `DESUtil.encrypt(obj, 当前时间字符串)` 对请求体加密，向经 `StrUtils.deCrypt` 解密得到的 C2 地址 `http://www.dbdxyp.com/qaz.do` 与 `http://www.llectmre.com/wsx.do` 发起 HTTP POST 请求，并以相同时间戳密钥解密响应内容。
  3. `processDownload()` 将响应载荷落盘为 `up.dex`，随后通过 `DexClassObject.newInstance()` 与 `DexClassLoader` 动态加载并执行 `Class.getMethod(name, Context.class).setAccessible(true).invoke(instance, context)`。
  4. 反射执行完成后，调用 `delDexStub()` 删除磁盘上的临时 DEX 文件以规避本地取证。
* **真实诱骗原话 / 界面文案**：本阶段为后台网络下发与反射加载流程，无可见界面文案。

#### 阶段 4：远端二阶段载荷无障碍诱导与高特权对抗（静态边界说明）

* **行为序列与强迫交互**：
  1. 一阶段 APK 包内静态不含自定义 `AccessibilityService`、不含 `BIND_ACCESSIBILITY_SERVICE` 权限声明，亦无硬编码的 `ACTION_ACCESSIBILITY_SETTINGS` 跳转或 `assets` / HTML / 悬浮窗遮罩布局；具体的无障碍诱导弹窗、服务注册及交互流转全部由 C2 下发的二阶段 `up.dex` 在运行时动态实现。
  2. 由于一阶段外壳本身以 `com.android.settings` 与 `android.uid.system` 身份运行，且 Manifest 预先申请了 `FORCE_STOP_PACKAGES`、`CLEAR_APP_USER_DATA`、`MASTER_CLEAR` 等系统级特权，二阶段载荷激活后具备在系统设置上下文中伪装诱导与对抗卸载、清除数据的底层能力。
* **真实诱骗原话 / 界面文案**：实际无障碍诱导话术与界面弹窗由远端二阶段 `up.dex` 动态下发，静态包内不可见。

---

### 真实样本静态逆向与代码对抗特征

* **APK 与权限声明结构**：
  * 落盘 APK 大小 `7,502,049` 字节，含 `1` 个 `classes.dex`，无商用加壳特征；Manifest 声明 `63` 项权限，包含 `BIND_NOTIFICATION_LISTENER_SERVICE`、`BLUETOOTH_PRIVILEGED`、`DISABLE_KEYGUARD`、`INTERACT_ACROSS_USERS_FULL`、`CALL_PHONE`、`PACKAGE_USAGE_STATS`、`READ_CONTACTS`、`WRITE_SETTINGS`、`MASTER_CLEAR`、`REBOOT`、`FORCE_STOP_PACKAGES`、`INSTALL_AS_USER`、`WRITE_SECURE_SETTINGS`。
  * 包内静态代码中的无障碍相关类（如 `Settings$AccessibilitySettingsActivity`、`ToggleAccessibilityServicePreferenceFragment`、`res/layout/enable_accessibility_service_dialog_content.xml`）均为 AOSP Settings 原生实现，DEX 字节同时包含 `AccessibilityService` 与 `AccessibilityNodeInfo` 相关引用。
* **关键类与方法锚点（APKAudit 逆向提取）**：
  * 入口与伪装组件：`com.android.settings.Settings`（Manifest activity `android:name="Settings"`）、`com.android.service.nowadays.Trade`、`com.android.service.chair.Chip`、`com.android.service.dreadful.Inflation`。
  * 调度与动态加载链：`Trade.onReceive` / `Trade.setSchedulerAlarm` → `Chip.onCreate` → `com.android.system.pipe.Scheduler.Scheduler.startScheduler` / `process` / `processDownload` → `com.android.system.pipe.hlp.DexClassObject.newInstance` / `invoke` → `Scheduler.execComponent` → `delDexStub()`。
  * C2 配置与字符串混淆：`com.android.system.pipe.Scheduler.SchData#schedulerURL` 经 `StrUtils.deCrypt` 解密还原 `http://www.dbdxyp.com/qaz.do` 与 `http://www.llectmre.com/wsx.do`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [The new landscape of preinstalled mobile malware: malicious code within (Malwarebytes)](https://blog.malwarebytes.com/cybercrime/2019/01/the-new-landscape-of-preinstalled-mobile-malware-malicious-code-within/)
  * 关联主事件档案：`[[[事件] Hqwar加壳投放器伪装Google Play Protect与运营商服务更新诱开无障碍投放银行木马案]]`
* **真实下载样本**：
  * **样本来源**：`MalRadar_2014_2021` / `Pool03_StaticOnly`（`Pipe` 家族，2019 年）
  * **SHA-256**：`11879714f901affc81bcd739056f3854e1aedebebe2a10bdea6aaaf6187ea53a`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Pipe_11879714f901affc.apk`
