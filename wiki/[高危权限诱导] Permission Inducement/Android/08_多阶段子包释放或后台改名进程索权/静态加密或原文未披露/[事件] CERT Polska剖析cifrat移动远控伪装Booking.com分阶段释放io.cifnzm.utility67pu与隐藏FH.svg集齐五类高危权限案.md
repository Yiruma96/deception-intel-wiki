# [事件] CERT Polska剖析cifrat移动远控伪装Booking.com分阶段释放io.cifnzm.utility67pu与隐藏FH.svg集齐五类高危权限案

* **攻击类型**：多阶段伪装更新侧载与全权限 Android 远控木马（Staged Dropper + Accessibility RAT `cifrat`） · 钓鱼邮件导流仿冒 Booking.com 更新页、两阶段本地解密侧载、SVG 隐写二层载荷与无障碍/录屏/悬浮窗/设备管理器接管
* **活跃时间与地区**：2026 年 4 月 3 日由 CERT Polska 披露 · 针对波兰及欧洲 Android 用户（钓鱼落地页使用波兰语 `Aktualizuj teraz` 等文案诱导更新）
* **涉事软件与样本**：
  * **钓鱼与跳转链路**：`https://share.google/Yc9fcYQCgnKxNfRmH` -> `https://booking.interaction.lat/starting/`（含仿冒更新页 `https://booking.interaction.lat/update/`）
  * **一阶段外层释放器**：`com.pulsebookmanager.helper`（应用名 `Pulse`，SHA-256：`d408588683b4e66bfe0b5bb557999844fe52d1bfbda6836a48e15290082a5d42`），包含定制 `Application` 类 `v0a0cac5c.l0a0cac5c`、入口 `BaseActionHandler6ut`、安装监控接收器 `AppTaskLoaderdu2` 及内嵌页面 `KokokotProcessorrdy`
  * **原生解码库与加密二阶段包**：`l0a0cac5c.so`（SHA-256：`f9c176f04b7c4061480c037abd2e6aebb4b9b056952a29585c8b448b8ec81a0e`，释放至 `/data/user/0/com.pulsebookmanager.helper/files/.ss/l0a0cac5c.so`）；`res/raw/init_bundle_uzge.bin`（SHA-256：`c11685cb53e264a90cbc749d04740c639c4cfdee794ab98cf16ebd007ceded3b`）
  * **二阶段释放 APK**：`io.cifnzm.utility67pu`（伪装应用名 `Google Play Services`，SHA-256：`0cf04d3a3a5a148f6f707cd2bc24b38179e0dc4252b4706f77a4d5498cf2c3e9`，定制 `Application` 类 `Cgridthey`）
  * **三阶段隐藏载荷**：伪装资源 `FH.svg`（经密钥 `mLYQ` 类 RC4 解密为 ZIP 归档 SHA-256：`3243a74015df81c999e4d11124351519e5b0d9c99c03ccb12c207d9fa894a21e`；内含 `classes.dex` SHA-256 `4ad813a484038ad2a3e66121e276c969a1b78f9c0eca0d2acb296799ea128303` 与 `classes2.dex` SHA-256 `12713e00658fdfa9a6466d23d934a709ef8b549449877e94981029ec2e22cbc9`）
  * **统计与双通道 WebSocket C2**：安装状态上报 `https://aplication.digital/receiving/stats/`；最终控制主机 `otptrade.world`（控制通道 `wss://otptrade.world:8443/control?sessionId=<uuid>`，数据通道 `wss://otptrade.world:8444/data?sessionId=<uuid>`）
  * **高危权限与暴露组件**：一阶段请求 `REQUEST_INSTALL_PACKAGES`、`RECEIVE_BOOT_COMPLETED`、`QUERY_ALL_PACKAGES`、`MANAGE_EXTERNAL_STORAGE`、`REQUEST_DELETE_PACKAGES`、`PACKAGE_USAGE_STATS`；二阶段清单直接注册无障碍服务 `TscTscbltService`（`BIND_ACCESSIBILITY_SERVICE`）、设备管理器 `DeviceAdminReceiver`（`BIND_DEVICE_ADMIN`）、短信捕获 `SmsCollectionService`/`SmsReceivedReceiver`（`BROADCAST_SMS`）、屏幕共享 `ScreenCaptureRequestActivity`/`ScreenSharingService`/`VncScreenSharingService`（`mediaProjection`）及摄像头 `CameraService`（`camera`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：钓鱼邮件引流与仿冒 Booking.com 强制安全更新弹窗

