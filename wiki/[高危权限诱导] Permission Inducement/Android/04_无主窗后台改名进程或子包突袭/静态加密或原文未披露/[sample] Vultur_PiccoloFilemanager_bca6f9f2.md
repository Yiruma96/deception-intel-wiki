# [sample] Vultur 官方商店一阶段释放器 Piccolo Filemanager 换皮开源 Amaze 与未知来源安装投递链剖析（bca6f9f2）

* **攻击类型**：高危权限诱导 · 官方应用商店一阶段无障碍零声明释放器（Dropper）配合死信箱配置与未知来源安装（`REQUEST_INSTALL_PACKAGES`）投递二阶段 VNC 木马
* **活跃时间与地区**：MalwareBazaar 收录时间为 2023-03-13（与 ThreatFabric 披露的 Vultur Wave 6 周期对应；内嵌签名时间信息标注 2022-12-23） · 波及欧洲及全球 Google Play Android 用户，具体感染规模与涉案金额未在单包档案中单列
* **涉事软件与样本**：恶意家族 `Vultur`（一阶段 Dropper） · 伪装应用 `Piccolo Filemanager`（包名 `com.piccolo.filemanager`，`targetSdk=31`，体积 6,131,098 字节，换皮自开源项目 `github.com/TeamAmaze/AmazeFileManager`） · 归档报告提及签名信息 `CN=Android, OU=Android, O=Google Inc., L=Mountain View, ST=California, C=US`（SHA-256 指纹前缀 `86:75:55:68...`）及死信箱端点 `hxxps://webnotes[.]pro/piccolomanager/raw`（已去活） · 关联二阶段载荷 `com.trouba.terrasse`（`e907e2a4dc74`） · 高危/关键权限 `REQUEST_INSTALL_PACKAGES`、`MANAGE_EXTERNAL_STORAGE`、`QUERY_ALL_PACKAGES`、`REQUEST_DELETE_PACKAGES`、`RECEIVE_BOOT_COMPLETED`、`USE_FINGERPRINT`、`DUMP`、`BIND_QUICK_SETTINGS_TILE` · SHA-256 `bca6f9f22b2045e8218f07dd76ce2759fa21e542c2e76e3733fed99153207d39` · 本地样本总库 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Vultur_bca6f9f22b20_bca6f9f22b2045e8218f07dd76ce2759fa21e542c2e76e3733fed99153207d39.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Vultur_bca6f9f22b2045e8.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：换皮开源文件管理器过审与装机潜伏

* **行为序列与强迫交互**：
  1. 攻击者直接编译开源 GPL 项目 `Amaze File Manager`，更名为 `Piccolo Filemanager`（`com.piccolo.filemanager`），保留 913 条完整合法文件管理资源、目录浏览、压缩包解压、FTP 与 SAF 目录授权（`Grant SAF access`）功能以及开源版权声明，借此通过官方应用商店（Google Play）自动化审核。
  2. 样本在 `AndroidManifest.xml` 中刻意**零声明** `AccessibilityService`、`DeviceAdmin`、短信读取与通知监听权限，仅申请与文件管理器职责看似相符的存储、包列表及安装器权限，使安装初期与首日使用表现完全正常，同时可在 Android 13+ 上规避系统对侧载应用“受限设置”的直接拦截。
* **真实诱骗原话 / 界面文案**：

> **【合法伪装功能界面文案】**
> * `"Grant SAF access"`（授予存储访问框架访问权限）

![阶段 1 实景（本机实拍参照 · 同序列安全/工具应用前置诱导流转）：以安全或工具应用权限引导与风险提示界面铺垫用户信任并推进权限放行](../../../../assets/samples/android/282a4dcdc285_utg_storyboard.png)

#### 阶段 2：死信箱远控开关唤醒与二阶段组件拉取

* **行为序列与强迫交互**：
  1. 应用潜伏并完成环境检查后，按内部日志链路 `"Checking plugin Configurations :"` → `"File configured, will try loading"` 触发远端配置读取。
  2. 归档分析指出该类样本将公开在线记事本服务死信箱（Dead-Drop Resolver）端点 `hxxps://webnotes[.]pro/piccolomanager/raw` 混杂在 19 条合法 GitHub/Apache/XDA 开源 URL 中，用于动态获取二阶段 Vultur 载荷地址与激活开关，无需重新上架即可切换 C2。（注：本地字节级静默扫描可见 URL 中仅直接提取到日志库及 `play.google.com` 等明文条目，未在明文 URL 表直接扫出 `webnotes.pro`。）
