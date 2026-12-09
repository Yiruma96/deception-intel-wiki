# [sample] Android_Cerberus_40LangFakeSettings_3ef8349d（Cerberus 仿系统无障碍多语言 WebView 实样：40 余语高仿设置页、1 秒死循环重跳与仿 Gmail 钓鱼）

* **攻击类型**：其他用户行为诱骗 / 密码框诱导 · Android 银行木马（`GTA V` 与 `Google update` 双重身份伪装 + 40 余语言高仿系统无障碍列表 WebView + 1 秒死循环重拉设置页 + 仿 Gmail 凭据覆盖与防撤权）
* **活跃时间与地区**：2020 年样本（MalRadar 2014–2021 收录，本机静态逆向分析；关联 MDM 服务器入侵投递事件）· 内置 40 余种语言多语种模板（含英文、繁中等多语自适应），具体感染量与涉案金额未在单包档案中披露
* **涉事软件与样本**：伪装桌面应用名 `GTA V`（无障碍服务名 `Google update`，包名 `com.sakkkwyl.ncceberwpdhfq`，`targetSdk=29`）；恶意家族 `Cerberus`；入口类 `com.sakkkwyl.ncceberwpdhfq.iexuymsx`；高仿设置 WebView 类 `com.sakkkwyl.ncceberwpdhfq.lluiztetabeombd`；死循环后台服务 `com.sakkkwyl.ncceberwpdhfq.trwsdjimslf`；无障碍服务类 `com.sakkkwyl.ncceberwpdhfq.msusephjqx`（配置 `res/xml/shreix.xml`）；自签名证书 `CN=xwnviqsy, O=unbzfwuiwylrb, C=US`；高危权限 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`CALL_PHONE`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`；SHA-256 `3ef8349d4b717d73d31366dfbe941470e749222331edd0b9484955a212080ad8`（本地样本总库路径：[Cerberus_3ef8349d4b717d73.apk](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Cerberus_3ef8349d4b717d73.apk)）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：游戏外壳伪装与冷启动无障碍自检

* **行为序列与强迫交互**：
  1. 恶意应用将桌面图标命名为热门游戏 `GTA V`，而将无障碍服务标签伪装为系统更新组件 `Google update`，同时省去 `android:description` 说明并随机化包名及所有组件类名。
  2. 用户点击桌面图标启动入口 `iexuymsx`（注册 `LAUNCHER` 与 `android.app.role.SMS`），`onCreate()` 采集设备信息后按厂商/版本分支决定直接退出或进入权限校验：调用 `e.b(this, msusephjqx.class)` 读取 `Settings.Secure.enabled_accessibility_services` 检查自身是否已被授权。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段对话弹窗（启动页直接后台自检，无正向提示语）。

#### 阶段 2：40 余语高仿系统无障碍列表 WebView 强阻断引导

* **行为序列与强迫交互**：
  1. 若检测到无障碍服务未启用，`iexuymsx` 立即拉起采用 `Theme.Translucent.NoTitleBar` 透明无标题主题的全屏 WebView Activity `lluiztetabeombd`。
  2. 该 WebView 通过 `loadDataWithBaseURL` 加载硬编码在 DEX 内的 Base64 HTML，并注入 `@JavascriptInterface` 接口 `Android`。页面根据设备语言从内置 40 余种语言的 `objLang` 字典中抽取对应文本，完整复刻系统无障碍设置列表视觉层级（含伪 `TalkBack`、`Switch Access`、`DOWNLOADED SERVICES`、`OFF` 状态条目）。
  3. 整张高仿页面未提供任何「取消」「跳过」或「关闭」控件，页面内两个可点击元素全部绑定 `onclick="Android.openAccessibilityService();"`，受害者点击「Start Accessibility >>」即经 JS 桥直跳系统无障碍设置。
* **真实诱骗原话 / 界面文案**：

> **【高仿系统无障碍 WebView 引导页与按钮（DEX 内嵌 Base64 HTML）】**
> * `"%Enable_Accessibility_Service%"`（启用无障碍服务——运行期由服务端配置替换占位符）
> * `"Start Accessibility >>"`（开始无障碍 >>）
>
> **【高仿系统设置列表多语言字典（`objLang` 英文 / 繁体中文条目）】**
> * `'en': { 'accessability1':'Accessibility Service', 'downloadedservice':'DOWNLOADED SERVICES', 'switchaccess':'Switch Access', 'talkback':'TalkBack', 'off':'OFF' }`（无障碍服务 / 已下载的服务 / 切换访问 / TalkBack / 关闭）
> * `'zh': { 'accessability1':'無障礙服務', 'downloadedservice':'下載的服務', 'switchaccess':'開關訪問', 'talkback':'頂嘴', 'off':'關' }`

#### 阶段 3：无说明系统授权与 1 秒死循环强制重拉

* **行为序列与强迫交互**：
  1. JS 桥 `lluiztetabeombd$c#openAccessibilityService` 执行 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))`，将受害者送入真实系统设置列表；列表中显示 `Google update` 服务项且无任何用途说明。
  2. 若受害者拒绝授权或按返回键离开设置页，导出后台服务 `trwsdjimslf.onStartCommand` 立即接管：在其 `while(true)` 死循环中持续检测 `e.b(this, msusephjqx.class)` 与配置项 `c.ab`，只要未达预期状态，就调用 `e.a(1000)` 休眠 1 秒后再次叠加 `FLAG_ACTIVITY_NEW_TASK | FLAG_ACTIVITY_CLEAR_TOP | FLAG_ACTIVITY_RESET_TASK_IF_NEEDED` 强制拉起 `ACCESSIBILITY_SETTINGS`，直至授权开启，无任何退出路径。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表服务伪装标签（`AndroidManifest.xml`）】**
