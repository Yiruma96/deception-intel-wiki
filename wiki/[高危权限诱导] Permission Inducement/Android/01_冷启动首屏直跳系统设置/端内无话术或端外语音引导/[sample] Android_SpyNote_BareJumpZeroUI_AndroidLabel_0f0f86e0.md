# [sample] Android SpyNote（Android）冷启动自销毁零文案裸跳无障碍设置与双锁控权案

* **攻击类型**：高危权限诱导 · Android 远控木马、冷启动自销毁零界面裸跳无障碍、设备管理器防卸载与云控开关远控
* **活跃时间与地区**：2020 年样本（`MalRadar_2014_2021` 样本池，关联面向叙利亚目标的网络钓鱼与监控行动） · 未加壳单 DEX 标准 APK（1 个 `classes.dex` 共 `2,807,128` 字节，`targetSdkVersion=22`）
* **涉事软件与样本**：
  * **伪装应用名 / 无障碍列表服务名 / 包名**：`Android` / `Android`（服务 `yps.eton.application.ysszamqyia1` 未配置 `android:label` 与 `android:description`，系统无障碍列表回退显示应用名 `Android`）/ `yps.eton.application`
  * **签名证书主题**：`Email Address: ilhak0101@gmail.com, Common Name: MAP, Organizational Unit: ConvertNB, Organization: makeapp, Locality: alger centre, State/Province: alger, Country: DZ`（阿尔及利亚自签证书，字符串资源 `@string/abcd04` 含署名 `Hamodi`）
  * **恶意家族**：`SpyNote`
  * **C2 基础设施**：`82.137.218.185`（硬编码于 `res/values/strings.xml` `@string/abcd00`，支持远端下发覆盖控制串 `abcd06`）
  * **高危权限与组件**：Manifest 核心权限集口径 `57` 项（离线字节清单声明 `35` 项），包含 `BIND_ACCESSIBILITY_SERVICE`（`yps.eton.application.ysszamqyia1`）、`BIND_DEVICE_ADMIN`（`ysszamqyia2`，配置 `@raw/android`）、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`CALL_PHONE`、`PROCESS_OUTGOING_CALLS`、`CAMERA`、`RECORD_AUDIO`，以及 `MediaProjection` 录屏、`VirtualDisplay`、`Keyguard` PIN 检测与 `DexClassLoader` 动态加载原语
  * **样本 SHA-256**：`0f0f86e025dd5ad4426d7324e589a0fa6bcb5eace56c17f7c54c0cfdecff276a`（本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyNote_0f0f86e025dd5ad4.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冒充「Android」系统组件诱导侧载与低版本权限审查页集中索权

* **行为序列与强迫交互**：
  1. 样本将应用名称硬编码为 `"Android"`（`@string/app_name` 与 `@string/abcd03`），配合包名 `yps.eton.application` 冒充系统自身组件诱导受害者侧载安装。
  2. 因 `targetSdkVersion=22`，真机/模拟器运行实采中启动即弹出深色主题系统权限审查页面 `Choose what to allow Android to access`，默认勾选开启 `Location`、`Contacts`、`Call logs`、`Phone`、`Files and media`、`SMS`、`Camera`、`Microphone` 共 8 类高危权限开关，诱导用户点击 `Continue` 一次性放行。
* **真实诱骗原话 / 界面文案**：

> **【应用与服务伪装名称（`res/values/strings.xml`）】**
> * 桌面与组件标签（`@string/app_name` / `@string/abcd03`）：`"Android"`
>
> **【真机运行时权限审查页文案（`0f0f86e025dd` 实采画面）】**
> * 页面标题：`"Choose what to allow Android to access"`（“选择允许 Android 访问的内容”）
> * 底部按钮：`"Cancel"` / `"Continue"`（“取消” / “继续”）

![阶段 1 实景（本机实拍）：应用伪装为 Android 触发系统运行时权限审查页，默认全开位置、通讯录、通话记录、电话、文件与媒体、短信、相机及麦克风权限开关](../../../../assets/samples/android/0f0f86e025dd_emu_step1.png)

