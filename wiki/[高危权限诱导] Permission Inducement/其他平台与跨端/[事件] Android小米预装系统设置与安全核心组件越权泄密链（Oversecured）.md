# [事件] Android小米预装系统设置与安全核心组件越权泄密链（Oversecured）

* **攻击类型**：高危权限诱导与系统特权组件边界突破 · 预装系统级应用（`android.uid.system` / `android.uid.bluetooth`）Intent 重定向越权、自定义导出组件命令注入、路径穿越任意文件读写、隐式 Intent 广播/Activity 跨包窃密、不安全反序列化及硬编码密钥缺陷链
* **活跃时间与地区**：2023-04-25 至 2023-04-30（Oversecured 在 5 天内向小米集中披露全部 20 项漏洞并协同修复）；2024-05-02（Oversecured 公开详细技术分析报告） · 全球小米/MIUI 设备用户 · 涉及 10 余个预装系统与应用组件共 **20 项**高危漏洞（含系统设置、安全中心、系统追踪、小米应用商店、安全核心组件、MIUI 蓝牙、电话服务、小米互传、相册、小米云服务、打印处理服务、小米视频）
* **涉事软件与样本**：
  * `com.miui.securitycenter`（Security / 安全中心，声明 `android:sharedUserId="android.uid.system"`）：导出 `com.miui.wakepath.ui.ConfirmStartActivity`
  * `com.android.traceur`（System Tracing / 系统追踪，AOSP 小米魔改版）：导出 `com.android.traceur.AppReceiver`
  * `com.android.settings`（Settings / 系统设置，AOSP 小米补丁版）：`com.android.settings.wifi.dpp.WifiDppEnrolleeActivity`（经 `miuix.appcompat.app.AppCompatActivity` / `AppDelegate` / `MultiAppFloatingActivitySwitcher.install()`）、导出 `com.android.settings.bluetooth.MiuiFastConnectResourceProvider`、未设权限的蓝牙/Wi-Fi/紧急联系人隐式广播与含小米账号/手机号的隐式 Activity
  * `com.xiaomi.mipicks`（GetApps / 小米应用商店，及报告中归类测试的 `com.miui.videoplayer`）：`LiveEventBusCore.java`（`intent.action.ACTION_LEB_IPC`）、`MainUserAgreementActivity` / `BaseUserAgreementActivity` / `UnlockActivity`、`AppChooserActivity` / `DebugPreferenceFragmentActivity`、`ClickTriggerUtil.java`（暴露会话令牌）；另小米云服务 `ShareLocationHybridActivity.java`（报告该节标题标注包名为 `com.xiaomi.mipicks`）
  * `com.miui.securitycore`（Security Core Component / 安全核心组件）：`SecondSpaceService.java` 动态接收器（`com.miui.securitycore.ACTION_TO_REMOVE_USER`）、`com.miui.xspace.receiver.MediaScannerReceiver`
  * `com.xiaomi.bluetooth`（MIUI Bluetooth，声明 `android:sharedUserId="android.uid.bluetooth"`）：导出 `com.android.bluetooth.ble.app.headset.HeadsetProvider` 及无权限蓝牙状态隐式广播
  * `com.android.phone`（Phone Services / 电话服务，AOSP 小米魔改版）：暴露虚拟 SIM 卡 ICCID/IMSI 的隐式 Activity Intent
  * `com.xiaomi.midrop`（ShareMe / 小米互传）：`/sdcard/ShareMe/safebox/` 隐私文件硬编码 DES 密钥（`"miuiMidrop"`）
  * `com.miui.gallery`（Gallery / 小米相册）：头像选择隐式 Intent 及 `com.android.camera.action.CROP` 结合 `Intent.FLAG_GRANT_READ_URI_PERMISSION` 越权授予任意 Content Provider 读取权限
  * `com.android.printspooler`（Print Spooler / 打印处理服务，AOSP 小米魔改版）：导出 `com.android.printspooler.convertpdf.ConvertPdfAlertActivity` 信任外部 `DocumentsProvider` 的 `_display_name`
  * `com.miui.videoplayer`（Mi Video / 小米视频）：隐式广播泄露小米账号用户名与邮箱

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：零权限恶意应用驻留与隐式/导出攻击面探测

