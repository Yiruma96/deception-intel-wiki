# [sample] CallerSpy 冒充 Google Play 服务冷启动批量索权、定向深链跳转 OPPO 悬浮窗页及裸项无障碍逆向分析（com.sas.gservices.accesibility / 38acf261）

* **攻击类型**：高危权限诱导 · Android 敏感权限批量强索与无障碍裸项滥用（假冒 `GSERVICES` 品牌冷启动强索 13 项隐私权限 + 定向跳转 OPPO/ColorOS 悬浮窗权限页 + 拒权后“功能禁用”弹窗强迫跳应用详情页 + 500ms 轮询至激活设备管理员 + 无标签无说明无障碍服务持续窃听）
* **活跃时间与地区**：2019 年 · 商业间谍与定向间谍活动（相关档案关联趋势科技 2019 年 CallerSpy 披露；归属事件参见同目录 `[事件] MonitorMinor与CallerSpy及LeifAccess伪系统安全服务：红绿清单索权、OPPO深链与CSS伪装二阶段DEX.md`）
* **涉事软件与样本**：伪装应用名 `GSERVICES`（资源混入大量 Google Play services 故障与更新文案） · 包名 `com.sas.gservices.accesibility` · 恶意家族 `CallerSpy` · 无障碍服务类名 `com.sas.gservices.accesibility.ACCESSIBILITY.notifications`（未声明 `android:label` 与 `android:description`，系统列表回退显示应用名 `GSERVICES` 且无任何用途说明；配置文件 `res/xml/accessibility_service_config.xml` 保留模板包名 `com.example.abdullah.accesibility_service`，启用 `canRetrieveWindowContent="true"`、`typeContextClicked|typeViewClicked`，`canPerformGestures="false"`、`isAccessibilityTool="false"`） · Manifest 声明 24 项权限（含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`PACKAGE_USAGE_STATS`、`READ_CONTACTS`、`READ_SMS`、`CALL_PHONE`、`CAMERA`、`RECORD_AUDIO`、`PROCESS_OUTGOING_CALLS`） · 含 1 个未加壳 DEX（`6,276,396` 字节，APK 总大小 `3,751,505` 字节） · SHA-256 `38acf26161a2c6429ee40d9b70d8419a9bd00eaa8740d221f943cea3229372dd` · 本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/CallerSpy_38acf26161a2c642.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冒充 Google Play 服务冷启动强索 13 项敏感权限

* **行为序列与强迫交互**：
  1. 恶意应用将桌面名称设为 `GSERVICES`，包名取为 `com.sas.gservices.accesibility`，并在 `res/values/strings.xml` 中植入 Google Play services 常见故障与更新提示文案进行身份冒用。
  2. 冷启动进入 `MainActivity#onCreate` 后，应用仅加载 `res/layout/activity_main.xml` 中的单行提示文本 `"Please wait setting up application!"`（无任何实际业务界面或取消按钮），立即启动前台服务 `AirddService` 并调用 `ActivityCompat.requestPermissions`（`requestCode=1`）一次性批量申请通讯录、短信、录音、相机、通话记录、定位等 13 项高敏运行时权限。
* **真实诱骗原话 / 界面文案**：

> **【主界面唯一可见提示（英文，`res/layout/activity_main.xml`）】**
> * `"Please wait setting up application!"`（直译：“请稍候，正在设置应用！”）
>
> **【资源内植入的 Google Play 服务伪装话术（英文，`res/values/strings.xml` GMS 模板资源）】**
> * `"%1$s won't work unless you enable Google Play services."`（直译：“%1$s 需要启用 Google Play 服务才能运行。”）
> * `"Update Google Play services"`（直译：“更新 Google Play 服务”）
> * `"%1$s is having trouble with Google Play services. Please try again."`（直译：“%1$s 与 Google Play 服务通信出现问题，请重试。”）

#### 阶段 2：定向深链跳转 OPPO / ColorOS 厂商悬浮窗权限页

