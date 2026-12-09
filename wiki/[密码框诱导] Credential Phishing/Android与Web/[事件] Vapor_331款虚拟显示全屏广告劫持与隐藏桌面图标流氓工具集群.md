# [事件] Vapor_331款虚拟显示全屏广告劫持与隐藏桌面图标流氓工具集群

* **攻击类型**：金融欺诈 · 恶意广告欺诈（Ad Fraud）× 虚拟显示无权限全屏弹窗劫持 × 隐藏桌面图标与钓鱼凭据窃取
* **活跃时间与地区**：2024 年初 – 2026 年 1 月（大多数恶意版本于 2024 年 Q3 集中上线活跃，最新一批于 2025 年 3 月 4 日仍上架 Google Play，2025 年全年相关家族持续活跃） · 全球 Google Play 平台 · IAS Threat Lab（2025-03-05）披露首批 180+ 个应用 ID、累计超 **5,600 万次下载**、日均产生 **2 亿+ 次广告竞价请求（bid requests）**；Bitdefender Labs（2025-03-18）进一步扩线发现至少 **331 款**恶意应用上架 Google Play（研究收尾时仍有 15 款在线）、累计总下载量超过 **6,000 万次**；Dr.Web（2026-01-15）统计 2025 年 Google Play 累计检出 180+ 个威胁（至少 **2,165,040 次**安装），其中 `Android.HiddenAds` 家族占移动恶意软件检出量的 **27.42%**（`Aegis` 子家族占比 **3.11%**），`Program.FakeAntiVirus.1` 占不受欢迎软件的 **10.37%**，`Android.Joker` 在年内被发现 80+ 款伪装应用
* **涉事软件与样本**：`Vapor` 恶意工具集群（331 款伪装二维码扫描器 `QR scanners`、记账应用 `Expense tracking apps`、健康应用 `Health apps`、壁纸应用 `Wallpaper apps`、手机优化与相机编辑类应用）；Google Play 关联家族与代表应用（Dr.Web 2025 年度报告）：`Android.HiddenAds.Aegis`（`Android.HiddenAds.Aegis.1`、`Android.HiddenAds.Aegis.8.origin`）、`Android.HiddenAds.4213` / `Android.HiddenAds.4215`（代表应用 `Time Shift Cam`、`Fusion Collage Editor`）、`Program.FakeAntiVirus.1`、`Android.Joker` 家族（`Android.Joker.2494` 伪装为 `File Text Messages`、`Android.Joker.2496` 伪装为 `Useful Cleaner`）；部分 `Vapor` 样本在系统设置应用列表中将应用名伪装为 `Google Voice`；不申请 `SYSTEM_ALERT_WINDOW` 权限而滥用 `DisplayManager.createVirtualDisplay` 与 `android.app.Presentation` 劫持前台屏幕

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（合规工具伪装与版本号热更新投毒）

* **行为序列与强迫交互**：
  1. 攻击者通过自动化打包工具或统一黑产集群在 Google Play 批量上架表面功能正常的实用工具应用，涵盖二维码扫描、日常开支记账、健康监测、壁纸美化及手机优化等高频刚需类别。
  2. 较早批次上架的应用初期完全不包含任何恶意代码或违规模块，待顺利通过 Google Play 审核并依靠正常功能积累起数千万级自然下载与用户口碑后，攻击者自 2024 年 Q3 起通过后续版本更新（Versioning）逐步剥离原有实用功能，注入流氓广告、自启动与钓鱼载荷（而 2025 年 3 月新上架批次则直接采用更隐蔽的隐藏组件注册方式入驻商店）。
  3. 同一威胁生态下的 `Android.HiddenAds`、`Android.Joker` 与 `Program.FakeAntiVirus.1` 亦采用相似伪装策略，以免费相机特效（`Time Shift Cam`、`Fusion Collage Editor`）、系统清理工具（`Useful Cleaner`）及短信/文档工具（`File Text Messages`）形态在官方商店诱导下载。
* **真实诱骗原话 / 界面文案**：原文未披露 Google Play 商店详情页具体宣传话术（应用以常规二维码扫描、记账、健康、壁纸及清理优化工具名义上架）。

#### 阶段 2：诱导进入与零交互自启动（ContentProvider 滥用与图标隐藏）

