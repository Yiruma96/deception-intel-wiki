# [事件] Bankosy伪装浏览器图标诱授权限并结合覆盖层与呼叫转移绕过语音2FA

* **攻击类型**：Android 移动银行木马与恶意权限诱导（伪装 Google Chrome 图标/名称编程跳转系统设置诱授 `PACKAGE_USAGE_STATS` 使用情况访问权限 → 探测前台金融应用并注入覆盖层窃取账密 → 静音锁屏 + 运营商服务码开启呼叫转移劫持语音电话 2FA 验证码）
* **活跃时间与地区**：`Android.Bankosy` 最早于 2014 年被 Symantec 记录，2016 年 1 月 SecurityWeek 披露其新增静音锁屏与呼叫转移劫持语音 2FA 能力，2016 年 6 月 2 日 Symantec（Broadcom）进一步披露 `Android.Bankosy` 与 `Android.Cepsohord` 新变种绕过 Android 5.0/6.0 `getRunningTasks()` 限制的前台探测手法 · 重点波及**亚太地区（Asia Pacific）**支持运营商拨号服务码呼叫转移的移动银行用户及全球 Android 用户（注：同期报道未披露具体感染数量或涉案金额统计）。
* **涉事软件与样本**：
  * **伪装应用与图标**：伪装为 `Google Chrome`（模仿 Chrome 应用图标与名称诱导授予使用情况访问权限）；关联本地实样 `BankBot-Sberbank` 伪装为俄罗斯联邦储蓄银行客户端 `Сбербанк`（包名 `krep.itmtd.ywtjexf`，原文件名 `krep.itmtd.ywtjexf-1.apk`）
  * **恶意家族**：`Android.Bankosy`、同期关联家族 `Android.Cepsohord`；关联本地实样家族 `BankBot-Sberbank`
  * **被滥用开源项目**：GitHub 开源库 `jaredrummler/AndroidProcesses`（免权读取 `/proc/`）、开源覆盖层 PoC `geeksonsecurity/android-overlay-malware-example`
  * **高危权限与系统机制**：`android.permission.PACKAGE_USAGE_STATS`（使用情况访问权限）、`UsageStatsManager` 2 秒窗口前台应用探测、`/proc/` 进程枚举、全屏覆盖层/WebView 注入（`SYSTEM_ALERT_WINDOW`）、静音模式与锁屏控制、运营商服务码呼叫转移（Call Forwarding）、短信拦截与删除、设备管理员（`BIND_DEVICE_ADMIN`）
  * **关联本地下载实样**：`BankBot-Sberbank`（`krep.itmtd.ywtjexf`，2025-01-13 捕获）：SHA-256 `9d767c41599325ccd0643d6f432b9075775a85c60df176a845605715be230263`（样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/BankBot-Sberbank_9d767c415993_9d767c41599325ccd0643d6f432b9075775a85c60df176a845605715be230263.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/BankBot-Sberbank_9d767c41599325cc.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：第三方商店诱骗安装与伪装身份注册 C2 后门

* **行为序列与强迫交互**：
  1. 攻击者通过第三方应用商店或陌生网页投放伪装应用（`Android.Bankosy`），诱导受害者侧载安装；其中部分变种将应用名称与图标伪装为受害者日常信任的 `Google Chrome` 浏览器。
  2. 木马启动后立即与 C2 服务器建立后门通信连接，采集设备系统特定信息发送至 C2 完成设备注册，并获取该设备的唯一标识 ID。
  3. 在同类型俄罗斯网银仿冒本地实样 `BankBot-Sberbank`（`9d767c41`）中，应用直接冒用 `Сбербанк`（Sberbank）名称与绿色标志，在启动权限引导页中请求文件与媒体、短信、通讯录、通话记录、日历和电话 6 项敏感权限（开关默认全开）。
* **真实诱骗原话 / 界面文案**：

> **【关联实样 `BankBot-Sberbank`（`9d767c41`）权限授权界面原话（本机实拍核验）】**
> * `"Choose what to allow Сбербанк to access"`（选择允许 Сбербанк 访问的内容）
> * `"Files and media: access photos, media, and files on your device"` / `"SMS: send and view SMS messages"` / `"Contacts: access your contacts"` / `"Call logs: read and write phone call log"` / `"Calendar: access your calendar"` / `"Phone: make and manage phone calls"`

