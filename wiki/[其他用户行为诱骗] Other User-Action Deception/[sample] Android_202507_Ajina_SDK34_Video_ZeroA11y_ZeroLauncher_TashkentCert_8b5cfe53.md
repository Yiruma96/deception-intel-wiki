# [sample] Android_202507_Ajina_SDK34_Video_ZeroA11y_ZeroLauncher_TashkentCert_8b5cfe53（中亚银行木马 Ajina.Banker 样本 Video：伪视频诱装、零桌面图标潜伏与清单伪加密对抗）

* **攻击类型**：Android 定向银行与短信窃密木马 · 社交聊天私密视频诱装、无桌面图标潜伏、ZIP 清单伪加密反解析及双语强制授权胁迫
* **活跃时间与地区**：2025-07-01 首次捕获（原始投递文件名包含 `27_03_2025` 日期标记） · 定向攻击中亚地区（乌兹别克斯坦塔什干地域证书痕迹）银行与金融用户；原始报告未披露具体感染量与涉案金额
* **涉事软件与样本**：
  * **伪装应用**：`Video`（原始投递文件名 `VIDEO_27_03_2025.MP4.apk`，包名 `cheli.ia_tochno.ne_negr`，`targetSdk=34`，`minSdk=21`，体积 `2,574,289` 字节，单 `classes.dex` 无 `.so` 库，无本地 HTML 资产）
  * **签名证书**：`META-INF/LULU.RSA`，暴露乌兹别克斯坦塔什干地域字符痕迹的自签名证书（Subject：`Common Name: Tashkent syvoqubpirb, Organizational Unit: zoyvwpi 3pj r, Organization: z8yqv0u3bpur , Locality: kOuvpuawb2pib, State/Province: xo ia19uv39y, Country: NUZ`；SHA-256：`E5371C59F3800597891FF92E97E80D42C53F12C8393746109C15BD6687B28D83`）
  * **恶意家族**：`Ajina-Banker`（情报标签：`Ajina, apk, signed`）
  * **特征 URL（已去活）**：`hxxps://google[.]com`
  * **高危权限与能力**：Manifest 共声明 `15` 项权限，核心含 `READ_SMS`、`RECEIVE_SMS`、`CALL_PHONE`、`READ_PHONE_NUMBERS`、`READ_PHONE_STATE`、`QUERY_ALL_PACKAGES`、`RECEIVE_BOOT_COMPLETED`、`USE_EXACT_ALARM`、`FOREGROUND_SERVICE`、`FOREGROUND_SERVICE_DATA_SYNC`、`WAKE_LOCK`、`INTERNET`；未在 Manifest 中声明 `LAUNCHER` 桌面入口（`Launchers=0`）与 `AccessibilityService`（`Accessibility=0`），但保留后台服务 `cheli.ia_tochno.ne_negr.core.CrashService`，并在 DEX/ARSC 中携带完整无障碍操控原语与提示资源
  * **SHA-256**：`8b5cfe53c6b30897bed06d794d73c0bb499620ca1e0128f18b1ae91a197d8548`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/Ajina-Banker_8b5cfe53c6b3_8b5cfe53c6b30897bed06d794d73c0bb499620ca1e0128f18b1ae91a197d8548.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Ajina-Banker_8b5cfe53c6b30897.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：Telegram“私密视频”双重后缀伪装投递

* **行为序列与强迫交互**：
  1. 攻击者通过 Telegram 等即时通讯渠道向中亚目标发送名为 `VIDEO_27_03_2025.MP4.apk` 的安装包，利用 `.MP4.apk` 双重后缀与日期命名伪装成拍摄于 2025 年 3 月 27 日的私密视频文件。
  2. 安装后应用名显示为中性词 `Video`，诱导受害者以为是视频播放或预览组件而完成侧载安装。
* **真实诱骗原话 / 界面文案**：

> **【诱骗安装包文件名与桌面应用名】**
> * `"VIDEO_27_03_2025.MP4.apk"` / `"Video"`（伪装为 2025 年 3 月 27 日拍摄的 MP4 视频文件）

#### 阶段 2：零桌面图标潜伏与清单伪加密对抗静态排查

* **行为序列与强迫交互**：
  1. 样本在 `AndroidManifest.xml` 中故意不配置任何 `LAUNCHER` 主入口 Activity（`main_activity` 为空、`Launchers=0`），安装后桌面不出现常规应用图标，使受害者误以为“视频打不开”或未成功安装，同时规避手动查找卸载。
  2. 此外，打包者在 ZIP 层面为 `AndroidManifest.xml` 条目置位了加密标志位（`flag_bits=0x1`），使标准 ZIP 解压工具在提取清单时直接报错（`encrypted, password required for extraction`），以此干扰传统离线静态分析流水线。
* **真实诱骗原话 / 界面文案**：本阶段无应用启动界面展示。

#### 阶段 3：俄英双语“不授权即无法运行”强迫授权交互