* **行为序列与强迫交互**：
  1. 在 `MainActivity#onCreate` 内，应用随即调用 `initOPPO()`，通过逐级 `try/catch` 定向拉起 OPPO / ColorOS 厂商定制的悬浮窗权限列表页面（依次尝试 `com.oppo.safe.permission.floatwindow.FloatWindowListActivity` 与 `com.coloros.safecenter` 对应 `FloatWindowListActivity`），在毫无前置说明的情况下把用户推向叠层显示（悬浮窗）受限设置页面（若非 OPPO 机型则静默吞掉异常）。
  2. 在通用 Android 模拟器真机动态 UTG 实测中，应用先后弹出系统运行时权限批量授予页（`Choose what to allow GSERVICES to access`）及旧版 Android 兼容警告框，在点击关闭后未在通用机型的桌面展示 `FloatWindowListActivity`，而静态跳转探测显示代码层仍指向该 OPPO 悬浮窗列表与后台约束组件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段应用自绘引导话术（直接调用系统/厂商设置界面）。

![阶段 2 实景（本样本模拟器 UTG 实测 8 帧记录）：首帧展示系统权限批量授权列表（Contacts、Call logs、SMS、Files and media、Phone、Microphone、Camera、Location），第二帧弹出旧版 Android 兼容提示框与 `All set you can close now` 提示，后续帧在通用非 OPPO 环境中停留在桌面而静态探测指向 `FloatWindowListActivity` 等后台组件](../../../../assets/samples/android/38acf26161a2_utg_storyboard.png)

#### 阶段 3：拒权恐吓弹窗强跳应用详情页与 500ms 死循环轮询

* **行为序列与强迫交互**：
  1. 若受害者拒绝运行时权限，`MainActivity#onRequestPermissionsResult`（`requestCode=1` 或 `2`）检测到拒权或 `shouldShowRequestPermissionRationale` 为真时，立即弹出原生不可取消的 `AlertDialog`（按钮中把“Cancel”错拼为 `"Canel"`），以“功能将被禁用”进行恐吓，要求用户重试或进入系统设置手动授权。
  2. 用户点击弹窗中的 `OK`（`MainActivity$6#onClick`）后，直接回调 `openSettingToGetPermission()`，携带 `package:com.sas.gservices.accesibility` 通过 `ACTION_APPLICATION_DETAILS_SETTINGS` 跳转至系统“应用详情”页，诱导用户放行全部权限。
  3. 与此同时，`MainActivity$1#run` 通过 `Handler` 每 `500ms` 静默轮询一次 `hasPermissions` 状态，一旦检测到权限齐备即转入后台静默采集与持久化阶段。
* **真实诱骗原话 / 界面文案**：

> **【拒权原生 `AlertDialog` 恐吓与引导文案（英文，`MainActivity#onRequestPermissionsResult` 硬编码）】**
> * `"You need to grant read contacts permission to use read contacts feature. Retry and grant it !"`（直译：“你需要授予读取通讯录权限才能使用读取通讯录功能。请重试并授予！”）
> * `"You denied read contacts permission. So, the feature will be disabled. To enable it, go on settings and grant read phone state permission for the application"`（直译：“你拒绝了读取通讯录权限，功能将被禁用。要启用它，请到设置中为应用授予读取电话状态权限”）
> * `"You denied read phone state permission. So, the feature will be disabled. To enable it, go on settings and grant read phone state permission for the application"`（直译：“你拒绝了读取电话状态权限，功能将被禁用。要启用它，请到设置中为应用授予读取电话状态权限”）

#### 阶段 4：激活设备管理员防卸载、全量隐私回传与无障碍裸项窃听