* **行为序列与强迫交互**：
  1. 应用安装完成后，恶意软件利用声明的联系人 `ContentProvider`（早期版本直接在 `AndroidManifest.xml` 中硬编码声明，后期演进为将 `ContentProvider` 引用隐藏在资源字符串中以规避静态检测）借助 Android 系统在安装后自动查询该 Provider 的机制，绕过 Android 13 的启动限制，在**完全无需用户点击打开**的情况下加载应用入口并实现后台自启动。
  2. 自启动后，应用在其入口点拉起一个在通知栏仅显示空白条目的前台服务（Foreground Service）以常驻保活；针对禁止后台直接启动前台服务的 Android API Level 31 及更高版本，样本则先通过原生代码弹出首个广告 Activity 使自身获得前台状态，再趁机启动前台服务并辅以冗余广播接收器实现持久化驻留。
  3. 图标与入口隐藏：应用默认禁用 `Launcher Activity`（或定义一个指向 `LEANBACK_LAUNCHER` Android TV 启动器的 `LAUNCHER` 别名 Activity），在通过 `ContentProvider` 触发原生代码完成初始化设置后，随即调用原生代码禁用自身启动器并清除最近任务列表可见性，使桌面图标完全消失（违反新版 Android 规范）；同时部分样本在系统「设置」应用管理列表中将名称更改为「`Google Voice`」冒充官方系统组件，阻碍用户识别与卸载。
* **真实诱骗原话 / 界面文案**：

> **【系统设置列表伪装名称（Bitdefender 报告实录）】**
> * 涉事应用在系统设置中的伪装命名：`"Google Voice"`（冒充 Google 官方语音服务以躲避用户手动卸载）

#### 阶段 3：端内强迫交互与全屏无权劫持（Virtual Display 锁死返回键 + 假杀毒恐吓）

* **行为序列与强迫交互**：
  1. 即使受害者正在正常使用其他第三方应用，涉事后台恶意组件无需申请 `SYSTEM_ALERT_WINDOW`（悬浮窗）权限，直接通过本地原生代码调用 `DisplayManager.createVirtualDisplay` 创建虚拟屏幕并配合 `Presentation` API 在延时后启动广告 Activity，将全屏视频插屏广告强行覆盖投射到当前用户界面最上层。
  2. 该全屏劫持 Activity 注册了**空的返回键（Back Button）回调**，受害者无论按系统返回键还是切换最近任务均无法退出广告界面，被迫完整观看广告或误触跳转。
  3. 在钓鱼与恐吓变体中，同一全屏劫持窗口不再仅展示商业广告，而是弹出高仿 `Facebook`、`YouTube` 等热门在线服务的登录页、银行卡绑定表单或设备感染恐吓弹窗（同期的 `Program.FakeAntiVirus.1` 亦通过模拟安全扫描虚报不存在的病毒威胁，要求购买完整版才能“清除感染”），诱骗受害者输入账号密码、信用卡信息或下载银行木马等第三方恶意 APK。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（钓鱼凭据与假安全威胁恐吓）】**
> * 涉事样本利用全屏劫持界面向受害者呈现仿冒 `Facebook`、`YouTube` 等在线服务登录请求，或以各类借口索要信用卡信息；部分变体以“设备已遭感染（threats of infected devices）”向用户发出恐吓，诱使其下载安装可导致银行木马落地的第三方应用；同期 `Program.FakeAntiVirus.1` 则虚构设备中毒警报并要求用户付费购买软件完整版以完成“查杀修复”。

#### 阶段 4：窃密、盗刷与收割（天量虚假曝光、凭据盗刷与增值订阅扣费）

* **行为序列与强迫交互**：
  1. 广告欺诈变现：全集群凭借 6,000 万+ 装机量持续在后台与虚拟显示层强弹毫无上下文关联的全屏视频广告，日均向广告交易平台发起超 **2 亿次**竞价请求（Bid Requests），直接收割广告主投放资金并耗尽用户设备电量与流量。
  2. 凭据与资金收割：通过全屏钓鱼页面收集的 `Facebook`、`YouTube` 等在线服务账号密码及信用卡数据被加密回传至与包名一一对应的专用 C2 域名，用于后续撞库、账号接管与信用卡盗刷；恐吓诱导下载的第三方恶意软件则进一步实施银行木马窃资。
  3. 静默订阅扣费（Dr.Web 同期监测的 Google Play 关联恶件 `Android.Joker` 家族）：如 `Useful Cleaner`（`Android.Joker.2496`）与 `File Text Messages`（`Android.Joker.2494`）等在商店共流窜 80+ 款同源变体，在后台悄然将受害者订阅至高额付费增值服务造成直接话费或账单扣款。
* **真实诱骗原话 / 界面文案**：原文未披露盗刷与后台 C2 回传阶段的交互文字。

---

### 真实样本静态逆向与代码对抗特征

