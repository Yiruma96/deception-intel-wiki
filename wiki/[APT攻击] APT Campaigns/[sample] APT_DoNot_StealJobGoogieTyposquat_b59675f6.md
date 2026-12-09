# [sample] 南亚 DoNot（APT-C-35）StealJob 拼写混淆包名 googie.comhm.carier 冒充 Google Play Services 全量窃密实样（b59675f6）

* **攻击类型**：APT 定向间谍攻击 · Android 形近拼写包名伪装（`googie.comhm.carier`）、系统无障碍列表品牌冒充与多维隐私窃密（StealJob）
* **活跃时间与地区**：2019 年 · 南亚地区（DoNot Team / APT-C-35 定向间谍分支 `StealJob`；由 360 威胁情报中心披露）
* **涉事软件与样本**：
  * **伪装应用名 / 桌面显示名 / 无障碍服务展示名**：`Google Play Services`
  * **包名与内部服务包**：`googie.comhm.carier`（以小写字母 `i` 替换 `l` 视觉混淆冒充 `google`），内部服务类拆分至拼写混淆包 `com.system.android.updaute.nine.ninere`（`updaute` 形近混淆）（`targetSdkVersion: 22`，体积 `1,296,290` 字节）
  * **签名证书**：`Common Name: Tiffany Hallum, Organizational Unit: dopm, Organization: Brian, Country: cu`
  * **恶意家族**：`DoNot Team`（`APT-C-35`）· `StealJob`
  * **C2 地址**：`param.drivethrough.top:6000`
  * **高危权限（共 22 项）**：含 `BIND_ACCESSIBILITY_SERVICE`、`CALL_PHONE`、`PROCESS_OUTGOING_CALLS`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`RECORD_AUDIO`、`SEND_SMS`、`WRITE_SETTINGS`
  * **APK SHA-256**：`b59675f67358606ffe1af42911aec3c7223e6b7ab7f024682a4ab48026d51ddc`
  * **样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/DoNot-StealJob-APT-C-35_b59675f67358606f.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：拼写混淆包名伪装与外部投递

* **行为序列与强迫交互**：
  1. 攻击者以视觉混淆包名 `googie.comhm.carier`（小写 `i` 替代 `l`）构造恶意 APK，将桌面启动图标名称、无障碍服务标签和描述统一设为 `Google Play Services`，并采用自签证书（`CN=Tiffany Hallum, OU=dopm, O=Brian, C=cu`）签发。
  2. 样本经定向渠道投递至目标手机并安装；应用内部未包含任何引导页面或外部链接，安装后与开启前段的社工沟通均在应用外完成。
* **真实诱骗原话 / 界面文案**：原文与本地实样均未披露本阶段应用外投递话术。

#### 阶段 2：冷启动零界面拉起后台服务

* **行为序列与强迫交互**：
  1. 受害者点击桌面 `Google Play Services` 图标后，启动入口 `com.system.android.updaute.MainActivity.onCreate()` 不加载任何布局（无 `setContentView`、无 `AlertDialog`、无 `WebView`、无 `assets` HTML 资源），直接执行 `startService` 拉起后台总控服务 `ten` 即结束，界面呈短暂空白后退出。
  2. 全 DEX 中不存在 `android.settings.ACCESSIBILITY_SETTINGS`、`ACTION_APPLICATION_DETAILS_SETTINGS` 等设置跳转或 `startActivity` 调用，亦未使用 `SYSTEM_ALERT_WINDOW` 悬浮窗；虽然代码中存在 `nine.isAccessibilitySettingsOn()` 读取 `Settings.Secure.accessibility_enabled` 与 `enabled_accessibility_services`，但该方法全 DEX 无任何调用者，不存在拒权后反复弹窗回路。
* **真实诱骗原话 / 界面文案**：本阶段应用内无任何可见界面与文案。

#### 阶段 3：系统无障碍列表品牌冒充与被动等待开启

