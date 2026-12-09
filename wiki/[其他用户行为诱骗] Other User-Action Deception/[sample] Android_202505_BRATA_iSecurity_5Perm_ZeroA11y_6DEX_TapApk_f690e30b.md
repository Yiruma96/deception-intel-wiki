# [sample] Android_202505_BRATA_iSecurity_5Perm_ZeroA11y_6DEX_TapApk_f690e30b（BRATA 极简二阶段投递器 iSecurity：仅 5 项权限零无障碍伪装安全工具并拉取 tap.apk）

* **攻击类型**：Android 银行木马二阶段投递器（Dropper）· 假安全工具社工诱装、极简权限规避扫描、裸 IP 远程载荷拉取与动态盗刷原语
* **活跃时间与地区**：2025-05-18 首次捕获 · 面向欧洲地区目标（法国 OVH 托管节点分发二阶段载荷）；原始报告未披露具体感染规模与涉案金额
* **涉事软件与样本**：
  * **伪装应用**：`iSecurity`（包名 `com.app.applaunch1234`，`targetSdk=29`，`minSdk=14`，体积 `1,222,714` 字节，基于 Basic4Android 框架构建，仅含 1 个未加壳 `classes.dex`，无 `.so` 库，无本地 HTML 资产）
  * **签名证书**：`META-INF/APKEASYT.RSA`（疑似经 APK Easy Tool 使用泄露的 AOSP 平台测试密钥重签名；Subject：`Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: California, Country: US`，有效期 2008–2035；SHA-256：`A40DA80A59D170CAA950CF15C18C454D47A39B26989D8B640ECD745BA71BF5DC`）
  * **恶意家族**：`BRATA-Banker-Dropper`（情报标签：`android, AndroidAgent, apk, banker, BRATA, signed, trojan`）
  * **二阶段载荷与更新配置 URL（已去活）**：`hxxp://51[.]38[.]113[.]144/AppUpdateExample[.]txt`、`hxxp://51[.]38[.]113[.]144/tap[.]apk`
  * **高危权限与能力**：Manifest 仅声明 `5` 项权限——`android.permission.FOREGROUND_SERVICE`、`android.permission.INTERNET`、`android.permission.REQUEST_INSTALL_PACKAGES`、`android.permission.WAKE_LOCK`、`android.permission.WRITE_EXTERNAL_STORAGE`；无 `AccessibilityService`、`DeviceAdmin`、`NotificationListener`、`VpnService` 与 `SYSTEM_ALERT_WINDOW`；保留 1 个桌面入口（`com.app.applaunch1234.main`）
  * **SHA-256**：`f690e30b6ee25c153effc5620fd7ec61481a449a127b54a67c7afc4c13d7917f`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/BRATA-Banker-Dropper_f690e30b6ee2_f690e30b6ee25c153effc5620fd7ec61481a449a127b54a67c7afc4c13d7917f.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/BRATA-Banker-Dropper_f690e30b6ee25c15.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假安全工具诱装与极简 5 权限规避初筛

* **行为序列与强迫交互**：
  1. 攻击者将投递器伪装为银行配套或系统安全工具 `iSecurity`（原始投递文件名 `apknew_550.apk`），诱导受害者下载安装。
  2. 为逃避传统端侧与商店侧基于“高危权限数阈值”或“无障碍服务声明”的静态检测，该第一阶段 APK 在 `AndroidManifest.xml` 中仅申请 `5` 项权限（`INTERNET`、`WRITE_EXTERNAL_STORAGE`、`REQUEST_INSTALL_PACKAGES`、`FOREGROUND_SERVICE`、`WAKE_LOCK`），既不声明 `BIND_ACCESSIBILITY_SERVICE`，也不声明短信、通话或悬浮窗权限。
* **真实诱骗原话 / 界面文案**：

> **【桌面应用伪装名称】**
> * `"iSecurity"`（伪装为安全防护类应用）

#### 阶段 2：冷启动连接裸 IP 读取更新配置与拉取 `tap.apk`

* **行为序列与强迫交互**：
  1. 受害者打开 `iSecurity` 后，入口组件 `com.app.applaunch1234.main` 启动后台服务 `starter` 与 HTTP 通信服务 `httputils2service`。
  2. 应用直接向硬编码的法国 OVH 裸 IP 节点发起明文 HTTP 请求，先访问 `hxxp://51[.]38[.]113[.]144/AppUpdateExample[.]txt` 检查更新指令或版本号，随后下载二阶段恶意安装包 `hxxp://51[.]38[.]113[.]144/tap[.]apk` 至本地存储。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段应用内向受害者展示的文字弹窗文案。

