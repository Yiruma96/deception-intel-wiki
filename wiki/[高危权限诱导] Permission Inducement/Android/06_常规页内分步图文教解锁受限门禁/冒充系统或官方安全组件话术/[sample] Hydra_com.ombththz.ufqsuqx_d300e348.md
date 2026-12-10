# [sample] Hydra 银行木马伪装奥地利 BAWAG PSK Security 诱导无障碍与 Tor/SOCKS5 控机（com.ombththz.ufqsuqx / d300e348）

* **攻击类型**：高危权限诱导 · Android 银行木马伪装银行安全应用诱导无障碍服务 + 覆盖层注入与隐蔽代理控机
* **活跃时间与地区**：2026 年 7 月 20 日首次捕获（样本时间戳 `2026-07-20 12:39:37`）· 针对奥地利 BAWAG P.S.K. 银行用户（伪装为 `BAWAG PSK Security`；原文未披露具体感染规模与涉案金额）
* **涉事软件与样本**：
  * **恶意家族**：`Hydra`（标签 `apk, Hydra, signed`；隶属事件 `[事件] Vultur假McAfee与Xenomorph与Mandrake高危无障碍木马`）
  * **伪装应用与包名**：显示名 `BAWAG PSK Security`，原始样本文件名 `bawag.apk`，包名 `com.ombththz.ufqsuqx`（`minSdk=19` / `targetSdk=24`）
  * **核心特权组件**：无障碍服务 `com.ombththz.ufqsuqx.bot.components.injects.system.InjAccessibilityService`、通知监听 `NLService`、锁机界面 `LockerActivity` / `LockerActivity$DummyActivity`、覆盖层及注入组件 `core.injects_core.Screen` / `Worker`、录屏组件 `ScreencastStartActivity` / `ScreencastService` / `UnlockActivity`、网络代理与隐蔽通信组件 `Socks5ProxyService` / `info.pluggabletransports.dispatch.service.DispatchVPN` / `DispatchService` / `org.torproject.android.service.OrbotService`
  * **声明高危权限（Manifest 共 30 项）**：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`CALL_PHONE`、`FOREGROUND_SERVICE`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`REQUEST_INSTALL_PACKAGES`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW` 等
  * **SHA-256**：`d300e348a236c6fc23bceae84fdbd6deecf8f41565c032c0d062733fcb066a6e`
  * **样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Hydra_d300e348a236_d300e348a236c6fc23bceae84fdbd6deecf8f41565c032c0d062733fcb066a6e.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hydra_d300e348a236c6fc.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与伪装安装

* **行为序列与强迫交互**：
  1. 攻击者将木马包装为奥地利银行安全工具 `BAWAG PSK Security`（`bawag.apk`，体积 `6,464,527` 字节），以 `targetSdk=24` 降低系统权限兼容门槛并诱导受害者安装。
* **真实诱骗原话 / 界面文案**：原文未披露外部投递或下载页面话术。

#### 阶段 2：假冒 BAWAG 红色盾牌三步无障碍教学与顶部提示条诱导

* **行为序列与强迫交互**：
  1. 应用经 `MainActivity` 与 `PermissionsActivity` 启动后，展示白底页面，上方放置仿 `BAWAG PSK Security` 的红色盾牌徽标，声称需要激活无障碍服务以保障应用正常运行。
  2. 页面列出 3 步开启操作（进入设置 → 打开「已下载的服务」菜单 → 为 `BAWAG PSK Security` 激活服务），底部配蓝色 `GO TO SETTINGS` 按钮，同时配合黑底顶部提示横幅重复催促用户前往开启无障碍。
* **真实诱骗原话 / 界面文案**：

> **【假冒 BAWAG PSK Security 三步无障碍引导页文案】**
> * `"Activate accessibility services for the correct application work:"`（为使应用正常运行，请激活无障碍服务：）
> * `"Step 1. - Go to Settings"`（第 1 步 - 前往设置）
> * `"Step 2. - Open \"Downloaded Services\" menu"`（第 2 步 - 打开“已下载的服务”菜单）
> * `"Step 3. - Activate services for the BAWAG PSK Security"`（第 3 步 - 为 BAWAG PSK Security 激活服务）
> * `"Enjoy your new opportunities"`（尽享您的全新体验）
> * `"GO TO SETTINGS"`（前往设置）
>
> **【顶部黑色提示横幅文案】**
> * `"BAWAG PSK Security / Activate accessibility services for the correct applicatio.."`（BAWAG PSK Security / 为使应用正常运行，请激活无障碍服务……）

![阶段 2 实景 1（本机实拍）：白底仿 BAWAG PSK Security 红色盾牌三步无障碍引导页与 GO TO SETTINGS 按钮](../../../../assets/samples/android/d300e348a236_emu_step1.png)

![阶段 2 实景 2（本机实拍）：同款页面顶部弹出黑色提示条重复催促激活 BAWAG PSK Security 无障碍服务](../../../../assets/samples/android/d300e348a236_emu_step2.png)

#### 阶段 3：电池白名单、通知监听与设备管理器巩固权限

* **行为序列与强迫交互**：
  1. 在 `PermissionsActivity` 调度下请求忽略电池优化（`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`）、悬浮窗（`SYSTEM_ALERT_WINDOW`）、安装未知应用（`REQUEST_INSTALL_PACKAGES`）以及设备管理器（`BIND_DEVICE_ADMIN`）权限。
  2. 通过 `PeriodicJobService` 与前台服务（`FOREGROUND_SERVICE`）维持后台持久化存活，并借助 `NLService` 读取系统通知栏信息。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段系统权限弹窗外的额外诱导文案。

#### 阶段 4：银行覆盖层窃密、短信拦截、录屏与 Tor/SOCKS5 隐蔽控机

* **行为序列与强迫交互**：
  1. 借助内置 WebView 资产、`core.injects_core.Screen`、`Worker` 及 `InjAccessibilityService` 实施银行应用覆盖层钓鱼与凭据窃取（DEX 语义关键词命中 `password`、`pin`、`cvv`、`otp`、`wallet`、`seed`、`overlay`、`bank`、`loan`、`credit`）。
  2. 通过 `ComposeSmsActivity` 与 `HeadlessSmsSendService` 实现短信截流与静默发送，结合 `ScreencastStartActivity` / `ScreencastService` / `UnlockActivity` 获取屏幕画面与解锁状态，并利用 `LockerActivity` 实现锁机对抗。
  3. 通过 `Socks5ProxyService`、`OrbotService` 与 `DispatchVPN` / `DispatchService` 建立 SOCKS5 代理与 Tor 匿名通信通道，辅助远端操控与数据回传。
* **真实诱骗原话 / 界面文案**：原文未披露后续银行覆盖层页面具体文本。

---

### 真实样本静态逆向与代码对抗特征

* **包体与字节码实证**：APK 体积 `6,464,527` 字节，未加壳（无商用加壳特征），含 `1` 个明文 `classes.dex`（`8,359,828` 字节）及 `1` 份内置 HTML/JS 资产，`AndroidManifest.xml` 声明 `30` 项权限，明文命中 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS` 与 `REQUEST_INSTALL_PACKAGES`；无障碍服务未随包提供独立 XML 配置文件。
* **核心组件拓扑**：
  * **Activities**：`com.ombththz.ufqsuqx.bot.components.locker.LockerActivity`、`LockerActivity$DummyActivity`、`com.ombththz.ufqsuqx.core.injects_core.Screen`、`com.ombththz.ufqsuqx.bot.components.screencast.UnlockActivity`、`com.ombththz.ufqsuqx.bot.sms.ComposeSmsActivity`、`com.ombththz.ufqsuqx.bot.PermissionsActivity`、`com.ombththz.ufqsuqx.MainActivity`、`com.ombththz.ufqsuqx.bot.components.screencast.ScreencastStartActivity`
  * **Services**：`com.ombththz.ufqsuqx.bot.sms.HeadlessSmsSendService`、`com.ombththz.ufqsuqx.core.PeriodicJobService`、`com.ombththz.ufqsuqx.bot.components.socks5.Socks5ProxyService`、`com.ombththz.ufqsuqx.bot.components.commands.NLService`、`com.ombththz.ufqsuqx.bot.components.injects.system.InjAccessibilityService`、`com.ombththz.ufqsuqx.core.injects_core.Worker`、`info.pluggabletransports.dispatch.service.DispatchVPN`、`org.torproject.android.service.OrbotService`、`com.ombththz.ufqsuqx.bot.components.screencast.ScreencastService`、`info.pluggabletransports.dispatch.service.DispatchService`
