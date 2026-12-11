# [事件] BugDrop与Chameleon加载器弹出分步图文教程诱导进入三点菜单解封受限设置案

* **攻击类型**：Android 恶意加载器与银行木马投放（`PackageInstaller` `SESSION_API` 绕过 Android 13 受限设置、内置 HTML 分步引导页拆盾开启无障碍服务、生物识别认证强制降级绕过、动态任务调度、银行界面叠加攻击与设备接管 DTO/ATO）
* **活跃时间与地区**：
  * `BugDrop` 与 `Hadoken Security` 关联活动：2022 年 5 月 31 日（团伙自宣帖发布）至 2022 年 8 月 16 日（ThreatFabric 披露）· 涉俄罗斯组织（`ru.mw`）、西班牙金融机构（`BBVA`）及默认预设 `+92` 区号（巴基斯坦）；
  * `Chameleon` 家族演进活动：2023 年 1 月初版出现（主要针对澳大利亚与波兰用户，冒充澳大利亚税务局 ATO 及波兰主流银行应用）至 2023 年 12 月 21 日（ThreatFabric 披露通过 `Zombinder` 分发的升级版 `Chameleon` 变种，目标扩展至英国与意大利 Android 用户）· 原文未披露具体感染总人数与涉案金额
* **涉事软件与样本**：
  * **幕后团伙与恶意家族**：`Hadoken Security`（自宣拥有 `Xenomorph` 银行木马、`MaqSpy` 间谍木马及 `Gymdrop` 加载器），新研发加载器 `BugDrop`（复用 `Brox` / `MasterFred` 源码）；升级版 `Chameleon` 银行木马，配合 `Zombinder` 两阶段分发器（同步投递 `Chameleon` 与 `Hook` 家族）
  * **伪装应用与包名**：
    * `BugDrop`：`another QRScan`（`hdkjvi.looawt.fpfzys`，含复用自 `Brox` 的 `com.secpro.androidapkupdater` 及默认 `+92` 区号的虚假 WhatsApp 发送活动）
    * `Xenomorph`：`Android Security Service`（`deceva.lgmihi.wtcozl`）、`Task Scheduler`（`wyrkpv.slyffg.berykl`）
    * `Gymdrop`：`Gym and Fitness Trainer`（`com.gym.trainer.jeux`）、`Document Scanner`（`com.portus.docscan`）
    * `Brox`：`Master`（`master.com`）、`Test`（`com.test.com`）
    * `Chameleon` 新变种：`Chrome`（`Z72645c414ce232f45.Z35aad4dde2ff09b48`、`com.busy.lady`）；早期版本伪装为 `Australian Taxation Office (ATO)` 及波兰银行应用
  * **C2 与恶意托管域名/路径**：`onion.ws`（TOR 协议 C2）、`http://repo.had0k3n.tech`（Port 8088 开放目录含 `8-aligned.apk`、`anotherqr.apk`、`bbva.html`、`deceva.lgmihi.wtcozl.apk`、`gmail.html`）、`http://x2u2.art/pt/pt.sibs.android.mbway.html`、`http://x2u2.art/pt/wit.android.bcpBankingApp.millennium.html`；`Chameleon` 使用钓鱼落地页配合合法 CDN 分发安装包
  * **高危权限与关键 API**：`Accessibility Services`（无障碍服务）、`REQUEST_INSTALL_PACKAGES`、`PackageInstaller` `SESSION_API`（`com.example.android.apis.content.SESSION_API_PACKAGE_INSTALLED`）、`KeyguardManager` API、`AlarmManager` API、`usagestats`（应用使用情况统计）
  * **SHA-256 哈希**：
    * `BugDrop`（`another QRScan`）：`214a576b46241bdf76bb4dbeacc7a456905eacd345fc515e0b38d6976c271168`、`367ae87d74c4d45aec595bdccee83a2d38b8ceb71956c902716141f163987c8a`
    * `Xenomorph`：`ab345951a3e673aec99f80d39fa8f9cdb0d1ac07e0322dae3497c237f7b37277`（`Android Security Service`）、`65c655663b9bd756864591a605ab935e52e5295735cb8d31d16e1a6bc2c19c28`（`Task Scheduler`）
    * `Gymdrop`：`30ee6f4ea71958c2b8d3c98a73408979f8179159acccc01b6fd53ccb20579b6b`（`Gym and Fitness Trainer`）、`3484a3e8743d65510de60b7bc91ee87da57573e22294fc36f731b3e1096adf15`（`Document Scanner`）
    * `Brox`：`1284d9e44fa5ac5b645c26c5e941cc392d77ab24ebfa91948688ce769ff71667`（`Master`）、`8d9facf6319339cfaf0de3e2da5727bd25a933b34b5f0b0029459d6d7e22689a`（`Test`）
    * `Chameleon` 新变种（`Chrome`）：`2211c48a4ace970e0a9b3da75ac246bd9abaaaf4f0806ec32401589856ea2434`（`Z72645c414ce232f45.Z35aad4dde2ff09b48`）、`0a6ffd4163cd96d7d262be5ae7fa5cfc3affbea822d122c0803379d78431e5f6`（`com.busy.lady`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装合法应用投递两阶段加载器（BugDrop 与 Zombinder/Chameleon）

