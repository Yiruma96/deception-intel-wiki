# [sample] Android_Coper_2026QSTileZeroLauncher_6406d67b（2026 Coper 无桌面图标加壳实样：快捷设置磁贴与系统设置伪入口及 res/raw 加密 DEX）

* **攻击类型**：Android 移动银行木马（`Coper`）· 无桌面图标隐匿入口（`QS_TILE_PREFERENCES` / `IA_SETTINGS`）+ 原生库解密 `res/raw` 密文 DEX + 仿冒 `Google Chrome` 短信与无障碍权限诱导
* **活跃时间与地区**：2026 年 · 面向土耳其语用户定向投放（无障碍服务描述采用土耳其语指令，并硬编码特定号码资源）· 在野单包实样分析，未披露感染规模与涉案金额
* **涉事软件与样本**：
  * **伪装应用与品牌**：`Google Chrome`（应用名称、主页面标题与无障碍服务名称均设为 `Google Chrome`）
  * **恶意家族与包名**：`Coper` · 包名 `com.nightcommonwz`（`targetSdk=33`，APK 体积 `1,164,507` 字节）
  * **签名证书**：`CN=Android Debug, OU=Android, O=Unknown, L=Unknown, ST=Unknown, C=US`
  * **核心载荷与原生库**：一阶段壳 `classes.dex`（`8,668` 字节、12 个类）；原生库 `lib/arm64-v8a/libpPOrPKtim.so`；加密二阶段载荷 `res/raw/piiyq`（`1,038,020` 字节高熵密文）
  * **高危权限与组件**：Manifest 实测声明 `35` 项权限（入库口径计 `40` 项），包含 `BIND_ACCESSIBILITY_SERVICE`（`com.nightcommonwz.p060u`）、`BIND_DEVICE_ADMIN`（`com.nightcommonwz.p061v`）、`BIND_NOTIFICATION_LISTENER_SERVICE`（`com.nightcommonwz.p093t`）、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`CALL_PHONE`、`READ_CONTACTS`、`QUERY_ALL_PACKAGES`、`WRITE_SETTINGS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`
  * **样本 SHA-256**：`6406d67b9abef51ee7058c77f886e5828e23c1bf8f31373f8ca2df65abb5b431`（样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Coper_6406d67b9abef51e.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：无桌面图标隐身与非典型系统入口拉起

* **行为序列与强迫交互**：
  1. 样本虽冒用 `Google Chrome` 作为应用显示名，但主入口 Activity `com.nightcommonwz.p066z` 刻意移除 `android.intent.category.LAUNCHER`，仅保留 `MAIN` 与 `INFO`，并配置 `excludeFromRecents=true` 与透明主题，导致安装后不在手机桌面生成常规图标，亦不进入最近任务列表（在真机动态测试中，点击桌面 Chrome 图标仅会打开系统预装的正版 Chrome `Welcome to Chrome` 欢迎页，从而掩护恶意样本驻留）。
  2. 为绕过常规沙箱与用户排查，样本改用 `android.service.quicksettings.action.QS_TILE_PREFERENCES`（下拉快捷设置磁贴偏好）、`com.android.settings.action.IA_SETTINGS`（伪装系统设置聚合入口）以及 `android.app.action.ANGLE_FOR_ANDROID` 意图过滤器制造系统组件假象并拉起进程。
  3. 进程一经拉起，Application 类 `com.nightcommonwz.XLspzbQzLbv` 在 `attachBaseContext` 中立即调用 `libpPOrPKtim.so` 的原生函数 `mhNpOPXJNhTYfi`，读取并解密 `res/raw/piiyq`（1,038,020 字节高熵密文）后经 `DexClassLoader` 动态加载真实引导逻辑。
* **真实诱骗原话 / 界面文案**：

> **【静态资源可见之伪装标题】**
> * `"Google Chrome"`（谷歌 Chrome 浏览器；绑定于应用名及 `res/layout/activity_main.xml` 页面标题，权限条目与按钮具体文本在运行时由加密二阶段 DEX 动态填充）

#### 阶段 2：后台静默组件切换与冒名系统短信权限索取

