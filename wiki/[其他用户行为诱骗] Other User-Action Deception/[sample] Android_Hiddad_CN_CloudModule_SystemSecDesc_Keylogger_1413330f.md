# [sample] Hiddad 家族伪装「云模块」与「系统安全服务」的中文无障碍键击窃密样本分析

* **攻击类型**：Android 无障碍权限滥用与后台键击窃密木马（伪装系统安全组件 + 动态加载 + 短信通联删除）
* **活跃时间与地区**：2018 年样本（来源池 `MalRadar_2014_2021` / `Pool02_UTG_NoA11y`）；面向中文用户的本土移动安全环境
* **涉事软件与样本**：
  * **伪装应用名**：`云模块`（`res/values/strings.xml` 键值 `show_name`）
  * **伪装系统身份**：`系统安全服务`（无障碍服务描述 `android:description`）
  * **包名与编译目标**：`com.android.boxa`（`targetSdk=20`，`minSdk=9`，共 34 项权限）
  * **无障碍服务类**：`com.android.boxa.HService`（全局通配监听，无 `packageNames` 限制）
  * **隐藏入口与保活组件**：`com.android.boxa.MainActivity`（`Theme.Translucent`，`excludeFromRecents=true`）、`MyReceiver`（监听 `BOOT_COMPLETED`、`CONNECTIVITY_CHANGE`、`SIM_STATE_CHANGED`）、`KService`（action `com.android.start.ac`，`exported=true`）
  * **恶意家族**：`Hiddad-CN-Keylogger`
  * **签名证书**：自签证书 `META-INF/ANDROIDD.RSA`，Subject 为 `Common Name: zsbox, Organizational Unit: zsbox, Organization: zsbox, Locality: Guangzhou, State/Province: Guangdong, Country: CN`
  * **高危权限（共 34 项）**：`BIND_ACCESSIBILITY_SERVICE`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`CALL_PHONE`、`PROCESS_OUTGOING_CALLS`、`CAMERA`、`RECORD_AUDIO`、`PACKAGE_USAGE_STATS`、`WRITE_SETTINGS`，并调用 `MediaProjection`
  * **样本哈希（SHA-256）**：`1413330f18c4237bfdc523734fe5bf681698d839327044d5864c9395f2be7fbe`（体积 `1,774,802` 字节）
  * **本地归档路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Hiddad-CN-Keylogger_1413330f18c4237b.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：透明冷启动与隐蔽后台初始化

* **行为序列与强迫交互**：
  1. 用户点击桌面名为「云模块」的应用图标，或系统触发 `BOOT_COMPLETED`、`CONNECTIVITY_CHANGE`、`SIM_STATE_CHANGED` 广播后，由 `MyReceiver` 间接拉起或直接进入 `com.android.boxa.MainActivity`。
  2. `MainActivity.onCreate()` 采用 `Theme.Translucent` 透明主题且声明 `excludeFromRecents=true`，全程不调用 `setContentView()`，在构造 `new b.a.a(getApplicationContext())` 后立即调用 `finish()` 退出，用户在界面上几乎察觉不到任何启动痕迹。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（主活动透明无界面）。

#### 阶段 2：低 SDK 降级规避与加密二阶段载荷加载

* **行为序列与强迫交互**：
  1. 样本声明 `targetSdk=20`、`minSdk=9`，在早期或兼容环境下安装即获得全部危险权限，规避运行时权限弹窗及 Android 13+ 受限设置管控。
  2. `b.a.a#a(Context)` 在启动时立即枚举已安装应用、读取 GPS 位置、遍历相机并调用 `AudioRecord.startRecording()`，同时按 `_id=?` 删除短信、联系人与通话记录。
  3. 类 `b.a.h#a` 从 `assets/` 目录解密高熵二进制资源（`sx`、`sy`、`dat`、`coso`、`dmnso`、`lc.dat`），并由 `b.a.b$a#a` 经 `DexClassLoader` 注入 `PathClassLoader` 的 `dexElements`；主 DEX 内未见 `ACCESSIBILITY_SETTINGS` 跳转或本地 HTML 引导页，仅存在跳转 `android.settings.USAGE_ACCESS_SETTINGS` 的路径。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（引导逻辑若存在则位于加密二阶段载荷内，主 DEX 未见界面文案）。