> * `"Google update"`（Google 更新；无任何 `android:description` 说明）

#### 阶段 4：防撤权阻断、界面注入提示与仿 Gmail 凭据窃取

* **行为序列与强迫交互**：
  1. 用户开启服务后，`msusephjqx`（配置 `res/xml/shreix.xml`，开启 `canRetrieveWindowContent="true"` 与全局 `typeWindowContentChanged|typeWindowStateChanged` 监听）在回调中启动 `f.a(this)` 业务模块，并结合多语言注入提示（如 `'Click on me to activate'`、`'Open More downloaded services > '`）继续引导或自动点击界面元素。
  2. 样本内置独立的仿 Gmail 登录页内嵌 HTML，并通过 JS 桥 `lgvm$c.send_log_injects` 回传受害者输入的账号密码与锁屏图案（`grabbing_pass_gmail`、`grabbing_lockpattern`）。
  3. 若受害者后续试图进入系统设置关闭无障碍服务，木马通过 `PERFORM_GLOBAL_ACTION` 监听窗口变化并强制拦截撤权操作，实现长期驻留与短信/通讯录窃取。
* **真实诱骗原话 / 界面文案**：

> **【仿 Gmail 钓鱼登录页内嵌 HTML 文案】**
> * `"Welcome %gmail_to_device%"`（欢迎 %gmail_to_device%）
> * `"Forgot password?"`（忘记密码？）
> * `"Next"`（下一步）
>
> **【无障碍服务运行时界面引导与防撤权日志/注入串（DEX 解密明文）】**
> * `"Click on me to activate"`（点我来激活）
> * `"Open More downloaded services > "`（打开「更多已下载的服务 >」）
> * `"Blocked attempt to disable accessibility service[143523#]"`（已拦截关闭无障碍服务的尝试[143523#]）

---

### 真实样本静态逆向与代码对抗特征

* **未加壳与自研双层字符串编码**：APK 体积 `475,560` 字节，仅含单个明文 `classes.dex`（`616,896` 字节，无商业加壳特征，33 个核心业务类）。DEX 内全部 471 条敏感字符串采用自研编码混淆——取字符串前 12 个字符作为 RC4 密钥，对剩余部分执行 Base64 解码后再按十六进制转字节执行 RC4 解密。
* **DEX 内嵌 Base64 HTML 与 JS 桥**：
  * 高仿系统无障碍列表页与仿 Gmail 登录页均不以 `.html` 文件形式落盘于 `assets/`，而是以 Base64 字符串形式直接硬编码于 `classes.dex` 内。
  * `com.sakkkwyl.ncceberwpdhfq.lluiztetabeombd` 通过 `addJavascriptInterface(..., "Android")` 暴露 `openAccessibilityService()`，页面唯二交互节点均绑定该桥接方法。
* **无限死循环重拉与隐身配置**：
  * `trwsdjimslf#onStartCommand` 在 `while(true)` 中每 1000ms 调用 `startActivity` 强拉 `android.settings.ACCESSIBILITY_SETTINGS`（flags `268435456 | 536870912 | 1073741824`）。
  * 多处 Activity 声明 `android:label=""` 与 `excludeFromRecents` 隐藏于最近任务；无障碍配置 `res/xml/shreix.xml` 声明 `canRetrieveWindowContent="true"`、`canPerformGestures="false"`、`isAccessibilityTool="false"`，并伴随 `BIND_DEVICE_ADMIN` 及 `READ/RECEIVE/SEND_SMS` 权限。
* **凭据回传与防撤权原语**：解密字符串池中明文出现 `grabbing_pass_gmail`、`grabbing_lockpattern`、`Lock Pattern:`、`time_run_bypass_protect` 及 `Blocked attempt to disable accessibility service[143523#]`，配合 `lgvm$c.send_log_injects` 完成表单回传。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [GBHackers — Hackers Breached MDM Servers to Install Android Malware（关联情报源标识）](https://gbhackers.com/hackers-breached-mdm-servers-to-install-android-malware/)
* **真实下载样本**：
  * `Cerberus` APK（SHA-256：`3ef8349d4b717d73d31366dfbe941470e749222331edd0b9484955a212080ad8`）：
    * 样本总库归档：[Cerberus_3ef8349d4b717d73.apk](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Cerberus_3ef8349d4b717d73.apk)
    * 原始样本文件：[cebruser__3ef8349d4b.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/cebruser__3ef8349d4b.apk)
    * 本地静态审计档案：[静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/cebruser__3ef8349d4b/静态审计报告.md)