* **行为序列与强迫交互**：
  1. 攻击者诱使小米设备用户安装一款表面不申请任何高危运行时权限（如通讯录、短信、电话、存储或定位权限）的第三方普通应用。
  2. 恶意应用在自身 `AndroidManifest.xml` 中提前注册高优先级（`android:priority="999"`）导出 `Activity` 与 `BroadcastReceiver`，专门监听小米系统设置、蓝牙、电话服务、小米视频、相册及应用商店发出的私有隐式 Intent 动作；同时准备测试用的未导出内部组件（如 `NotExportedActivity`、`MyNotExportedService`、`MyNotExportedReceiver`）及伪造的 `DocumentsProvider` 准备接收系统特权代理转发或读写外部文件。
* **真实诱骗原话 / 界面文案**：原文未披露恶意应用伪装诱骗安装话术。

#### 阶段 2：无警示授权弹窗诱导与隐式 Intent 被动截获

* **行为序列与强迫交互**：
  1. **缺省风险提示与伪造调用方名称的强迫确认界面（`com.miui.securitycenter`）**：恶意应用主动向系统安全中心的导出 `ConfirmStartActivity`（Action 为 `android.app.action.CHECK_ALLOW_START_ACTIVITY`）传入内嵌目标 `Intent`（`android.intent.extra.INTENT`）以及攻击者完全可控的 `CallerPkgName`、`CalleePkgName` 和 `UserId`（如填入 `"root"` 混淆视听）。该界面名义上向用户请求允许启动应用组件，却**未提供任何关于该跨组件启动危险性的解释说明**，一旦用户点击确认，安全中心即以 `android.uid.system` 系统级身份执行 `startActivity()`。
  2. **被动抢占隐式广播与隐式 Activity**：当用户正常使用系统设置、蓝牙耳机、电话、相册换头像、应用商店 H5 跳转或小米视频账号变更功能时，小米预装组件发出的大量隐式 Intent（涵盖已连接 Wi-Fi、蓝牙设备信息、紧急联系人、小米账号用户名与邮箱、过滤后的手机号、虚拟 SIM 卡 ICCID/IMSI 以及小米全局支付/订单会话令牌）被恶意应用以高优先级 `BroadcastReceiver` 或 `InterceptActivity` 直接拦截并倾倒出完整 `Intent` 载荷。
* **真实诱骗原话 / 界面文案**：

> **【原文转述界面交互缺陷（安全中心 `ConfirmStartActivity`）】**
> * 报告指出，导出的 `com.miui.wakepath.ui.ConfirmStartActivity` 旨在向用户请求启动一个 Activity 的权限，但界面未就该操作的安全风险提供任何解释说明，且调用方与被调用方应用名称（`CallerPkgName`、`CalleePkgName`）均可由攻击者任意控制。

![阶段 2 实景（报告原图）：Oversecured 对安全中心 ConfirmStartActivity 的静态扫描报告，展示 CHECK_ALLOW_START_ACTIVITY 与 CallerPkgName/CalleePkgName 缺乏校验即调用 startActivity(intent2)](../../assets/report_screenshots/p1_perm/oversecured-com-2e5de87eb7_65e521eb.png)

#### 阶段 3：系统特权代理转发、命令注入与文件越权边界突破