* **包内静态提取外联/配置 URL（含捆绑 SDK 与本地桥接地址）**：
  * `http://100.69.205.47/authHint.htm?apiList=`
  * `http://127.0.0.1`
  * `http://h5.m.taobao.com/awp/core/detail.htm?id=%s`
  * `http://hz.pre.tbusergw.taobao.net/gw.do`
  * `http://hz.tbusergw.taobao.net/gw.do`
  * `http://imgcache.qq.com/channel/mini_app/upgrade.html`
  * `http://jsbridge/`
  * `http://localhost`
  * `http://localhost/agc/apigw/dlm/dlm-service/v2/usage/first-open-link`
  * `http://localhost/agc/apigw/dlm/dlm-service/v2/usage/links`
  * `http://localhost/agc/apigw/dlm/dlm-service/v2/usage/repeat-open-link`
  * `http://localhost/agc/apigw/oauth2/v1/token`
  * `http://localhost/agc/apigw/router`
  * `http://login.m.taobao.com/cooperation/bindLogin.htm?code=%s&IBB=%s&appkey=%s`
  * `http://login.m.taobao.com/qrcodeShow.htm?appKey=%s&from=bcqrlogin`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告 / 样本收录与包内提取 URL 记录**：
  * [MalwareBazaar 样本档案（d300e348a236...）](https://bazaar.abuse.ch/sample/d300e348a236c6fc23bceae84fdbd6deecf8f41565c032c0d062733fcb066a6e/)
  * 包内静态提取链接（完整保留）：[http://100.69.205.47/authHint.htm?apiList=](http://100.69.205.47/authHint.htm?apiList=)、[http://127.0.0.1](http://127.0.0.1)、[http://h5.m.taobao.com/awp/core/detail.htm?id=%s](http://h5.m.taobao.com/awp/core/detail.htm?id=%s)、[http://hz.pre.tbusergw.taobao.net/gw.do](http://hz.pre.tbusergw.taobao.net/gw.do)、[http://hz.tbusergw.taobao.net/gw.do](http://hz.tbusergw.taobao.net/gw.do)、[http://imgcache.qq.com/channel/mini_app/upgrade.html](http://imgcache.qq.com/channel/mini_app/upgrade.html)、[http://jsbridge](http://jsbridge)、[http://localhost](http://localhost)、[http://localhost/agc/apigw/dlm/dlm-service/v2/usage/first-open-link](http://localhost/agc/apigw/dlm/dlm-service/v2/usage/first-open-link)、[http://localhost/agc/apigw/dlm/dlm-service/v2/usage/links](http://localhost/agc/apigw/dlm/dlm-service/v2/usage/links)、[http://localhost/agc/apigw/dlm/dlm-service/v2/usage/repeat-open-link](http://localhost/agc/apigw/dlm/dlm-service/v2/usage/repeat-open-link)
* **真实下载样本**：
  * MalwareBazaar：[https://bazaar.abuse.ch/sample/d300e348a236c6fc23bceae84fdbd6deecf8f41565c032c0d062733fcb066a6e/](https://bazaar.abuse.ch/sample/d300e348a236c6fc23bceae84fdbd6deecf8f41565c032c0d062733fcb066a6e/)
  * SHA-256：`d300e348a236c6fc23bceae84fdbd6deecf8f41565c032c0d062733fcb066a6e`
  * 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Hydra_d300e348a236_d300e348a236c6fc23bceae84fdbd6deecf8f41565c032c0d062733fcb066a6e.zip`（密码 `infected`）与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hydra_d300e348a236c6fc.apk`
  * 扩展落盘与审计目录：`corpus/samples/unpacked/d300e348a236c6fc/d300e348a236c6fc23bceae84fdbd6deecf8f41565c032c0d062733fcb066a6e.apk`、`无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/Hydra__d300e348a2`
