# [sample] Android_FantasyHub_TikTok18_Homoglyph_SessionDropper_202602_2a5f808f（FantasyHub 零无障碍投放器仿冒成人版 TikTok18 借假更新与会话安装绕过受限设置案）

* **攻击类型**：高危权限诱导 · Android 零无障碍一阶段会话投放器（仿冒 Google Play 更新弹层 + `PackageInstaller$Session` 绕过受限设置 + 原生加载器 `libmetamask_loader.so`）
* **活跃时间与地区**：首次捕获日期 `2026-02-06` · 俄语/东欧 Telegram 黑产频道分发（签名证书关联塞尔维亚标识 `C=RS`） · 单包实样取证（文件体积 `8,633,097` 字节）
* **涉事软件与样本**：伪装应用名 `ТikТоk18.`（报道元数据标注含西里尔字母 `Т`/`о` 同形异义字混排）；原始交付文件名 `TikTok18.apk`；包名 `com.pc07b68963.ikk18`（`targetSdk 34`）；恶意家族 `FantasyHub`；签名证书 `META-INF/A95F5A45.RSA`（自签证书，元数据标注主体 `CN=main_app, O=Org, C=RS`）；原生库 `lib/arm64-v8a/libmetamask_loader.so` 与 `lib/armeabi-v7a/libmetamask_loader.so`；后台请求 URL `https://play.google.com/store/apps/details?id=com.zhiliaoapp.musically&pli=1`；无障碍权限 `a11y=0`（报道外衣记录 9 项权限，落盘 `AndroidManifest.xml` 经加密处理）；APK SHA-256 `2a5f808f305334a0cfec1daa7290ace649079ab9c6dbed43f77ffdccb55c6e31`；本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/FantasyHub_2a5f808f3053_2a5f808f305334a0cfec1daa7290ace649079ab9c6dbed43f77ffdccb55c6e31.zip` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/FantasyHub_2a5f808f305334a0.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：Telegram 群组以成人版 TikTok18 诱饵投递零无障碍外衣 APK

* **行为序列与强迫交互**：
  1. 攻击者在俄语/东欧 Telegram 群组中以“成人版 TikTok18”为诱饵分发 `TikTok18.apk`，目标包采用混合西里尔同形字的显示名 `ТikТоk18.` 规避常规品牌关键字监测。
  2. 该一阶段投放器完全不声明任何无障碍服务（`a11y=0`），外衣权限极简，并对 `AndroidManifest.xml` 进行加密对抗处理，以绕过商店审核与静态无障碍规则查杀。
* **真实诱骗原话 / 界面文案**：原文未披露 Telegram 群组引流阶段的具体文案原话。

#### 阶段 2：冷启动加载 Play 商店详情页并在前景叠加仿冒 Google Play 更新弹层

* **行为序列与强迫交互**：
  1. 受害者安装并打开该应用后，后台 WebView 尝试访问合法 TikTok 的 Google Play 页面（`https://play.google.com/store/apps/details?id=com.zhiliaoapp.musically&pli=1`；在无网络沙箱环境下表现为 `net::ERR_INTERNET_DISCONNECTED`）。
  2. 与此同时，应用前景立即弹出高仿 Google Play 风格的底部更新提示弹层，附带 `18+` 与 TikTok 徽标图标及 `2.2 MB` 体积说明，宣称必须先安装更新才可使用应用，并提供 `Details` 与绿色高亮 `Update` 按钮诱导点击。
* **真实诱骗原话 / 界面文案**：

> **【本样本模拟器实采前景仿冒 Google Play 更新弹层文案】**
> * `"Google Play"`
> * `"Update available"`（“有可用更新”）
> * `"You need to install the update to use the application."`（“您需要安装更新才能使用该应用。”）
> * `"Unknown application · Size: 2.2 MB"`（“未知应用 · 大小：2.2 MB”）
> * `"Details"` / `"Update"`（“详情” / “更新”）

![阶段 2 实景（本样本模拟器实采）：后台 WebView 加载 Google Play 详情页的同时前景弹出仿冒 Google Play 的 Update available 诱导更新弹层](../../../../assets/samples/android/2a5f808f3053_emu_step1.png)