* **行为序列与强迫交互**：
  1. **Hadoken Security / BugDrop 分发链**：攻击者在开放服务器 `repo.had0k3n.tech`（Port 8088）同时托管 `Xenomorph` 样本（`Android Security Service`、`Task Scheduler`）、叠加页面（`bbva.html`、`gmail.html`）以及伪装为二维码扫描器的 `BugDrop` 安装包 `anotherqr.apk`（应用名 `another QRScan`），其中部分虚假界面包含默认国家区号 `+92`（巴基斯坦）的 WhatsApp 消息发送页。
  2. **Chameleon / Zombinder 分发链**：`Chameleon` 早期版本在澳大利亚（冒充澳大利亚税务局 `ATO`）和波兰（冒充主流银行 App）通过钓鱼页面与合法 CDN 分发；2023 年底的升级版则由更新后的 `Zombinder` 两阶段分发器投递，在英国和意大利常伪装为 `Google Chrome` 浏览器诱骗用户下载安装。
* **真实诱骗原话 / 界面文案**：

> **【攻击团伙自宣页面原话（repo.had0k3n.tech 重定向主页，2022-05-31）】**
> * `"We are Hadoken.Security"`（“我们是 Hadoken.Security”）
> * `"Our mainstream products: • Xenomorph Banker RAT • MaqSpy spyware RAT • Gymdropper Family - the most successful malware distribution companies through the implementation of the downloader in popular applications from google play"`（“我们的主流产品：• Xenomorph 银行木马 RAT • MaqSpy 间谍木马 RAT • Gymdropper 家族——通过在 Google Play 热门应用中植入下载器而成为最成功的恶意软件分发方”）

![阶段 1 实景（报告原图）：Hadoken Group 自宣页面与 repo.had0k3n.tech 开放目录内托管的 anotherqr.apk、deceva.lgmihi.wtcozl.apk 及 bbva.html/gmail.html 文件清单](../../../../assets/report_screenshots/p1_perm/www-threatfabric-com-a63c4e8553_a4574ecb.png)

#### 阶段 2：规避 Android 13 受限设置拦截（Session API 安装与 HTML 分步指引拆盾）

