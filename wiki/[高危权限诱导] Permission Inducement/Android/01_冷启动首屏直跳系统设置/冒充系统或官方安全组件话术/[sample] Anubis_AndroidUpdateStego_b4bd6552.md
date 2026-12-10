# [sample] Anubis 伪装 Android Update 借图片隐写反射解密二阶段 DEX 诱开无障碍实样（`com.kcyhit.tjdedz` / `b4bd6552`）

* **攻击类型**：高危权限诱导 · Android 银行木马伪装系统更新、图片隐写反射加载二阶段载荷与无障碍服务权限诱骗
* **活跃时间与地区**：2024 年（`MalwareBazaar_2022_2026` 样本池）· 面向英语/泛国际 Android 用户 · 样本大小 `370,274` 字节（内含 1 个未加壳主 DEX `357,348` 字节与 `188,565` 字节高熵加密载荷 `image/mediumcrop`）
* **涉事软件与样本**：
  * **伪装应用与包名**：桌面显示名 `Android Update`（包名 `com.kcyhit.tjdedz`，真实 `Application` 类 `com.hatsdi.tiscpme.rkAOtE`，`targetSdkVersion=27`）
  * **无障碍服务伪装**：服务类名 `com.kcyhit.tjdedz.OgPmKURFy`，无障碍列表显示名 `Active Secure Service`（配置文件 `res/xml/pjmjvpvbevy.xml` 缺失 `android:description`，`settingsActivity` 残留开发模板 `com.example.root.myapplication.MainActivity`）
  * **恶意家族**：`Anubis`
  * **高危权限与敏感组件（Manifest 声明 22 项权限）**：`BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`PACKAGE_USAGE_STATS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`CALL_PHONE`、`RECORD_AUDIO`、`SMS_DELIVER` / `WAP_PUSH_DELIVER` 及 15 项监听开机/亮屏/解锁/安装/短信事件的广播接收器 `ukviwoxpegs.bdmZLEASRteL`
  * **SHA-256**：`b4bd65520d764bea63e2956f63cfe1e79109aa63efc39f3fd938e29df77cf0fd`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Anubis_b4bd65520d764bea.apk`（关联真机 UTG 实测目录：`无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Anubis__b4bd65520d`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装系统更新落地与一阶段 Dropper 反射解密二阶段载荷

* **行为序列与强迫交互**：
  1. 样本将自身桌面应用名伪装为系统更新组件 `Android Update`，然而其 `AndroidManifest.xml` 中声明的 30 余个 `com.kcyhit.tjdedz.*` 组件（包括入口 `LAUNCHER Activity` `com.kcyhit.tjdedz.vfxtsmnymfkv.VazLacq`、无障碍服务 `OgPmKURFy` 与广播接收器 `ukviwoxpegs.bdmZLEASRteL`）在明文 `classes.dex` 中完全缺失，且 15 个 `res/layout/*.xml` 均为 104 字节空壳、`res/drawable/ndtmprlsq.jpg` 为 0 字节占位、`res/values/strings.xml` 仅含一条无意义占位串 `actTest`。
  2. 用户点击桌面 `Android Update` 图标冷启动后，进程率先执行异源 `Application` 类 `com.hatsdi.tiscpme.rkAOtE#onCreate`，立即构造解密器 `com.hatsdi.tiscpme.izEMFNpwhrNV` 并调用 `qxACAmGXDfo(Application)`。
  3. 解密器读取索引文件 `image/firstlist.txt`（内容仅指向 `image/mediumcrop`）及 4 个 36–43 字节的随机字母配置分片，将 `image/mediumcrop` 中 `188,565` 字节高熵密文（文件头 `91 e0 02 00`）解密并通过 `qxACAmGXDfo()` 反射加载二阶段 DEX 类，在运行期动态激活引导界面与木马逻辑。
* **真实诱骗原话 / 界面文案**：

> **【桌面启动器伪装名称】**
> * `"Android Update"`（“安卓更新”）

#### 阶段 2：静默直跳系统无障碍列表与匿名化伪装诱导开启

* **行为序列与强迫交互**：
  1. 二阶段载荷在运行期直接拉起系统 `Accessibility`（无障碍）设置页面，明文包内不提供任何前置功能说明或跳过入口。
  2. 真机动态 UTG 实测显示，系统 `DOWNLOADED APPS` 列表下出现绿色安卓机器人图标的 `Active Secure Service` 条目，初始状态为 `Off`（关闭）。
  3. 点入 `Active Secure Service` 服务详情页后，仅展示 `Use Active Secure Service` 总开关与 `Active Secure Service shortcut`（Hold volume keys）快捷方式，下方明确显示 `"No description provided."`——攻击者刻意省略 `android:description` 以隐藏高危用途说明，仅凭“Active Secure Service”字面安全感诱导受害者授权。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务列表伪装名称】**
> * `"Active Secure Service"`（“活动安全服务”，`android:description` 缺失，详情页显示 `"No description provided."`）

![阶段 2 实景（本机实拍）：系统 Accessibility 设置列表页中 DOWNLOADED APPS 栏出现伪装为 Active Secure Service 的恶意服务条目（状态为 Off）](../../../../assets/samples/android/b4bd65520d76_raw_frame.png)

#### 阶段 3：系统全控制风险提示、拒权后跨窗请求后台常驻与居中 Toast 追压

* **行为序列与强迫交互**：
  1. 当用户尝试开启 `Active Secure Service` 时，系统弹出风险确认弹窗提示该服务将获得完全控制设备权限（`View and control screen` 与 `View and perform actions`），真机自动化测试点击 `Deny` 拒权。
  2. 拒权返回后，恶意样本在 `+2.0s` 内迅速将前景切换至系统电池优化白名单请求弹窗（`Let app always run in background?`），以 `Android Update` 名义索要忽略电池优化（`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`）常驻权限。
  3. 当测试再次拒绝该后台请求后，在 `+10.5s` 时样本仍驻留并叠加上一层居中悬浮 Toast 提示 `"Enable access for 'Active Secure Service'"`，持续将受害者视线引导回无障碍服务授权动作。
* **真实诱骗原话 / 界面文案**：

> **【跨窗居中 Toast 诱导文案（真机实拍提取）】**
> * `"Enable access for 'Active Secure Service'"`（“为 ‘Active Secure Service’ 启用访问权限”）

![阶段 3 实景（本机实拍）：7 帧真机 UTG 完整行为序列——依次经历系统无障碍列表、无描述详情页、全控制权限拒绝，随后跳转以 Android Update 名义索要后台常驻并叠加居中 Toast 提示 Enable access for 'Active Secure Service'](../../../../assets/samples/android/b4bd65520d76_utg_storyboard.png)

#### 阶段 4：获权后全窗口内容窃取、广播自启驻留与金融覆盖劫持

* **行为序列与强迫交互**：
  1. 一旦受害者在循环施压下开启 `Active Secure Service`，`com.kcyhit.tjdedz.OgPmKURFy` 即依据 `res/xml/pjmjvpvbevy.xml` 激活 `canRetrieveWindowContent=true`、全窗口事件监听（`typeWindowContentChanged | typeWindowStateChanged`）与 `flagIncludeNotImportantViews | flagReportViewIds`，实时捕获前台窗口文本与控件 ID。
  2. 配合 `SYSTEM_ALERT_WINDOW` 悬浮窗、`PACKAGE_USAGE_STATS` 应用使用情况监听、`SMS_DELIVER` / `READ_SMS` / `RECEIVE_SMS` / `SEND_SMS` 短信接管能力，以及监听开机（`BOOT_COMPLETED`）、亮屏（`SCREEN_ON`）、解锁（`USER_PRESENT`）和包安装（`PACKAGE_ADDED`）的 15 项广播接收器 `bdmZLEASRteL`，木马可在后台长期驻留并执行典型 Anubis 银行覆盖层劫持与短信验证码窃取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（二阶段载荷内动态构建）。

---

### 真实样本静态逆向与代码对抗特征

* **一阶段 Dropper 与图片隐写反射加载**：
  * 唯一 `classes.dex` 仅含 41 个高度混淆类（`com.hatsdi.tiscpme` / `com.jegeqkhn.jegeqkhn`），方法体经控制流平坦化处理并伪造 API 方法名（如 `flushdata`、`enumElements`）。
  * 核心加载链为 `com.hatsdi.tiscpme.rkAOtE#onCreate` -> 构造 `com.hatsdi.tiscpme.izEMFNpwhrNV` -> `qxACAmGXDfo(android.app.Application)` -> 读取 `image/firstlist.txt` 索引的 `image/mediumcrop` 密文并经 `qxACAmGXDfo(byte[])` 与 `qxACAmGXDfo(InputStream, boolean)` 解密 -> `qxACAmGXDfo()` 反射取 `Class` 执行二阶段载荷。
* **无障碍配置与多组件隐匿（`res/xml/pjmjvpvbevy.xml`）**：
  * 服务 `com.kcyhit.tjdedz.OgPmKURFy` 绑定 `BIND_ACCESSIBILITY_SERVICE`，声明 `canRetrieveWindowContent="true"`、`canPerformGestures="false"`、`isAccessibilityTool="false"`，未限定 `packageNames`（全局通配监听），且完全省略 `android:description`，`settingsActivity` 残留黑产构建模板值 `com.example.root.myapplication.MainActivity`。
  * 多个辅助 Activity 使用空 `android:label=""` 与 `69` 字节 `1x1` 占位图标 `luixbfsajat.png` 以隐藏在最近任务列表，全部组件名均随机化（`OgPmKURFy`、`vfxtsmnymfkv`、`ukviwoxpegs`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无独立外部网页报告（本篇基于本地归档实样静态逆向与真机 UTG 实测分析；关联事件档案见同目录 `[事件] Anubis伪装工具应用上架商店诱开无障碍并劫持数百金融覆盖层.md`）
* **真实下载样本**：
  * 来源池：`MalwareBazaar_2022_2026`
  * SHA-256：`b4bd65520d764bea63e2956f63cfe1e79109aa63efc39f3fd938e29df77cf0fd`
  * 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Anubis_b4bd65520d764bea.apk`
  * 本地原归档实测目录：`无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Anubis__b4bd65520d.apk`、`无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Anubis__b4bd65520d`