* **真实诱骗原话 / 界面文案**：

> **【应用内云插件缺失掩护提示（归档提取）】**
> * `"Piccolo Filemanager Cloud plugin not found"`（未找到 Piccolo Filemanager 云插件）

#### 阶段 3：诱导放行「允许安装未知应用」并侧载二阶段 Vultur 木马

* **行为序列与强迫交互**：
  1. 样本复用或模仿“未找到云插件 / 需安装必需扩展或更新组件”的语境，利用 `REQUEST_INSTALL_PACKAGES` 权限拉起系统安装拦截流程。
  2. 当系统弹出“出于安全考虑，不允许从此来源安装未知应用”的阻断提示后，界面引导用户进入系统“安装未知应用（Install unknown apps）”设置页，手动开启 `Allow from this source`（允许来自此来源的应用）开关。
  3. 开关放行后，系统弹出确认安装对话框（`Do you want to install this application?`），用户点击安装即可将配套的二阶段 Vultur 载荷（如 `com.trouba.terrasse` / `e907e2a4dc74`）植入设备，进而接管无障碍权限、键盘记录与 VNC 屏幕录制/控制。
* **真实诱骗原话 / 界面文案**：原文未披露本样本在安装引导弹窗中除上述云插件提示之外的更多自绘话术。

![阶段 3 实景（本机实拍参照 · 同序列未知来源安装拆盾与投递流转）：系统拦截后引导前往 Install unknown apps 开启 Allow from this source 并确认安装二阶段 APK](../../../../assets/samples/android/545fb5d571ca_utg_storyboard.png)

---

### 真实样本静态逆向与代码对抗特征

* **包结构与文件规模**：未加壳 Java APK，体积 `6,131,098` 字节，包含 `837` 个归档条目、`2` 个 DEX 文件，无原生 `.so` 库，未命中商用加壳器。
* **Manifest 权限与隐蔽特征**：
  * 本地磁盘静态解析检出 `15` 项清单权限，包含 `REQUEST_INSTALL_PACKAGES`、`QUERY_ALL_PACKAGES`、`MANAGE_EXTERNAL_STORAGE`、`REQUEST_DELETE_PACKAGES`、`RECEIVE_BOOT_COMPLETED`、`USE_FINGERPRINT`、`DUMP`、`BIND_QUICK_SETTINGS_TILE` 等（旧档案表格亦概括为 14 项核心投递权限）。
  * 清单级特权服务保持全零：`AccessibilityService = 0`、`DeviceAdmin = 0`、`NotificationListener = 0`。
* **DEX 行为特征与字符串痕迹**：
  * 归档记录显示 DEX 内隐藏敏感能力包括 `dynamic_dex_loader`、`device_admin_reset_pwd`、`keyguard_pin_check`、`a11y_find_by_text`，以及插件配置加载日志字符串 `"Checking plugin Configurations :"` 和 `"File configured, will try loading"`。
  * 存在 `com.amaze.cloud.permission` 等开源换皮残留标识。
* **静态解析边界说明**：本地自动化取证中，可见明文 URL 主要为 `hxxp://www[.]slf4j[.]org/...`、`hxxp://logback[.]qos[.]ch/...` 日志库地址及 `hxxps://play[.]google[.]com/store`；`cert_files` 条目解析为空（签名信息可能封装于 APK v2/v3 签名块中）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页链接（本篇为基于 ThreatFabric Vultur Wave 6 关联事件与本地样本实测整理的个案档案，关联母事件：`[事件] Vultur 伪装McAfee Security与短信电话混合社工VNC控屏木马`）。
* **真实下载样本**：
  * SHA-256：`bca6f9f22b2045e8218f07dd76ce2759fa21e542c2e76e3733fed99153207d39`
  * 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Vultur_bca6f9f22b20_bca6f9f22b2045e8218f07dd76ce2759fa21e542c2e76e3733fed99153207d39.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Vultur_bca6f9f22b2045e8.apk`
