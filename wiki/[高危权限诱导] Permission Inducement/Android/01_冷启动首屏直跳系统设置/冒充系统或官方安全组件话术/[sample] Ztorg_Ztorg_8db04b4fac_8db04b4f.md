# [sample] Ztorg（LocationServices）Android 权限诱导与二阶段加密载荷静态剖析（8db04b4fac4c）

* **攻击类型**：高危权限诱导 · Android 无障碍服务与设备管理器双重伪装诱导（冷启动无界面静态加壳 + 二阶段 XOR 加密 DEX 动态装载）
* **活跃时间与地区**：2017 年（源自 `MalRadar_2014_2021` 样本池及卡巴斯基 Securelist 2017 年 `Ztorg` 披露报告） · 地区与具体感染规模原样本档案未单独披露（同池共收录 `Ztorg` 家族样本 5 个）
* **涉事软件与样本**：伪装桌面应用名 `LocationServices`（无障碍服务与设备管理器标签 `Daemon Service`，说明 `Daemon`） · 包名 `com.android.musitk.in` · `targetSdkVersion=25` · 恶意家族 `Ztorg` · 无障碍服务类名 `com.android.musitk.in.sr.BAService`（`canRetrieveWindowContent=False`、`canPerformGestures=False`、`isAccessibilityTool=False`，全局通配未限定 `packageNames`） · 设备管理器接收器 `com.android.musitk.in.re.MDAReceiver` · 后台服务 `com.android.musitk.in.sr.CService` · 共现高危权限 `BIND_DEVICE_ADMIN`、`CAMERA`、`PACKAGE_USAGE_STATS`、`SYSTEM_ALERT_WINDOW`、`SYSTEM_OVERLAY_WINDOW`、`WRITE_SETTINGS`、`DISABLE_KEYGUARD`、`INSTALL_PACKAGES`、`DELETE_PACKAGES`、`ACCESS_SUPERUSER` · SHA-256 `8db04b4fac4cd4368a85dfad85e16e9acadc301700532302687dc273f028bdbd` · 本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Ztorg_8db04b4fac4cd436.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动无界面跳转桌面与静默后台拉起

* **行为序列与强迫交互**：
  1. 样本以 `LocationServices` 为桌面显示名安装到 Android 设备，入口 Activity 为 `com.android.musitk.in.Main`（配置 `@android:style/Theme.NoDisplay` 且 `noHistory=true`），不在界面绘制任何布局或诱导弹窗。
  2. 用户或系统触发 `LAUNCHER` 入口后，`Main.onCreate()` 在 `d.c(this)==0` 时直接执行 `finish()`，并以 `ACTION_MAIN` + `CATEGORY_HOME` 立即返回系统桌面；`onResume()` 末尾亦无条件调用 `finish()`，在表面上呈现“点击图标无界面闪退回桌面”的隐蔽表象。
  3. 与此同时，`Main.onCreate()` 启动后台服务 `com.android.musitk.in.sr.CService` 并调用壳入口 `a.a.a.g.a(this)`，随后在 `a.a.a.g.e()` 中从外部存储拷贝载荷文件到应用私有目录 `getFilesDir()`。
* **真实诱骗原话 / 界面文案**：主包在冷启动阶段不渲染任何可见文本或弹窗；仅在 `AndroidManifest.xml` 中将桌面应用名设为系统风格名称：

> **【桌面应用图标名称（`AndroidManifest.xml` `application android:label`）】**
> * `"LocationServices"`（定位服务）

![阶段 1 实景（本机动态实采）：Ztorg（8db04b4fac4c）多次尝试启动后均无前台应用界面弹出，持续停留在 NexusLauncher 桌面并静默探测后台接收器组件](../../../../assets/samples/android/8db04b4fac4c_utg_storyboard.png)

#### 阶段 2：二阶段加密 DEX 装载与远端动态引导触发

* **行为序列与强迫交互**：
  1. 一阶段主包（`classes.dex`）仅充当加载器与转发壳，静态搜索 `ACTION_ACCESSIBILITY_SETTINGS`、`ACTION_APPLICATION_DETAILS_SETTINGS`、`android.settings` 均零命中，包内亦无引导 `Dialog`、`WebView` 或 HTML 页面。
  2. 壳入口 `a.a.a.g.e()` 与 `a.a.a.a.c()` 对外部存储拷贝至 `getFilesDir()` 的加密载荷执行“首尾 5 字节校验 + 10 字节密钥异或 + 去除 30 字节头尾”的自定义解密，再通过 `DexClassLoader` 动态加载二阶段 DEX；同时 `a.a.a.c.a()` 包含网络下载逻辑（`com.b.a.a`）与 4 小时节流控制，可进一步从远端下发二阶段引导页面或配置。
  3. 真正的权限引导界面（`Activity` / `Dialog` / 悬浮窗）及系统设置页跳转指令全部封装于运行期解密加载的二阶段 DEX 中，由 `Main` 退回桌面后在后台择机弹出引导界面将受害者引向系统无障碍设置。
* **真实诱骗原话 / 界面文案**：主包静态资源内不含任何引导说明或恐吓弹窗文字，具体诱导文案位于运行期解密的二阶段载荷内，静态无法还原。

#### 阶段 3：系统无障碍列表与设备管理器身份伪装授权

