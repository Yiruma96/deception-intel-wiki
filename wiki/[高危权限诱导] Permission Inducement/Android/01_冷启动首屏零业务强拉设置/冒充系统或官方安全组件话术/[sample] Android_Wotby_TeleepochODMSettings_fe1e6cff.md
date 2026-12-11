# [sample] Android 供应链/ODM 签名加壳样本「Wotby」（`fe1e6cff`）冒名系统设置与 `BaseDexClassLoader` 注入案

* **攻击类型**：高危权限诱导 · Android 供应链/白牌 ODM 设备预装风险样本、全量冒名系统 `com.android.settings` 入口、隐藏加密资产解密及 `BaseDexClassLoader` 反射注入二阶段载荷
* **活跃时间与地区**：2020 年披露并归档（关联 Malwarebytes 2020-07 Lifeline 补助项目预装恶意手机调查报告及 `MalRadar_2014_2021` 样本池） · APK 体积 `37,823,070` 字节（含 `1,803` 个 ZIP 条目，包含 `classes.dex` 与 `classes2.dex` 双 DEX，无原生 `.so` 库），具体感染人数与涉案金额未在单包样本档案中披露
* **涉事软件与样本**：
  * **伪装应用与包名**：桌面显示名 `Settings`（复用 AOSP 字符串 `@7F0E027F`） / 冒用系统包名 `com.android.settings`（`targetSdk=25`、`versionName="7.1.1"`，Manifest 声明 `sharedUserId="android.uid.system"`、`coreApp="true"`、`original-package`、`requiredForAllUsers`）
  * **入口与恶意加载器类**：`<application android:name="com.sek.dap.Apps">`（一阶段 Loader 含 `com.sek.dap.a~e`）、二阶段反射目标 `com.sek.apps.AppsDataApplication#initData(Context)`
  * **签名证书**：APK 深度解析记录为深圳白牌方案商 `Teleepoch` 证书（`Email Address: teleepoch@teleepoch.com, Common Name: teleepoch, Organizational Unit: SoftwareDept, Organization: Teleepoch, Locality: Shenzhen`；注：离线磁盘截断清单检查未包含该字段佐证）
  * **恶意家族**：`Wotby`
  * **声明高危权限与能力命中**：原档记录声明 78 项系统级权限；本地字节实测命中共现高敏接口与权限：`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`、`READ_CONTACTS`、`PACKAGE_USAGE_STATS`、`CALL_PHONE` 以及 `AccessibilityService` / `AccessibilityNodeInfo`（注：Manifest 未直接声明恶意 `AccessibilityService`，包内 AOSP `Settings` 框架代码自带系统设置相关引用）
  * **SHA-256**：`fe1e6cff49e218e2eab8f96ef92817f217127fbf21d4a010092597986874b2ed`（本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Wotby_fe1e6cff49e218e2.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：全量复用系统「Settings」身份并抢占系统设置启动入口

* **行为序列与强迫交互**：
  1. 样本以白牌 ODM 供应链/系统级组件形式存在，直接盗用 `com.android.settings` 包名，在 `AndroidManifest.xml` 中全量复用 AOSP `Settings` 图标、主题、多套 `res/xml/accessibility_settings*.xml` 与 `res/layout/enable_accessibility_service_dialog_content.xml` 原生资源界面作为外层掩护，并借助 `activity-alias name="Settings"` 同时抢占桌面 `LAUNCHER` 与 `android.settings.SETTINGS` 系统入口。
  2. 与官方 AOSP 系统设置不同，其 `<application android:name>` 被篡改为非 AOSP 入口类 `com.sek.dap.Apps`，同时声明 `sharedUserId="android.uid.system"`、`coreApp="true"`、`original-package` 与 `requiredForAllUsers`，伪装成具备系统特权的出厂核心应用。
* **真实诱骗原话 / 界面文案**：

> **【桌面与伪装入口显示名称（`resources.arsc @7F0E027F`）】**
> * `"Settings"`（“设置”）

#### 阶段 2：进程冷启动即无界面解密 `/.err8.log` 并反射注入二阶段 DEX

* **行为序列与强迫交互**：
  1. 当进程启动触发 `com.sek.dap.Apps#onCreate()` → `init()` 时，一阶段 Loader 在无任何可见界面提示的情况下（仅输出 `Log.e("Test", "--ERR3 AppsDataApplication: ~111/222")` 调试日志），由 `com.sek.dap.a.<init>()` 读取隐藏密文文件 `/.err8.log` 并与 `/.08.log` 比对校验。
  2. 随后代码调用 `com.sek.dap.d.a`（基于 `MessageDigest`）完成解密，并由 `com.sek.dap.b.a()` 将载荷落盘为 `/.e9.jar` 与 `/.e9.dex`（包内另携带伪装为字体和文本的加密资产 `assets/ti.ttf`、`assets/wiz.txt` 与 `small.ttf`）。
  3. 紧接着，`com.sek.dap.c` 在 `<clinit>` 静态块中将内置 Base64 常量解码为注入清单（`/.err8.log,/.e9.jar,/.e9.dex,com.android.content.Context,dexElements,dalvik.system.BaseDexClassLoader,pathList,lib2,libc,/.o.jar,small.ttf`），通过反射修改 `dalvik.system.BaseDexClassLoader` 的 `pathList` / `dexElements` 完成二阶段 DEX 动态注入。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（冷启动一阶段解密与反射注入过程无用户界面输出）。

