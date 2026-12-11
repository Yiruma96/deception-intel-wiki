# [事件] Chameleon 阻断指纹人脸生物识别强制降级窃取 PIN 码银行木马

* **攻击类型**：Android 银行木马高危权限诱导与认证降级劫持（Zombinder 伪装投放 + Android 13+「受限设置」HTML 分步拆盾诱导 + `InterruptBiometric` 强制阻断指纹/人脸认证降级窃取锁屏 PIN + `UsageStats` 备用前台检测覆盖层窃密）
* **活跃时间与地区**：2023 年 1 月首次现身（初期主要针对澳大利亚与波兰，包括冒充澳大利亚税务局 ATO 及波兰主流银行与加密货币服务）；2023 年底至 2024 年经 Zombinder 升级演化后于 2023 年 12 月 21 日由 ThreatFabric 披露 · 波及澳大利亚、波兰、英国与意大利
* **涉事软件与样本**：
  * **恶意家族与投放器**：`Chameleon`（含 `Chameleon.B` 变种）及双阶段投放器 `Zombinder`（部分战役同步投放 `Hook` 木马家族）
  * **权威报告披露样本（均伪装 `Google Chrome`）**：
    * `Z72645c414ce232f45.Z35aad4dde2ff09b48`（`Chrome`，SHA-256：`2211c48a4ace970e0a9b3da75ac246bd9abaaaf4f0806ec32401589856ea2434`）
    * `com.busy.lady`（`Chrome`，SHA-256：`0a6ffd4163cd96d7d262be5ae7fa5cfc3affbea822d122c0803379d78431e5f6`）
    * `qWQCnKxHcb4762ce6c5c584085f9d70.qWQCnKxHcc4d1...`（`Chrome`，SHA-256：`c892786de2f7a8b6ccf6c48cdc6fb39234feb988ac9b9d1de3eccf8ee61ea147`）
    * `cTfoGw1db1eada1946a0e4cae.cTfoGwba06e365976c568...`（`Chrome`，SHA-256：`a27170030cecd641d0ed2d7ede87b4d0c5b469d47a8cf611372376e0bd3344dd`）
    * `FIdce47ff6d0098ccb8c97.Fl30efa7256a963112de8d`（`Chrome`，SHA-256：`2d05a21d944038ef00837f0c89e8dad695f5d7daddd249c3f7884323931a6f84`）
  * **关联本地实测恶意样本（伪装澳洲加密货币交易所 `CoinSpot`）**：
    * `com.top.omit`（显示名 `CoinSpot`，2023-04-13 首次捕获，SHA-256：`153410238d01773e5c705c6d18955793bd61cb2e82c5c7656e74563bb43b3ffa`，本地归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Chameleon_153410238d01_153410238d01773e5c705c6d18955793bd61cb2e82c5c7656e74563bb43b3ffa.zip` 及 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Chameleon_153410238d01773e.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（合法 CDN 与钓鱼页伪装 Chrome / 税务局 / 交易所投放）

* **行为序列与强迫交互**：
  1. 早期波次中，Chameleon 通过钓鱼网页与合法内容分发网络（CDN）URL 分发 APK，主要在澳大利亚与波兰冒充澳大利亚税务局（ATO）、当地主流银行应用以及加密货币服务（如本地实样中的 `CoinSpot`）。
  2. 2023 年底演化出的新版变种进一步将目标扩展至英国与意大利，改用升级版 `Zombinder` 双阶段投放器，利用 `PackageInstaller` 的 `SESSION_API` 安装会话机制，将自身伪装为 `Google Chrome` 浏览器应用落地至受害者设备。
* **真实诱骗原话 / 界面文案**：
  * 伪装应用名称与机构名：`"Google Chrome"`（`Chameleon.B` 批量样本）、`"CoinSpot"`（`com.top.omit` 本地实样）、`"Australian Taxation Office (ATO)"`（早期澳洲波次）。

![阶段 1 实景（报告原图）：ThreatFabric 披露的四份伪装 Google Chrome 的 Chameleon.B 样本清单及其随机化包名与 SHA-256](../../../../assets/report_screenshots/p1_perm/www-threatfabric-com-59f7637e18_ea14023a.png)

#### 阶段 2：诱导解除 Android 13+「受限设置」并开启无障碍服务

* **行为序列与强迫交互**：
  1. 针对 Android 13（API Level 33）及以上系统对侧载应用默认禁用无障碍服务的「受限设置（Restricted Settings）」安全机制，新版 Chameleon 在收到 C2 下发的 `"android_13"` 指令后，会检测 `Build.VERSION.SDK_INT >= 33` 及 `"restrict_opened"` 状态；若存在限制，立即通过 `Intent.putExtra("action", "restriction")` 跳转至内置 HTML 引导页，手把手指导受害者进入系统应用信息页手动解除「允许受限设置」，并一步步开启无障碍服务。
  2. 在关联本地实测样本 `CoinSpot`（`com.top.omit`）中，攻击者还将一份 17,970 字节的 HTML/CSS/SVG/多语种 JS 页面经过 Base64 编码藏入 `resources.arsc` 的 `webhhelp` 字符串键中；运行期在 WebView 内解码渲染出像素级高仿 Android「无障碍服务 → 已下载的服务」列表页，并叠加固定定位的悬浮动态指向手指 SVG（`st01`），根据 `navigator.language` 自适应匹配 15+ 种系统语言，精准引导用户点击 `Open Settings` 并打开对应开关。
* **真实诱骗原话 / 界面文案**：

> **【本地实样 `com.top.omit` (`webhhelp` Base64 解码) 高仿系统无障碍设置页多语种文案原文】**
> * 英语（`en`）：`"Accessibility Service"` → `"DOWNLOADED SERVICES"` → `"Switch Access"` / `"TalkBack"` (`"OFF"`) → 引导按钮 `"Open Settings"`（无障碍服务 → 已下载的服务 → 开关控制 / TalkBack（关闭）→ 打开设置）
> * 德语（`de`）：`"Eingabehilfedienst"` → `"HERUNTERGELADENE DIENSTLEISTUNGEN"` → `"Zugriff wechseln"` (`"AUS"`)
> * 意大利语（`it`）：`"Servizio di accessibilità"` → `"SERVIZI SCARICATI"` → `"Cambia accesso"`
> * 波兰语（`pl`）：`"Usługa dostępności"` → `"POBRANE USŁUGI"` → `"Przełącz dostęp"`
> * 西班牙语（`es`）：`"Accesibilidad"` → `"Servicios instalados"` → `"Abrir Ajustes"`
> * 繁体中文机翻指纹（`zh`）：「無障礙服務」→「下載的服務」→「開關訪問」→「頂嘴」（将原生英文 `TalkBack` 机械直译为「頂嘴」）

#### 阶段 3：阻断生物识别认证，强制降级窃取明文锁屏 PIN

* **行为序列与强迫交互**：
  1. 取得无障碍服务权限后，新版 Chameleon 支持接收 C2 指令 `"interrupt_biometric"` 并执行 `InterruptBiometric` 方法。
  2. 该方法结合 `KeyguardManager` API（`isKeyguardSecure()`）与 `AccessibilityEvent` 实时监测设备屏幕状态与锁屏界面节点；只要屏幕未处于原生图案（`lockPatternView`）、PIN 码（`pinEntry`）或密码输入框（`passwordEntry`）界面，木马即利用无障碍辅助操作持续打断指纹或人脸识别弹窗，迫使设备回退至传统的 PIN 码、图案或密码认证方式。
  3. 受害者被迫在屏幕上输入锁屏 PIN 码或密码时，Chameleon 通过键盘记录（Keylogging）完整截获明文解锁凭据；由于生物特征本身无法被远程复现，强制降级至 PIN 码使攻击者此后可随时借助无障碍手势与动作远程唤醒并解锁受害者手机。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体伪造提示文案，该阶段主要通过高频打断系统生物识别弹窗迫使系统回退至原生锁屏 PIN/图案输入界面（原文核心机制界定：`"So although the victim's biometric data remains out of reach for actors, they force the device to fall back to PIN authentication, thereby bypassing biometric protection entirely."`）。

#### 阶段 4：双模前台监测、覆盖层窃密与设备接管（DTO / ATO）收割

* **行为序列与强迫交互**：
  1. 在完成凭据窃取与驻留后，Chameleon 通过 `AlarmManager` 每 60 秒（`60000L`）周期性调度任务，并在接收 `"inejction_type"` [sic] 指令后支持在 `"a11y"`（无障碍）与 `"usagestats"`（`UsageStats` 应用使用情况统计，适用于 Android 23+）两种前台监测模式间动态切换——即便无障碍服务被关闭，仍可通过 `UsageStats` 获取当前前台应用包名并按配置拉起覆盖层 `Injection` 活动。
  2. 在收割阶段，Chameleon 集成了完整的能力矩阵：覆盖层攻击（Overlay attack）、键盘记录（Key Logger）、屏幕截图（Screen Capture）、Cookie 窃取（Cookie Stealing）、通知与短信拦截（Push/SMS Interception）、通讯录与文件及地理位置窃取、通过无障碍执行远程操作（DTO）、SOCKS 代理、通话控制，以及阻止卸载、杀软规避与阻止关机（Deny Power Off）等持久化对抗能力，最终实现账户接管（ATO）与设备接管（DTO）资金盗转。

![阶段 4 实景（报告原图）：ThreatFabric 梳理的 Chameleon Android 银行木马全链路能力矩阵（涵盖分发、变现、ATO 欺诈、DTO 设备接管与抗卸载持久化五大模块）](../../../../assets/report_screenshots/p1_perm/www-threatfabric-com-59f7637e18_117f2bf6.png)

---

### 真实样本静态逆向与代码对抗特征

* **Android 13+ 受限设置检测与引导触发（ThreatFabric 逆向片段）**：
  * 检测指令开关 `"android_13"`、`Build.VERSION.SDK_INT >= 33` 以及尚未解锁标记 `"restrict_opened"`，满足条件即跳转加载内置 HTML 分步引导页：
  ```java
  if (!class.devicebuild() && (class2.commandlist("android_13", Boolean.valueOf(true)) && Build.VERSION.SDK_INT >= 33 && !class2.commandlist("restrict_opened", Boolean.FALSE))
  {
      this.startActivity(new Intent(this, class0).putExtra("action", "restriction"));
  }
  ```
* **`InterruptBiometric` 锁屏状态探测与生物识别打断逻辑（ThreatFabric 逆向片段）**：
  * 校验屏幕状态与 `KeyguardManager.isKeyguardSecure()`，通过 `findViewByContainsID(getRootInActiveWindow(), ...)` 检测当前界面是否已出现 `lockPatternView`、`pinEntry` 或 `passwordEntry`，若尚未退回标准口令输入界面的话则继续执行无障碍打断动作：
  ```java
  public final void interruptBiometric(AccessibilityEvent accessibilityEvent0) {
      if (accessibilityEvent0.getPackageName() != null) {
          if (bCBFNOgmB2372b7065b5f58f8f9f.screenstatus != 1 && (KeyguardManager != null && (KeyguardManager.isKeyguardSecure()))) {
              if (getInstance.findViewByContainsID(getInstance.getRootInActiveWindow(), "lockPatternView") != null) {
                  return;
              }
              if (getInstance.findViewByContainsID(getInstance.getRootInActiveWindow(), "pinEntry") != null) {
                  return;
              }
              if (getInstance.findViewByContainsID(getInstance.getRootInActiveWindow(), "passwordEntry") != null) {
                  return;
              }
          }
  ```
* **`AlarmManager` 定时调度与 `a11y` / `usagestats` 双模覆盖层切换（ThreatFabric 逆向片段）**：
  * 使用 `AlarmManager.set` 每 60 秒循环唤醒广播；当无障碍未开启或 C2 指定 `"inejction_type"` 为 `"usagestats"` 时，降级调用 `class.usage_stats()` 获取前台包名并在命中配置后通过 `ActivityThread.startActivity` 启动注入界面：
  ```java
  public final void run() {
      ((AlarmManager)class.this.getApplicationContext().getSystemService("alarm")).set(0, System.currentTimeMillis() + 60000L, PendingIntent.getBroadcast(class.this.getApplicationContext(), 5333, new Intent(class.this.getApplicationContext(), class2.class), 0xC000000));
      if (!class.accessibility_enabled(class2.class) || (class.list("inejction_type", "a11y").equals("usagestats"))) {
          if (class.usage_stats()) {
              String s = class.this.currentActivity();
              if ((class.commandlist("injection", Boolean.TRUE)) && (class.config(s)) && !false) {
                  new Handler(Looper.getMainLooper()).post(new Runnable() {
                      @Override
                      public final void run() {
                          ActivityThread.startActivity(new Intent(ActivityThread, class2.class).putExtra("app", this.val$lastPackage).addFlags(0x10000000).addFlags(0x8000));
                      }
  ```
* **关联本地实样 `com.top.omit`（`15341023`）静态与 Base64 隐藏资产特征**：
  * **基础结构**：`minSdk=16` / `targetSdk=26`，单 `classes.dex`（1,742,356 字节，未加壳），Manifest 声明 35 项权限（含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_INSTALL_PACKAGES`），内置多版本无障碍配置 `res/xml/accessibility.xml`、`res/xml-v18/accessibility.xml`、`res/xml-v22/accessibility.xml` 与 4 份 HTML/JS 资产，Activity 与 Service 采用 32 位十六进制随机类名混淆（`c7ed26b8...`）。
  * **Base64 藏匿高仿无障碍设置页（`strings.xml -> webhhelp`）**：将 17,970 字节的仿 Android 无障碍设置页编码后存入字符串资源 `webhhelp` 规避明文 `assets/` HTML 扫描，DOM 内嵌系统返回箭头 PNG 与固定定位手指 SVG（`st01`）配合多语种词典 `objLang` 渲染诱导页：
  ```html
  <h3>%Enable_Accessibility_Service%</h3>
  <div class="header">
      <img src="data:image/png;base64,..." />
      <b id="accessability1"></b>
  </div>
  <div class="hsp"><b id="downloadedservice"></b></div>
  <div class="els"><div class="nm"><b id="switchaccess"></b></div><div id="off3"></div></div>
  <div class="els"><div class="nm"><b id="talkback"></b></div><div id="off4"></div></div>
  <img class="st01" style="z-index: 999; position: fixed; width: 60px;" src="data:image/svg+xml,..." />
  ```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Android Banking Trojan Chameleon can now bypass any Biometric Authentication - ThreatFabric](https://www.threatfabric.com/blogs/android-banking-trojan-chameleon-is-back-in-action)
* **真实下载样本**：
  * **MalwareBazaar**：[SHA-256 `153410238d01773e5c705c6d18955793bd61cb2e82c5c7656e74563bb43b3ffa`](https://bazaar.abuse.ch/sample/153410238d01773e5c705c6d18955793bd61cb2e82c5c7656e74563bb43b3ffa/)（`com.top.omit` / `CoinSpot`）
  * **本地归档路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Chameleon_153410238d01_153410238d01773e5c705c6d18955793bd61cb2e82c5c7656e74563bb43b3ffa.zip` 及 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Chameleon_153410238d01773e.apk`
* [ThreatFabric: Chameleon Is Now Targeting Employees Masquerading as a CRM App (2024-08)](https://www.threatfabric.com/blogs/chameleon-is-now-targeting-employees-masquerading-as-crm-app)
