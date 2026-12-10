# [事件] BankBot-YNRK仿冒数字身份核验覆盖层诱开无障碍并输入银行凭据

* **攻击类型**：移动银行与加密钱包木马（Banking & Crypto-Wallet Trojan）· 高危权限诱导（仿冒政务数字身份应用诱装 + 无障碍权限滥用 + 设备管理员防卸载 + 假「Personal Information Verification」全屏覆盖层掩护 + 屏幕骨架采集与钱包自动化窃密）
* **活跃时间与地区**：2025 年 10 月（Cyfirma 于 2025 年 10 月 29 日发布调查报告） · 主要面向印度尼西亚（仿冒印尼数字人口身份政务应用 `Identitas Kependudukan Digital`），同时内置针对印尼、越南、马来西亚、印度、新加坡等亚太地区 60 余家银行/电子钱包应用及 16 种主流加密货币钱包的劫持目标清单
* **涉事软件与样本**：
  * 恶意家族：`Android/BankBot-YNRK`
  * 伪装应用与载体：冒充印度尼西亚数字人口身份政务应用 `IdentitasKependudukanDigital.apk` / `identitaskependudukandigital.apk`（体量约 `23.88 MB`），并在运行期可通过 `GoAppLauncher` 与 `activity-alias` 动态替换为 `Google News` 图标与名称并在 WebView 加载真实 `news.google.com` 以伪装身份
  * Cyfirma 披露的三份实样哈希：
    * 样本 1（`IdentitasKependudukanDigital.apk`，`25,039,234` bytes）：SHA-256 `cb25b1664a856f0c3e71a318f3e35eef8b331e047acaf8c53320439c3c23ef7c`
    * 样本 2（`identitaskependudukandigital.apk`，`25,039,234` bytes）：SHA-256 `19456fbe07ae3d5dc4a493bac27921b02fc75eaa02009a27ab1c6f52d0627423`
    * 样本 3（`identitaskependudukandigital.apk`，`25,039,230` bytes）：SHA-256 `a4126a8863d4ff43f4178119336fa25c0c092d56c46c633dc73e7fc00b4d0a07`
  * 关联本地归档实样（同库关联 `AndroRAT-ScreenSpy` 样本）：包名 `com.example.reverseshell2` / 伪装名 `Google Service Framework`，SHA-256 `b3ae61c01e9a1be1cc1c6b39d2bb6158f2a0f99de7ab16bff2c48973b3885e40`（样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/AndroRAT-ScreenSpy_b3ae61c01e9a_b3ae61c01e9a1be1cc1c6b39d2bb6158f2a0f99de7ab16bff2c48973b3885e40.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/AndroRAT-ScreenSpy_b3ae61c01e9a1be1.apk`）
  * C2 与 WebView 加载域名：`ping[.]ynrkone[.]top`（HTTP/聊天室控制端口 `8181`，Janus WebRTC WebSocket 端口 `8989`）、`Plp[.]foundzd[.]vip`（样本 1）、`Plp[.]e1in2[.]top`（样本 2）、`Plp[.]en1inei2[.]top`（样本 3）
  * 核心组件与持久化机制：`nmm-protect` 代码混淆、`JobHandlerService`（`JobScheduler`）、`RemoteService`、`LocalService`、`GoAppLauncher`、Accessibility Service、Device Administrator、MMI 呼叫转移（`21*{str}#`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒印尼数字人口身份应用诱装、环境探测与静音隐蔽

* **行为序列与强迫交互**：
  1. 攻击者将恶意 APK 伪装为印度尼西亚官方数字人口身份应用（`IdentitasKependudukanDigital.apk` / `identitaskependudukandigital.apk`，约 `23.88 MB`），利用政务身份核验场景诱导受害者下载安装。
  2. 应用启动初始化时首先执行反沙箱与真机指纹检测：校验设备制造商、型号与 ROM（包括识别 `HUAWEI` `SNE-LX1`、`HONOR` `STK-LX1`、`OPPO` / `Realme` / `ColorOS`、Google Pixel 与三星机型，并通过静态哈希表 `f192OOOO` 将小米/红米、三星、Vivo、Oppo/Realme、Nokia、Infinix 型号与屏幕分辨率映射匹配），同时排查 `generic`、`unknown`、`google_sdk`、`Emulator`、`Cuttlefish`、`Android SDK built for x86`、`Genymotion`、`ranchu`、`goldfish` 等模拟器特征。
  3. 确认处于真实目标设备后，木马在界面恢复活动时立即调用系统 `AudioManager`，将音乐、铃声与系统通知音量全部设为零，消除后续操作期间的来电与短信提示音。
* **真实诱骗原话 / 界面文案**：

> **【伪装应用文件名与身份标识】**
> * `"IdentitasKependudukanDigital.apk"` / `"identitaskependudukandigital.apk"`（印尼「数字人口身份」应用仿冒名称）

