# [sample] SpyNote 盗用微信包名叠加空白应用名与自签名证书远控样本（cedb29b3）

* **攻击类型**：Android 远控木马 / 伪装包名与高危权限诱导（无障碍服务滥用、空白名称隐身、后台剪贴板读取与防卸载对抗）
* **活跃时间与地区**：2026 年 11 月 19 日（首次捕获时间 `2026-11-19 14:26:03`） · 目标面向微信生态用户（本地归档实样未披露具体地域受害人数与涉案金额）
* **涉事软件与样本**：伪装包名 `com.tencent.mm`（盗用微信官方包名，桌面显示名 `app_name` 为空字符串 `""`） · 恶意家族 `SpyNote`（`SpyNote / SpyMax` 系） · 原始样本文件名 `816ff97c55fa609561bd900657ad5431.apk` · 签名证书 `META-INF/CERT.RSA`（`CN=astra, OU=mnb, O=bbc, L=jaipur, ST=rajasthan, C=IN`，SHA-256 前缀 `56:CE:53:51:A3:CB:59:8B...`，有效期 `2025-01-11` 至 `2028-01-11`） · 核验高危权限含 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`WRITE_SETTINGS` 等（早期静态清单记录达 99 项权限） · SHA-256 `cedb29b3dff81aa6652eebd774a501452b16547b627939405f5fb74da849bd09` · 本地归档路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SpyNote_cedb29b3dff8_cedb29b3dff81aa6652eebd774a501452b16547b627939405f5fb74da849bd09.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyNote_cedb29b3dff81aa6.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：微信包名欺骗、自签证书打包与侧载安装

* **行为序列与强迫交互**：
  1. 攻击者使用印度拉贾斯坦邦斋浦尔主题自签名证书（`CN=astra, OU=mnb, O=bbc, L=jaipur, ST=rajasthan, C=IN`）打包恶意 APK（`816ff97c55fa609561bd900657ad5431.apk`），盗用微信官方包名 `com.tencent.mm`。
  2. 安装包将桌面与系统列表显示名 `app_name` 设为空字符串 `""`，且 `main_activity` 为空，配合非腾讯官方签名实现包名混淆与安装后在桌面、最近任务栏及应用列表中的视觉隐身。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：前置引导弹窗与系统无障碍设置跳转（同行为序列界面参照）

* **行为序列与强迫交互**：
  1. 样本在静态归档状态下明文 `lure_strings` 为空、`res/xml` 隐藏且 `dex_count=0`，实际 UI 引导逻辑依赖运行期动态释放。
  2. 参照 SpyNote 家族同行为序列，应用常通过通讯修复、系统更新或安全服务类前置阻断弹窗，要求用户点击确认并跳转至系统无障碍设置页面。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（本机实拍 · 同行为序列界面参照）：通讯或语音消息修复类 Action Required (1/2) 前置阻断弹窗参照（画面实景：Voicemail 应用界面弹出白色 Action Required (1/2) 对话框，要求用户点击 OK 前往设置开启无障碍服务）](../../../../assets/samples/android/36158735c544_emu_step1.png)

#### 阶段 3：跨窗引导催权、级联放行敏感权限与防撤权驻留（同行为序列界面参照）

* **行为序列与强迫交互**：
  1. 样本将 `targetSdk` 锁定为 `28`（`minSdk=16`），清单声明 `AccessibilityService`（1 项）及 `SYSTEM_ALERT_WINDOW` 等敏感权限；由于 `app_name=""`，在系统已下载的无障碍服务列表中仅表现为无名空白条目。
  2. 结合同行为序列的跨窗诱导模式，在系统无障碍或设置列表页顶部叠加悬浮提示卡片与后台保活确认弹窗，引导用户放行权限并允许后台持续运行；获权后可自动确认后续运行时权限弹窗并监控系统应用管理页面以阻断卸载与撤权操作。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 3 实景（本机实拍 · 同行为序列界面参照）：系统无障碍列表页顶部并发叠加跨窗引导卡片与后台保活弹窗参照（画面实景：顶部白色通知卡片显示 Install-app 与 Update/Attention required，背景为列出 Install-app、media player(Off) 的设置页，中央弹出 Let app always run in background? 对话框，含 Deny/Allow 按钮）](../../../../assets/samples/android/d079d95e295d_emu_step2.png)

#### 阶段 4：剪贴板、短信、音视频与屏幕全量窃听能力

* **行为序列与强迫交互**：
  1. 本地磁盘清单复核确认样本声明 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS` 与 `WRITE_SETTINGS`。
  2. 早期静态解析记录还列及其清单中包含 `READ_CLIPBOARD_IN_BACKGROUND`、`CAPTURE_AUDIO_OUTPUT`、`RECORD_AUDIO`、`CAMERA`、`READ_CALL_LOG`、`ACCESS_BACKGROUND_LOCATION`、`DISABLE_KEYGUARD`、`USE_BIOMETRIC`、`SET_VOLUME_KEY_LONG_PRESS_LISTENER`、`REQUEST_INSTALL_PACKAGES`、`REQUEST_DELETE_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`MANAGE_EXTERNAL_STORAGE`、`WRITE_SECURE_SETTINGS`、`ACCESS_SUPERUSER` 等全量权限（注：部分权限列表在磁盘快照中被截断，且因 `dex_count=0`，具体运行期触发逻辑无法从静态字节复核）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **签名证书与身份错配特征**：
  * 包名：`com.tencent.mm`（与微信官方签名完全不符）。
  * 桌面显示名：`""`（空字符串，`app_name_obfuscation = {"empty": true, "suspicious": true}`），`main_activity = ""`。
  * 签名证书：`META-INF/CERT.RSA`，主题信息 `CN=astra, OU=mnb, O=bbc, L=jaipur, ST=rajasthan, C=IN`，证书 SHA-256 前缀 `56:CE:53:51:A3:CB:59:8B...`，有效期 `2025-01-11` 至 `2028-01-11`。
* **静态脱壳遮蔽与权限拼贴特征**：
  * APK 共 `714` 个条目，`dex_count=0`，无 `.so` 库及 HTML 资源文件，明文 `lure_strings = []`、`res/xml` 隐藏，`minSdk=16` / `targetSdk=28`。
  * 本地磁盘核验清单命中 `BIND_ACCESSIBILITY_SERVICE`、`AccessibilityService`、`SYSTEM_ALERT_WINDOW`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`WRITE_SETTINGS`；早期静态权限清单共记录 99 项权限，其中混入 `com.joaomgcd.taskersettings.SET_SETTING`、`com.latedroid.juicedefender.*` 等自动化/早期工具残余权限名，属于 SpyNote / CraxsRAT 开源构建器模板的典型权限拼贴特征。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无新增外部网页报告（本篇为本地静态归档单包实样剖析，关联家族总案参见 `[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马.md`）。
* **真实下载样本**：
  * 完整 SHA-256：`cedb29b3dff81aa6652eebd774a501452b16547b627939405f5fb74da849bd09`
  * 本地样本总库路径：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SpyNote_cedb29b3dff8_cedb29b3dff81aa6652eebd774a501452b16547b627939405f5fb74da849bd09.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyNote_cedb29b3dff81aa6.apk`