#### 阶段 3：调用系统安装器诱导确认更新二阶段载荷

* **行为序列与强迫交互**：
  1. 下载完成后，应用利用自身的 `REQUEST_INSTALL_PACKAGES` 权限与 AndroidX `FileProvider`，构造 MIME 类型为 `application/vnd.android.package-archive` 的 `ACTION_VIEW` 安装 Intent，调起系统包安装器界面，将 `tap.apk` 伪装为安全组件或应用更新诱导用户点击“安装”。
  2. 该投递架构与另一批次 `BRATA` 样本高度同源，借“第一阶段极简权限过审 + 第二阶段侧载全权限载荷”拆分攻击链。
* **真实诱骗原话 / 界面文案**：本阶段依赖系统应用安装器引导用户完成安装，原文未披露应用自绘提示原话。

#### 阶段 4：二阶段银行木马进驻与黑屏盗刷衔接

* **行为序列与强迫交互**：
  1. 静态扫描在第一阶段 DEX 中亦检测到 `FLAG_SECURE`（`flag_secure_check`）、`TYPE_ACCESSIBILITY_OVERLAY`、`keyguard_pin_check`、`a11y_find_by_id`、`a11y_find_by_text` 等相关系统常量及屏幕亮度归零相关行为特征。
  2. 一旦受害者安装二阶段载荷 `tap.apk`，恶意软件即可在受害者操作网银时配合黑屏或遮挡掩护后台自动转账、窃取短信验证码与锁屏 PIN。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **极简权限拆分投毒（5 权限 + 零无障碍 Manifest）**：
  * 经本地字节核验，`AndroidManifest.xml` 仅包含 `FOREGROUND_SERVICE`、`INTERNET`、`REQUEST_INSTALL_PACKAGES`、`WAKE_LOCK`、`WRITE_EXTERNAL_STORAGE` 共 `5` 项权限（`Accessibility=0`），完全避开常规短信权限三件套与无障碍静态特征阈值。
  * 注：早期归档元数据曾标注 `6DEX` 与纯 AOSP 密钥，但本地二进制实测该 APK 仅含单个 `classes.dex`（无 `.so`、无本地 HTML 资源），签名证书文件为 `META-INF/APKEASYT.RSA`，内含泄露的 AOSP 测试公钥身份（`android@android.com`）。
* **Basic4Android 结构与裸 IP 投递硬编码**：
  * 组件结构：`com.app.applaunch1234.main`（Activity）、`com.app.applaunch1234.starter`（Service / BroadcastReceiver）、`com.app.applaunch1234.httputils2service`（Service / BroadcastReceiver）。
  * 硬编码 URL 与安装原语：`classes.dex` 直接包含 `http://51.38.113.144/AppUpdateExample.txt` 与 `http://51.38.113.144/tap.apk`，配合 `androidx/core/content/FileProvider`、`ACTION_VIEW` 与 `application/vnd.android.package-archive` 完成二阶段 APK 投递；同时 DEX 字符串表中命中 `FLAG_SECURE`、`TYPE_ACCESSIBILITY_OVERLAY` 等框架常量及 `password`/`login`/`signin`/`credential`/`bank`/`webview` 等关键词。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案为基于真实落地二进制样本的静态分析档案）。
* **真实下载样本**：
  * **来源池与情报标签**：`live_malwarebazaar`（标签：`android, AndroidAgent, apk, banker, BRATA, signed, trojan`；原始文件名 `apknew_550.apk`）
  * **SHA-256**：`f690e30b6ee25c153effc5620fd7ec61481a449a127b54a67c7afc4c13d7917f`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/BRATA-Banker-Dropper_f690e30b6ee2_f690e30b6ee25c153effc5620fd7ec61481a449a127b54a67c7afc4c13d7917f.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/BRATA-Banker-Dropper_f690e30b6ee25c15.apk`
  * **本地历史归档样本路径**：[f690e30b6ee25c153effc5620fd7ec61481a449a127b54a67c7afc4c13d7917f.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/f690e30b6ee25c15/f690e30b6ee25c153effc5620fd7ec61481a449a127b54a67c7afc4c13d7917f.apk)