#### 阶段 3：诱导放行「允许安装未知应用」拆盾与多语言闭环催装

* **行为序列与强迫交互**：
  1. 用户点击 `Update` 后，投放器拉起系统安装请求，触发 Android 系统的未知来源安装限制弹窗，诱导用户跳转至“安装未知应用（Install unknown apps）”系统设置页并手动开启“允许来自此来源（Allow from this source）”开关。
  2. 若用户在安装确认环节点击取消，样本调用包内预置的多语言安装重试提示（覆盖 `error_prepare_install`、`install_cancelled_message`、`app_already_installed_message`、`Erreur`/`Error` 等状态），反复弹窗催促用户重新完成更新安装。
* **真实诱骗原话 / 界面文案**：

> **【系统未知来源拆盾流转文案（同序列实机参照）】**
> * `"For your security, your phone is not allowed to install unknown apps from this source."`（“出于安全考虑，您的手机不允许安装来自此来源的未知应用。”）
> * `"Install unknown apps · Allow from this source"`（“安装未知应用 · 允许来自此来源”）
> * `"Do you want to install this application?"`（“您要安装此应用吗？”）

![阶段 3 实景（同序列系统拆盾实机参照）：Android 系统提示放行「允许来自此来源」未知应用安装开关并确认安装二阶段 APK 流转](../../../../assets/samples/android/545fb5d571ca_utg_storyboard.png)

#### 阶段 4：通过 PackageInstaller$Session 会话式释放二阶段高危木马

* **行为序列与强迫交互**：
  1. 一旦用户放行未知应用安装开关，一阶段投放器加载原生动态库 `libmetamask_loader.so`，并调用 Android `PackageInstaller$Session` API 以会话流方式静默或半自动提交安装内嵌/释放的二阶段核心载荷。
  2. 借由 `PackageInstaller$Session` 会话上下文，二阶段木马得以绕过 Android 13–15 系统对直接侧载 APK 实施的“受限设置（Restricted Settings）”限制，在落地后直接引导受害者开启高危无障碍与远控权限。
* **真实诱骗原话 / 界面文案**：原文未披露二阶段核心载荷安装后具体对话原话。

---

### 真实样本静态逆向与代码对抗特征

* **二进制与原生加载器结构**：APK 总体积 `8,633,097` 字节，实测包含单一 `classes.dex` 文件，同时在 `lib/arm64-v8a/` 与 `lib/armeabi-v7a/` 两个架构目录下均内置原生加载库 `libmetamask_loader.so`。
* **清单加密与证书特征**：
  * 实盘检测发现 `AndroidManifest.xml` 经过加密对抗处理（常规静态清单解析报 `apk_parse_error`），需结合动态运行及 DEX/原生层行为进行归类。
  * 证书文件为 `META-INF/A95F5A45.RSA` 自签证书（分析记录标注主体信息为 `CN=main_app, O=Org, C=RS`）。
* **会话投放与字符混淆特征**：
  * 逆向记录表明应用名 `ТikТоk18.` 在拉丁字母中混入西里尔同形字（`CYRILLIC + LATIN`），DEX 层命中 `package_installer_session` 原语，资源段包含多语言安装状态与错误重试闭环键值（`error_prepare_install`、`install_cancelled_message`、`app_already_installed_message`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无新增独立外部网页报告（本篇为基于本地落盘在野实样及其模拟运行实采界面的独立取证档案）。
* **真实下载样本**：
  * MalwareBazaar 在野样本归档（SHA-256：`2a5f808f305334a0cfec1daa7290ace649079ab9c6dbed43f77ffdccb55c6e31`）：[MalwareBazaar 样本记录](https://bazaar.abuse.ch/sample/2a5f808f305334a0cfec1daa7290ace649079ab9c6dbed43f77ffdccb55c6e31/)
  * 本地样本总库归档 ZIP：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/FantasyHub_2a5f808f3053_2a5f808f305334a0cfec1daa7290ace649079ab9c6dbed43f77ffdccb55c6e31.zip`
  * 本地样本总库解包 APK：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/FantasyHub_2a5f808f305334a0.apk`