![阶段 1 实景（本机实拍）：关联实样 BankBot-Sberbank（9d767c41）冒用银行图标与名称索要文件、短信、通讯录、通话记录、日历及电话权限](../../assets/samples/android/9d767c415993_emu_step1.png)

#### 阶段 2：伪装 Google Chrome 编程拉起系统设置，诱授使用情况访问权限

* **行为序列与强迫交互**：
  1. 由于 Android 5.0 Lollipop 与 Android 6.0 Marshmallow 废弃了 `getRunningTasks()` 接口，银行木马无法再直接获取当前前台正在运行的应用；为恢复覆盖层注入的精准触发能力，`Android.Bankosy` 与 `Android.Cepsohord` 采用了两种替代方案：
     * **社工诱授 `PACKAGE_USAGE_STATS`**：系统级权限 `android.permission.PACKAGE_USAGE_STATS` 无法通过常规应用内弹窗获取，必须由用户在系统“设置”中手动开启。木马遂在代码层主动通过 Intent 拉起系统“使用情况访问权限（Usage Access）”设置页，同时在列表中将自身名称和图标伪装为 `Google Chrome`，诱使受害者误以为是 Chrome 浏览器需要该权限而手动拨动授权开关（注：Symantec 指出部分 OEM 厂商如三星不支持通过编程方式直接拉起该特定设置页面）。
     * **免权限读取 `/proc/` 进程信息**：部分变种直接引入 GitHub 开源库 `jaredrummler/AndroidProcesses`，无需任何额外权限即可遍历 `/proc/` 文件系统判断当前前台进程（该方法在 Android N 中失效）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 木马通过将应用图标与显示名称伪装成 `"Google Chrome"`，并在代码层面自动拉起 Android 系统“使用情况访问权限（Usage Access）”设置界面，利用用户对官方浏览器的信任诱导其手动开启 `android.permission.PACKAGE_USAGE_STATS` 权限。

#### 阶段 3：高频轮询前台网银应用并注入高仿登录覆盖层窃取账密

* **行为序列与强迫交互**：
  1. 一旦获得 `PACKAGE_USAGE_STATS` 权限，木马调用 Android 5.0 引入的 `UsageStatsManager` 接口，持续查询过去 2 秒（two seconds）内设备上所有应用的使用统计记录，并按最近活跃时间戳计算出当前处于前台的最高优先级 Activity/应用包名。
  2. 当监测到受害者打开目标网上银行应用时，木马即刻在真实网银界面上方注入高仿钓鱼覆盖层（overlay "injections"，其触发逻辑借鉴了 GitHub 开源项目 `geeksonsecurity/android-overlay-malware-example`），诱导受害者在假登录界面输入银行卡号、账号和密码（即双因素认证中的“第一因子”）。
  3. 关联本地 `BankBot-Sberbank` 实样（`9d767c41`）包内即内嵌 7 份 HTML/JS 钓鱼资产，直接通过全屏 WebView 呈现高仿 `"Сбербанк Онлайн"` 俄语登录与注册页面窃取账密。
* **真实诱骗原话 / 界面文案**：

> **【关联实样 `BankBot-Sberbank`（`9d767c41`）WebView 钓鱼覆盖页原话（本机实拍核验）】**
> * `"Сбербанк Онлайн"`（Sberbank 在线）
> * `"Для доступа к счетам и картам зарегистрируйте свой телефон."`（若要访问账户和银行卡，请注册您的手机。）
> * `"ВОЙТИ В СБЕРБАНК ОНЛАЙН"`（登录 Sberbank 在线） / `"ЗАРЕГИСТРИРОВАТЬСЯ"`（注册）
> * `"Убедитесь, что у Вас подключена услуга \"Мобильный банк\""`（请确保您已开通“手机银行”服务）

![阶段 3 实景（本机实拍）：关联实样 BankBot-Sberbank（9d767c41）内置 WebView 呈现高仿 Сбербанк Онлайн 俄语登录钓鱼页面](../../assets/samples/android/9d767c415993_apk_webview_overlay.png)

#### 阶段 4：静音锁屏叠加运营商服务码开启呼叫转移，劫持语音 2FA 盗刷

