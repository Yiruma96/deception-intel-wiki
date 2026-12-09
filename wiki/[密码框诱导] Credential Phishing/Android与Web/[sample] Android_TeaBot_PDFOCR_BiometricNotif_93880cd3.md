# [sample] Android_TeaBot_PDFOCR_BiometricNotif_93880cd3（TeaBot/Anatsa 假 PDF 文字识别插件：反射壳注入与生物识别/锁屏 PIN/无障碍多维窃密实样）

* **攻击类型**：密码框诱导 · 伪装为办公效率附加组件的 Android 银行木马（结合反射解密壳、无障碍权限诱导、生物识别与锁屏 PIN 探测、通知监听及网银覆盖层实施凭据窃取）
* **活跃时间与地区**：2022–2026 年（MalwareBazaar 归档） · 面向 Android 移动网银用户 · 关联定量指标为单包实样 `3,875,576` 字节（约 3.88 MB），含 1 个主 `classes.dex`（`8,173,680` 字节）及 `266 KB` 加密二阶段载荷 `assets/oHkaUfo/U6fdggioU1.pyp`
* **涉事软件与样本**：
  * **伪装应用与标识**：桌面显示名 `PDF Text Recognition: Add-On` · 包名 `com.obckaliva.ebnxvikzi`（`targetSdkVersion=28`） · 所属恶意家族 `TeaBot / Anatsa`
  * **签名证书主题**：南京默认调试证书（`Common Name: np, Organizational Unit: np, Organization: np, Locality: 南京, State/Province: 江苏, Country: 中国`）
  * **C2 基础设施**：配置文件 `assets/centauri_oversea_singapore/centauri_oversea_cp.cfg` 指向 `ms.singaporepaya.com`（`119.28.109.70`）
  * **高危权限与关键组件**：`AndroidManifest.xml` 声明 21 项权限（含 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`QUERY_ALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`）及优先级 `999` 的 `SMS_DELIVER` 接收器；关键组件包括伪装游戏包下的加载器 `com.car.parking.master.puzzle.truck.games.a/b/c`、入口 `in.makaek.galbak.KAopneaoniAoiasM`、无障碍服务 `in.makaek.galbak.UIDNwaidobaWIODb`（配置 `res/xml/asclllservizio.xml`）及注入页 `in.makaek.galbak.inject.uibwduIABuIaw`；DEX 能力命中 `a11y_find_by_text`、`a11y_window_content`、`biometric_prompt`、`keyguard_pin_check`、`notif_listener_jump`、`package_installer_session`
  * **样本哈希**：SHA-256 `93880cd38abffa10e753c17ae7c14f0833356cba601bd1a3d3998859f47c900f`
  * **本地归档路径**：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/TeaBot-Anatsa_93880cd38abf_93880cd38abffa10e753c17ae7c14f0833356cba601bd1a3d3998859f47c900f.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/TeaBot-Anatsa_93880cd38abffa10.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：低敏感办公插件伪装投放

* **行为序列与强迫交互**：
  1. 攻击者将木马伪装为低敏感度的办公效率插件 `PDF Text Recognition: Add-On`（包名 `com.obckaliva.ebnxvikzi`），通过非官方或 Dropper 渠道分发，并刻意将全部 Activity 的 `android:label` 置为空字符串，以在界面标题与最近任务列表中隐藏真实模块名称。
  2. 样本冷启动时不直接加载恶意业务类，而是由隐藏在 `com.car.parking.master.puzzle.truck.games` 命名空间下的 `Application` 类 `a.attachBaseContext` 触发解密加载链。
* **真实诱骗原话 / 界面文案**：原文未披露分发引流阶段的具体文案（桌面仅可见应用名称 `"PDF Text Recognition: Add-On"`）。

#### 阶段 2：attachBaseContext 反射替换与加密载荷装载

* **行为序列与强迫交互**：
  1. 进程创建瞬间，`a.attachBaseContext` 调用 `b.a(Context)` 与 `b.a(Context, File, File, String, String)`，通过 `ZipFile`/`ZipEntry` 从安装包内提取并解密 `assets/oHkaUfo/U6fdggioU1.pyp`（266 KB，zlib 压缩后仍为高熵密文）与 `assets/analytics` 载荷。
  2. 随后调用 `c.a(Context, String, boolean)` 落盘并利用反射替换 `ActivityThread.mInstrumentation`、`mBoundApplication` 与 `ApplicationInfo.className`，使真实二阶段代码在任何界面渲染前接管应用上下文。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：冷启动拉起无障碍引导与隐匿服务说明

* **行为序列与强迫交互**：
  1. 解密载荷激活后，由启动入口 `in.makaek.galbak.KAopneaoniAoiasM` 立即拉起并跳转至系统无障碍设置页（`android.settings.ACCESSIBILITY_SETTINGS`），在顶部标题栏伪装显示 `"PDF Text Recognition: Add-On"`，同时在页面底部弹出红色悬浮提示要求启用无障碍服务。
  2. 无障碍服务 `in.makaek.galbak.UIDNwaidobaWIODb` 绑定的配置 `res/xml/asclllservizio.xml` 刻意省略 `android:description` 与 `android:summary`，导致系统无障碍列表中不显示任何用途说明；同时通过 `in.makaek.galbak.inject.uibwduIABuIaw`（`singleTask` + `excludeFromRecents` + `Theme.NoTitleBar`）在设置页上方叠放覆盖引导层。
