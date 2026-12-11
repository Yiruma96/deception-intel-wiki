# [sample] Android_SpyMax_YgdyegObfSDCardLog_66c012f5（SpyMax 零界面静默跳无障碍与字符串噪声混淆样本分析）

* **攻击类型**：高危权限诱导 · Android 无障碍服务滥用（冷启动零说明静默强跳 + 拒权前台重拉回环 + 全局界面文本落盘窃密）
* **活跃时间与地区**：2020 年样本（`MalRadar_2014_2021` 样本池收录）· 签名证书关联中东地区（`Locality: diwanea`，`Email: arshad.alkaabi96@gmail.com`），与同批 `FBPRO` 及 `null` 样本共用同一攻击者证书；具体实际感染量与受害金额未披露
* **涉事软件与样本**：伪装显示名 `AppName`（包名 `com.mobihk.v`，`targetSdk=22`）；恶意家族 `SpyMax`；主入口与无障碍服务类 `com.mobihk.v.kforniwwsw7`（Launcher）、`com.mobihk.v.kforniwwsw1`（AccessibilityService）、`com.mobihk.v.kforniwwsw2`（设备管理器接收器，引用 `@raw/dad`）；跳权线程 `c.b.a.ca`；C2 域名与端口 `assdsiwi.ddns.net:1515`；签名证书 `Email Address: arshad.alkaabi96@gmail.com, Common Name: arshad ali, Organizational Unit: sector2, Organization: non, Locality: diwanea, State/Province: non`；高危权限 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`、`CALL_PHONE`、`CAMERA`、`PROCESS_OUTGOING_CALLS`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`RECORD_AUDIO`（元数据记录 57 项权限，清单字节扫描提取 35 项核心权限）；APK SHA-256 `66c012f52476b7fc36d3a0c7ab571a5c64532f9afc25fd0baa62b8836a5455c3`（本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyMax_66c012f52476b7fc.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动桌面隐匿与系统权限审查

* **行为序列与强迫交互**：
  1. 样本以通用占位名 `AppName` 安装落地，`targetSdk=22` 使系统首次运行时先呈现 `ReviewPermissionsActivity`，一次性列出位置、联系人、通话记录、电话、文件与媒体、短信、相机及麦克风权限开关，用户仅能点击 `Continue` 继续；随后桌面弹出旧版 Android 系统兼容性提示框。
  2. 用户进入冷启动入口 `com.mobihk.v.kforniwwsw7`（配置 `android:excludeFromRecents="true"`）后，`onCreate` 立即执行 `b()`，读取资源开关位串 `grrppppp`（`"10000"`），当 `charAt(0)=='1'` 时调用 `setComponentEnabledSetting` 禁用自身启动器组件，隐匿桌面与最近任务栏入口。
  3. 应用本体不包含任何业务说明页、`assets/` 资源、`WebView` 或原生 `AlertDialog` 引导弹窗，不向用户展示任何功能解释。
* **真实诱骗原话 / 界面文案**：

> **【通用空白占位标签（`res/values/strings.xml`）】**
> * `"AppName"`（`app_name`，桌面显示名与系统无障碍列表回退名称）
> * `"Service"`（`srssssss`，全包所有 `service` 与 `receiver` 组件共用的空白占位标签）

![阶段 1 实景（本机实拍）：真机 UTG 8 帧记录，依次呈现 ReviewPermissionsActivity 对 AppName 的权限审查页、旧版 Android 兼容性警告框及后台静默 Activity 跳转探测状态](../../../../assets/samples/android/66c012f52476_utg_storyboard.png)

#### 阶段 2：后台线程零铺垫静默强跳无障碍与设备管理器设置

* **行为序列与强迫交互**：
  1. `kforniwwsw7` 每次进入前台触发 `onStart` 时，调用 `d()` 启动后台线程 `new Thread(new ca(this)).start()`。
  2. 在 `c.b.a.ca#run` 中读取 `grrppppp`（`"10000"`）：若 `charAt(1)=='1'` 且无障碍服务状态标志 `kforniwwsw0.m == false`，直接以 `FLAG_ACTIVITY_NEW_TASK` 执行 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))`，将系统「无障碍 / 已安装的服务」列表页强行推至前台。
  3. 同一线程中若 `grrppppp.charAt(3)=='1'` 且 `!new V(ctx).a()`，还会同步调用 `startActivityForResult(intent, 100)` 拉起系统「激活设备管理器」页面（`android.app.action.ADD_DEVICE_ADMIN`），并刻意将 `android.app.extra.ADD_EXPLANATION` 设为空字符串 `""`，隐藏索权理由。
* **真实诱骗原话 / 界面文案**：原文未披露额外界面文案（属于零应用内引导的静默强跳模式，设备管理器激活说明字段为 `""`）。

