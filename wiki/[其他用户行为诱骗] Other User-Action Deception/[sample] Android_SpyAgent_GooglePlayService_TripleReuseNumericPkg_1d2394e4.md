# [sample] SpyAgent 伪装 Google Play Service 的三重标签复用与数字包名混淆间谍木马分析

* **攻击类型**：Android 间谍木马（伪装官方系统服务 + 冷启动隐藏图标 + 无障碍静默全应用读屏与短信通联窃取）
* **活跃时间与地区**：2018 年样本（来源池 `MalRadar_2014_2021` / `Pool02_UTG_NoA11y`）；关联 Donot 相关移动端间谍样本分析
* **涉事软件与样本**：
  * **伪装应用名与服务名**：`Google Play Service`（应用 `android:label`、无障碍服务 `android:label` 与无障碍 `android:description` 三处全部复用 `@string/app_name`）
  * **包名与编译目标**：`com.system.android.updater`（`targetSdk=22`，共 21 项权限）
  * **无障碍服务类**：`com.system.android.updater.nine.ninere`（`res/xml/accessibility.xml`，`canRetrieveWindowContent=true`，全局通配监听）
  * **核心功能组件**：冷启动入口 `MainActivity`、后台服务 `com.system.android.updater.ten.ten`（`IntentService`）、状态自检 `nine.nine.isAccessibilitySettingsOn` 及数字命名混淆模块 `eleven`、`thirteen`
  * **恶意家族**：`SpyAgent`
  * **签名证书**：简易自签证书，Subject 为 `Common Name: hellow`
  * **高危权限（共 21 项）**：`BIND_ACCESSIBILITY_SERVICE`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`CALL_PHONE`、`PROCESS_OUTGOING_CALLS`、`RECORD_AUDIO`、`WRITE_SETTINGS`
  * **硬编码网络地址**：私网回传地址 `hxxp://192[.]168[.]1[.]23:46/hello/upload`；外部载荷下载链接 `hxxps://drive[.]google[.]com/uc?export=download&id=0B7XnkW5Cp2z4YTVRTnR2M3lIQ2M`
  * **样本哈希（SHA-256）**：`1d2394e4501d1ed83259333e5aa81cdbc58557c42a4d4976982d84dd6fdd4128`（单 DEX `2,159,728` 字节，未加壳）
  * **本地归档路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/SpyAgent_1d2394e4501d1ed8.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：外部渠道投递与系统更新包名伪装

* **行为序列与强迫交互**：
  1. 攻击者将木马包名命名为具有系统组件混淆感的 `com.system.android.updater`，桌面名称设为 `Google Play Service`，通过外部投放渠道（如短信或钓鱼落地页）诱导用户下载安装。
  2. 静态逆向确认该 APK 内部不存在任何应用内引导弹窗、Activity 说明页、WebView、HTML 教学页或设置跳转代码，引导用户前往开启无障碍的社工话术完全由包外渠道承担。
* **真实诱骗原话 / 界面文案**：原文未披露包外投递渠道的具体话术原文。

#### 阶段 2：冷启动无 UI 隐藏桌面图标与入口级反移除

* **行为序列与强迫交互**：
  1. 用户点击桌面图标启动应用后，`com.system.android.updater.MainActivity.onCreate()` 不调用 `setContentView()`，不展示任何界面，同步执行 `removeShortcut()` 并通过 `startService(new Intent(this, ten.class))` 拉起后台 `IntentService`。
  2. `MainActivity.removeShortcut()` 调用 `setComponentEnabledSetting(getComponentName(), 2, 1)` 禁用自身启动组件，并发送 `com.android.launcher.action.UNINSTALL_SHORTCUT` 广播以 `"ServiceUpdate"` 为快捷方式名从桌面删除应用图标，从而切断用户事后通过桌面进入应用或卸载停用服务的直观路径。
* **真实诱骗原话 / 界面文案**：

> **【快捷方式卸载广播附加名（`MainActivity.removeShortcut()` 硬编码）】**
> * `"ServiceUpdate"`（服务更新）

#### 阶段 3：系统无障碍列表「Google Play Service」三重复用冒名诱骗