* **真实诱骗原话 / 界面文案**：

> **【应用内悬浮引导提示原话】**
> * `"Tooltip: You need enable Accessibility"`（提示：您需要启用无障碍功能）

![阶段 3 实景（本样本实拍）：冷启动跳转至伪装为 PDF 文字识别插件的系统无障碍引导页（画面实景：顶部标题栏显示“PDF Text Recognition: Add-On”，页面展示 Android Accessibility 列表与“Installed services / 5 services”，底部红色提示条显示“Tooltip: You need enable Accessibility”）](../../assets/samples/android/93880cd38abf_utg_storyboard.png)

#### 阶段 4：生物识别/锁屏 PIN 强迫交互、通知监听与网银窃密

* **行为序列与强迫交互**：
  1. 服务获权激活全局事件监听（`typeAllMask`、`canRetrieveWindowContent=true`、`canPerformGestures=true`、`flagRetrieveInteractiveWindows`）后，结合主 DEX 内置的 `biometric_prompt` 与 `keyguard_pin_check` 能力，在目标场景下探测或禁用生物识别验证，弹出锁屏/口令引导界面迫使用户输入设备解锁凭据。
  2. 同时依托 `notif_listener_jump`、`a11y_find_by_text`、`a11y_window_content`、`package_installer_session` 及优先级 `999` 的 `SMS_DELIVER` 短信拦截器，全面收割通知栏验证码、短信 OTP 与网银登录凭据，并与 C2 `ms.singaporepaya.com`（`119.28.109.70`）通信外传。
* **真实诱骗原话 / 界面文案**：具体二阶段锁屏覆盖层与网银登录弹窗由加密载荷 `U6fdggioU1.pyp` 或远端下发，本单包静态分析未提取到对应界面的逐字诱导文本。

![阶段 4 实景（同序列参考 · 挂锁与口令强迫交互）：恶意样本在权限诱导后弹出挂锁图标引导页并强迫输入口令的流转参考（画面实景：8 帧真机 UTG 流转，展示 AppleProtect 批量敏感权限授权页→旧版系统兼容性提示弹窗→蓝色挂锁图标“Choose passphrase / Repeat passphrase”双口令输入页与软键盘输入过程）](../../assets/samples/android/4e0bcfc83f8a_utg_storyboard.png)

---

### 真实样本静态逆向与代码对抗特征

* **主 DEX 抽空与游戏命名空间掩护**：
  * 主 `classes.dex`（`8,173,680` 字节）中对 `in.makaek`、`UIDNwaidobaWIODb`、`KAopneaoniAoiasM` 与 `ACCESSIBILITY_SETTINGS` 的字符串检索全部无命中，真实业务与界面逻辑封装于 `assets/oHkaUfo/U6fdggioU1.pyp`（`78 9C` zlib 头解压后仍为高熵密文）和 `assets/analytics` 中。
  * 壳入口刻意寄宿在与工具职能毫无关联的 `com.car.parking.master.puzzle.truck.games` 游戏包命名空间下，并以单字母类名 `a`、`b`、`c` 混淆：
    * `com.car.parking.master.puzzle.truck.games.a.attachBaseContext`
    * `com.car.parking.master.puzzle.truck.games.b.a(Context, File, File, String, String)`
    * `com.car.parking.master.puzzle.truck.games.c.a(Context, String, boolean)`
* **五维能力集合与资产混杂**：
  * 本地字节审计确认 `AndroidManifest.xml` 声明 21 项高危权限，DEX 字符串命中 `a11y_find_by_text`、`a11y_window_content`、`biometric_prompt`、`keyguard_pin_check`、`notif_listener_jump` 与 `package_installer_session`；包内另含 `assets/tcaptcha_webview.html`（腾讯验证码回调 iframe 骨架）与 `assets/centauri_oversea_singapore/centauri_oversea_cp.cfg`（含 C2 `ms.singaporepaya.com` / `119.28.109.70`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：暂无独立外部网页报告（本篇为在野单包实样逆向剖析，关联母事件：`wiki/[密码框诱导] Credential Phishing/[事件] ERMAC v3.0 源码泄露与700+银行加密应用覆盖木马.md`）。
* **真实下载样本**：
  * 来源池：`MalwareBazaar`
  * 完整 SHA-256：`93880cd38abffa10e753c17ae7c14f0833356cba601bd1a3d3998859f47c900f`
  * 本地归档路径：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/TeaBot-Anatsa_93880cd38abf_93880cd38abffa10e753c17ae7c14f0833356cba601bd1a3d3998859f47c900f.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/TeaBot-Anatsa_93880cd38abffa10.apk`
