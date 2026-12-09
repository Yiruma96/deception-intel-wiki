# [sample] Octo 银行木马仿冒 Google Chrome 的 DEX 内嵌 Base64 多语种无障碍诱导样本分析

* **攻击类型**：Android 银行木马与无障碍权限强迫诱导（DEX 内嵌 Base64 本地 WebView 教学 + 按键劫持与拒权循环 + 窗口凭据窃取）
* **活跃时间与地区**：2023 年捕获（`MalwareBazaar_2022_2026` / `Pool03_StaticOnly`）；内置 `pl`/`pt`/`de`/`es`/`tr`/`it`/`en` 七语种分支，重点沿用土耳其语无障碍描述特征
* **涉事软件与样本**：
  * **伪装应用名与服务名**：`Google Chrome`（桌面显示名与无障碍列表服务名共用 `@7F030000`）
  * **包名与编译目标**：`com.portnight`（`targetSdk=28`，共 25 项权限）
  * **无障碍服务类**：`com.portnight.p058m`（`res/xml-v22/vcrtpnmrrdxfig.xml`，启用 `canRetrieveWindowContent` 与 `canPerformGestures` / `dispatchGesture`，全局通配监听）
  * **核心功能组件**：冷启动入口 `com.portnight.p017g`、轮询调度 `com.portnight.p037c`、前台服务 `p062u`、全屏 WebView 教学页 `com.portnight.p086p`（UA 伪装为 `CriOS/56.0.2924.75`）
  * **恶意家族**：`Octo`
  * **签名证书**：`META-INF/octofud.RSA`，主体字段全空（`Common Name: Unknown, Organizational Unit: Unknown, Organization: Unknown, Locality: Unknown, State/Province: Unknown, Country: Unknown`）
  * **高危权限（共 25 项）**：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`BIND_NOTIFICATION_LISTENER_SERVICE`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`CALL_PHONE`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`WRITE_SETTINGS`，及 `MediaProjection` / `createVirtualDisplay`
  * **样本哈希（SHA-256）**：`0a2f1bdec6df99d0de397ffdd63f1c89341b7bd53fa4dd5868e567109fdd507f`（体积 `196,083` 字节）
  * **本地归档路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Octo_0a2f1bdec6df99d0.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动秒退隐匿入口与直跳系统无障碍

* **行为序列与强迫交互**：
  1. 受害者点击桌面伪装为「Google Chrome」的图标后，入口活动 `com.portnight.p017g.onCreate()`（声明 `excludeFromRecents` 与固定竖屏 `screenOrientation=10`）立即调用 `finish()` 销毁自身，避免在最近任务栏或应用界面留痕。
  2. 后台调度模块 `com.portnight.p037c#case` 检查无障碍服务是否已激活；若未开启且满足 `last_acsb_shown_time`（10 秒 / 30 秒）节流条件，立即调用 `fddo.goto#dgjaertjardthjdgu`，构造显式 Intent 直达 `com.android.settings/.Settings$AccessibilityInstalledServiceActivity`（若失败则回退 `android.settings.ACCESSIBILITY_SETTINGS`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段应用内文字（冷启动入口无界面即退出）。

#### 阶段 2：DEX 内 Base64 解码多语种全屏 WebView 分步教学与按键封锁

* **行为序列与强迫交互**：
  1. 方法 `fddo.for#else` 从 DEX 字节码常量池解码出约 47KB 的本地 Bootstrap HTML 引导页（`guide.html`），`fddo.class#else` 写入 `smart_inject=acsb` 标记后启动 `com.portnight.p086p`。
  2. `p086p#goto` 使用 `loadDataWithBaseURL` 加载本地 HTML，动态替换 `%LANG%`、`%APP_TITLE%`（替换为 `Google Chrome`）、`%IS_XIAOMI%`、`%IS_SAMSUNG%` 等占位符，依据设备语言输出四步无障碍开启教学，页面中**无任何隐私说明、用途解释或取消/跳过按钮**。
  3. 界面通过 `setFinishOnTouchOutside(false)` 禁止外部点击关闭，并在 `p086p#onKeyDown` 中直接吞掉 `HOME(3)`、`BACK(4)` 与 `MENU(82)` 按键事件，阻止用户按常规方式退出引导页。
* **真实诱骗原话 / 界面文案**：

> **【全屏 WebView 四步教学文案（土耳其语分支，`guide.html` JS 变量）】**
> * `"Erişebilirlik Servisleri Etkinleştirme"`（启用无障碍服务）
> * `"Yüklü Servisler menüsünü açın"`（打开「已安装的服务」菜单）
> * `"İndirilen Hizmetler menüsünü açın"`（打开「已下载的服务」菜单）
> * `"Ayarını bulun 'Google Chrome'"`（找到设置项「Google Chrome」）
> * `"Bu ayarı etkinleştirin"`（启用该设置）
> * `"Ayarları Açın"`（打开设置）
>
> **【全屏 WebView 四步教学文案（英语默认分支，`guide.html` JS `default(en)`）】**
> * `"Enable Accessibility Service / Open 'Downloaded Services' / Open 'Installed Services' / Find 'Google Chrome' / Set switch ON / Open Settings"`（启用无障碍服务 / 打开「已下载的服务」/ 打开「已安装的服务」/ 找到「Google Chrome」/ 将开关拨到 ON / 打开设置）