#### 阶段 3：空白服务项蒙混与拒权返回死循环重拉

* **行为序列与强迫交互**：
  1. 在系统无障碍服务列表页中，`com.mobihk.v.kforniwwsw1` 刻意省略 `android:label` 与 `android:description`，导致系统仅回退显示应用名 `AppName`，且下方完全缺失权限用途说明文字，试图蒙混诱导点击开启。
  2. 该样本未设置任何取消、跳过或温和降级路径：用户若拒绝授权并按返回键离开系统设置页，只要应用再次进入前台触发 `kforniwwsw7#onStart`，后台线程即检测 `kforniwwsw0.m` 仍为 `false` 并再次强制跳回 `android.settings.ACCESSIBILITY_SETTINGS`，直至无障碍开关被启用为止。
* **真实诱骗原话 / 界面文案**：系统无障碍列表项无 `android:description` 说明文字（空白展示）。

![阶段 3 实景（系统机制参照：同序列样本 0960616a0aeb 实拍）：展示缺少用途描述（No description provided.）的系统无障碍服务详情页及系统完全控制授权弹窗](../../../../assets/samples/android/0960616a0aeb_utg_storyboard.png)

#### 阶段 4：全局界面文本静默落盘 `/sdcard/` 与提权截屏

* **行为序列与强迫交互**：
  1. 一旦用户开启开关，系统回调 `com.mobihk.v.kforniwwsw1#onServiceConnected`，将 `eventTypes` 设为 `-1`（监听全部界面事件）、`flags` 设为 `89` 并置 `kforniwwsw0.m = true`。
  2. 随后 `onAccessibilityEvent` 在无界面状态下持续采集屏幕控件文本（`getText()`）、来源应用包名、Base64 应用图标及 `HH:mm a` 时间，拼接为 `key_log…LogOn…` 格式日志写入 `/sdcard/` 外部存储，形成全局界面与键盘输入记录，并连接配置在 `strings.xml` 中的 `assdsiwi.ddns.net:1515` 回传数据。
  3. 此外，若开关位串 `grrppppp` 的 `charAt(4)=='1'`，后台线程还会尝试调用 `Runtime.exec("su")` 提权并执行 `/system/bin/screencap -p /sdcard/rootSU.png` 进行屏幕截图；并借助 `kforniwwsw2` 设备管理器实现抗卸载驻留。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段话术（获权后全部窃密行为在后台静默落盘与回传，无前端 UI 展示）。

---

### 真实样本静态逆向与代码对抗特征

* **容器与静态可读性**：未加壳标准 APK（`994,982` 字节，含 1 个未加密 DEX 共 `712,924` 字节），无 `assets/` 目录、无 `WebView`、无 `DexClassLoader`，全部逻辑静态明文可读。
* **`'ygdyeg'` 字符串噪声插入混淆**：在关键系统路径与敏感命令字符串中插入 `'ygdyeg'` 噪声子串，运行期调用 `replace` 动态剥离还原（如将 `"ygdyegsu"` 还原为 `"su"`，并还原 `"android.settings.ACCESSIBILITY_SETTINGS"`、`"root"`、`"ASCII"`）。
* **开关位串编码与随机命名**：业务组件类随机化命名为 `kforniwwsw0`–`kforniwwsw14`，资源键名随机化为 `grrppppp`、`hsthhhhh`、`srssssss`。其中 `grrppppp="10000"` 被用作功能控制位串：`charAt(0)` 控制隐藏启动器图标、`charAt(1)` 控制跳转无障碍设置、`charAt(3)` 控制跳转设备管理器、`charAt(4)` 控制触发 root 截屏；若远端或新构建体改写为 `"00000"` 则进入静默潜伏态。
* **无障碍与权限配置**：`com.mobihk.v.kforniwwsw1` 配置 `canRetrieveWindowContent=False`、`canPerformGestures=False`、`isAccessibilityTool=False`，监听范围全局通配；DEX 与清单明文命中 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Commercial Surveillanceware Operators Latest to Take Advantage of COVID-19（MalRadar 样本池关联来源标识）](https://blog.lookout.com/commercial-surveillanceware-operators-latest-to-take-advantage-of-covid-19)
* **真实下载样本**：
  * `SpyMax` APK（SHA-256：`66c012f52476b7fc36d3a0c7ab571a5c64532f9afc25fd0baa62b8836a5455c3`）：
    * 样本总库归档：[SpyMax_66c012f52476b7fc.apk](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyMax_66c012f52476b7fc.apk)
    * 原始样本文件：[SpyMax__66c012f524.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/SpyMax__66c012f524.apk)
    * 本地静态审计与 UTG 目录：[静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/SpyMax__66c012f524/静态审计报告.md)
