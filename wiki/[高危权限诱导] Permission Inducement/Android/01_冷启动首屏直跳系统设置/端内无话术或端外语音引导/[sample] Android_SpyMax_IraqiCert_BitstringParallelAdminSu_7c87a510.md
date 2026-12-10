# [sample] Android_SpyMax_IraqiCert_BitstringParallelAdminSu_7c87a510（SpyMax 位串开关并发提权实样 AppName/Service：伊拉克证书 + 空说明设备管理器 + 裸跳无障碍 + su 提权）

* **攻击类型**：高危权限诱导 · Android 多路并发提权木马（配置位串并联触发设备管理器、无障碍服务与 `su` Root 提权 + 泛化服务名伪装 + 仿冒社交平台凭据钓鱼）
* **活跃时间与地区**：2020 年在野样本（源自 Lookout 2020 年商业监控软件报告与 MalRadar 数据集，本机深度取证日期 2026-12-07）· 签名证书指向伊拉克迪瓦尼亚省（`Locality: diwanea, Country: iq, Email: arshad.alkaabi96@gmail.com`），包名模板与阿尔及利亚证书样本同源，具体受害人数与感染量未在单包档案中披露
* **涉事软件与样本**：桌面占位显示名 `AppName`（包名 `yps.eton.application`，`targetSdk=22`）；系统无障碍列表显示名 `Service`（`@string/abcd03`）；内置仿冒 Facebook 与 `golo` 登录页面（`res/layout/act_16.xml`、`act_26.xml`）及内嵌二阶段载荷 `raw/google.apk`；恶意家族 `SpyMax`（`SpyNote / SpyMax` 家族）；签名证书主题 `Email Address: arshad.alkaabi96@gmail.com, Common Name: arshad ali, Organizational Unit: sector2, Organization: non, Locality: diwanea, State/Province: non, Country: iq`；C2 地址 `assdsiwi.ddns.net:1515`；无障碍服务类 `yps.eton.application.ysszamqyia1`、启动器 `ysszamqyia7`、悬浮窗类 `ysszamqyia5`、运行期配置跳转类 `ysszamqyia19`；高危权限 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`CALL_PHONE`、`CAMERA`、`PROCESS_OUTGOING_CALLS`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`RECORD_AUDIO`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`（清单实测声明 35 项 / 报告统计 57 项；`a11y=1`、`admin=1`、`vpn=0`）；SHA-256 `7c87a510ff43866ba135c3ab6623b1fab5d6924d6238daafc68276eda8c55bf6`（本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyMax_7c87a510ff43866b.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：占位命名伪装、全量权限集中审批与入口瞬时销毁

* **行为序列与强迫交互**：
  1. 样本将桌面图标名称硬编码为通用占位词 `AppName`（`@string/app_name`），包名沿用地下生成器模板 `yps.eton.application`，并将所有 Activity 设为 `excludeFromRecents=true`，使其在系统最近任务视图中隐身。
  2. 因 `targetSdkVersion=22`，真机安装启动时首先触发系统权限复核页（`ReviewPermissionsAct`），一次性索要位置（`Location`）、通讯录（`Contacts`）、通话记录（`Call logs`）、电话（`Phone`）、文件与媒体（`Files and media`）、短信（`SMS`）、相机（`Camera`）与麦克风（`Microphone`）共 8 组高危权限，点击 `Continue` 后在桌面弹出旧版 Android 兼容性警告框。
  3. 桌面启动入口 `yps.eton.application.ysszamqyia7` 在 `onCreate()` 首行即调用 `finish()` 瞬时销毁自身（不调用 `setContentView`，亦无任何 `AlertDialog` 或 `Toast`），并在 `onCreate()` 与 `onResume()` 中通过 `eflobknlcjtaefcmmgjt()` / `izezqztvpopulbhmjqvg()` 启动持有 `ReentrantLock` 串行锁的后台线程 `ysszamqyia7$1.run`。
* **真实诱骗原话 / 界面文案**：

> **【占位应用与服务名称（`res/values/strings.xml`）】**
> * `"AppName"`（桌面图标与系统应用信息页显示名 `@string/app_name`）
> * `"Service"`（系统无障碍服务列表项显示名 `@string/abcd03`，刻意省略 `android:description`）

#### 阶段 2：配置位串并联触发设备管理器、裸跳无障碍与 `su` Root 提权

* **行为序列与强迫交互**：
  1. 后台线程 `ysszamqyia7$1.run` 读取开关位串 `R.string.abcd06`（包内默认值 `"10000"`，同时包内另设 `ysszamqyia19.pkfvgtngbzwgeqjureag00(cfgString, context, skip)` 接收运行期/云控传入的配置串），在约 1.5 秒延迟（`Thread.sleep(1500L)`）后按位并发触发三条高危提权链路。
  2. **设备管理器链路（`abcd06.charAt(3)=='1'`）**：调用 `startActivityForResult(intent, 100)` 拉起系统 `ACTION_ADD_DEVICE_ADMIN` 激活确认页，同时将说明参数 `android.app.extra.ADD_EXPLANATION` 设为空串 `BuildConfig.FLAVOR`（`""`），使系统授权弹窗不展示任何申请理由。
  3. **无障碍裸跳链路（`abcd06.charAt(1)=='1'`，或备用入口 `pkfvgtngbzwgeqjureag00` 在 `skip==false` 时）**：不提供任何应用内前置说明、弹窗或遮罩，直接构造 `Intent`（`setFlags(0x10000000)`、`setAction("android.settings.ACCESSIBILITY_SETTINGS")`）强制跳转系统无障碍列表，要求用户在列表中找到并开启名为 `"Service"` 的泛化条目；应用内未设取消/跳过或降级路径。
  4. **Root 提权链路（`abcd06.charAt(4)=='1'`）**：通过字符串拆解混淆执行 `Runtime.exec("spyandroidsu".replace("spyandroid", ""))` 尝试调用 `su` 获取超级用户权限。
* **真实诱骗原话 / 界面文案**：

> **【设备管理器空说明构造（`ysszamqyia7$1.run`）】**
> * `putExtra("android.app.extra.ADD_EXPLANATION", BuildConfig.FLAVOR)`（显式传入空字符串，隐藏设备管理器权限申请原因）

![阶段 2 实景（本机实拍）：SHA-256 前缀 7c87a510ff43 真机 UTG 10 帧实采，依次展示 AppName 在系统权限复核页索要 8 组敏感权限、弹出兼容性警示框、在应用抽屉中呈现 AppName 图标以及进入系统 App info 页查看其敏感权限与存储占用状态](../../../../assets/samples/android/7c87a510ff43_utg_storyboard.png)

#### 阶段 3：仿冒社交登录界面窃取账号凭据

* **行为序列与强迫交互**：
  1. 除无障碍与系统级提权外，样本内部还预置了仿冒 Facebook 与 `golo` 品牌的钓鱼登录布局（`res/layout/act_16.xml` 使用 `facebookk` 图标，`res/layout/act_26.xml` 使用 `golo` 图标，部分品牌字符串以 `"spyandroidFacebspyandroidook"` 经 `String.replace("spyandroid", "")` 在运行期还原为 `"Facebook"`）。
  2. 受害者在仿冒界面输入账号密码并点击登录按钮（`@id/login`，绑定 `onClick=save`）后，木马调用 `saveLog()` 将输入凭据拼接为 `user:/pass:` 格式写入本地文件，同时内置 `res/layout/sshat.xml` 构建仿聊天远程会话窗口。
* **真实诱骗原话 / 界面文案**：

> **【仿冒 Facebook / golo 钓鱼登录页文案（`res/layout/act_16.xml`、`act_26.xml`）】**
> * `"Login"`（登录）
> * `" New user ? Register Here "`（新用户？在此注册）
> * `" Forgot password ? "`（忘记密码？）
> * `"Sign in"`（登录）
>
> **【远控聊天窗口提示文案（`res/layout/sshat.xml`）】**
> * `"Write a message"`（输入消息）

#### 阶段 4：全事件无障碍接管、屏幕录制与 C2 远控收割

* **行为序列与强迫交互**：
  1. 一旦无障碍服务 `yps.eton.application.ysszamqyia1` 在系统设置中被开启，系统回调 `onServiceConnected()` 将其配置为 `flags=89`、`eventTypes=-1`、`feedbackType=16` 的全局通配监听服务，并通过 `AccessibilityNodeInfo` 按 ID/文本定位控件以及投射 `type_accessibility_overlay` 覆盖层。
  2. 样本同步集成 `MediaProjection` + `VirtualDisplay` 屏幕录制与截屏、锁屏 PIN 探测（`keyguard_pin_check`）、设备管理器锁屏/改密/擦除数据、动态 DEX 加载（`dynamic_dex_loader`）、内嵌载荷 `raw/google.apk` 以及短信/通话/通讯录/录音全量窃取能力，并将窃取数据通过 `assdsiwi.ddns.net:1515` 回传至 C2 服务器。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **容器与明文可读性**：未加壳标准 APK，含 1 个未加密 DEX 文件（`2,807,128` 字节），无商用加壳特征；`AndroidManifest.xml` 实测声明 35 项权限（原归档统计含衍生权限共 57 项），明文命中 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`MediaProjection`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`。