* **行为序列与强迫交互**：
  1. 当 500ms 轮询确认权限就绪后，`MainActivity$1$1` 与 `MainActivity$insertUserDataLocally` 立即在后台读取短信、通讯录、通话记录与外置存储 `.jpg` 图片列表，写入本地数据库并通过 `StoreDataToRemoteServer`、录音、截屏、通话录音等 7 个采集服务向远端服务器回传。
  2. 随后 `AsyncTask` 的 `onPostExecute` 调用 `makeDeviceAdministator()`（`requestCode=47`），拉起 `android.app.action.ADD_DEVICE_ADMIN` 激活设备管理器防止卸载，并结合 `BOOT_COMPLETED`、`restart_service`、`TimerCheckReceiver` 与 `AirddService` 构建守护重启链。
  3. 值得注意的静态特征是：该包内**未包含 `ACTION_ACCESSIBILITY_SETTINGS` 的直接代码跳转或应用内无障碍教学页**；无障碍服务 `ACCESSIBILITY.notifications` 以**无 `android:label`、无 `android:description` 的裸项（仅回退显示 `GSERVICES`）**挂在系统无障碍服务列表中（依赖外部投放指引或人工开启），一旦启用即可结合 `canRetrieveWindowContent="true"` 持续捕获窗口内容与点击事件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **未加壳明文架构与模板残留指纹**：
  * 样本含 1 个未加壳 DEX（`6,276,396` 字节），无密文动态加载或字符串加密，界面与跳转逻辑全量明文可读。
  * 无障碍配置文件 `res/xml/accessibility_service_config.xml` 中 `android:settingsActivity=""`，且 `packageNames` 仍保留开发者原始模板值 `"com.example.abdullah.accesibility_service"`（与当前包名 `com.sas.gservices.accesibility` 不符）；原生弹窗取消按钮存在拼写错误 `"Canel"`。
* **OEM 厂商深链与受限设置跳转锚点**：
  * OPPO/ColorOS 悬浮窗定向跳转：`com.sas.gservices.accesibility.MainActivity#initOPPO`（`com.oppo.safe.permission.floatwindow.FloatWindowListActivity` → `com.coloros.safecenter...FloatWindowListActivity`）
  * 应用详情页跳转：`com.sas.gservices.accesibility.MainActivity#openSettingToGetPermission`（`android.settings.APPLICATION_DETAILS_SETTINGS`）
  * 设备管理器激活：`com.sas.gservices.accesibility.MainActivity#makeDeviceAdministator`（`android.app.action.ADD_DEVICE_ADMIN`，`requestCode=47`）
  * 500ms 轮询采集：`MainActivity$1#run` → `MainActivity$1$1` / `MainActivity$insertUserDataLocally`
* **无障碍裸项与权限集合**：
  * 服务 `com.sas.gservices.accesibility.ACCESSIBILITY.notifications` 在 `AndroidManifest.xml` 未设置 `android:label` 与 `android:description`，配置启用 `canRetrieveWindowContent="true"` 及 `typeContextClicked | typeViewClicked`。
  * `AndroidManifest.xml` 共声明 24 项权限，明文命中 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`PACKAGE_USAGE_STATS`、`READ_CONTACTS`、`READ_SMS`、`CALL_PHONE`、`CAMERA`、`RECORD_AUDIO`、`PROCESS_OUTGOING_CALLS`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 趋势科技 2019 年公开披露归属线索（本地样本审计记录标注之原始来源标识）：[Mobile Cyberespionage Campaign Distributed Through CallerSpy Mounts Initial Phase of a Targeted Attack (Trend Micro)](https://www.trendmicro.com/en_us/research/19/l/mobile-cyberespionage-campaign-distributed-through-callerspy-mounts-initial-phase-of-a-targeted-attack.html)
  * 同目录归属综合事件档案：`[事件] MonitorMinor与CallerSpy及LeifAccess伪系统安全服务：红绿清单索权、OPPO深链与CSS伪装二阶段DEX.md`
* **真实下载样本**：
  * SHA-256：`38acf26161a2c6429ee40d9b70d8419a9bd00eaa8740d221f943cea3229372dd`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/CallerSpy_38acf26161a2c642.apk`
  * 原始落盘样本与真机 UTG 取证目录：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\CallerSpy__38acf26161.apk`、`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\CallerSpy__38acf26161`
