# [事件] OverlayPhantom 银行木马伪造目标银行图标通知横幅诱击并借无障碍挂载 180 余款本地 HTML 覆盖层三端口远控案

* **攻击类型**：高危权限诱导 · 两阶段 Android 银行木马与远控 RAT（政务/热门应用释放器拆盾、伪装 Google Play Services 诱导开启无障碍、伪造目标应用通知横幅诱击、本地 WebView 钓鱼覆盖层与三端口实时录屏）
* **活跃时间与地区**：自 2025 年 5 月初活跃（Cyble 报告披露图片路径为 2026 年 5 月） · 覆盖 **10 个国家**（美国 62 款、德国 22 款、澳大利亚 16 款、芬兰 11 款、法国 11 款、比利时 10 款、意大利 10 款、西班牙 8 款、荷兰 7 款、英国 3 款），精准狙击 **180 余款**（报告统计图精确计 **189 款**）金融与加密应用，分布于传统银行（57%）、加密货币（22%）、金融与投资（11%）及信用合作社（10%）四大领域
* **涉事软件与样本**：
  * 恶意家族：`OverlayPhantom`（两阶段投递）。
  * 伪装载体：一阶段释放器仿冒奥地利官方电子身份应用 `ID Austria`（版本号 `1.0`）或面向西班牙用户的热门消费应用 `TikTok`；二阶段核心载荷部署后隐藏自身图标并改扮 `Google Play Services`（界面名 `Google Play services`）。
  * 分发与 C2 基础设施：钓鱼下载链接 `hxxps://bitlrewards-app[.]com/api/download/IDAustria`；多端口 TCP C2 服务器 `199.217[.]99[.]122`（端口 `9090` 实时屏幕流、`9091` 指令分发与数据回传、`9092` 设备状态上报）。
  * 样本 SHA-256 哈希：`9ef37376bfaa18e193cc72218924ad8ebf56d2667d348f0eae5ae6ec45ab8775`、`f8b614a2918378063d6e6655b676ceb52ae65b1510e2cc08087fcac31acb7aeb`、`8ddc1f2a75f3d5b5bd054a5367bd5015ebc90f3453d63c7cce438c12dc2ae86a`。
  * 滥用高危权限与能力：安装未知应用权限（`Install unknown apps`）、Android 无障碍服务（`AccessibilityService`）、屏幕捕获（`MediaProjection` API）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒政务身份与热门应用的钓鱼链接引流

* **行为序列与强迫交互**：
  1. 攻击者通过恶意钓鱼 URL（如 `hxxps://bitlrewards-app[.]com/api/download/IDAustria`）主动分发两阶段释放器 APK，将诱饵伪装为奥地利官方电子身份认证应用 `ID Austria`（利用政务身份核验的高信任度降低权限戒心）。
  2. 同一威胁活动同时在西班牙等地投放仿冒 `TikTok` 的释放器变体，面向欧美及澳大利亚等 10 国的 189 款银行、理财与加密钱包用户展开跨区域投递。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 1 实景（报告原图）：Cyble 统计的 OverlayPhantom 跨 10 国 189 款金融与加密货币目标应用及四大行业占比分布图](../../../../assets/report_screenshots/p1_perm/cyble-com-38b9516a0f_85c35408.png)

#### 阶段 2：伪造 Google Play 服务更新弹窗诱导拆盾与侧载核心载荷

* **行为序列与强迫交互**：
  1. 受害者运行仿冒 `ID Austria` 的释放器后，应用立即弹出高仿软件更新卡片，声称必须先更新 Google Play 服务才能使用 `ID Austria`，并以醒目的蓝色按钮诱导点击更新。
  2. 点击更新后，释放器将受害者引导至 Android 系统的 `Install unknown apps` 设置页，诱使其为 `ID Austria 1.0` 打开 `"Allow from this source"`（允许来自此来源的应用）开关，借机在终端安装二阶段核心载荷 `OverlayPhantom`。
* **真实诱骗原话 / 界面文案**：

> **【假 Google Play 服务更新诱导卡片原文】**
> * 顶部标签：`"Software update"`（软件更新）
> * 标题：`"Update required — Google Play services"`（需要更新——Google Play 服务）
> * 说明：`"Update your Google services to start using ID Austria."`（更新您的 Google 服务以开始使用 ID Austria。）
> * 提示框：`"This update is required to continue using the application."`（必须进行此更新才能继续使用该应用。）
> * 按钮：`"Update now"`（立即更新）

![阶段 2 实景（报告原图）：仿冒 ID Austria 释放器依次呈现的假 Google Play 服务更新弹窗、更新后无障碍引导页及系统「允许安装未知应用」开启界面](../../../../assets/report_screenshots/p1_perm/cyble-com-38b9516a0f_a1f52783.png)