* **行为序列与强迫交互**：
  1. **系统身份任意组件代理访问**：
     * **任意未导出 Activity**：借助安全中心 `ConfirmStartActivity`（`android.uid.system`）启动设备上任意已安装应用的未导出或受权限保护 `Activity`；或在 GetApps 中利用 `MainUserAgreementActivity`（经 `UnlockActivity` 的 `pendingIntentAction`）及 `AppChooserActivity` 绕过内部校验启动任意未导出或外部 `Activity`。
     * **任意未导出 Service**：利用小米补丁版系统设置 `WifiDppEnrolleeActivity`（`miuix` 浮动窗口 SDK `MultiAppFloatingActivitySwitcher.install()`）接受攻击者传入的 `floating_service_pkg` 与 `floating_service_path`，以 `com.android.settings` 系统权限绑定设备上任意应用的任意服务（该 SDK 缺陷同样存在于多款小米应用中）。
     * **任意未导出 BroadcastReceiver**：向安全核心组件 `MediaScannerReceiver` 发送 `MEDIA_SCANNER_SCAN_FILE` 或 `miui.intent.action.MEDIA_SCANNER_SCAN_FOLDER` 广播并附加 `selector`（`setSelector()`），该组件虽重置了 `component` 字段却保留了 `selector`，导致安全核心组件以系统权限将广播重定向至设备上任意应用的任意广播接收器。
  2. **OS 命令注入与破坏性系统操作**：
     * 向魔改版系统追踪组件 `com.android.traceur.AppReceiver` 发送包含 `"ACTION": "traceutil_delete"` 与恶意构造 `ACTION_DELETE_FILE` 字符串（拼接 `.perfetto-trace` 与 shell 命令注入片段）的广播，直接触发 `TraceUtils.exec()` 调用 `sh -c` 执行系统级 Shell 命令。
     * 向安全核心组件 `SecondSpaceService` 动态注册的无保护广播接收器发送 `com.miui.securitycore.ACTION_TO_REMOVE_USER` 广播，直接触发停止当前用户、删除该用户并锁屏的破坏性操作；向 `GetApps` 集成的 `LiveEventBusCore` 发送 `intent.action.ACTION_LEB_IPC` 构造恶意 Gson 反序列化 `VirtualRefBasePtr` 对象导致内存破坏；向小米云服务 `ShareLocationHybridActivity` 动态接收器发送 `ACTION_DATA_CHANGED` 与恶意 `push_data` 在内置 WebView 中拼接执行任意 JS（XSS）。
  3. **任意文件窃取、覆写与 Content Provider 权限穿透**：
     * **路径穿越窃密**：向系统设置 `MiuiFastConnectResourceProvider` 传入经 URL 编码与 `#` 锚点后缀绕过（满足 `.endsWith(".zip") && !contains("../")`）的 URI，以系统权限读取 `/data/system/users/0/settings_secure.xml` 等受保护系统文件；向 MIUI 蓝牙 `HeadsetProvider` 传入 `../../` 路径穿越 URI，以 `android.uid.bluetooth` 权限窃取任意可达文件。
     * **任意文件写入/覆写**：拉起打印处理服务 `ConvertPdfAlertActivity` 并指向恶意 `DocumentsProvider`，在查询 `_display_name` 时返回含 `../../` 的路径字符，借 `androidx.documentfile` 未校验缺陷将文件写至越权路径。
     * **任意 Content Provider 授权窃取**：在小米相册头像选取流程中，恶意应用先拦截隐式选图 `Intent`，随后在自身 `Activity` 返回结果后继续注册匹配 `com.android.camera.action.CROP`；由于相册存在双缺陷——自动向所有可处理 `CROP` 的应用授予读取权限，且直接携带 `Intent.FLAG_GRANT_READ_URI_PERMISSION` 启动带攻击者指定 URI（如通讯录 `ContactsContract.CommonDataKinds.Phone.CONTENT_URI`）的 Intent，恶意应用从而直接读取本无权访问的敏感 Content Provider 数据。

![阶段 3 实景（报告原图）：Oversecured 对系统追踪组件 com.android.traceur.AppReceiver 的扫描报告，展示未校验输入经 clearSavedTraces 拼接 rm 命令后传入 sh -c 执行](../../assets/report_screenshots/p1_perm/oversecured-com-2e5de87eb7_4b554e00.png)

#### 阶段 4：隐私数据、凭据令牌与系统敏感文件全面收割