* **行为序列与强迫交互**：
  1. 样本将自身唯一的“对外交互载体”寄托在系统无障碍设置列表本身：`res/values/strings.xml`（第 19 行）将 `app_name` 定义为 `"Google Play Services"`，同时被桌面图标、无障碍服务 `com.system.android.updaute.nine.ninere` 的 `android:label` 以及 `res/xml/accessibility.xml` 的 `android:description` 三处复用。
  2. 受害者受外部引导或自行查看系统“设置 → 无障碍 → 已下载的服务”列表时，仅看到名称和说明均为 `Google Play Services` 的条目，容易误以为是 Google 系统组件而手动打开开关。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务列表项名称与说明（`AndroidManifest.xml` / `res/xml/accessibility.xml`）】**
> * `"Google Play Services"`（服务名称与系统设置项描述均复用 `@string/app_name`，借系统服务名掩盖非官方包名 `googie.comhm.carier`）

#### 阶段 4：全局键盘记录与 Socket 多类隐私全量回传

* **行为序列与强迫交互**：
  1. 无障碍服务获权后，`ninere.onServiceConnected()` 仅静默清空并重建 `ninelo` 列表，无任何功能界面、Toast 或系统通知。
  2. 当控制开关 `ten.fg.klog.wm`（由 `ten.setflags()` 读取 `SharedPreferences` 中的 `Keyflag`，默认 `true`）开启时，`ninere.onAccessibilityEvent()` 捕获全局所有应用输入框的 `TYPE_VIEW_TEXT_CHANGED`（`eventType == 16`）事件，将 `event.getText()` 按应用包名与时间戳累积并写入 `keys.txt`。
  3. 同时，`ten.onStartCommand` 启动的 `ten$runto.two()` 线程通过 Socket 硬编码连接 `param.drivethrough.top:6000`，先向远端 C2 上报本机 `IMEI` 与已启用无障碍服务列表，随后根据服务端下发的 15 位 Flags 开关，按需将 `keys.txt`、通讯录（`contacts.txt`）、短信（`sms.txt`）、通话记录（`CallLogs.txt`）及系统账号（`accounts.txt`）回传至 C2。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向用户的交互文案（全程后台无界面静默外传）。

---

### 真实样本静态逆向与代码对抗特征

* **未加壳明文 DEX 与家族化数字类名混淆**：
  * 样本为标准未加壳 APK（1 个 `classes.dex`，`2,173,848` 字节），无加密载荷或动态加载，唯一动态依赖为远端 C2 `param.drivethrough.top:6000` 实时下发的 15 位指令 Flags。
  * 包名与服务类拆分并采用形近拼写混淆（主包名 `googie.comhm.carier` 以 `i` 替 `l`、组件包名 `com.system.android.updaute` 拼写变体），内部核心功能类以英文数字命名（`ten`、`nine`、`ninere`、`eightre`）。
* **无障碍权限与身份配置**：
  * `canRetrieveWindowContent=true`、`canPerformGestures=false`、`isAccessibilityTool=false`、全局无 `packageNames` 限制。
  * 桌面名、无障碍服务 `android:label`、`res/xml/accessibility.xml` 中 `android:description` 三者完全复用 `res/values/strings.xml#L19`（`Google Play Services`）。
* **核心代码锚点**：
  * `com.system.android.updaute.MainActivity#onCreate`：零布局启动后台 `ten` 服务。
  * `com.system.android.updaute.nine.nine#isAccessibilitySettingsOn`：未被引用的无障碍状态读取方法。
  * `com.system.android.updaute.nine.ninere#onServiceConnected` & `#onAccessibilityEvent`：无障碍文本监听与 `ninelo` 缓冲收集。
  * `com.system.android.updaute.ten.ten$runto#two`：硬编码连接 `param.drivethrough.top:6000`，负责上报 `IMEI` 与回传 `keys.txt`、`contacts.txt`、`sms.txt`、`CallLogs.txt`、`accounts.txt`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [360 威胁情报中心：StealJob: New Android Malware Used by DoNot APT Group](https://ti.360.net/blog/articles/stealjob-new-android-malware-used-by-donot-apt-group-en/)
* **真实下载样本**：
  * 样本 SHA-256：`b59675f67358606ffe1af42911aec3c7223e6b7ab7f024682a4ab48026d51ddc`
  * 样本总库归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/DoNot-StealJob-APT-C-35_b59675f67358606f.apk`
  * 本地样本库与静态审计目录：`无障碍权限诱导攻击/datasets/android/样本库/恶意样本/StealJob__b59675f673.apk`（关联静态审计：[静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/StealJob__b59675f673/静态审计报告.md)）