#### 阶段 2：冷启动瞬间 `finish()` 自销毁并延时 1.5 秒裸跳系统无障碍设置页

* **行为序列与强迫交互**：
  1. 用户点击桌面图标 `"Android"` 后，Launcher Activity `yps.eton.application.ysszamqyia7`（配置 `excludeFromRecents=true`）在 `onCreate()` 中不调用 `setContentView()`，首条语句即执行 `finish()` 销毁自身界面，随后调用 `Thread.sleep(1500L)` 并通过 `izezqztvpopulbhmjqvg()` 将自身启动组件设置为 `COMPONENT_ENABLED_STATE_DISABLED`（抹除桌面入口）。用户在视觉上仅经历“点击图标闪退，1.5 秒后直接落入系统设置页”。
  2. 在 `onStart()` 中调用 `pkfvgtngbzwgeqjureag()` 启动线程 `ysszamqyia7$1.run()`，读取 `res/values/strings.xml` 中 5 位配置串 `abcd06`（默认 `"10000"`，且可被远端 `82.137.218.185` 下发内容 `saveRES` 覆盖）。当无障碍开关位 `abcd06.charAt(1)=='1'` 成立且服务尚未开启（`ysszamqyia0.tzjquxmaybrwoyyijjpd==false`）时，直接以 `FLAG_ACTIVITY_NEW_TASK`（`0x10000000`）拉起 `android.settings.ACCESSIBILITY_SETTINGS`。后台服务侧亦在 `ysszamqyia19.pkvgtngbzwgeqjureag00()` 保留同构跳转逻辑供云控再次拉起。
  3. 系统无障碍列表中出现一条未配 `android:label` 与 `android:description`、仅回退显示应用名 `"Android"` 的裸服务条目，借系统设置页原生外观充当“诱导提示”；若用户拒绝并返回，该样本在 `onResume()` 仅重跑状态回写 `eflobknlcjtaefcmmgjt()` 而非死循环重跳，但因启动组件已被禁用，再次点击桌面图标通常表现为无响应或闪退。
* **真实诱骗原话 / 界面文案**：应用侧零自绘弹窗、零说明文案、零取消入口；系统无障碍服务列表仅回退显示服务名称 `"Android"`，描述说明区域完全空白。

#### 阶段 3：同步拉起无说明设备管理器激活页与同序列跨窗催权参照

* **行为序列与强迫交互**：
  1. 在同一线程 `ysszamqyia7$1.run()` 中，当 `abcd06.charAt(3)=='1'` 且设备管理器未激活（`ysszamqyia15.yzjsjlwtxfqjqwqyhxtf()==false`）时，样本同步通过 `startActivityForResult(..., 100)` 拉起 `android.app.action.ADD_DEVICE_ADMIN` 激活设备管理员组件 `ysszamqyia2`（策略配置 `@raw/android`），且刻意将 `android.app.extra.ADD_EXPLANATION` 设为 `BuildConfig.FLAVOR`（空字符串），使用户看不到任何激活原因。
  2. 当 `abcd06.charAt(4)=='1'` 时，进一步触发 `MyRoohabfdtidhodlsopviuhd()` 执行附加检查或动作。
  3. 参照同序列跨窗催权机制，在系统无障碍服务列表上方可并发叠加顶部通知提示卡（`"Update / Attention required"`）并串接后台常驻权限请求框（`"Let app always run in background?"`），形成“无障碍服务 + 设备管理器”防卸载、防撤权双重锁。
* **真实诱骗原话 / 界面文案**：

> **【设备管理器激活说明字段（`ysszamqyia7$1.run`）】**
> * `putExtra("android.app.extra.ADD_EXPLANATION", BuildConfig.FLAVOR)`（显式传入空字符串）
>
> **【同序列系统无障碍列表与跨窗催权参照界面文案（`d079d95e295d` 参照画面）】**
> * 顶部通知卡片：`"Update"` / `"Attention required"`（“更新 / 需要关注”）
> * 后台常驻弹窗：`"Let app always run in background?"`（“允许应用始终在后台运行吗？”），选项 `"Deny"` / `"Allow"`（“拒绝” / “允许”）