* **行为序列与强迫交互**：
  1. 在真机动态运行序列中，由于主入口无桌面图标且界面延迟加载，探测触发内部组件 `p034a`、`p090b` 等静态跳转路由时，前台一度维持桌面静止而未暴露业务 UI。
  2. 随后木马通过 `GrantPermissionsActi` 切入高危权限索取阶段：在底屏展示包含复选框的 `SMS` 权限说明界面（背景上方隐约可见仿冒的 Chrome 图标），随即在上方反复弹出系统短信权限请求框，借 `Google Chrome` 名义要求用户授予发送和查看短信权限；该弹窗仅提供 `Allow` 与 `Deny` 选项，无“取消”或“暂不”出口，且在动态观测中连续两次重复弹出强化诱导。
* **真实诱骗原话 / 界面文案**：

> **【真机动态运行捕获之端内权限说明页与系统弹窗原话】**
> * `"SMS"` / `"Send and receive SMS messages"` / `"SMS access required for messaging features"` / `"Allow"`（短信 / 发送和接收短信 / 消息功能需要短信访问权限 / 允许）
> * `"Allow Google Chrome to send and view SMS messages?"`（允许 Google Chrome 发送和查看短信吗？——按钮：`Allow` / `Deny`）

![阶段 1-2 实景（本机实拍）：Coper 实样 6406d67b9abe 动态运行 UTG 8 帧流转（第 1-6 帧显示桌面无恶意图标、点击桌面 Chrome 仅拉起正版 Chrome 欢迎页及后台静默跳转 p034a/p090b 组件；第 7-8 帧两次重复弹出「Allow Google Chrome to send and view SMS messages?」系统短信权限请求框）](../../../../assets/samples/android/6406d67b9abe_utg_storyboard.png)

#### 阶段 3：运行时填充权限清单页与无障碍服务诱导开启

* **行为序列与强迫交互**：
  1. 根据静态布局逆向，样本内置了 `res/layout/activity_main.xml` 权限清单式引导页（含 `permissionItem`、`permissionCheckbox`、`permissionTitle`、`permissionDesc`、`btnAction` 控件，静态仅标题绑定 `Google Chrome`，其余文本留空待二阶段 DEX 运行时填充）及全屏 `WebViewActivity`（`res/layout/activity_webview.xml`，静态无本地 HTML，疑加载运行时或远端教学页），另备有三个透明/对话框叠层 Activity（`com.nightcommonwz.p045o`、`com.nightcommonwz.p011l`、`com.nightcommonwz.p042v`）用于叠加悬浮引导。
  2. 引导跳转至系统无障碍服务列表后，木马将无障碍服务 `com.nightcommonwz.p060u` 的名称伪装为 `Google Chrome`，并在服务说明字段填写土耳其语操作指令“启用无障碍服务”，诱导用户在系统弹出的“允许完全控制设备（Allow ... to have full control of your device?）”警告框中点击 `Allow` 完成授信。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务列表伪装条目与描述原话】**
> * `"Google Chrome"` / `"Erişebilirlik Servisileri Etkinleştirme"`（Google Chrome / 启用无障碍服务；其中 `Servisileri` 为样本原拼写）

![阶段 3 实景（本机实拍 · 同序列系统权限页参照）：Android 系统「Accessibility → Downloaded apps → 服务详情页 → Allow ... to have full control of your device?」完整授权流转参照（图示为同序列参照样本 Protezione Cliente 跳转系统无障碍列表并触发完全控制设备系统警告框的真实界面流程）](../../../../assets/samples/android/0960616a0aeb_utg_storyboard.png)

#### 阶段 4：全局控制、短信与通知窃听及抗清理驻留