#### 阶段 3：系统无障碍列表伪装「系统安全服务」诱骗授权

* **行为序列与强迫交互**：
  1. 应用主 DEX 中不含本地弹窗或 WebView 引导页，但其在 `AndroidManifest.xml` 与 `res/layout/hservice.xml` 中静态注册了无障碍服务 `com.android.boxa.HService`。
  2. 当用户进入「系统设置 → 无障碍 → 已安装服务」列表时，该服务由于未配置独立服务 `android:label`，在列表中回落显示为应用名「云模块」，并将服务说明 `android:description` 设为「系统安全服务」，冒充终端内置安全组件诱骗用户手动打开开关。
* **真实诱骗原话 / 界面文案**：

> **【桌面启动器与应用列表显示名（`res/values/strings.xml#show_name`）】**
> * 「云模块」
>
> **【系统无障碍服务列表说明（`res/values/strings.xml#description` 经 `res/layout/hservice.xml` 绑定）】**
> * 「系统安全服务」

#### 阶段 4：全应用输入文本窃密、录屏与毁证落盘

* **行为序列与强迫交互**：
  1. 无障碍服务获权绑定后，`com.android.boxa.HService.onAccessibilityEvent` 在未限制 `packageNames` 的全局监听状态下，持续处理 `TYPE_VIEW_TEXT_CHANGED(16)` 与 `TYPE_WINDOW_STATE_CHANGED(8)` 事件。
  2. 服务读取事件文本与来源包名，并调用 `HService#a` 递归遍历 `getRootInActiveWindow()` 节点树，抓取各类界面中的 `TextView` 与 `EditText` 文本（覆盖密码与聊天输入）。
  3. 采集结果经 `HService#a(String, String)` 追加写入外置存储 `/sdcard/<g.O>/<g.N>` 下按包名命名的文件中；同时应用声明并调用 `MediaProjection` 录屏能力及短信/通联记录删除逻辑完成数据窃取与痕检清理。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（获权后纯后台静默采集与落盘）。

---

### 真实样本静态逆向与代码对抗特征

* **主 DEX 结构与动态加载对抗**：
  * APK 体积 `1,774,802` 字节，共 25 个归档条目，外层仅包含 1 个未加壳的 `classes.dex`。
  * 主 DEX 类名与常量经混淆处理（如 `b.a.a`、`b.a.h`、`g.R`、`g.Z`），核心通信与二阶段逻辑隐藏于 `assets/sx`、`sy`、`dat`、`coso`、`dmnso`、`lc.dat` 等高熵加密资源中，运行时通过 `b.a.h#a` 解密并由 `b.a.b$a#a` 借助 `DexClassLoader` 注入执行（注：纯静态字节边界下未对二阶段密文展开运行期还原）。
* **无障碍配置与窃密代码锚点**：
  * `res/layout/hservice.xml` 仅绑定 `android:description="@string/description"`（值「系统安全服务」），未显式声明 `accessibilityFlags` 与 `canRetrieveWindowContent`，降低无障碍配置页的显眼度。
  * 关键实现锚点：`com.android.boxa.MainActivity.onCreate`、`b.a.a#a`、`b.a.h#a`、`b.a.b$a#a`、`com.android.boxa.HService.onAccessibilityEvent`、`com.android.boxa.HService#a(String, String)`。
  * 本地静态扫描显示 `html_assets` 为空、无本地覆盖层页面，字符串扫描命中 `password`；`res/values` 中存在的南非荷兰语 `common_google_play_services_*` 为第三方 Google Play Services 库自带冗余字符串。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [GBHackers: Advanced Android Trojan 分析参考](https://gbhackers.com/advanced-android-trojan/)（本地静态审计报告记录之原始来源标识）
* **真实下载样本**：
  * 来源池：`MalRadar_2014_2021` / `Pool02_UTG_NoA11y`
  * SHA-256：`1413330f18c4237bfdc523734fe5bf681698d839327044d5864c9395f2be7fbe`
  * 本地样本总库归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Hiddad-CN-Keylogger_1413330f18c4237b.apk`（原样本库与静态审计目录：[hiddad__1413330f18.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/hiddad__1413330f18.apk)、[静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/hiddad__1413330f18/静态审计报告.md)）