![阶段 1 实景（报告原图）：BankBot-YNRK 反序列化代码中的设备型号校验与 runningOnEmulator() 沙箱检测逻辑](../../../../assets/report_screenshots/p1_perm/www-cyfirma-com-9934c0f10b_4ba9dc75.png)

#### 阶段 2：C2 回传设备画像并指令引导开启无障碍与设备管理器权限

* **行为序列与强迫交互**：
  1. 木马主动连接 `ping[.]ynrkone[.]top:8181`，上传设备识别字符串、感染应用名、时区、手机品牌、电池优化白名单状态、无障碍服务开启状态以及本机已安装应用列表，同时从 C2 拉取目标金融与应用包名清单，服务端返回 `"operation successful"`。
  2. 当木马从 C2 接收到 `"OPEN_ACCESSIBILITY"` 指令后，程序自动跳转至 Android 系统的无障碍设置界面（重点针对 Android 13 及以下允许无障碍自动授权的系统版本），诱导受害者手动开启其无障碍服务。
  3. 同步检查当前应用是否已激活设备管理员（Device Administrator）；若未激活，则发起系统 Intent 弹窗请求受害者授予设备管理员权限，以阻止后续卸载并强化控制。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（Cyfirma 调查报告披露）】**
> * 收到服务端 `"OPEN_ACCESSIBILITY"` 指令后，自动把用户重定向至系统无障碍设置页并提示开启其无障碍服务；若尚未取得设备管理员权限，则发起系统授权界面引导用户激活设备管理员。

#### 阶段 3：弹出「Personal Information Verification」全屏覆盖层掩护后台赋权与身份切换

* **行为序列与强迫交互**：
  1. 一旦受害者开启无障碍服务，木马立即拉起一个全屏覆盖层（Overlay），以印度尼西亚语显示仿冒的 `"Personal Information Verification"`（个人信息核验）等待界面，要求受害者停留在页面等待核验完成。
  2. 在该假核验界面稳住受害者视线的同时，木马在后台滥用无障碍自动交互能力，静默点击允许自身所需的全部系统权限，并拉起 `RemoteService`、`LocalService` 与 `JobHandlerService`（依托 `JobScheduler` 注册 `30` 秒退避且重启持久化的后台任务）。
  3. 为进一步降低怀疑并持续隐匿，木马在触发 `GoAppLauncher` 后可通过 `activity-alias` 将桌面应用图标与名称动态替换为 **Google News**，并在 WebView 内加载真实 `https://news.google.com`，同时三个变体还分别尝试通过 WebView 加载 `Plp[.]foundzd[.]vip`、`Plp[.]e1in2[.]top` 与 `Plp[.]en1inei2[.]top`。
* **真实诱骗原话 / 界面文案**：

> **【全屏覆盖层界面主题与原文转述话术】**
> * `"Personal Information Verification"`（个人信息核验——印度尼西亚语全屏覆盖层主题文案，指示受害者等待核验完成以掩护后台静默授权与服务启动）

#### 阶段 4：屏幕骨架采集、银行/钱包自动化操作、生物识别跳过与通信劫持

* **行为序列与强迫交互**：
  1. 木马利用无障碍服务持续抓取前台屏幕内容与 UI 元数据（视图边界、包名、类名、View ID、文本内容与无障碍描述），在后台重构目标银行应用的「骨架视图（skeleton UI）」，从而自动化填入凭据或发起欺诈交易。
  2. 针对目标名单中的 16 款加密货币钱包（如 Exodus、MetaMask、Trust Wallet、SafePal、imToken、TokenPocket 等），内置的 Kotlin 钱包自动化控制器可直接启动钱包应用、浏览页面并读取助记词、私钥、余额与交易详情；当系统弹出生物识别验证框时，依据 `autoCloseBiometrics` 标志自动关闭或跳过提示框，借无障碍模拟用户交互完成转账。
  3. 同步窃取剪贴板中的密码与加密货币密钥，收集短信、通讯录、定位与照片；当收到 `"CALL_FORWARD"` 指令时，构造标准 MMI 指令 `21*{str}#` 静默开启呼叫转移，并支持锁屏解锁、切换输入法（IME）、卸载/安装应用及隐藏悬浮遮罩等全套远控命令。
* **真实诱骗原话 / 界面文案**：

> **【真实诱骗原话 / 界面文案】**
> * 本阶段主要在无障碍权限生效后通过后台采集 UI 骨架、自动关闭生物识别弹框及静音截获通信实现无感收割，原文未披露额外独立前台诱骗对白。

---


![阶段 2 实景（报告原图）：Cyfirma 报告截图显示假冒印尼电子身份应用 IdentitasKependudukanDigital 已列于安卓系统“Device admin apps”设备管理员列表中](../../../../assets/report_screenshots/p1_perm/www-malwarebytes-com-c05eb0090e_e04aa7d7.png)

### 真实样本静态逆向与代码对抗特征