* **行为序列与强迫交互**：
  1. 获权后，无障碍服务 `com.nightcommonwz.p060u`（依据 `res/xml/frpbvnlsv.xml`）开启 `typeAllMask` 全事件监听、窗口内容读取、交互窗口检索及手势模拟能力，可自动点击确认弹窗并读取银行应用界面。
  2. 样本同时配置了通知监听服务 `com.nightcommonwz.p093t`、短信拦截接收器 `com.nightcommonwz.p042s` / `p059o`、设备管理器 `com.nightcommonwz.p061v`（配置文件 `res/xml/jsxolmcsrbe`），以及监听 `SCREEN_ON`、`USER_PRESENT`、`BOOT_COMPLETED`、`PACKAGE_ADDED` 的高优先级广播接收器 `p059b`（`priority=999`），实现锁屏唤醒拉起、验证码拦截及防卸载持久化。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **原生 SO 解密壳与高熵 `res/raw` 载荷**：
  * 壳 `classes.dex` 仅 `8,668` 字节（`12` 个类：`BuildConfig`、`R` 系列及 `XLspzbQzLbv`），未命中商业加壳器但属于自研原生加壳。
  * `com.nightcommonwz.XLspzbQzLbv.attachBaseContext()` 直接调用 native 方法 `mhNpOPXJNhTYfi`（位于 `lib/arm64-v8a/libpPOrPKtim.so`），该 `.so` 通过 `getApplicationInfo` → `res/Resources` → `openRawResource` 读取 `res/raw/piiyq`（`1,038,020` 字节高熵随机数据，头部 `93 d5 f1 91 ...`、零字节占比仅 `0.4%`）并交由 `dalvik/system/DexClassLoader` 动态加载二阶段 DEX。
* **非典型系统入口与多透明叠层组件**：
  * 主 Activity `com.nightcommonwz.p066z` 放弃 `CATEGORY_LAUNCHER`，改为注册 `android.service.quicksettings.action.QS_TILE_PREFERENCES`、`com.android.settings.action.IA_SETTINGS` 与 `android.app.action.ANGLE_FOR_ANDROID`，配合 `excludeFromRecents=true` 隐身。
  * 声明多个透明/对话框主题 Activity（`p045o`、`p011l` 采用 `Theme.AppCompat.Transparent.NoActionBar`，`p042v` 采用 `@android:style/Theme.Dialog`）以及 `WebViewActivity`（`res/layout/activity_webview.xml`）。
* **资源混淆与静态字符串锚点（`res/values/strings.xml` & `res/xml/frpbvnlsv.xml`）**：
  * 资源名与类名全量随机化（`piiyq`、`frpbvnlsv`、`xSZVfqzKjSCM`、`mrbdscokmxblewuu`、`jsxolmcsrbe`、`p060u`、`p066z` 等），伴随资源混淆特征。
  * `res/values/strings.xml` 中键 `a` 为 `"Google Chrome"`（共用于应用名、主 Activity 标签、无障碍服务标签及 `activity_main` 标题），键 `xSZVfqzKjSCM` 为 `"Erişebilirlik Servisileri Etkinleştirme"`，键 `mrbdscokmxblewuu` 硬编码号码字符串 `"165917261214"`。
  * `res/xml/frpbvnlsv.xml` 为无障碍服务配置 `typeAllMask`、`canRetrieveWindowContent="true"`、`canPerformGestures="true"`、`flagRetrieveInteractiveWindows`、`flagReportViewIds`、`isAccessibilityTool="false"`，监听范围全局通配。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告；本篇为在野单包实样静态逆向与真机动态分析档案，关联主事件档案：[Coper银行木马仿冒应用弹出设置授权指引诱开无障碍窃密截码](../../06_%E5%B8%B8%E8%A7%84%E9%A1%B5%E5%86%85%E5%88%86%E6%AD%A5%E5%9B%BE%E6%96%87%E6%95%99%E8%A7%A3%E9%94%81%E5%8F%97%E9%99%90%E9%97%A8%E7%A6%81/%E5%86%92%E5%85%85%E7%B3%BB%E7%BB%9F%E6%88%96%E5%AE%98%E6%96%B9%E5%AE%89%E5%85%A8%E7%BB%84%E4%BB%B6%E8%AF%9D%E6%9C%AF/%5B%E4%BA%8B%E4%BB%B6%5D%20Coper%E9%93%B6%E8%A1%8C%E6%9C%A8%E9%A9%AC%E4%BB%BF%E5%86%92%E5%BA%94%E7%94%A8%E5%BC%B9%E5%87%BA%E8%AE%BE%E7%BD%AE%E6%8E%88%E6%9D%83%E6%8C%87%E5%BC%95%E8%AF%B1%E5%BC%80%E6%97%A0%E9%9A%9C%E7%A2%8D%E7%AA%83%E5%AF%86%E6%88%AA%E7%A0%81.md)
* **真实下载样本**：
  * `Coper_6406d67b9abef51e.apk`：SHA-256 `6406d67b9abef51ee7058c77f886e5828e23c1bf8f31373f8ca2df65abb5b431` | 本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Coper_6406d67b9abef51e.apk`