* **无交互自启动与图标动态隐藏（Bypass Android 13 限制）**：
  * **触发机制**：在应用内声明一个系统会自动查询的联系人 `ContentProvider`（早期版本直接写于 `AndroidManifest.xml`，后续变体将该 `ContentProvider` 声明转移并作为字符串引用隐藏在资源文件中以规避静态规则）。系统安装完成后自动查询该 Provider，从而在无用户点击交互的情况下唤醒应用入口。
  * **图标隐藏方案一**：默认将 `Launcher Activity` 设为禁用状态，借助 `ContentProvider` 启动机制在原生代码层先启用 Launcher 完成“初始化设置（setup procedure）”，随后再次通过原生代码禁用 Launcher，使图标从手机桌面彻底消失。
  * **图标隐藏方案二**：利用仅面向 Android TV、普通手机不予展示的 `LEANBACK_LAUNCHER`，创建一个指向该 `LEANBACK_LAUNCHER` 首屏 Activity 的 `LAUNCHER` 类别别名 Activity（Alias Activity），在默认禁用状态与运行时动态启用/禁用之间按需切换。
  * **隐藏最近任务**：在 `AndroidManifest.xml` 中配置特定属性，使恶意弹窗 Activity 不出现在系统最近任务（Recent Tasks）列表，并在 Java 层不直接显式调用该广告 Activity（实际调用全部下沉至随机命名的 Native 库）。
* **无 `SYSTEM_ALERT_WINDOW` 权限的虚拟显示（Virtual Display）全屏弹窗链**：
  * 清单文件中完全不申请 `SYSTEM_ALERT_WINDOW` 悬浮窗权限，而是从受保护的 Native 库中执行以下 Android API 调用序列以强拉全屏界面并锁死退出路径（Activity 内注册空 `Back` 按键回调）：
    1. 调用 `DisplayManager.createVirtualDisplay` 创建随机名称虚拟屏幕，传入标志位组合：`DisplayManager.VIRTUAL_DISPLAY_FLAG_PUBLIC | DisplayManager.VIRTUAL_DISPLAY_FLAG_PRESENTATION | DisplayManager.VIRTUAL_DISPLAY_FLAG_OWN_CONTENT_ONLY`；
    2. 注册 `DisplayManager.DisplayListener` 并实现 `onDisplayAdded` 回调以检索新建的虚拟屏幕对象；
    3. 捕获到新虚拟屏幕后，调用 `android.app.Presentation(context, new_display)` 并在其上执行 `show()`；
    4. 经过短暂延时后，附带 `Intent.FLAG_ACTIVITY_NEW_TASK` 标志位调用 `startActivity` 拉起目标全屏广告或钓鱼页面 Activity。
* **C2 通信加密、多态键值与 Native 强混淆反分析**：
  * **持久化保活适配**：在 Android API 31+ 阻止纯后台启动前台服务后，先借由上述机制弹起首屏广告 Activity 获取合法“前台状态”，再由 Native 代码拉起显示空白通知栏的前台服务。
  * **C2 与协议对抗**：几乎每款样本均绑定专属定制 C2 域名与分包下发链接；采用 **AES + Base64 + 自定义加密** 组合通信；设备指纹与窃密数据采用字典结构回传，且字典键名（Keys）在每个应用中均经**多态变异（Polymorphed）** 唯一生成；服务端解密后的返回配置故意构造为乱码式结构（jibber-jabber response）以阻断自动化规则提取广告 SDK 配置。
  * **静态与动态反分析**：Java 层字符串普遍使用基于 **XOR**（输入为 Base64 编码字符串、明文或硬编码字节数组）进行混淆；核心唤醒与弹窗逻辑隐藏在随机命名的 Native 库中，并采用 **Armariris** 工具进行混淆加固，同时内置运行时检测（Runtime Checks）探测模拟器环境与调试器挂载；同期 Google Play 另存在通过 **DEX 转 C 代码** 及 **NP Manager**（绕过修改后数字签名校验）进行加固的同生态恶意软件。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [IAS Threat Lab: Vapor Ad-Fraud Scheme — 180+ Fake Android Utility Apps (2025-03-05)](https://integralads.com/insider/ias-threat-lab-fraud-scheme-fake-android-apps)
  * [Bitdefender Labs: Vapor Campaign — 331 Malicious Google Play Apps Bypassed Android Security with 60M+ Downloads (2025-03-18)](https://www.bitdefender.com/en-gb/blog/labs/malicious-google-play-apps-bypassed-android-security)
  * [Doctor Web: Review of Virus Activity on Mobile Devices in 2025 — HiddenAds, FakeAntiVirus & Useful Cleaner Joker (2026-01-15)](https://news.drweb.com/show/?i=15104&lng=en&c=5)
