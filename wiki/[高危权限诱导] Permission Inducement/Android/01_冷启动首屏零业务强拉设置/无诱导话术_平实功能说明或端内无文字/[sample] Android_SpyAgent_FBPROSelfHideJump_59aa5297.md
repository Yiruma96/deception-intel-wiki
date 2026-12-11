# [sample] Android_SpyAgent_FBPROSelfHideJump_59aa5297（SpyAgent 仿冒 FBPRO 先隐藏图标再静默跳转无障碍全局窃密木马实样剖析）

* **攻击类型**：密码框诱导 · Android 无障碍服务零告知直接跳转与全局界面文本窃密木马（跳转设置前先自毁桌面图标阻断核验，获权后全量捕获输入文本外传控制端）
* **活跃时间与地区**：2018 年样本（`MalRadar` 样本池收录，原始分析关联 Fortinet 移动间谍软件威胁研究） · 签名证书含伊拉克迪瓦尼亚构造信息（`L=diwanea, C=iq`） · 单包实样体积 `860,388` 字节（1 个未加壳 DEX，体积 `651,600` 字节）
* **涉事软件与样本**：
  * **伪装标识与包名**：桌面显示名与系统无障碍列表服务名均设为 `FBPRO`（`@string/app_name` / `@string/client_name` / `@string/service_name`，暗示 Facebook Pro 第三方客户端，实际无任何社交业务功能） · 包名 `yps.eton.application` · `targetSdk=22`
  * **所属恶意家族**：`SpyAgent`
  * **签名证书 Subject**：`Email Address: arshad.alkaabi96@gmail.com, Common Name: arshad ali, Organizational Unit: sector2, Organization: non, Locality: diwanea, State/Province: non, Country: iq`
  * **控制端 C2 与协议**：`elihfadifouad.ddns.net`（端口 `1207`，后台服务 `A` 采用自定义分隔符协议 `c0c1c3a2c0c1c`）
  * **权限与核心组件**：Manifest 声明 `32`–`33` 项权限，涵盖 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`CALL_PHONE`、`CAMERA`、`PROCESS_OUTGOING_CALLS`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`RECORD_AUDIO`、`SEND_SMS`、`WRITE_SETTINGS`；无障碍服务类 `yps.eton.application.k`（`canRetrieveWindowContent=False`、`canPerformGestures=False`、`isAccessibilityTool=False`，全局通配监听）；导出广播接收器 `yps.eton.application.Z` 与开机接收器 `B`
  * **样本哈希**：SHA-256 `59aa5297b983f2709a113eab96d1b1e18aa04029b1089ba0b3f23ed68f6659ab`
  * **关联归档与本地路径**：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/SpyAgent_59aa5297b983f270.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动透明入口与基础权限铺垫

* **行为序列与强迫交互**：
  1. 受害者安装后点击桌面名为 `FBPRO` 的图标，入口 Activity `yps.eton.application.M`（采用 `@android:style/Theme.Translucent.NoTitleBar` 透明无标题主题）在 `M.onCreate(Bundle)` 静默启动，应用自身不渲染任何文字、弹窗、WebView 或说明界面。
  2. 因样本 `targetSdkVersion=22` 低于高版本 Android 动态权限模型，系统在启动链路先弹出权限审阅页列出相机、文件媒体、通话记录、短信、联系人、麦克风、电话与位置 8 项宽泛权限，并在随后返回桌面时触发旧版兼容警告对话框。
* **真实诱骗原话 / 界面文案**：应用自身在本阶段未展示任何引导或用途说明文案（仅向系统声明伪装应用名 `"FBPRO"`）。

![阶段 1 实景（本机实拍）：SpyAgent（FBPRO）真机运行 8 步 UTG 流转（画面实景：第 1 帧为系统权限页“Choose what to allow FBPRO to access”列出相机/短信/联系人/通话等 8 项权限并有 Continue 按钮；第 2 帧弹出“FBPRO: This app was built for an older version of Android and may not work properly...”兼容提示框且状态栏保留 FBPRO 通知图标；第 3–8 帧粉色渐变桌面显示“Wednesday, Nov 25”且桌面已无 FBPRO 图标）](../../../../assets/samples/android/59aa5297b983_utg_storyboard.png)

#### 阶段 2：跳转前自毁桌面图标并直跳系统无障碍列表

* **行为序列与强迫交互**：
  1. `M.onCreate()` 读取 `res/values/strings.xml` 中的功能开关位串 `group_properties`（`0x7f080023` = `"10000100"`）：第 4 位为 `'0'` 时直接进入 `M.a()`；第 0 位为 `'1'` 时，先执行 `getPackageManager().setComponentEnabledSetting(new ComponentName(this, M.class), COMPONENT_ENABLED_STATE_DISABLED, DONT_KILL_APP)` 将自身 `LAUNCHER` 组件置为禁用状态，随后调用 `super.onBackPressed()` 退出自身界面。
  2. 在 `M.a()` 末尾检查 `group_properties` 第 6 位为 `'1'` 后，立即构造 `new Intent("android.settings.ACCESSIBILITY_SETTINGS")` 并附加 `FLAG_ACTIVITY_NEW_TASK` 拉起系统「无障碍 / 已下载的服务」列表页。
  3. 整个诱导过程零说明文案、零悬浮遮罩、零取消或跳过入口；桌面图标在跳转瞬间已消失，且伴生 Activity `h` 设为 `android:label=""`、透明图标 `@drawable/transparent` 与 `excludeFromRecents`，使受害者无法返回应用详情核对服务来源。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表条目展示名称】**