#### 阶段 3：JS 桥再跳设置、系统列表冒名与拒权死循环压迫

* **行为序列与强迫交互**：
  1. 用户点击 WebView 中的「打开设置」按钮时，触发 JavascriptInterface 桥接方法 `com.portnight.p086p$ifdf#open_acsb_settings`，再次拉起系统无障碍已安装服务页，并调用 `try()` 写入 `smart_inject` 及 `finishAndRemoveTask()` 清理应用界面痕迹。
  2. 在系统设置「已安装服务」列表中，恶意条目名称显示为被冒用的「Google Chrome」，而系统服务说明 `android:description` 则呈现特征性的土耳其语错拼文案，诱导用户误认其为浏览器内置服务而开启开关。
  3. 若用户未授权即返回，`p037c#case` 会在 10 秒 / 30 秒节流窗口到期后再次拉起 `p062u` 前台服务与系统无障碍设置页并弹出 Toast 催促；同时 `p086p#case` 每 1000ms 轮询 3 次，未获权即强制走 `try()` 重入循环。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务列表说明（`res/xml-v22/vcrtpnmrrdxfig.xml` `@7F050001`）】**
> * `"Erişebilirlik Servisileri Etkinleştirme"`（启用无障碍服务——含家族特征性拼写错误 `Servisileri`）
>
> **【拒权返回后强制催促 Toast（`com.portnight.p037c#case` 硬编码）】**
> * `"Servisi etkinleştirin"`（请启用该服务——运行期将 `%APP%` 替换为 `Google Chrome`）

#### 阶段 4：无障碍获权后的浏览器凭据抓取与多维窃密

* **行为序列与强迫交互**：
  1. 无障碍服务 `com.portnight.p058m` 在系统设置中被开启后，进入 `onServiceConnected` / `onAccessibilityEvent` 后台静默运行阶段，具备读取窗口内容（`canRetrieveWindowContent`）与手势注入（`dispatchGesture`）能力。
  2. 逆向分析显示 `p058m#final` 读取真实 `com.android.chrome` 浏览器的 `url_bar`，`p058m#const` 抓取 `pin_value` 与 `current_user` 等字段并回传 `"GOOGLE_AUTH"` 日志。
  3. 同时样本申请了设备管理器（`BIND_DEVICE_ADMIN`）、通知监听（`BIND_NOTIFICATION_LISTENER_SERVICE`）、屏幕捕获（`MediaProjection` / `createVirtualDisplay`）及短信收发权限；因 APK `assets/` 内无独立 HTML 覆盖层页面文件，银行钓鱼覆盖层与远程 VNC 交互能力在纯静态边界外需结合运行期确认。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（获权后转入后台监听与凭据抓取）。

---

### 真实样本静态逆向与代码对抗特征

* **DEX 内嵌 Base64 隐藏引导载体**：
  * APK 极小（`196,083` 字节，仅 11 个归档条目，单 `classes.dex` 未加壳），`assets/` 与 `res/` 中完全不包含 HTML 引导文件（`html_assets` 为空），规避传统针对静态资产目录的扫描。
  * 全部 47KB 多语种引导网页以 Base64 常量形式直接硬编码于 `fddo.for#else` 方法中，运行时解码后由 `p086p#goto` 通过 `loadDataWithBaseURL` 注入 WebView，并注册 `Android.open_acsb_settings` JS 桥。
* **品牌复用、签名异常与同源指纹**：
  * 桌面图标名与无障碍服务 `android:label` 共用字符串资源 `@7F030000`（`Google Chrome`），`android:description` 重现 Octo/Coper 地下构建套件标志性的土耳其语错拼 `"Erişebilirlik Servisileri Etkinleştirme"`。
  * 签名证书 `META-INF/octofud.RSA` 所有主体字段均为 `Unknown`，与 Google 官方签名毫无关联。
  * 关键代码与字符串锚点：`com.portnight.p017g.onCreate`、`com.portnight.p037c.case`、`fddo.goto.dgjaertjardthjdgu`、`fddo.for.else`、`com.portnight.p086p.goto`、`com.portnight.p086p$ifdf.open_acsb_settings`、`com.portnight.p086p.onKeyDown`、`com.portnight.p058m.final`、`com.portnight.p058m.const`；DEX 静态命中 `password`、`login`、`webview`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇为基于本地实样与静态逆向审计的归档）
* **真实下载样本**：
  * 来源池：`MalwareBazaar_2022_2026` / `Pool03_StaticOnly`
  * SHA-256：`0a2f1bdec6df99d0de397ffdd63f1c89341b7bd53fa4dd5868e567109fdd507f`
  * 本地样本总库归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Octo_0a2f1bdec6df99d0.apk`（原样本库与静态审计目录：[Octo__0a2f1bdec6.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Octo__0a2f1bdec6.apk)、[静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/Octo__0a2f1bdec6/静态审计报告.md)）