* **行为序列与强迫交互**：
  1. 为应对部分银行弃用短信验证码（SMS OTP）、改用**语音电话播报一次性验证码（voice call-based 2FA）**来规避短信劫持木马的策略，`Android.Bankosy` 在后门指令集中专门内置了语音来电劫持链：
  2. 当攻击者准备利用阶段 3 窃取的第一因子账号密码发起非法转账前，先通过 C2 向受害者手机下发控制指令，将手机切换为**静音模式（silent mode）**并**强制锁屏（lock the device）**，使受害者完全察觉不到接下来的来电动作。
  3. 随后，木马利用亚太地区多数移动运营商支持的**特殊服务拨号代码（special service code）**自动触发**呼叫转移（call forwarding）**，将受害者手机的来电全部转接至攻击者控制的指定电话号码。
  4. 攻击者使用窃得的网银凭据登录并提交转账交易；银行系统发起语音 2FA 验证呼叫受害者手机时，来电直接被静默转移到攻击者接听，攻击者读取语音验证码后即可完成盗刷。同时，该木马仍保留拦截传入短信、删除短信及擦除设备数据等传统破坏功能。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的界面文案（通过后台静音锁屏及运营商呼叫转移服务码静默完成）。

---

### 真实样本静态逆向与代码对抗特征

1. **Symantec 报告披露 `Android.Bankosy` 前台探测机制**：
   * **`UsageStatsManager` 2 秒窗口轮询**：查询过去 2 秒的应用使用统计（`queryUsageStats`），比较最近使用时间得出前台 Top Activity，配合编程启动 `Settings.ACTION_USAGE_ACCESS_SETTINGS` 页面与 Chrome 图标/名称伪装绕过系统权限隔离。
   * **开源项目滥用**：引入 `jaredrummler/AndroidProcesses` 读取 `/proc/` 规避 `getRunningTasks()` 限制；覆盖层注入逻辑与 `geeksonsecurity/android-overlay-malware-example` 高度一致。
2. **关联本地实样 `BankBot-Sberbank`（SHA-256 `9d767c41599325ccd0643d6f432b9075775a85c60df176a845605715be230263`）静态字节实证**：
   * **APK 基础结构**：未加壳标准 APK，体积 `824,755` 字节，内含 1 个未加壳 DEX（`949,844` 字节）及 **7 份内嵌 HTML/JS 钓鱼资产**。
   * **身份冲突特征**：桌面显示名伪冒俄罗斯国有银行 `Сбербанк`，但包名为随机字符串 `krep.itmtd.ywtjexf`（`minSdk=8`），签名证书为纯随机乱码（`CN=Hjdhojk Lnckroko, OU=Cmdjde, O=Vaakyatcw, L=Apiewmqb, S=Ryodhtsw, C=US`，证书 SHA-256 `89 75 80 53 97 13 E4 20 39 B1 6C B6 87 81 B5 32 12 D5 F0 73 ED BC 20 9E 53 E3 7B CE 4E BD 73 0A`）。
   * **Manifest 与 DEX 字节命中**：`AndroidManifest.xml` 声明 23 项权限，明文命中 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_DEVICE_ADMIN`（防卸载锁定 `device_admin_lock`）、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW` 以及 `a11y_find_by_text`、`webview_js_interface`（内嵌特征 URL `hxxp://yandex[.]ru`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Android malware finds new ways to derive current running tasks - Broadcom (Symantec)](https://community.broadcom.com/viewdocument/android-malware-finds-new-ways-to-d?CommunityKey=1ecf5f55-9545-44d6-b0f4-4e4a7f5f5e68&tab=librarydocuments)
  * [Android Trojan Intercepts Voice Call-Based 2FA: Symantec - SecurityWeek](https://www.securityweek.com/android-trojan-intercepts-voice-call-based-2fa-symantec)
* **真实下载样本**：
  * BankBot-Sberbank（SHA-256：`9d767c41599325ccd0643d6f432b9075775a85c60df176a845605715be230263`，来源池：`live_malwarebazaar`） — 本地样本总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/BankBot-Sberbank_9d767c415993_9d767c41599325ccd0643d6f432b9075775a85c60df176a845605715be230263.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/BankBot-Sberbank_9d767c41599325cc.apk`