* **行为序列与强迫交互**：
  1. **路线 A（BugDrop 与 Zombinder 基于 Session API 绕过受限设置）**：由于 Google 从 Android 13 起引入“受限设置（Restricted Settings）”禁止传统侧载应用申请无障碍权限，仅允许由基于会话的 API（Session-based API，应用商店常用方式）安装的程序申请权限，`BugDrop` 基于 `Brox` 教程代码测试加入 `SESSION_API_PACKAGE_INSTALLED` 动作，试图以会话安装方式落地 `Xenomorph`（早期开发中版本因漏声明 `REQUEST_INSTALL_PACKAGES` 而向 `onion.ws` TOR C2 报错回传）；后续成熟化的 `Zombinder` 已完整使用 `PackageInstaller` 的 `SESSION_API` 执行两阶段释放，同时部署 `Chameleon` 与 `Hook` 家族。
  2. **路线 B（Chameleon 检测到 Android 13 受限设置后弹出 HTML 分步引导页）**：当升级版 `Chameleon` 接收到 C2 下发的 `"android_13"` 指令，且检测到设备系统版本为 Android 13 及以上（`Build.VERSION.SDK_INT >= 33`）同时尚未标记 `"restrict_opened"` 时，会主动启动携带 `putExtra("action", "restriction")` 的 Activity。
  3. **诱导手动解封与启用无障碍**：一旦确认设备上存在 Android 13 受限设置拦截，木马立即加载一张内置 HTML 引导页面，通过手动分步流程诱导受害者一步步解除系统限制并开启无障碍服务（Accessibility Service）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * ThreatFabric 披露，Chameleon 在确认设备存在 Android 13 受限设置后，加载内置 HTML 页面，通过手动分步流程（"guiding users through a manual step-by-step process to enable the Accessibility Service on Android 13 and higher"）引导用户在 Android 13 及更高版本设备上启用无障碍服务。

#### 阶段 3：无障碍接管与生物识别认证强制降级（InterruptBiometric）

* **行为序列与强迫交互**：
  1. **`BugDrop` 启动交互与 C2 拉取**：伪装为二维码阅读器的 `BugDrop` 启动后直接向用户索取无障碍服务权限；获权后在界面展示加载动画，同时连接 `onion.ws` TOR C2 获取配置及后续 `Xenomorph` 载荷下载地址。
  2. **`Chameleon` 强制打断生物识别弹窗**：`Chameleon` 收到 C2 指令 `"interrupt_biometric"` 后触发 `InterruptBiometric` 方法，利用 `KeyguardManager` API（检查 `isKeyguardSecure()`）和 `AccessibilityEvent` 实时监测锁屏状态与界面元素（检查是否已处于 `lockPatternView`、`pinEntry` 或 `passwordEntry`）。
  3. **降级切换至 PIN/图案解锁**：在满足条件时，木马通过无障碍事件动作将生物识别认证界面强制切换为标准 PIN/图案/密码认证——由于攻击者无法获取受害者的指纹或面部等生物特征数据，该降级操作一方面使木马可通过键盘记录窃取 PIN 码、密码或解锁图案，另一方面可利用已窃取的 PIN/密码配合无障碍手势在后续随时主动解锁受害设备。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段施害方具体诱骗文案。

#### 阶段 4：任务调度监测前台与银行界面叠加窃密、设备接管（DTO/ATO）

* **行为序列与强迫交互**：
  1. **动态调度与双模前台监测**：升级版 `Chameleon` 引入 `AlarmManager` 定时任务调度，并支持 C2 指令 `"inejction_type"` [sic]：当无障碍服务启用时通过无障碍监听前台并拉起 `"Injection"` 叠加层活动；若无障碍被关闭，则自动切换至 `"usagestats"` 模式（Android API 23+），通过采集用户应用使用统计识别当前前台银行应用并触发叠加攻击。
  2. **银行叠加界面窃密（Credential Harvesting）**：`Xenomorph` 安装后向 C2 请求加密 JSON 配置，下发目标应用包名与对应的钓鱼 HTML 地址（如 `http://repo.had0k3n.tech/bbva.html`、`http://x2u2.art/pt/pt.sibs.android.mbway.html`、`http://x2u2.art/pt/wit.android.bcpBankingApp.millennium.html` 等），在用户打开目标银行或邮箱（如 Gmail）App 时覆盖高仿登录页面。
  3. **代理与设备接管（DTO/ATO）**：`Xenomorph` 的运行时模块（Runtime modules）及 `Chameleon` 的代理与无障碍操控能力可在受感染设备上直接执行手势、点击与屏幕读取，绕过静态凭据依赖，在已授权金融会话中完成账户接管（ATO）与设备接管（DTO）。
* **真实诱骗原话 / 界面文案**：

> **【BBVA 西班牙银行高仿叠加登录界面原话（bbva.html）】**
> * `"NIF, NIE, Tarjeta o Pasaporte"`（“身份证号 NIF、外国人居留号 NIE、银行卡或护照”）
> * `"Clave de acceso"`（“访问密码”）
> * `"¿Has olvidado tu clave de acceso?"`（“忘记访问密码？”）
> * `"Iniciar sesión"` / `"Crear clave de acceso"` / `"Hazte cliente"`（“登录” / “创建访问密码” / “成为客户”）