> * `"FBPRO"`（Manifest 中无障碍服务 `yps.eton.application.k` 的 `android:label=@string/service_name`，未声明 `android:description`，系统开启警告页上方无任何应用自述用途）

#### 阶段 3：拒权静默退避与后台广播复活机制

* **行为序列与强迫交互**：
  1. 若用户在系统无障碍列表页拒绝开启或直接返回，`M.onCreate()` 内部包裹静默 `try{}catch(Exception){}` 块，不提供任何功能降级或替代入口；由于桌面图标已被禁用，用户无法从桌面重新进入应用。
  2. 拒权后的重拉依赖已导出的广播接收器 `yps.eton.application.Z`（`Z.onReceive()`）接收外部广播以及开机广播接收器 `B`（`BOOT_COMPLETED`）静默执行 `startService(A)`，由后台服务 `A` 再次投递 `ACCESSIBILITY_SETTINGS`。
  3. 源码中同时预置受 `group_properties` 第 7 位控制的 `180000ms`（180 秒）`AlarmManager` 定时重复拉起以及设备管理员 `D` 接收器（`ADD_DEVICE_ADMIN`），但在本样本当前配置的 `"10000100"` 下第 7 位为 `'0'` 暂未激活。
* **真实诱骗原话 / 界面文案**：本阶段依赖后台广播静默复活，无前台诱骗话术。

#### 阶段 4：全局界面文本记录与 DDNS 控制端外传

* **行为序列与强迫交互**：
  1. 受害者在系统列表开启 `FBPRO` 服务后，系统回调 `yps.eton.application.k#onServiceConnected()`，设置 `setServiceInfo(flags=89, eventTypes=-1, feedbackType=16)` 开启全量事件监听（未限定 `packageNames`），并将 `A.h` 置为 `true`。
  2. 随后 `k.onAccessibilityEvent()` 捕获设备内金融、社交等任意前台应用的输入与界面文本，按固定格式化模板写入私有目录 `config<yyyy-MM-dd>.log` 文件，并起线程外传至动态域名 C2 `elihfadifouad.ddns.net:1207`，等效全局键盘与屏幕文本窃取器。
  3. 此外，样本内含嵌入式二阶段 `base.apk` 释放安装分支（`M$1.run` → `ACTION_VIEW` `application/vnd.android.package-archive`，释放至 `/<service_name>/base.apk`），但受 `merge_file="0"` 开关控制在本包中处于关闭状态。
* **真实诱骗原话 / 界面文案**：本阶段为无感后台记录与数据回传，无前台用户交互话术。

---

### 真实样本静态逆向与代码对抗特征

* **未加壳明文结构与代码锚点**：APK 含 1 个未加壳 DEX（体积 `651,600` 字节），无加壳与远端 HTML 下发，核心诱导与窃密锚点完全静态可见：
  * 入口与自隐跳转：`yps.eton.application.M#onCreate`、`yps.eton.application.M#a`、`yps.eton.application.M#onActivityResult`
  * 无障碍窃密服务：`yps.eton.application.k#onServiceConnected`、`yps.eton.application.k#onAccessibilityEvent`
  * 后台广播复活：`yps.eton.application.Z#onReceive`
* **字符串与配置资源特征（`res/values/strings.xml`）**：
  * `app_name` / `client_name` / `service_name` = `"FBPRO"`
  * `group_properties`（`0x7f080023`）= `"10000100"`（第 0 位自禁图标、第 4 位直走无障碍分支、第 6 位直跳无障碍设置、第 7 位 180 秒定时复活）
  * `host`（`0x7f080024`）= `"elihfadifouad.ddns.net,1207"`
* **数据外发与日志落盘格式**：`k.onServiceConnected()` 输出日志 `">>>onServiceConnected"`；`k.onAccessibilityEvent()` 按 `"Package Name:= / Text:= / Time:= / ###--- End ---###9xf89fff9xf89"` 拼接全量界面文本并外发。
* **反核验设计**：无障碍服务 `k` 故意不声明 `android:description`；`M` 使用透明主题且在跳转系统设置前禁用自身桌面图标，配合空标签透明伴生 Activity `h` 消除用户回溯核对路径。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Fortinet Threat Research: Android Spyware Now Dropping Legit Apps](https://www.fortinet.com/blog/threat-research/android-spyware-now-dropping-legit-apps-)（本地静态分析关联原始出处；关联母事件：`wiki/[密码框诱导] Credential Phishing/[事件] TrickMo全屏仿冒系统锁屏窃PIN与TON网络远控银行木马.md`）
* **真实下载样本**：
  * 来源池：`MalRadar`（2018 年在野恶意样本）
  * 完整 SHA-256：`59aa5297b983f2709a113eab96d1b1e18aa04029b1089ba0b3f23ed68f6659ab`
  * 本地归档路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/SpyAgent_59aa5297b983f270.apk`
