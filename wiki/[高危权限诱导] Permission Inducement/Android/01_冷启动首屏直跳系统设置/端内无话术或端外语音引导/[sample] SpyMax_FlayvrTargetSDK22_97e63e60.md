# [sample] SpyMax 劫持 Flayvr 相册包名并降级 targetSdk=22 绕过运行时授权弹窗样本剖析（97e63e60）

* **攻击类型**：高危权限诱导（Android `targetSdk=22` 历史 API 降级规避运行期动态授权弹窗 · 合法相册包名劫持 · 无障碍服务与动态 DEX 加载）
* **活跃时间与地区**：2025–2026 年归档 · 关联母事件：[CraxsRAT（SpyMax）东南亚假外卖快递 App 5 分钟窃密木马](<./[事件] CraxsRAT（SpyMax）东南亚假外卖快递App 5分钟窃密木马.md>)
* **涉事软件与样本**：伪装应用名 `Images`（劫持合法相册应用 `Flayvr` 包名 `com.flayvr.flayvr`） · 恶意家族 `SpyMax`（`SpyNote / SpyMax`） · `minSdk=21` / `targetSdk=22` · 通用伪造签名证书 `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Moun` · 高危权限与组件包括 `BIND_ACCESSIBILITY_SERVICE`、`READ_CONTACTS`、`READ_SMS`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS` 等（Manifest 声明 28–29 项权限） · DEX 敏感能力 `dynamic_dex_loader` · SHA-256 `97e63e6063345318325b666c54cdffb474725349d948626ef5671bb22020e335` · 样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SpyMax_97e63e606334_97e63e6063345318325b666c54cdffb474725349d948626ef5671bb22020e335.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyMax_97e63e6063345318.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：劫持相册包名与 `targetSdk=22` 降级规避运行时逐项弹窗

* **行为序列与强迫交互**：
  1. 攻击者劫持合法相册应用 `Flayvr` 的包名 `com.flayvr.flayvr`，以桌面名称 `Images` 伪装为系统或个人图库工具分发，并将 `targetSdkVersion` 刻意降级锁死在 `22`（Android 5.1，即 Android 6.0 引入运行时动态权限弹窗之前的最后一个版本）。
  2. 在旧版兼容机制下，侧载安装即可一次性静默获授 Manifest 中声明的 28–29 项敏感权限，免去运行期逐项敏感权限弹窗的交互摩擦。
  3. 在高版本 Android 真机测试中，启动入口先由系统弹出 `ReviewPermissionsAct` 权限复核页（`Choose what to allow Images to access`），一次性将 `SMS`、`Call logs`、`Contacts`、`Files and media`、`Camera`、`Microphone`、`Location`、`Phone` 共 8 项高敏权限开关默认置为开启状态，用户点击 `Continue` 后批量授权，随后弹出旧版 SDK 兼容提醒弹窗（`This app was built for an older version of Android...`）。
* **真实诱骗原话 / 界面文案**：

> **【应用伪装名称（包内无应用内诱导正文，借相册名 `Images` 与系统权限复核页批量获权）】**
> * `"Images"`（桌面及系统权限复核标题伪装应用名：「图片/相册」）

![阶段 1 实景（本机实拍）：SpyMax 样本（97e63e606334）以 Images 名义触发系统 8 项高敏权限批量复核页、旧版 Android 兼容弹窗及混淆 WebView 错误页的 8 步 UTG 流转图](../../../../assets/samples/android/97e63e606334_utg_storyboard.png)

#### 阶段 2：混淆 WebView 页面加载、无障碍服务注册与动态载荷扩展

* **行为序列与强迫交互**：
  1. 关闭兼容提示弹窗后，应用进入混淆命名的 WebView Activity（如 `iozrkbwina.wtxxtfsusg`）；在离线真机环境中页面顶部仅显示 `net::ERR_INTERNET_DISCONNECTED` 网络断开错误页（在线环境下用于加载远端诱导或业务页面）。
  2. Manifest 中同步注册无障碍服务（`AccessibilityService` / `BIND_ACCESSIBILITY_SERVICE`）与短信、联系人、悬浮窗、系统设置写入权限，并在 DEX 中嵌入 `dynamic_dex_loader` 动态加载接口以扩展后续恶意功能。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **包结构与壳层特征**：极简未加壳标准 APK（1 个 `classes.dex` 仅 `43,744` 字节），无商业加壳特征；`minSdk=21` / `targetSdk=22`；签名使用通用伪造证书 `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Moun`。
* **Manifest 权限与 DEX 敏感特征**：
  * Manifest 声明 28–29 项权限，明文命中 `AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`READ_CONTACTS`、`READ_SMS`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`。
  * DEX 敏感能力命中 `dynamic_dex_loader`（动态 DEX 加载），包含混淆命名 Activity（实测可见 `iozrkbwina.wtxxtfsusg` 等随机字串组件名）。

---

### 来源清单（权威网页 + 真实样本归档）

* **关联事件档案**：
  * [CraxsRAT（SpyMax）东南亚假外卖快递 App 5 分钟窃密木马](<./[事件] CraxsRAT（SpyMax）东南亚假外卖快递App 5分钟窃密木马.md>)
* **真实下载样本**：
  * SHA-256：`97e63e6063345318325b666c54cdffb474725349d948626ef5671bb22020e335`
  * 样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SpyMax_97e63e606334_97e63e6063345318325b666c54cdffb474725349d948626ef5671bb22020e335.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyMax_97e63e6063345318.apk`
  * 本机持久化归档：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\97e63e6063345318\97e63e6063345318325b666c54cdffb474725349d948626ef5671bb22020e335.apk`、`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\97e63e6063345318325b666c54cdffb474725349d948626ef5671bb22020e335.zip`（密码 `infected`）