#### 阶段 3：反射拉起 `AppsDataApplication#initData` 并动态呈现权限引导（静态边界）

* **行为序列与强迫交互**：
  1. 一阶段注入完成后，`com.sek.dap.Apps#init` 直接通过 `Class.forName("com.sek.apps.AppsDataApplication").getDeclaredMethod("initData", Context.class).invoke(...)` 移交控制权。
  2. 由于 `com.sek.apps.AppsDataApplication` 类体并不存在于静态 APK 的 DEX 文件中（一阶段 Manifest 亦未声明独立的恶意 `AccessibilityService`），二阶段载荷解密后动态注册的界面、跳转 `android.settings.ACCESSIBILITY_SETTINGS` 或 `ACTION_APPLICATION_DETAILS_SETTINGS` 的具体触发时机、高仿弹窗文案以及设置页防撤权监听逻辑均位于运行期解密载荷之内，纯静态分析无法直接还原其完整交互文字。
* **真实诱骗原话 / 界面文案**：一阶段静态不可达（包裹内 `resources.arsc` 与 XML 中的 `accessibility_*` 文案及蓝牙/TTS 提示均属于搬运的 AOSP Settings 原生界面，非本样本自定义诱导文本；Android 系统无障碍设置与「允许完全控制设备」高危授权弹窗通用交互参见下方参照序列）。

![阶段 3 实景（同序列系统页参照）：Android 系统无障碍已下载服务列表、服务开关详情页及「Allow ... to have full control of your device?」系统高危授权确认框的真机 UTG 流转参照（图示以 BetterLauncher 系统无障碍页面流转为参照）](../../../../assets/samples/android/69f1433daddd_utg_storyboard.png)

---

### 真实样本静态逆向与代码对抗特征

* **一阶段纯 Loader 与静态边界核验**：
  * APK 体积 `37,823,070` 字节，包含 `classes.dex` 与 `classes2.dex` 双明文 DEX（共 `1,803` 个 ZIP 条目，无原生 `.so` 库，无商业壳特征标签），但恶意二阶段逻辑被加密存储于自定义资产文件中并在运行期加载。
  * 本地磁盘静态扫描可直接命中 `AccessibilityService`、`AccessibilityNodeInfo`、`SYSTEM_ALERT_WINDOW`、`READ_CONTACTS`、`WRITE_SETTINGS`、`PACKAGE_USAGE_STATS` 等关键接口/权限；部分早先元数据所述的 78 项权限计数与 `sharedUserId` / `Teleepoch` 证书在离线截断清单核验中未单独闭环展开，需结合完整 APK 解析与运行期动态 UTG 验证。
* **伪装为字体与日志的加密资产与反射注入链**：
  * `com.sek.dap.a~e` 使用单字母类名混淆，将密文载荷伪装成 `/.err8.log`、`/.08.log`、`small.ttf` 及 `assets/ti.ttf`、`assets/wiz.txt`。
  * `com.sek.dap.c.<clinit>`（1,667 条指令）内嵌 Base64 常量表，解码出 `/.e9.jar`、`/.e9.dex`、`dexElements`、`dalvik.system.BaseDexClassLoader`、`pathList` 实施运行期反射注入，并反射调用外部二阶段类 `com.sek.apps.AppsDataApplication.initData(Context)`。
* **核心代码锚点**：
  * `com.sek.dap.Apps#onCreate` / `#init`
  * `com.sek.dap.a#<init>(Context)` / `#a(Context)`、`com.sek.dap.b#a`、`com.sek.dap.d#a`（`MessageDigest` 解密与写盘）
  * `com.sek.dap.c#<clinit>`（Base64 注入清单解码）
  * `AndroidManifest.xml`（`package="com.android.settings"`、`android:name="com.sek.dap.Apps"`、`activity-alias android:name="Settings"`）

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [We found yet another phone with pre-installed malware via the Lifeline Assistance program (Malwarebytes)](https://blog.malwarebytes.com/android/2020/07/we-found-yet-another-phone-with-pre-installed-malware-via-the-lifeline-assistance-program/)
* **真实下载样本**：
  * 样本来源：`MalRadar_2014_2021` 样本池
  * 样本 SHA-256：`fe1e6cff49e218e2eab8f96ef92817f217127fbf21d4a010092597986874b2ed`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Wotby_fe1e6cff49e218e2.apk`
  * 实测样本与静态审计归档：[Wotby__fe1e6cff49.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Wotby__fe1e6cff49.apk) · [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/Wotby__fe1e6cff49/静态审计报告.md)