* **行为序列与强迫交互**：
  1. 应用通过保活服务 `cheli.ia_tochno.ne_negr.core.CrashService` 与精确闹钟/开机自启广播在后台持续驻留运行。
  2. 资源文件 `resources.arsc` 中预置了俄语与英语双语权限警告弹窗文案及伪装成通用服务的无障碍标签，以“缺少权限则应用无法工作”逼迫受害者授予短信、通话及电话号码读取等敏感权限。
* **真实诱骗原话 / 界面文案**：

> **【俄语权限警告弹窗文案（提取自 `resources.arsc` `[ru]`）】**
> * 标题：`"Внимание!"`（“注意！”）
> * 正文：`"Приложение не будет работать без указанных прав!"`（“没有所列权限，应用将无法运行！”）
> * 按钮：`"Разрешить"` / `"Отклонить"`（“允许” / “拒绝”）
> * 系统服务标签与描述：`"Служба"` / `"Service"`（“服务”）
>
> **【英语权限警告弹窗文案（提取自 `resources.arsc` `[default]`）】**
> * 标题：`"Warning!"`（“警告！”）
> * 正文：`"This app won't work without that permissions!"`（“没有这些权限，本应用将无法运行！”）
> * 按钮：`"Grant permissions"` / `"Decline"`（“授予权限” / “拒绝”）
> * 系统服务标签与描述：`"Accessibility Service"` / `"Service"`（“无障碍服务” / “服务”）

#### 阶段 4：后台窃取中亚银行短信 OTP 与本机通讯情报

* **行为序列与强迫交互**：
  1. 样本获取 `READ_SMS`、`RECEIVE_SMS`、`READ_PHONE_NUMBERS`、`READ_PHONE_STATE`、`CALL_PHONE` 与 `QUERY_ALL_PACKAGES` 等权限后，可全面盘点受害者设备内安装的金融银行应用列表，并在后台拦截、转发银行短信一次性验证码（OTP）与本机号码状态。
  2. `classes.dex` 中同时包含 `dispatchGesture`、`performGlobalAction`、`findAccessibilityNodeInfosByText`、`findAccessibilityNodeInfosByViewId` 及锁屏检测相关符号，具备与中亚银行钓鱼/劫持模块联动的能力；但本次离线静态核验确认单包内不含本地 HTML 覆盖层资产。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段针对具体银行界面的话术。

---

### 真实样本静态逆向与代码对抗特征

* **ZIP 伪加密标志对抗（`AndroidManifest.xml`）**：
  * 本地字节实测 `AndroidManifest.xml` 在 ZIP 中央目录/本地文件头的通用标志位被设为 `flag_bits=0x1`（即标准 ZIP 密码加密标记），导致常规 `zipfile` 提取报加密错误，但 Android 系统与宽容 AXML 解析器仍可直接解析其内容，借此制造解析器与沙箱之间的静态分析盲区。
* **清单隐匿与 DEX 原语背离**：
  * Manifest 仅声明 `15` 项权限且无 `LAUNCHER` Activity、无 `BIND_ACCESSIBILITY_SERVICE` 服务声明，仅声明后台组件 `cheli.ia_tochno.ne_negr.core.CrashService`（源文件锚点 `CrashService.kt`，含 `CrashService$ensureServiceStaysRunning$restartService...`）。
  * `classes.dex` 却包含 `dispatchGesture`、`performGlobalAction`、`findAccessibilityNodeInfosByText`、`findAccessibilityNodeInfosByViewId` 及 `keyguard_pin_check` 相关原语，`resources.arsc` 亦保留 `permission_warning`、`permission_message`、`permission_allow`、`permission_decline`、`accessibility_service_label`、`accessibility_service_description` 等完整资源项。
* **地域证书与包名指纹**：
  * 包名 `cheli.ia_tochno.ne_negr` 与证书 `META-INF/LULU.RSA` 中的 `CN=Tashkent syvoqubpirb, C=NUZ` 清晰印证其东欧/中亚俄语系黑产开发者背景及面向乌兹别克斯坦的定向攻击属性。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案为基于真实落地二进制样本的静态分析档案）。
* **真实下载样本**：
  * **来源池与情报标签**：`live_malwarebazaar`（标签：`Ajina, apk, signed`；原始文件名 `VIDEO_27_03_2025.MP4.apk`）
  * **SHA-256**：`8b5cfe53c6b30897bed06d794d73c0bb499620ca1e0128f18b1ae91a197d8548`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/Ajina-Banker_8b5cfe53c6b3_8b5cfe53c6b30897bed06d794d73c0bb499620ca1e0128f18b1ae91a197d8548.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Ajina-Banker_8b5cfe53c6b30897.apk`
  * **本地历史归档样本路径**：[8b5cfe53c6b30897bed06d794d73c0bb499620ca1e0128f18b1ae91a197d8548.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8b5cfe53c6b30897/8b5cfe53c6b30897bed06d794d73c0bb499620ca1e0128f18b1ae91a197d8548.apk)