* **行为序列与强迫交互**：
  1. 零权限恶意应用在终端用户毫无感知（或仅在个别组件见到无风险警示的常规确认框）的情况下，静默收割设备系统配置、蓝牙与 Wi-Fi 连接详情、紧急联系人、通讯录、虚拟 SIM 卡 ICCID/IMSI、小米账号凭据与会话令牌，以及 `/sdcard/ShareMe/safebox/` 中使用硬编码 DES 密钥（`"miuiMidrop"`）加密的隐私文件元信息。
  2. 结合系统级 `Intent` 重定向与文件读写原语，攻击者可在系统 UID 上下文中跨越 Android 应用沙箱边界访问任意第三方与系统应用内部未导出组件及受限数据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

Oversecured 扫描与验证报告揭示了小米预装组件中几类最具代表性的静态代码与清单对抗特征：

1. **安全中心 `ConfirmStartActivity` 特权重定向与未校验组件**：
   * 清单声明 `android:sharedUserId="android.uid.system"`，导出 `com.miui.wakepath.ui.ConfirmStartActivity` 响应 `android.app.action.CHECK_ALLOW_START_ACTIVITY`。
   * `mo11715A()` 从 Intent 读取 `CallerPkgName`、`CalleePkgName`、`UserId` 与内嵌 `android.intent.extra.INTENT`，未对内嵌目标组件做权限或导出属性核验即通过 `BaseActivity.startActivity(intent2)` 拉起目标界面。
2. **系统追踪 `AppReceiver` Shell 命令拼接特征**：
   * `AndroidManifest.xml` 中 `com.android.traceur.AppReceiver` 声明 `android:exported="true"` 且无权限限制。
   * `onReceive()` 解析 `ACTION` 为 `"traceutil_delete"` 时的 `ACTION_DELETE_FILE` 字段并传入 `TraceUtils.clearSavedTraces()`，该方法直接将参数拼接进 `"rm -f /data/local/traces/" + str` 后交给 `Runtime.exec(new String[]{"sh", "-c", str})`。
3. **系统设置 `miuix` SDK 浮动窗口服务绑定与 URI 校验绕过**：
   * AOSP 原始 `WifiDppEnrolleeActivity` 被替换为继承 `miuix.appcompat.app.AppCompatActivity`，其 `AppDelegate` 调用 `MultiAppFloatingActivitySwitcher.install()` 时直接读取 Intent extra `floating_service_pkg` 与 `floating_service_path` 绑定任意服务。
   * `MiuiFastConnectResourceProvider` 的校验逻辑 `uri.toString().endsWith(".zip") && !uri.toString().contains("../")` 可被 `%2F` URL 编码与 `#` URI 片段同时绕过，且未校验文件打开模式权限标志。
4. **安全核心 `MediaScannerReceiver` 选择器（Selector）残留与相册 `CROP` 授权链**：
   * `com.miui.xspace.receiver.MediaScannerReceiver` 仅清除了传入 `Intent` 的 `component` 值而保留了 `selector`（`getSelector()`），使系统应用转发至选择器指定的任意未导出 `BroadcastReceiver`。
   * `com.miui.gallery` 同时暴露隐式选图拦截面与 `com.android.camera.action.CROP` 的 `FLAG_GRANT_READ_URI_PERMISSION` 自动授权，使拦截方得以循环等待并读取通讯录等任意 Content Provider。
5. **硬编码 DES 密钥与隐式 Intent 泄密清单**：
   * `com.xiaomi.midrop`（ShareMe）在隐私保险箱处理中硬编码 DES 密钥 `"miuiMidrop"`；`com.android.settings`、`com.xiaomi.bluetooth`、`com.android.phone`、`com.miui.videoplayer` 与 `com.xiaomi.mipicks` 多处使用未限定接收方的隐式广播与隐式 Activity 传递敏感信息与会话令牌。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Oversecured (2024-05-02) — 20 Security Issues Found in Xiaomi Devices](https://oversecured.com/blog/20-security-issues-found-in-xiaomi-devices)