* **行为序列与强迫交互**：
  1. 当二阶段载荷将用户引导至系统“设置 → 无障碍 → 已下载的服务”列表，或触发激活设备管理器系统弹窗时，系统界面展示的均是与桌面名 `LocationServices` 毫无关联的通用守护名称。
  2. `AndroidManifest.xml` 中无障碍服务 `com.android.musitk.in.sr.BAService` 与设备管理器接收器 `com.android.musitk.in.re.MDAReceiver` 共用同一对资源字符串（`acc_title` 与 `acc_desc`），使受害者在系统列表中无法把“守护服务”与此前安装的 `LocationServices` 对应起来。
  3. 用户被要求在系统无障碍服务列表或设备管理器弹窗中开启/激活该条目；主包已声明 `SYSTEM_ALERT_WINDOW` / `SYSTEM_OVERLAY_WINDOW` 权限，具备在二阶段载荷中于系统设置页上方叠放引导遮罩的能力。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表与设备管理器弹窗展示文本（`res/values/strings.xml`）】**
> * 服务/接收器标题（`acc_title`）：`"Daemon Service"`（守护服务）
> * 服务/接收器说明（`acc_desc`）：`"Daemon"`（守护进程）

![阶段 3 实景（同序列 Android 系统授权流转参照，示例条目为 `Protezione Cliente`）：本样本在系统“设置 → 无障碍 → 已下载的服务”中对应展示为 `Daemon Service` / `Daemon`，诱导用户在系统高危权限确认框中授予控制权](../../../../assets/samples/android/0960616a0aeb_utg_storyboard.png)

#### 阶段 4：无障碍事件全量反射外派与守护保活

* **行为序列与强迫交互**：
  1. 一旦用户开启 `Daemon Service` 无障碍权限，主包内的 `com.android.musitk.in.sr.BAService` 监听全局所有应用（未限定 `packageNames`），在 `onAccessibilityEvent()` 回调中不执行本地业务逻辑，而是先调用 `a.a.a.g.a().a()` 探测二阶段载荷是否就绪。
  2. 若二阶段载荷尚未装载，则调用 `b(this)` 触发装载流程；随后通过 `g.a(this).a(service, event)` 将 `AccessibilityService` 实例与无障碍事件全量反射转发给二阶段载荷执行后续监控与操控。
  3. `BAService.onAccessibilityEvent()` 内置 `Math.abs(now - last) > 1800000`（30 分钟节流）机制，周期性拉起 `Main` 维持活跃；同时样本还携带 `4` 个 `:daemonServiceN` 进程守护组件、`libdaemon_api20/21.so` 以及 `assets/armeabi/daemon`（9,444 字节 ELF 守护二进制），配合设备管理器（`BIND_DEVICE_ADMIN`）及 `INSTALL_PACKAGES` / `DELETE_PACKAGES` / `DISABLE_KEYGUARD` / `ACCESS_SUPERUSER` 等声明权限支撑驻留与后续恶意动作。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **主包静态隐蔽与无界面入口**：
  * `com.android.musitk.in.Main` 使用 `@android:style/Theme.NoDisplay` 与 `noHistory=true`，`onCreate()` 内在 `d.c(this)==0` 时 `finish()` 并以 `ACTION_MAIN` + `CATEGORY_HOME` 返回桌面，`onResume()` 末尾无条件 `finish()`。
  * 主 `classes.dex` 中全部类名与方法名常量均以字节数组形式经 `a.a.c.e.a(byte[])` 在运行期解密，规避静态字符串检索。
* **二阶段载荷解密与动态装载链**：
  * `a.a.a.g#e`：从外部存储拷贝载荷至 `getFilesDir()`。
  * `a.a.a.a#c`：执行“首尾 5 字节校验 + 10 字节密钥 XOR + 去除 30 字节头尾”解密后通过 `DexClassLoader` 动态加载。
  * `a.a.a.c#a`：封装 `com.b.a.a` 网络下载逻辑并带有 4 小时节流控制。
* **无障碍与设备管理器双重伪装配置**：
  * `AndroidManifest.xml` 中 `com.android.musitk.in.sr.BAService`（`android:label="@string/acc_title"`）与 `com.android.musitk.in.re.MDAReceiver`（`BIND_DEVICE_ADMIN`）同时复用 `res/values/strings.xml` 第 3–4 行 `acc_title="Daemon Service"`、`acc_desc="Daemon"`（经 `res/xml/mms_config.xml` 引用为 `android:description`），且桌面应用名使用 `LocationServices`，三处身份完全割裂。
  * `BAService#onAccessibilityEvent`：直接通过 `a.a.a.g.a(service, event)` 将事件转发至二阶段加密载荷，并内置 1,800,000 ms（30 分钟）节流拉起 `Main`。
* **本地原生守护组件**：
  * `assets/armeabi/daemon` 经核验为 9,444 字节 ELF 可执行文件（非 DEX），配合 `libdaemon_api20/21.so` 及 4 个 `:daemonServiceN` 组件实现进程保活。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Ztorg: Money for Infecting Your Smartphone (Kaspersky Securelist)](https://securelist.com/ztorg-money-for-infecting-your-smartphone/78325)
* **真实下载样本**：
  * SHA-256：`8db04b4fac4cd4368a85dfad85e16e9acadc301700532302687dc273f028bdbd`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Ztorg_8db04b4fac4cd436.apk`