* **行为序列与强迫交互**：
  1. 攻击者向目标发送社会工程学钓鱼邮件，诱导受害者点击内嵌链接。
  2. 点击链接后先经 `https://share.google/Yc9fcYQCgnKxNfRmH` 中转，随后跳转至 `https://booking.interaction.lat/starting/`。
  3. 落地页高度仿冒 `Booking.com` 品牌视觉风格并虚化背景搜索界面，弹出半透明全屏安全更新警示，谎称用户当前版本（`23.10.0`）过旧会导致数据丢失，必须立即点击黄色按钮 `"Aktualizuj teraz"` 更新至最新版 `24.04.1`，借此诱骗用户下载恶意安装包 `com.pulsebookmanager.helper.apk`（伪装为 `Booking.com Pulse` 应用）。
* **真实诱骗原话 / 界面文案**：

> **【仿冒 Booking.com 钓鱼落地页文案（波兰语原文）】**
> * `"Wymagana jest aktualizacja zabezpieczen. Zaktualizuj do najnowszej wersji, aby uniknac utraty danych spowodowanej stara wersja aplikacji."`（需要进行安全更新。请更新至最新版本，以免因旧版应用造成数据丢失。）
> * `"Twoja wersja: 23.10.0"` / `"Najnowsza wersja: 24.04.1"`（你的版本：23.10.0 / 最新版本：24.04.1）
> * `"Aktualizuj teraz"`（立即更新）

![阶段 1 实景（报告原图）：Chrome 访问 booking.interaction.lat 仿冒 Booking.com 页面并弹出波兰语安全更新诱骗提示与黄色 Aktualizuj teraz 按钮](../../../../assets/report_screenshots/p1_perm/cert-pl-0b44ea10a1_78d8a0f4.png)

#### 阶段 2：诱导开启未知来源安装、Pulse 释放器落地与分阶段解包

* **行为序列与强迫交互**：
  1. 受害者点击下载后，Android 系统拉起“安装未知应用（Install unknown apps）”设置流，诱导用户为 Chrome 开启 `"Allow from this source"`（允许来自此来源的应用），随后弹出安装确认框安装外层释放器 `Pulse`（`com.pulsebookmanager.helper`）。
  2. 安装启动时，`v0a0cac5c.l0a0cac5c.attachBaseContext()` 率先将原生库 `l0a0cac5c.so` 释放至私有目录并加载，借助 JNI 字符串解码与反调试检查（读取 `/proc/self/maps` 检测 `libjdwp.so`、Frida 与模拟器）后，由 `BaseActionHandler6ut` 加载本地 `file:///android_asset/gfjdkqdca.html` 并注册 `Android` JS 桥（采集设备型号/SDK 并通过 `start()` 推进安装），同时经 `KokokotProcessorrdy` 再次展示 `https://booking.interaction.lat/update/` 伪装界面。
  3. 外层释放器利用原生解码出的 32 字节 XOR 密钥解密 `res/raw/init_bundle_uzge.bin`，创建 `PackageInstaller` 会话并以“需要安装权限 / 请完成安装以继续”等引导文案诱骗用户点击安装伪装名为 `Google Play Services` 的二阶段 APK（`io.cifnzm.utility67pu`），同时向 `aplication.digital/receiving/stats/` 实时上报 `dropper_opened`、`install_started`、`install_completed`、`implant_launched` 等漏斗事件。
* **真实诱骗原话 / 界面文案**：

> **【Android 未知来源侧载与外层释放器内嵌引导文案】**
> * `"Install unknown apps"` -> `"Allow from this source"` -> `"Install this app? Pulse"`（安装未知应用 -> 允许来自此来源 -> 要安装此应用吗？Pulse）
> * `"Please complete the installation to continue"` / `"Installation Permission Required"` / `"Secure installation process"` / `"Install Software"`（外层 APK `strings.xml` 诱骗安装提示：请完成安装以继续 / 需要安装权限 / 安全安装流程 / 安装软件）

![阶段 2 实景（报告原图）：Chrome 已开启允许未知来源安装开关并弹出系统安装提示框诱导安装外层释放器 Pulse](../../../../assets/report_screenshots/p1_perm/cert-pl-0b44ea10a1_1c81a95d.png)

#### 阶段 3：隐藏 FH.svg 解包与五类高危权限连续收割