#### 阶段 3：交互式分步教程诱导开启伪装成 Google Play Services 的无障碍服务

* **行为序列与强迫交互**：
  1. 核心载荷落地后立即改扮为系统组件 `Google Play Services` 并隐藏自身桌面图标，提高受害者识别与卸载难度。
  2. 释放器内置的更新后引导页面弹出分步图文教程（内嵌高亮标示系统 `Accessibility → Downloaded apps → Google Play services` 条目的示意图），要求受害者前往无障碍设置开启权限以“启用核心功能”。
* **真实诱骗原话 / 界面文案**：

> **【假更新后配置与无障碍引导弹窗原文】**
> * 标题：`"Post-update setup"`（更新后设置）
> * 正文：`"After installing the update, additional configuration is required."`（安装更新后，需要进行额外配置。）
> * 权限借口：`"The app will request Accessibility permission to enable its core features. Instructions will be provided once the update is complete."`（该应用将请求无障碍权限以启用核心功能。更新完成后将提供操作说明。）

#### 阶段 4：伪造目标银行通知横幅诱击、本地 HTML 覆盖层窃密与三端口远控收割

* **行为序列与强迫交互**：
  1. 获得无障碍权限后，木马立即与 `199.217[.]99[.]122` 建立三端口双向 TCP 通信（`9091` 接收 30 余条远控指令并回传窃取数据、`9092` 上报设备状态、`9090` 传输实时屏幕流）。
  2. **主动伪造通知诱击与被动前台拦截双管齐下**：一方面，操作员可下发 `notif` 指令，在手机状态栏弹出**完全冒用目标银行真实图标与应用名称的虚假通知横幅**诱骗受害者点击，或下发 `pinj` 强制弹出锁屏 PIN、密码或手势图案采集窗；另一方面，无障碍服务持续静默比对前台应用包名与内置的 180 余款金融目标清单。
  3. **像素级本地 HTML 覆盖层窃密**：受害者点击假通知或正常启动任一受监控金融/加密应用时，木马瞬间从 APK 本地资源目录调取对应高仿 HTML 页面在 WebView 中全屏覆盖渲染，窃取登录用户名、密码及银行卡信息并静默回传。
  4. **低带宽实时录屏与设备端欺诈**：操作员可随时经 `startStreamJpeg` 启动 `MediaProjection` 连续画面串流，同时结合黑屏遮罩（`blankScreen`）、剪贴板改写（`buf`）以及点击、长按、滑动等无障碍手势模拟直接操控受害者设备完成欺诈操作。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **本地内置目标表与无缝 WebView 覆盖架构**：源码硬编码涵盖 10 国 189 款银行、理财及加密钱包的目标列表，并将高仿 HTML 钓鱼模板直接打包在 APK 资源目录内（避免临时拉取页面造成加载延迟），借无障碍服务监听前台切换并覆盖渲染，同时支持通过 `target` 与 `resendInj` 指令动态下发或重置目标注入名单。
* **三端口分离 C2 与 30 余项远控功能架构**：C2 流量按职能拆分至非标端口 `9090`（画面流）、`9091`（控制面与回传）、`9092`（状态遥测）；30 余条指令归纳为三类核心能力——设备控制与无障碍自动化（手势模拟、导航按键、亮屏/锁屏、黑屏遮罩、剪贴板读写）、主动诱骗采集（`notif` 伪造目标应用通知、`pinj` 锁屏凭据覆盖窗）及实时可视化监控（`startStreamJpeg` 录屏、`startStreamACNode` 无障碍视图树回传）。
* **低带宽 JPEG 实时录屏与断线重连设计**：收到 `startStreamJpeg` 后通过 `MediaProjection` 建立名为 `jpeg-stream` 的 `VirtualDisplay` 并绑定 `ImageReader`，将捕获帧等比缩放至 540 像素固定宽度并压缩为 JPEG，先发送 Bot ID 与设备 ID 完成会话注册再经 9090 端口持续推流；循环内置无帧休眠及约 2 秒间隔的有限次断线重连阈值控制，可由 `stopStreamJpeg` 干净停流。
* **隐藏与免杀对抗特征**：采用字符串混淆、隐藏启动器图标、冒用系统名称 `Google Play Services` 及利用广播接收器触发录屏服务以维持驻留与隐蔽性。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [OverlayPhantom Android Banking Trojan: Fake Target-App Notification Banners & 180+ Bundled HTML Overlays - Cyble](https://cyble.com/blog/overlayphantom-android-banking-trojan)
* [OverlayPhantom - Android banking malware - Broadcom](https://www.broadcom.com/support/security-center/protection-bulletin/overlayphantom-android-banking-malware)
