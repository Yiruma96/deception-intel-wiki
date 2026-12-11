# [sample] Android_SpyMax_LiteralNullLabel_ed96bc77（SpyMax 极端命名混淆样本：应用名与无障碍服务名均硬编码为字面量 null + 空布局透明启动直跳设置）

* **攻击类型**：高危权限诱导 · Android 无障碍服务滥用与极端命名混淆（字面量 `null` 双重名称隐匿 + 空布局全透明启动 + 设备管理拒权双分支强跳无障碍 + 原始 Socket 全屏文本外发）
* **活跃时间与地区**：2020 年在野样本（源自 Lookout 2020 年商业监控软件报告与 MalRadar 数据集，本机深度取证日期 2026-12-07）· 签名证书与 `7c87a510` 等同源样本一致指向伊拉克迪瓦尼亚省（`Email: arshad.alkaabi96@gmail.com, Locality: diwanea, Country: iq`），具体受害地区与感染量未在单包档案中披露
* **涉事软件与样本**：桌面应用名与无障碍服务列表项双硬编码为字面量 `null`（包名 `yps.eton.application`，`targetSdk=22`）；隐藏组件 `h`（图标 `@drawable/transparent`、标签 `""`、`excludeFromRecents=true`）；恶意家族 `SpyMax`（`SpyNote / SpyMax` 家族）；签名证书主题 `Email Address: arshad.alkaabi96@gmail.com, Common Name: arshad ali, Organizational Unit: sector2, Organization: non, Locality: diwanea, State/Province: non, Country: iq`；C2 地址 `assdsiwi.ddns.net:1515`；无障碍服务类 `yps.eton.application.k`、透明启动器 `M`、设备管理器接收器 `D`（`res/xml/device_admin.xml`）、后台定时拉起接收器 `Z`、核心后台服务 `A`；二阶段占位文件 `res/raw/google.apk`（本样本包内已剥离为 `0` 字节）；高危权限 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`CAMERA`、`RECORD_AUDIO`、`READ_CONTACTS`、`READ_CALL_LOG`、`CALL_PHONE`、`PROCESS_OUTGOING_CALLS`、`WRITE_SETTINGS`（报告统计 32 项）；SHA-256 `ed96bc775074cb74426d061a9ec4cb5d0078c1077d229c702fa5da9a1f4febae`（本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyMax_ed96bc775074cb74.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：字面量 `null` 命名混淆与全透明空布局冷启动

* **行为序列与强迫交互**：
  1. 攻击者在 `res/values/strings.xml` 中将 `app_name` 与 `service_name` 均硬编码为字面量字符串 `"null"`，且不声明 `android:description`，企图使桌面图标、系统权限复核页及系统无障碍服务列表条目均呈现为看似空值或系统占位符的 `null`，干扰受害者识别与日志排查；同时隐藏组件 `h` 采用透明图标 `@drawable/transparent` 与空标签 `""`。
  2. 因 `targetSdkVersion=22`，真机运行时首先触发系统权限复核页（`ReviewPermissionsAct`），显示 `"Choose what to allow null to access"`，默认开启相机、文件与媒体、通话记录、短信、联系人、麦克风、电话及位置全部 8 组高危权限开关，诱导用户点击 `Continue` 放行。
  3. 桌面启动器 `yps.eton.application.M` 配置了 `Theme.Translucent.NoTitleBar` 全透明主题，其布局 `res/layout/activity_m.xml` 仅含一个空的 `<x />` 节点，全包不含任何 `AlertDialog`、引导 Activity、`WebView`、本地 HTML 或悬浮引导遮罩；用户点击图标后屏幕无任何应用界面呈现，代码即开始读取八位行为开关配置串 `group_properties`（本地默认值 `"00000000"`）。
* **真实诱骗原话 / 界面文案**：

> **【极端占位名称混淆（`res/values/strings.xml`）】**
> * `"null"`（`app_name` 桌面应用名与 `service_name` 系统无障碍服务列表项双硬编码字面量）

![阶段 1 实景（本机实拍）：SHA-256 前缀 ed96bc775074 真机 UTG 实采画面，系统权限复核页显示 Choose what to allow null to access，集中索要相机、文件与媒体、通话记录、短信、联系人、麦克风、电话与位置共 8 组敏感权限](../../../../assets/samples/android/ed96bc775074_utg_storyboard.png)

#### 阶段 2：配置门控静默跳设置与设备管理拒权双分支强跳

* **行为序列与强迫交互**：
  1. `M#onCreate()` 读取 `group_properties` 位串控制流：当 `charAt(4) != '0'` 时，调用 `startActivityForResult(..., 100)` 拉起 `ACTION_ADD_DEVICE_ADMIN` 请求激活设备管理器（`yps.eton.application.D` + `res/xml/device_admin.xml`）以建立抗卸载屏障；当 `charAt(4) == '0'` 且 `charAt(6) == '1'` 时，则直接执行 `M#a()`。
  2. 在设备管理器请求返回的 `M#onActivityResult()` 回调中，`if (i2 == -1) { a(); } else { a(); } finish();` 将同意与拒绝两条分支强行归并——无论用户点击激活还是取消设备管理器，均在 `super.onBackPressed()` 之后以 `FLAG_ACTIVITY_NEW_TASK` 立即强跳 `android.settings.ACCESSIBILITY_SETTINGS`（需 `charAt(6)=='1'` 放行）并销毁自身，全流程不提供任何取消停留或合法降级出口。
  3. 当 `group_properties.charAt(7) == '1'` 时，木马还通过 `AlarmManager` 每 `180000` 毫秒（3 分钟）周期性拉起广播接收器 `Z` 作为后台重激活通道。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段应用内引导文案（全包采用无应用内界面、无叠层遮罩、直接跳转系统原生设置页的静默流程）。