![阶段 4 实景（报告原图）：Xenomorph C2 返回的加密解密后 JSON 叠加配置及指向的 http://repo.had0k3n.tech/bbva.html 高仿西班牙银行登录覆盖界面](../../../../assets/report_screenshots/p1_perm/www-threatfabric-com-a63c4e8553_75039722.png)

---

### 真实样本静态逆向与代码对抗特征

* **1. `BugDrop` 基于 Session API 的安装包构造片段（Smali）**：
  在源自 `Brox`（`com.secpro.androidapkupdater`）的修改代码中引入 `SESSION_API_PACKAGE_INSTALLED` 意图动作，用于测试通过会话式安装绕过 Android 13 受限设置：
```smali
.method public constructor <init>(Context, String, c)V
          .registers 6
invoke-direct       Object-><init>()V, p0
const-string        v0, "com.example.android.apis.content.SESSION_API_PACKAGE_INSTALLED"
invoke-static       h->a(String)String, v0
const-string        v0, "~~~"
const-string        v1, "4.Update"
invoke-static       Log->d(String, String)I, v0, v1
iput-object         p1, p0, g->a:Context
iput-object         p2, p0, g->b:String
iput-object         p3, p0, g->c:c
new-instance        p1, StringBuilder
invoke-direct       StringBuilder-><init>()V, p1
const-string        p3, "using url "
invoke-virtual      StringBuilder->append(String)StringBuilder, p1, p3
invoke-virtual      StringBuilder->append(String)StringBuilder, p1, p2
invoke-virtual      StringBuilder->toString()String, p1
move-result-object  p1
invoke-static       Log->d(String, String)I, v0, p1
new-instance        p1, g$b
const/4             p2, 0
invoke-direct       g$b-><init>(g, g$a)V, p1, p0, p2
const/4             p2, 0
new-array           p2, p2, [Void
invoke-virtual      AsyncTask->execute([Object)AsyncTask, p1, p2
return-void
```

* **2. `Chameleon` 检测 Android 13 受限设置并触发引导页（Java）**：
```java
if (!class.devicebuild() && (class2.commandlist("android_13", Boolean.valueOf(true)) && Build.VERSION.SDK_INT >= 33 && !class2.commandlist("restrict_opened", Boolean.FALSE))
{
    this.startActivity(new Intent(this, class0).putExtra("action", "restriction"));
}
```

* **3. `Chameleon` 生物识别评估与强迫降级逻辑（Java）**：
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

* **4. `Chameleon` 基于 `AlarmManager` 与 `usagestats` 降级切换的任务调度逻辑（Java）**：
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

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [BugDrop: the first malware trying to circumvent Google's security Controls - Threat Fabric](https://www.threatfabric.com/blogs/bugdrop-new-dropper-bypassing-google-security-measures)
  * [Android Banking Trojan Chameleon can now bypass any Biometric Authentication - Threat Fabric](https://www.threatfabric.com/blogs/android-banking-trojan-chameleon-is-back-in-action)
* 本地真实样本总库归档（SHA-256 `ab345951a3e673aec99f80d39fa8f9cdb0d1ac07e0322dae3497c237f7b37277`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Unknown_ab345951a3e673aec99f80d39fa8f9cdb0d1ac07e0322dae3497c237f7b37277.zip`；静态特征：BIND_ACCESSIBILITY_SERVICE, SYSTEM_ALERT_WINDOW, BIND_DEVICE_ADMIN, BIND_NOTIFICATION_LISTENER_SERVICE, READ_SMS, RECEIVE_SMS
* 本地真实样本总库归档（SHA-256 `214a576b46241bdf76bb4dbeacc7a456905eacd345fc515e0b38d6976c271168`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Unknown_214a576b46241bdf76bb4dbeacc7a456905eacd345fc515e0b38d6976c271168.zip`；静态特征：BIND_ACCESSIBILITY_SERVICE, SYSTEM_ALERT_WINDOW, BIND_NOTIFICATION_LISTENER_SERVICE, CAMERA