![阶段 3 实景（同序列机制参照）：系统无障碍服务列表页顶部并发叠加跨窗通知提示卡与后台常驻权限请求弹窗的同序列机制参照](../../../../assets/samples/android/d079d95e295d_emu_step2.png)

#### 阶段 4：无障碍获权后全局读屏、远程锁机擦除与 C2 悬浮窗劫持

* **行为序列与强迫交互**：
  1. 一旦用户在系统无障碍列表中启用 `"Android"` 服务 `yps.eton.application.ysszamqyia1`，系统完成绑定并持续触发 `onAccessibilityEvent()` 回调。
  2. 借助 DEX 中实测命中的 `a11y_find_by_id`、`a11y_find_by_text`、`type_accessibility_overlay`、`mediaprojection_capture`、`virtual_display`、`keyguard_pin_check`、`dynamic_dex_loader` 以及 `device_admin_lock`、`device_admin_reset_pwd`、`device_admin_wipe` 等高危原语，木马可在后台实施屏幕录制、锁屏密码探测、远端 C2（`82.137.218.185`）实时下发 `TYPE_APPLICATION_OVERLAY` 悬浮窗覆盖、短信与通讯录窃取、通话监听及远程锁机擦除。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（获权后悬浮窗与指令内容由远端 C2 `82.137.218.185` 实时下发）。

---

### 真实样本静态逆向与代码对抗特征

* **容器与可读性**：未加壳标准单 DEX APK（1 个明文 `classes.dex` 共 `2,807,128` 字节，无商用加壳特征），Manifest 与 DEX 控制流均静态明文可读，未使用 WebView 或本地 HTML 引导页。
* **身份错配与控制流混淆**：
  * **“Android” 同名隐身与无描述裸服务**：`app_name` 与 `abcd03` 均硬编码为 `"Android"`；无障碍服务 `ysszamqyia1` 刻意省略 `android:label` 与 `android:description` 及独立 XML 元数据，规避系统风险说明呈现（Manifest 静态配置 `canRetrieveWindowContent=False`、`canPerformGestures=False`、`isAccessibilityTool=False`，全局通配监听窗口）。
  * **标识符混淆与垃圾控制流**：所有业务类与方法名均采用无意义随机小写串（如 `ysszamqyia1`、`pkfvgtngbzwgeqjureag`、`izezqztvpopulbhmjqvg`、`eflobknlcjtaefcmmgjt`），并插入大量 `charAt` 开关分支与死循环垃圾代码干扰分析。
* **核心代码与机制锚点**：
  * **冷启动自销毁与自禁用**：`yps.eton.application.ysszamqyia7.onCreate()` 立即调用 `finish()` 与 `Thread.sleep(1500L)`；`izezqztvpopulbhmjqvg()` 调用 `PackageManager.setComponentEnabledSetting(ComponentName(this, ysszamqyia7.class), 2, 1)` 禁用入口组件。
  * **双路径无障碍与设备管理触发**：`ysszamqyia7$1.run()` 与服务侧同构副本 `yps.eton.application.ysszamqyia19.pkvgtngbzwgeqjureag00()` 依据 `res/values/strings.xml` 的 `abcd06` 位串发起 `android.settings.ACCESSIBILITY_SETTINGS` 与 `ADD_DEVICE_ADMIN`。
  * **远控配置锚点**：`res/values/strings.xml` 明文存储 C2 地址 `abcd00="82.137.218.185"`、署名 `abcd04="Hamodi"` 及开关位串 `abcd06="10000"`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Nation-State Mobile Malware Targets Syrians with COVID-19 Lures (Lookout, MalRadar 样本同源标识)](https://blog.lookout.com/nation-state-mobile-malware-targets-syrians-with-covid-19-lures)
* **真实下载样本**：
  * 样本来源：`MalRadar_2014_2021` 样本池
  * 样本 SHA-256：`0f0f86e025dd5ad4426d7324e589a0fa6bcb5eace56c17f7c54c0cfdecff276a`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyNote_0f0f86e025dd5ad4.apk`