* **反分析混淆与硬件指纹画像（Cyfirma 逆向分析）**：
  * 样本采用 `nmm-protect` 对代码实施混淆加固；环境探测逻辑在静态字段 `f13205OOOO` 中动态装入检查器，并由 `O0oO()` 专门检验 OPPO / Realme / ColorOS 生态特征，`runningOnEmulator()` 核验 `Build.HARDWARE.equals("goldfish") && Build.BRAND.startsWith("generic_")`，同时在 `f192OOOO` 静态哈希表中维护小米、三星、Vivo、Oppo/Realme、Nokia、Infinix 机型与屏幕分辨率的映射。
  * 通过 `logDeviceInfo(String str)` 经 `Logging.m73d` 采集 SDK 版本、OS Release、Brand、Build ID、Hardware、Manufacturer、Model 与 Product 字段；C2 主通道基于 `ping[.]ynrkone[.]top:8181` 的聊天室自动化处理器及端口 `8989` 的 Janus WebRTC WebSocket 会话初始化例程。
* **金融与加密货币覆盖目标清单**：
  * C2 下发的目标包名清单涵盖越南（MoMo `com.mservice.momotransfer`、SCB、MyVIB、Techcombank、VCB `com.VCB`、VietinBank、VPBank、ZaloPay、ACB、Agribank、BIDV、MB Bank 等）、马来西亚（Maybank、Hong Leong、Public Bank、CIMB、RHB、AmBank、BSN、Affin、Bank Islam、Alliance、UOB）、印度（SBI Yono、ICICI、HDFC、AXIS、Bank of Baroda、Kotak）、印尼（BCA `com.bca`、D-Bank PRO、MobilePanin、OCTO Mobile、BRILink、Livin' by Mandiri `id.bmri.livin`、SeaBank、BNI、BTN、Bank Neo、BSI、BRI `id.co.bri.brimo`、OCBC、JATIM、PermataBank、Jenius、Muamalat）及新加坡（DBS）共 60 余项包名；钱包自动化控制器针对 Bitcoin、Valor、Exodus、Status、MetaMask、Coinomi、Coin98 Super Wallet、AUTOS、BitKeep、Blockchain wallet、imToken、MeWallet、Krystal、SafePal、Trust wallet 与 TokenPocket。
* **关联本地实样结构对照（`com.example.reverseshell2` / `b3ae61c01e9a`）**：
  * 本地关联归档的 `AndroRAT-ScreenSpy` 样本（`2,332,330` bytes，单 `classes.dex` 共 `4,039,744` bytes，使用 `META-INF/ANDROIDD.RSA` / `CN=Android Debug` 签名）故意将 `targetSdk` 设为 `22`（`minSdk=16`），Manifest 声明 17 项权限（含 `READ_SMS`、`CAMERA`、`RECORD_AUDIO`、`SYSTEM_ALERT_WINDOW`、`READ_CALL_LOG` 等）且未声明 `BIND_ACCESSIBILITY_SERVICE`，但 DEX 内部仍明文存在 `AccessibilityService`、`AccessibilityNodeInfo`、`MediaProjection` 与 `createVirtualDisplay` 等录屏及虚拟屏控屏接口。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Cyfirma: Investigation Report on Android/BankBot-YNRK](https://www.cyfirma.com/research/investigation-report-android-bankbot-ynrk-mobile-banking-trojan)
* **真实下载样本**：
  * **Cyfirma 报告关联样本（Android/BankBot-YNRK）**：
    * `IdentitasKependudukanDigital.apk`：SHA-256 `cb25b1664a856f0c3e71a318f3e35eef8b331e047acaf8c53320439c3c23ef7c`
    * `identitaskependudukandigital.apk`：SHA-256 `19456fbe07ae3d5dc4a493bac27921b02fc75eaa02009a27ab1c6f52d0627423`
    * `identitaskependudukandigital.apk`：SHA-256 `a4126a8863d4ff43f4178119336fa25c0c092d56c46c633dc73e7fc00b4d0a07`
  * **本地归档关联实样（AndroRAT-ScreenSpy / `com.example.reverseshell2`）**：MalwareBazaar 归档标签 `live_malwarebazaar` · SHA-256 `b3ae61c01e9a1be1cc1c6b39d2bb6158f2a0f99de7ab16bff2c48973b3885e40` · 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/AndroRAT-ScreenSpy_b3ae61c01e9a_b3ae61c01e9a1be1cc1c6b39d2bb6158f2a0f99de7ab16bff2c48973b3885e40.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/AndroRAT-ScreenSpy_b3ae61c01e9a1be1.apk`
* ['Sneaky' Android Malware Hiding in Fake News & Digital ID Apps Abusing Accessibility, Device Admin & Silencing Notifications - Malwarebytes](https://www.malwarebytes.com/blog/news/2025/11/sneaky-new-android-malware-takes-over-your-phone-hiding-in-fake-news-and-id-apps)
* [New Android/BankBot-YNRK Trojan Reinforces Mobile Banking Threats - Zimperium](https://zimperium.com/blog/mobile-threat-watch/new-android/bankbot-ynrk-trojan-reinforces-mobile-banking-threats)