* **行为序列与强迫交互**：
  1. 伪装为 `Google Play Services` 的二阶段包 `io.cifnzm.utility67pu` 启动时，其自定义 `Application` 类 `Cgridthey` 提取隐藏资源文件 `FH.svg`，使用硬编码密钥 `"mLYQ"` 经类 RC4 算法解密得到最终恶意 ZIP/DEX 载荷并动态加载执行。
  2. 最终模块在侧载完成后的引导流程中连续诱导用户授予**无障碍服务（`TscTscbltService`）**、**屏幕捕获/录屏（`MediaProjectionManager.createScreenCaptureIntent`）**、**通知访问**、**悬浮窗（用于覆盖层注入）**与**设备管理员（`DeviceAdminReceiver`）**权限，彻底完成端侧接管闭环。
* **真实诱骗原话 / 界面文案**：原文未逐字引述本阶段端内引导弹窗具体外文文案，仅披露外层与系统提示结构并警示侧载后连续索取无障碍、录屏、通知与悬浮窗权限的诱导模式。

#### 阶段 4：双通道 WebSocket 远控、HTML 覆盖层钓鱼与 SOCKS5 代理中继

* **行为序列与强迫交互**：
  1. 远控模块屏蔽 TLS 证书校验（`applyC2SslTrust` 恒返回 `true`），分别连接 `wss://otptrade.world:8443/control`（控制信道）与 `:8444/data`（高吞吐数据信道）。
  2. `KeyloggerHandler` 重点盯防包含 `"systemui"`、`"settings"`、`"bank"`、`"pay"`、`"wallet"`、`"crypto"`、`"binance"`、`"coinbase"`、`"whatsapp"`、`"telegram"`、`"messenger"` 的敏感包名并监听锁屏按键事件（`KEY_PRESS_LOCKSCREEN`），配合 `PatternLockActivity`、`PINLockActivity`、`PasswordLockActivity` 窃取解锁凭据。
  3. 攻击者下发指令通过 `HtmlOverlayActivity` 在目标银行或加密货币应用前触发动态 HTML 覆盖层钓鱼（上报 `html_injection_triggered`、`html_data_captured`）；同时支持 `ScreenSharingService`/`VncScreenSharingService` 实时推流屏幕画面与 UI 布局树（`screenFrame`、`screenLayout`）、远程手势操控、短信窃取、摄像头调用及建立鉴权 SOCKS5 隧道将受害终端充当网络代理节点。
* **真实诱骗原话 / 界面文案**：原文未披露 HTML 注入模板内部具体欺诈文案。

---

### 真实样本静态逆向与代码对抗特征

* **外层清单（`com.pulsebookmanager.helper`）分阶段安装特征**：在 `AndroidManifest.xml` 中提前声明 `REQUEST_INSTALL_PACKAGES` 与 `<queries><package android:name="io.cifnzm.utility67pu"/></queries>`，并注册监听 `PACKAGE_ADDED` / `PACKAGE_REPLACED` 的 `AppTaskLoaderdu2` 广播接收器追踪二阶段安装结果：
  ```xml
  <uses-permission android:name="android.permission.REQUEST_INSTALL_PACKAGES" />
  <queries>
      <package android:name="io.cifnzm.utility67pu" />
  </queries>
  ```
* **三层嵌套载荷混杂与 JNI 字符串混淆**：外层 Java 调用 `m0a0cac5c.F0a0cac5c_11()` 经由 `l0a0cac5c.so`（`JNI_OnLoad` 注册本地方法）动态解码核心包名与 URL，再以 32 字节密钥异或解密 `res/raw/init_bundle_uzge.bin` 释放二阶段 APK；二阶段再将真实远控 DEX 伪装为矢量图资产 `FH.svg`，通过混淆后的类 RC4 逻辑解包加载。
* **二阶段恶意组件矩阵暴露**：在解密 `FH.svg` 前，`io.cifnzm.utility67pu` 的清单已直接声明 `TscTscbltService`（`BIND_ACCESSIBILITY_SERVICE`）、`SmsReceivedReceiver`（高优先级 `999` 拦截 `SMS_RECEIVED`）、`DeviceAdminReceiver`（`BIND_DEVICE_ADMIN`）、`ScreenSharingService`（`mediaProjection`）与 `CameraService`（`camera`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Analysis of cifrat: could this be an evolution of a mobile RAT? - CERT Polska](https://cert.pl/en/posts/2026/04/cifrat-analysis)