* **跨国证书与模板复用实证**：
  * 签名证书（`arshad.alkaabi96@gmail.com` / 伊拉克迪瓦尼亚省）与同库前序捕获的其他 `SpyMax` 样本共享完全一致的私钥指纹，而包名 `yps.eton.application` 又与阿尔及利亚证书 `SpyNote` 样本同源，印证地下 RAT 生成器模板与证书的跨地区复用。
* **字符串拆解混淆与高危原语**：
  * 关键敏感字符串采用 `"spyandroid"` 占位符在运行期通过 `String.replace("spyandroid", "")` 还原（如 `"spyandroidsu"` → `"su"`、`"spyandroidFacebspyandroidook"` → `"Facebook"`）。
  * DEX 明文命中 `a11y_find_by_id`、`a11y_find_by_text`、`device_admin_lock`、`device_admin_reset_pwd`、`device_admin_wipe`、`dynamic_dex_loader`、`keyguard_pin_check`、`mediaprojection_capture`、`type_accessibility_overlay`、`virtual_display`。
* **关键代码锚点**：
  * 启动入口与位串并发控制：`yps.eton.application.ysszamqyia7#onCreate`、`ysszamqyia7$1#run`、`ysszamqyia19#pkfvgtngbzwgeqjureag00`
  * 无障碍服务注册：`yps.eton.application.ysszamqyia1#onServiceConnected`
  * 资源与钓鱼布局：`res/values/strings.xml#abcd03`、`res/layout/act_16.xml`、`res/layout/act_26.xml`、`res/layout/sshat.xml`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Commercial Surveillanceware Operators Latest to Take Advantage of COVID-19 (Lookout)](https://blog.lookout.com/commercial-surveillanceware-operators-latest-to-take-advantage-of-covid-19)
* **真实下载样本**：
  * `SpyMax` APK（SHA-256：`7c87a510ff43866ba135c3ab6623b1fab5d6924d6238daafc68276eda8c55bf6`）：
    * 样本总库归档：[SpyMax_7c87a510ff43866b.apk](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyMax_7c87a510ff43866b.apk)
    * 原始样本文件：[SpyMax__7c87a510ff.apk](file:///C:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/SpyMax__7c87a510ff.apk)
    * 本地静态审计与 UTG 目录：[静态审计报告.md](file:///C:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/SpyMax__7c87a510ff/静态审计报告.md)
    * 关联主事件档案：[SpyMax衍生木马Craxs Rat伪装东南亚电商与反诈及交友应用采用L3分步指引诱导开启无障碍远控.md](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/wiki/[高危权限诱导]%20Permission%20Inducement/[事件]%20SpyMax衍生木马Craxs%20Rat伪装东南亚电商与反诈及交友应用采用L3分步指引诱导开启无障碍远控.md)