#### 阶段 3：全事件无障碍屏幕文本采集与原始 Socket 外发

* **行为序列与强迫交互**：
  1. 一旦用户在系统无障碍列表中找到并开启名为 `null` 的服务 `yps.eton.application.k`，系统回调 `k#onServiceConnected()` 将其配置为 `flags=89`（包含非重要视图、增强 Web 无障碍、上报视图 ID、获取交互窗口）与 `eventTypes=-1`（监听全部事件类型），监听范围全局通配。
  2. 随后每当窗口事件发生，木马通过 `k#onAccessibilityEvent()` 将屏幕上全部可见文本、来源应用包名与时间戳写入私有日志文件 `configYYYY-MM-DD.log`；当 `A.i` 标志为真时，经 `A.b` 建立原始 Socket 连接，将数据（含以空白字符拼接的分隔符 `c0c1c3a2c0c1c`、`fxf0x4x4x0fxf`）直接外发至 `assdsiwi.ddns.net:1515`。
  3. 样本中同时保留了 `M$1#run()` 在 `charAt(0)=='1'` 时通过 `ACTION_VIEW`（MIME 类型 `application/vnd.android.package-archive`）安装 `res/raw/google.apk` 的二阶段投递逻辑，但该 APK 包内的 `res/raw/google.apk` 文件长度为 `0` 字节，二阶段载荷已被剥离。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **容器与明文可读性**：未加壳标准 APK，体积 `827,174` 字节，含 438 个 ZIP 条目与 1 个未加密 `classes.dex`（无 `.so` 或 `.html` 资源，无商用加壳特征）；清单与 DEX 明文命中 `BIND_ACCESSIBILITY_SERVICE`、`AccessibilityService`、`AccessibilityNodeInfo`、`SYSTEM_ALERT_WINDOW`、`BIND_DEVICE_ADMIN`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`CAMERA`、`RECORD_AUDIO`、`READ_CONTACTS`、`READ_CALL_LOG`、`CALL_PHONE` 及字符串 `password`。
* **极端名称与空白字符对抗**：
  * `res/values/strings.xml` 将 `app_name` 与 `service_name` 均设为 `"null"`，无障碍服务省略 `android:description`；隐藏 Activity `h` 配置 `excludeFromRecents=true`、`icon=@drawable/transparent`、`label=""`。
  * 多处使用空白字符拼接外发分隔符（`c0c1c3a2c0c1c`、`fxf0x4x4x0fxf`）以规避静态字符串特征匹配。
* **8 位行为开关位图（`res/values/strings.xml#group_properties = "00000000"`）**：
  * `charAt(0)`：控制是否释放并安装二阶段 APK（`M$1#run`）
  * `charAt(4)`：控制是否走 `ADD_DEVICE_ADMIN` 设备管理器路径，否则直接走 `M#a()` 跳转无障碍设置
  * `charAt(6)`：控制是否允许 `M#a()` 拉起 `android.settings.ACCESSIBILITY_SETTINGS`
  * `charAt(7)`：控制是否启用每 180 秒周期触发的 `AlarmManager` + `Z` 广播接收器重拉通道
* **关键代码与配置锚点**：
  * 透明空壳入口与拒权归并：`yps.eton.application.M#onCreate`、`#a`、`#onActivityResult`、`res/layout/activity_m.xml`（`<x />`）
  * 无障碍全事件采集与 Socket 外发：`yps.eton.application.k#onServiceConnected`、`#onAccessibilityEvent`、`#a(String, Context)`
  * C2 配置：`res/values/strings.xml#host = "assdsiwi.ddns.net,1515"`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Commercial Surveillanceware Operators Latest to Take Advantage of COVID-19 (Lookout)](https://blog.lookout.com/commercial-surveillanceware-operators-latest-to-take-advantage-of-covid-19)
* **真实下载样本**：
  * `SpyMax` APK（SHA-256：`ed96bc775074cb74426d061a9ec4cb5d0078c1077d229c702fa5da9a1f4febae`）：
    * 样本总库归档：[SpyMax_ed96bc775074cb74.apk](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyMax_ed96bc775074cb74.apk)
    * 原始样本文件：[SpyMax__ed96bc7750.apk](file:///C:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/SpyMax__ed96bc7750.apk)
    * 本地静态审计与 UTG 目录：[静态审计报告.md](file:///C:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/SpyMax__ed96bc7750/静态审计报告.md)
    * 关联主事件档案：[SpyMax衍生木马Craxs Rat伪装东南亚电商与反诈及交友应用采用L3分步指引诱导开启无障碍远控.md](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/wiki/[高危权限诱导]%20Permission%20Inducement/[事件]%20SpyMax衍生木马Craxs%20Rat伪装东南亚电商与反诈及交友应用采用L3分步指引诱导开启无障碍远控.md)
