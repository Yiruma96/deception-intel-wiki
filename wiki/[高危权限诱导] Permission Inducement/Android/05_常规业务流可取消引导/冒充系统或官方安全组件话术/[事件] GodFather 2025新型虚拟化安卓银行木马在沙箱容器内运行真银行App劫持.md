# [事件] GodFather 2025新型虚拟化安卓银行木马在沙箱容器内运行真银行App劫持

* **攻击类型**：Android 银行木马（Session-based 释放器拆盾侧载 + 分步图文/高仿 Google Play Protect 诱导开启无障碍 + 内嵌 `VirtualApp` 虚拟化沙箱容器与 `Xposed` 运行时 Hook 劫持真实银行应用 + 锁屏凭证窃取覆盖层）
* **活跃时间与地区**：2023 年 2 月（捕获跨品牌三重拼贴早期变种 `138551cd`）至 2025 年 6 月（Zimperium zLabs 披露升级为端侧虚拟化宿主架构的 GodFather 新变种） · 全球范围（共收录约 484 / 近 500 款金融、加密交易所、支付及社交靶标应用；2025 年虚拟化重点定向攻击 12 家土耳其及阿塞拜疆主流银行客户端）
* **涉事软件与样本**：
  * **伪装应用与载体**：`Müzik Yükle` / `Müzik` / `Müzik İndir`（Zimperium 2025 披露的土耳其音乐下载器释放器及内嵌负载）；`Android Protect`（高仿 Google Play Protect，本地实样 `9dfb5b4a`）；`MYT Müzik`（冒充土耳其音乐应用，本地实样 `138551cd`）
  * **包名、进程与无障碍类名**：虚拟化容器进程 `com.heb.reb:va_core`；`com.infosoft.docutain`（无障碍类 `com.spotify.music.InputService`，冒用 Spotify 命名空间，含 `DeviceAdmin` 与 `MediaProjection`）；`com.expressvpn.vpn`（无障碍类 `com.viber.voip.InputService`，盗用 ExpressVPN 包名与 Viber 类名，声明 `OPPO_COMPONENT_SAFE` 权限，伪造证书 `CN=Android, O=Android, L=Mountain View, ST=California, C=US`）
  * **恶意家族与集成开源框架**：GodFather（整合 `VirtualApp`、`XposedBridge`、`XposedInstaller`、`Xposed` 实现沙箱虚拟化与 API Hook）
  * **重点虚拟化靶标银行（Zimperium Table 1，12 家）**：Akbank Mobile（`com.akbank.android.apps.akbank_direkt`）、Fibabanka（`com.fibabanka.Fibabanka.mobile`）、Garanti BBVA Mobile（`com.garanti.cepsubesi`）、Halkbank Mobil（`com.tmobtech.halkbank`）、ING Mobil（`com.ingbanktr.ingmobil`）、Birbank（`az.kapitalbank.mbanking`）、Kuveyt Türk Mobile（`com.kuveytturk.mobil`）、İşCep（`com.pozitron.iscep`）、Şeker Mobil（`tr.com.sekerbilisim.mbank`）、Türkiye Finans Mobile（`com.tfkb`）、Yapı Kredi Mobile（`com.ykb.android`）、Ziraat Mobile（`com.ziraat.ziraatmobil`）；另通过 C2 下发 Base64 格式覆盖约 484 款全球支付、电商、社交通讯及超 100 款加密货币钱包/交易所应用
  * **C2 与通信方式**：`SharedPreferences` 内嵌 Base64 编码 C2 URL；通过 Telegram 作为 Dead Drop Resolver 获取 C2 地址；WebSocket 远控指令通道
  * **高危权限**：`BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`REQUEST_INSTALL_PACKAGES`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`CALL_PHONE`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`BIND_DEVICE_ADMIN`、`MediaProjection`、`OPPO_COMPONENT_SAFE`
  * **本地实测在野样本与总库路径**：
    * `9dfb5b4a`（`com.infosoft.docutain`，2023 年，12,008,461 字节，8 个未加壳 DEX）：SHA-256 `9dfb5b4ad9aac36c2d7fbb93f8668faa819cb0df16f4a55d00f1cdda89c9a6d2`（本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/GodFather_9dfb5b4ad9aac36c.apk`）
    * `138551cd`（`com.expressvpn.vpn` / `MYT Müzik`，2023-02-01，6.10 MB，1 个未加壳 DEX）：SHA-256 `138551cd967622832f8a816ea1697a5d08ee66c379d32d8a6bd7fca9fdeaecc4`（本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/GodFather_138551cd9676_138551cd967622832f8a816ea1697a5d08ee66c379d32d8a6bd7fca9fdeaecc4.zip` 及 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/GodFather_138551cd96762283.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触、Session-based 释放器拆盾与诱导侧载

* **行为序列与强迫交互**：
  1. **恶意投放与释放器诱导**：攻击者搭建钓鱼下载站分发伪装为音乐下载工具（`Müzik Yükle`）的释放器 APK，将真正核心木马隐藏在 `assets` 目录中。
  2. **引导授予「安装未知应用」并会话安装核心包**：释放器首次打开后展示 `"Müzik Yükle"` 启动页，要求用户授予以解锁应用全部功能，随后引导至系统「Install unknown apps（安装未知应用）」页开启 `Allow from this source`，再利用 `PackageInstaller.Session`（Session-based Installation）从 `assets` 释放并弹出系统安装框安装名为 `Müzik` 的主体恶意宿主应用（以此绕过 Android 13+ 对侧载应用开启无障碍的「受限设置」阻断）。
* **真实诱骗原话 / 界面文案**：

> **【Zimperium Fig. 3 · `Müzik Yükle` 释放器启动页及安装引导逐字文案】**
> * 启动页提示：`"Uygulamanın tüm özelliklerini kullanmak için izin vermeniz gerekiyor."`（Zimperium 原文英译 `"You need to grant permission to use all the features of the application"` / “您需要授予权限才能使用本应用的全部功能。”）
> * 释放界面底部引导文案：`"Müzik indirip dinleyebilmek için eklentiyi kurup aktif etmeniz gerekmektedir. Eklentiyi kurduktan sonra ayarlar kısmında bulunan \"Erişilebilirlik\" seçeneğinden indirilen veya yüklenen uygulamalar bölümündeki Müzik İndir seçeneğini aktif ediniz."`（“为了下载并收听音乐，您需要安装并激活插件。安装插件后，请在设置中的‘无障碍’选项里‘已下载或已安装的应用’部分激活 Müzik İndir 选项。”）
> * 进度按钮状态：`"Eklenti kuruluyor lütfen bekleyiniz."`（“正在安装插件，请稍候。”）

![阶段 1 实景（报告原图）：Zimperium 披露 GodFather 释放器 Müzik Yükle 请求权限、引导开启安装未知应用并经 Session 安装 Müzik 负载](../../../../assets/report_screenshots/p1_perm/zimperium-com-af4df0fc4d_63836568.png)

---

#### 阶段 2：端内强迫交互与分步图文 / 高仿 Play Protect 诱导开启无障碍

* **行为序列与强迫交互**：
  1. **路线 A（分步红框教学引导 · Zimperium 2025 虚拟化变种）**：主体安装完成后，木马向用户展示内嵌红框标注的的三星/Android 系统设置分步截图指南，手把手指引受害者进入「Erişilebilirlik（无障碍）→ Yüklü uygulamalar（已安装应用）→ Müzik İndir」并打开开关；在系统弹出 `"Allow Müzik to have full control of your device?"` 高危警告框时诱使用户点击 `Allow`，随后在后台展示 `"Müzik Listesi Güncelleniyor.. %0"` 假更新进度条掩护初始化。
  2. **路线 B（像素级复刻 Google Play Protect + 三星深链高亮 + 15 秒重跳循环 · 实样 `9dfb5b4a`）**：入口 `datamediaGrenadian` 加载 `res/layout/activity_play.xml` 高仿 Google Play Protect 扫描页，点击绿色 `Scan` 按钮后不执行任何扫描，而是直接检查无障碍状态并在未授权时携带 `:settings:fragment_args_key="com.infosoft.docutain/com.spotify.music.InputService"` 深链跳转系统无障碍列表页（三星机型优先直达 `com.samsung.accessibility.installed_service`），同时在顶部弹出催权通知横幅；若用户拒绝返回，后台服务 `transectionhipjoint$1` 配合 `startAlarm(15000)` 持续复查重拉无障碍设置页（真机 UTG 实测拒权返回后 +2.0 秒即触发 `RELAUNCHED_A11Y_SETTINGS`）。
  3. **自动自授权限**：一旦获得无障碍权限，木马立即利用自动点击自授通知读取、忽略电池优化等附加权限，并开始向 C2 回传屏幕点击事件（`tap events`）与设备已安装应用列表。
* **真实诱骗原话 / 界面文案**：

> **【Zimperium Fig. 3 · 无障碍分步图文教学与假加载界面文案】**
> * 分步指引文字：`"Please follow the steps below on the next screen: 1. On the Accessibility screen, find Download Music and tap on it / Attention: may be different for each device / 2. Enable the Download Music switch"`（“请在下一屏幕按以下步骤操作：1. 在无障碍页面找到 Download Music 并点击（注意：不同设备可能有所差异）；2. 开启 Download Music 开关”）
> * 授权后假进度界面：`"Müzik Listesi Güncelleniyor.. %0"`（“正在更新音乐列表.. %0”）
>
> **【本地实样 `9dfb5b4a` · 高仿 Google Play Protect 扫描页与催权通知文案】**
> * 假安全扫描页原文：`"Android Protect"` / `"No harmful apps found"`（“未发现有害应用”）/ `"Android protect hasn't scanned yet."`（“Android Protect 尚未扫描。”）/ `"Scan"`（“扫描”）/ `"Recently scanned apps"` / `"+20 more"` / `"Android Protect regularly checks your apps and device for harmful behavior. You'll be notified of any security risks found."`
> * 系统设置页顶部跨窗催权通知：`"Android Protect / Please activate for updates to be active"`（“请激活以使更新生效”）
>
> **【本地实样 `138551cd` · 定制系统设置路径兜底提示】**
> * `"Could not find the default accessibility settings activity. Please configure..."`（“无法找到默认无障碍设置界面，请手动配置…”）

![阶段 2 实景（报告原图）：Zimperium 披露 GodFather 弹出系统无障碍完全控制授权框、内置红框分步教学与假音乐列表更新加载页](../../../../assets/report_screenshots/p1_perm/zimperium-com-af4df0fc4d_6f6df533.png)

![阶段 2 实景（本机实拍）：GodFather 实样 9dfb5b4a 像素级复刻 Google Play Protect 扫描页“Android Protect / No harmful apps found”](../../../../assets/samples/android/9dfb5b4ad9aa_raw_frame.png)

![阶段 2 实景（本机实拍）：GodFather 实样 9dfb5b4a 真机 UTG 全链路（假扫描页点击 Scan 直跳无障碍页并顶部推送催权横幅，拒权 2 秒后重拉设置页）](../../../../assets/samples/android/9dfb5b4ad9aa_utg_storyboard.png)

---

#### 阶段 3：端侧虚拟化沙箱构建与真银行 App 无感启动劫持

* **行为序列与强迫交互**：
  1. **构建隔离虚拟环境**：木马向 C2 上报设备已安装应用清单；一旦命中目标银行 App，宿主利用内置的 `VirtualApp` 虚拟化框架在内部私有虚拟文件系统中创建隔离运行环境，并从网络下载安装虚拟化所需的 Google Play Store、Google Play Services 与 Google Services Framework APK。
  2. **解析真实银行 APK 生成缓存配置**：木马解析手机上已安装的正版银行 APK，提取包名、签名、原生库等关键元数据，在虚拟空间目录下序列化生成 `package.ini`、`certificate.ini` 与 `signature.ini`，为运行真银行副本做准备。
  3. **拦截 Intent 无感重定向至容器 `StubActivity`**：木马替换系统标准 `ActivityManager` 为自研代理；当受害者像往常一样点击桌面正版银行 App 图标时，GodFather 通过无障碍服务捕获启动动作，拦截原始 Intent 并替换为伪造 Intent，将用户无感重定向至虚拟进程 `com.heb.reb:va_core` 内的占位 `StubActivity`，在虚拟沙箱中启动**真银行应用本身**（而非传统 HTML 仿冒页面）。由于受害者交互的正是货真价实的银行原生界面，任何视觉检查与防钓鱼警觉均被彻底中和。
* **真实诱骗原话 / 界面文案**：本阶段利用真实银行 App 原生界面在虚拟容器内运行，无额外伪造欺诈提示词。

---

#### 阶段 4：运行时 Hook 窃密、反检测致盲、锁屏密码盗取与远控收割

* **行为序列与强迫交互**：
  1. **Xposed 网络与函数级运行时 Hook**：针对虚拟化运行中的不同目标银行，木马动态加载定制 `InterceptorHandler`，通过 `XposedBridge` Hook `OkHttpClient.Builder.build()` 注入恶意网络拦截器，实时明文记录银行登录凭证与全部 HTTP 请求/响应，并可绕过 Root 检测。
  2. **致盲银行安全控件检测**：木马在运行时 Hook `getEnabledAccessibilityServiceList` 等系统检测 API，强制使其返回**空列表**，让真银行客户端内置的反无障碍、防屏幕观察自检机制完全失效。
  3. **盗取设备锁屏 PIN / 图案 / 密码**：木马通过 `phonelock` 远控指令或策略触发高仿系统锁屏覆盖层，直接诱骗用户输入设备解锁图案、PIN 码或密码并回传。
  4. **经典 HTML 覆盖层与黑屏更新掩护双轨兜底**：除虚拟化容器劫持外，GodFather 仍保留传统覆盖层能力（C2 下发 Base64 靶标配置，覆盖约 484 款全球应用），并支持通过 `sunblack`（伪装系统更新黑屏遮罩）、`blackscreen`、`autopattern`、`opencontrol` 等 35+ 条 WebSocket 指令实现远程手势点击与自动解锁盗刷。
* **真实诱骗原话 / 界面文案**：

> **【Zimperium Table 2 · `sunblack` 远控指令触发的土耳其语假更新遮罩文案】**
> * 遮罩文本：`"Güncelleme kuruluyor.."`（“正在安装更新..”）

---

### 真实样本静态逆向与代码对抗特征

* **ZIP 头部篡改与 `$JADXBLOCK` 反静态解析**（Zimperium 2025 技术分析）：
  * 恶意样本篡改 `AndroidManifest.xml` 所在 ZIP 本地文件头（Local File Header），将 `General Purpose Flags` 的 bit 0 置位以诱使反编译与分析工具误判为加密 ZIP 需口令解压；同时注入畸形额外字段名 `$JADXBLOCK`（如 `\x00JADXBLOCK...\x00JADXBLOCK_EXT_8756REF_650`）专门对抗 JADX 等开源反编译器。
  * Manifest 刻意混入大量无关冗余权限与混淆字符串，并将核心恶意逻辑从原生层（Native `.so`）迁移回 Java 层，以配合 `VirtualApp` / `Xposed` 运行。

![静态逆向实景（报告原图）：Zimperium 披露 GodFather 样本 AndroidManifest.xml 的 ZIP 文件头篡改 GPF 加密标志位并植入 $JADXBLOCK 额外字段](../../../../assets/report_screenshots/p1_perm/zimperium-com-af4df0fc4d_056cf7d5.png)

* **Xposed 运行时 Hook 与系统检测绕过**（Zimperium 2025 Fig. 17–19）：
  * Hook `OkHttpClient.Builder.build()`：在目标银行实例初始化 HTTP 客户端时注入代理拦截器，按包名匹配创建专用 `InterceptorHandler` 窃取通信内容与认证凭据。
  * Hook `getEnabledAccessibilityServiceList`：直接拦截并篡改返回值返回空集合，向虚拟化容器内的真银行 App 隐匿所有活跃的无障碍监听服务。
* **本地实样代码与跨品牌伪装特征**：
  * `9dfb5b4a`（`com.infosoft.docutain`）：入口 `datamediaGrenadian.onCreate` 加载 `res/layout/activity_play.xml`（借 `GifImageView` 与 `guard1~guard6` 构造伪扫描动效），点击 `Scan` 触发 `elsewardsreacquaintance.checkAccess()` 与 `access_intent`（含 `:settings:fragment_args_key`）；后台 `transectionhipjoint$1.run` 内含 `DEVICE()` 与 `HUW_VERSION()`（显式适配华为机型分支）及 `startAlarm(15000)`；无障碍服务伪装为 `com.spotify.music.InputService`，远控日志 TAG 为 `"Grabber"`。
  * `138551cd`（`com.expressvpn.vpn`）：包名劫持 ExpressVPN、桌面伪装 `MYT Müzik`、无障碍类劫持 `com.viber.voip.InputService`，并内嵌 `OPPO_COMPONENT_SAFE` 权限及 `a11y_dispatch_gesture`、`type_accessibility_overlay`、`keyguard_pin_check`、`mediaprojection_capture`、`virtual_display`、`package_installer_session` 等高敏行为能力。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Zimperium: GodFather 2025 Virtualization-Based Android Banking Trojan](https://zimperium.com/blog/your-mobile-app-their-playground-the-dark-side-of-the-virtualization)
* **真实下载样本**：
  * 在野捕获实样（`com.infosoft.docutain` / `Android Protect`）：SHA-256 `9dfb5b4ad9aac36c2d7fbb93f8668faa819cb0df16f4a55d00f1cdda89c9a6d2`
    * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/GodFather_9dfb5b4ad9aac36c.apk`
  * MalwareBazaar（2023-02-01，`com.expressvpn.vpn` / `MYT Müzik`）：SHA-256 `138551cd967622832f8a816ea1697a5d08ee66c379d32d8a6bd7fca9fdeaecc4`
    * 本地样本总库路径：
      * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/GodFather_138551cd9676_138551cd967622832f8a816ea1697a5d08ee66c379d32d8a6bd7fca9fdeaecc4.zip`
      * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/GodFather_138551cd96762283.apk`
* [The Godfather enters: banking Trojan targets more than 400 apps - Group-IB](https://www.group-ib.com/media-center/press-releases/godfather-trojan)