* **行为序列与强迫交互**：
  1. 当受害者在外部渠道指令下自行进入系统「设置 → 无障碍 → 已安装服务」页面时，系统列表展示的恶意服务条目无论名称还是描述均显示为 `Google Play Service`。
  2. 受害者误以为其属于 Google 官方基础服务而手动拨动开启开关；应用内置 `com.system.android.updater.nine.nine.isAccessibilitySettingsOn(Context)`，通过读取 `Settings.Secure` 的 `accessibility_enabled` 与 `enabled_accessibility_services` 自检是否已获权。
* **真实诱骗原话 / 界面文案**：

> **【应用名称与无障碍服务名称/说明（`res/values/strings.xml#app_name` 与 `res/xml/accessibility.xml` 复用）】**
> * `"Google Play Service"`（谷歌 Play 服务）

#### 阶段 4：全应用窗口文本静默采集、JSON 归集与多源窃密

* **行为序列与强迫交互**：
  1. 无障碍服务 `com.system.android.updater.nine.ninere` 获权后，`onServiceConnected()` 初始化 `ninelo` 列表；在全局通配监听下，`onAccessibilityEvent()` 于 `klog.wm` 为真时持续捕获 `TYPE_WINDOW_STATE_CHANGED(32)`、`TYPE_VIEW_TEXT_CHANGED(16)` 与 `TYPE_WINDOW_CONTENT_CHANGED(8)` 事件。
  2. 服务通过 `addnew()` 将事件文本与来源应用包名归类，并启动 `keyclass` 线程调用 `newjson()` 组装为 `{application, value:[{title,time,message}]}` 明文 JSON 存入本地数据库 `Dname`。
  3. 与此同时，后台服务 `ten.ten.onStartCommand()` 初始化 `One`、`two`、`three`、`four`、`five`、`eleven`、`thirteen` 等采集模块及 `ten$runto` 线程，结合短信、联系人、通话记录与录音权限收集设备信息，并通过硬编码私网地址与 Google Drive 下载链接进行数据上传与外联载荷配置（注：动态回传协议细节未在纯静态边界内展开验证）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（获权后纯后台静默读屏与归集）。

---

### 真实样本静态逆向与代码对抗特征

* **三重身份槽位复用与数字包名混淆**：
  * `AndroidManifest.xml` 中的应用 `android:label`、无障碍服务 `android:label` 以及 `res/xml/accessibility.xml` 中的 `android:description` 三处全部指向 `@string/app_name`（`"Google Play Service"`），但签名证书仅为 `Common Name: hellow`。
  * 内部代码采用英文数字混淆命名子包与类（如 `nine.ninere`、`ten`、`eleven`、`thirteen`），单 `classes.dex` 共 `2,159,728` 字节，未加壳（`packer_hits` 为空）。
* **静默采集与无 UI 特征锚点**：
  * 全 DEX 零命中 `ACCESSIBILITY_SETTINGS`、`APPLICATION_DETAILS_SETTINGS`、`AlertDialog`、WebView 或悬浮窗引导代码；包内无任何密码框或覆盖层资产（静态字符串仅命中 `password`、`login`）。
  * 核心代码锚点：`com.system.android.updater.MainActivity.onCreate`、`MainActivity.removeShortcut`、`com.system.android.updater.ten.ten.onStartCommand`、`com.system.android.updater.nine.ninere.onAccessibilityEvent` / `addnew` / `newjson`、`com.system.android.updater.nine.nine.isAccessibilitySettingsOn`、`res/xml/accessibility.xml`。
  * 硬编码外联端点：`hxxp://192[.]168[.]1[.]23:46/hello/upload` 与 `hxxps://drive[.]google[.]com/uc?export=download&id=0B7XnkW5Cp2z4YTVRTnR2M3lIQ2M`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [360 威胁情报中心：Donot Android 样本分析参考](https://ti.360.net/blog/articles/analysis-of-donot-andriod-sample/)（本地静态审计报告记录之原始来源标识）
* **真实下载样本**：
  * 来源池：`MalRadar_2014_2021` / `Pool02_UTG_NoA11y`
  * SHA-256：`1d2394e4501d1ed83259333e5aa81cdbc58557c42a4d4976982d84dd6fdd4128`
  * 本地样本总库归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/SpyAgent_1d2394e4501d1ed8.apk`（原样本库与静态审计目录：[SpyAgent__1d2394e450.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/SpyAgent__1d2394e450.apk)、[静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/SpyAgent__1d2394e450/静态审计报告.md)）
