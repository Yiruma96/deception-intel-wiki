# [事件] GodFather虚拟化宿主与Herodotus与Sturnus与PromptSpy覆盖层木马

* **攻击类型**：密码框诱导 / 新一代 Android 银行木马聚合演进（应用虚拟化宿主劫持、动态 HTML 覆盖层、拟人延时远程输入、端到端加密通讯明文截获、桌面/锁屏截图伪装遮罩、Virbox 商业加壳与 GenAI 辅助控制）
* **活跃时间与地区**：2023 年 1 月至 2026 年 11 月持续演化（本地 `GodFather` 样本最早捕获于 `2023-01-17` 与 `2024-02-29`，Zimperium 于 `2025-06-18` 披露 `GodFather` 虚拟化宿主版；Cleafy 于 `2025-09-30` 披露 `Klopatra`，已追踪逾 40 个构建版本、2 个主僵尸网络感染超 `3,000` 台设备及逾 `1,000` 名确认受害者；ThreatFabric 于 `2025-10-28` 披露 `Herodotus`、于 `2025-11-20` 披露 `Sturnus`、于 `2026-11-18` 披露 `Bazuka`；ESET 于 `2026-02-19` 披露 `PromptSpy`） · 土耳其（`GodFather` 虚拟化宿主重点针对 12 家土耳其金融机构）、意大利与西班牙（`Klopatra` 主攻西/意银行，`adsservices[.]uk` 峰值观测 `2,433` 台、`adsservice2[.]org` `495` 台、`141[.]98.11.227` `214` 台、`guncel-tv-player-lnat[.]com` `194` 台；`Herodotus` 活跃于意大利和巴西；`Sturnus` 主攻南欧与中欧）及北美、欧洲、全球约 `484` 至近 `500` 款银行、支付、电商、社交与 100+ 加密钱包应用
* **涉事软件与样本**：
  * **`GodFather`（虚拟化宿主与传统覆盖层家族）**：
    * 伪装应用与进程：土耳其语音乐应用 `Müzik Yükle` / `Müzik İndir` / `Müzik`；虚拟化宿主的执行进程 `com.heb.reb:va_core`（集成开源 `VirtualApp`、`XposedBridge`、`XposedInstaller`），在受控空间内下载安装 `Google Play Store`、`Google Play Services` 与 `Google Services Framework` APK 并托管真实银行应用副本
    * 本地实测已下载样本 1（仿海贝音乐）：包名 `com.hiby.music`，应用名 `'D\u200eE\u200eH\u200eA\xa0M\u200eü\u200ez\u200ei\u200ek'`（插入 7 枚 `U+200E` LRM 与 `U+00A0`），AOSP 测试签名 `android@android.com`，伪造无障碍服务 `com.viber.voip.InputService`，SHA-256 `3bbef6f36e2e673df2620a01463f9b598d0f70c76f450601ec29873d8eba5b7a`（样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/GodFather_3bbef6f36e2e_3bbef6f36e2e673df2620a01463f9b598d0f70c76f450601ec29873d8eba5b7a.zip` 及 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/GodFather_3bbef6f36e2e673d.apk`）
    * 本地实测已下载样本 2（LRM 混淆双样本）：包名 `com.alphainventor.filemanager`（显示名 `'Ş\u200ea\u200er\u200ek\u200eı\xa0E\u200ev\u200er\u200ee\u200en\u200ei'`，冒充 `com.viber.voip.InputService`，AOSP 测试签名 `android@android.com`），SHA-256 `75cc07a1af57d9d2a9a06840a25d1b9b368b1ddd57d98bac9a5a5f2f4d0d931d`（样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/GodFather_75cc07a1af57_75cc07a1af57d9d2a9a06840a25d1b9b368b1ddd57d98bac9a5a5f2f4d0d931d.zip` 及 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/GodFather_75cc07a1af57d9d2.apk`）；对照空标签样本 `com.motivities.grubroot`（`app_name=""`，内部 `strings.xml` 伪装 `Settings` / `tr: Ayarlar`、`İzin Ver`，证书 `CN=drolls, O=Bedlingtonshire, ST=trampage`）
    * 本地实测已下载样本 3（`MYT Müzik`）：包名 `com.snaperfect.inframe1`，显示名 `MYT Müzik`，伪造 `com.viber.voip.InputService` 与 `com.viber.voip.MediaProjectionRequestActivity`，SHA-256 `3d4f63fc88ec8a4dfc9a5c3fee1a59ded40bbb2f4f04ed937c135b144e8a166d`（样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/GodFather_3d4f63fc88ec_3d4f63fc88ec8a4dfc9a5c3fee1a59ded40bbb2f4f04ed937c135b144e8a166d.zip` 及 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/GodFather_3d4f63fc88ec8a4d.apk`）
  * **`Hook`（同源分发渠道本地实测投递器样本）**：
    * 伪装应用 `Ultraviewer`，包名 `com.half.powder`（主活动 `com.olympic.hen.Dbiologygadget`，仅声明 `REQUEST_INSTALL_PACKAGES` 单一高危安装权限并内嵌 WebView 资产），SHA-256 `6ca691c97ab0028ce9acade5d079289668b1d0339ad330181c84fc7e7114c509`（样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Hook_6ca691c97ab0_6ca691c97ab0028ce9acade5d079289668b1d0339ad330181c84fc7e7114c509.zip` 及 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Hook_6ca691c97ab0028c.apk`）
  * **`Herodotus`（MaaS 拟人远控银行木马）**：
    * 地下论坛代号 `"K1R0"` 运营；意大利战役伪装名 `Banca Sicura`（连接 `af45kfx.google-firebase[.]digital`），巴西战役伪装名 `Modulo Seguranca Stone`（连接 `g24j5jgkid.google-firebase[.]digital`）；披露样本 `com.cd3.app`（显示名 `Chrome`，SHA-256 `53ee40353e17d069b7b7783529edda968ad9ae25a0777f6a644b99551b412083`，C2 `gj23j4jg[.]google-firebase[.]digital`，基于 MQTT 协议并复用部分 `Brokewell` 动态模块）
  * **`Sturnus`（私有运营与 E2EE 通讯截获木马）**：
    * 披露样本：`com.klivkfbky.izaybebnx`（显示名 `Google Chrome`，SHA-256 `045a15df1121ec2a6387ba15ae72f8e658c52af852405890d989623cf7f6b0e5`，C2 `amoled[.]multicoloredhdrsupport[.]xyz`）；`com.uvxuthoq.noscjahae`（显示名 `Preemix Box`，SHA-256 `0cf970d2ee94c44408ab6cbcaabfee468ac202346b9980f240c2feb9f6eb246d`，C2 `walnut[.]almondcollections[.]com`）；同时监控 `WhatsApp`、`Telegram`、`Signal`
  * **`Klopatra`（土耳其语团伙 Virbox 加壳木马）**：
    * Dropper 伪装盗版 IPTV 应用 `Mobdro Pro IP TV + VPN`（使用 `JSON Packer` 藏匿载荷，集成 `Virbox` 商业壳与 `NP Manager` 字符串加密）；C2 域名/IP：`adsservices[.]uk`（`141[.]98.11.80`）、`adsservice2[.]org`（`141[.]98.11.69`）、`141[.]98.11.227`、`guncel-tv-player-lnat[.]com`（`37[.]114.60.174`），含 30 个公开 SHA-256 样本
  * **`Bazuka`（模块化欺诈框架，含 23 个动态 DEX 模块与 AI C2）**：
    * Dropper 样本 `TikTok18-Dropper-tiktok18-premium-1793332000-daf6efe2.apk`（SHA-256 `f046b50166c8229b49839eeebcc7fd14bf3f198e4ec1bfde8a5b271e1407dec5`，启动 `com.tiktok.premium.pro`）、Downloader 样本（SHA-256 `4d572669d6000304a692874c1583021dfdb4f2f113ea487e470f7e4c486e503a`）、Core 核心（SHA-256 `3cb8711a51331123247476eef768c435d6286a21cd8ac5479a6276349632c82b`）；C2 域 `c2ws/c2data/c2proxy/c2api.brokerok[.]org`、`95.181.213[.]21`、`170.168.61[.]117`（`gargona[.]cash`）
  * **`PromptSpy` / `VNCSpy`（ESET 2026-02 披露）**：首款被报道利用 Gemini（GenAI）解析屏幕 UI 并将自身锁定在多任务列表防清理的 Android 威胁（注：原始报告 URL 当前返回 404，仅保留已归档的核心机制与信源链接）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高诱惑工具伪装侧载、零宽字符隐身与会话式安装器绕过受限设置

* **行为序列与强迫交互**：
  1. **工具/媒体/安全组件名义诱导侧载**：各家族通过钓鱼站点或短信（SMiShing）分发恶意 Dropper——`GodFather` 伪装为音乐下载器 `Müzik Yükle`、`DEHA Müzik`、`Şarkı Evreni` 或 `MYT Müzik`；`Klopatra` 伪装为免费流媒体应用 `Mobdro Pro IP TV + VPN`；`Herodotus` 伪装为银行安全插件 `Banca Sicura`（意大利“安全银行”）或巴西收单安全模块 `Modulo Seguranca Stone`；`Bazuka` 借成人软件 `TikTok18+`（`TikTok18-Dropper-tiktok18-premium-...apk`）引流并尽量削减 Dropper Manifest 权限；本地 `Hook` 样本则伪装为远程控制工具 `Ultraviewer` 呈现隐私同意页。
  2. **利用 `PackageInstaller$Session` 绕过 Android 13+ 受限设置**：为突破 Android 13+ 对侧载应用开启无障碍服务的系统限制，`GodFather`、`Herodotus`、`Klopatra` 与 `Bazuka` 的 Dropper 普遍先请求 `REQUEST_INSTALL_PACKAGES` 权限，弹窗谎称需要授权“才能使用应用全部功能”或“安装插件”，再通过会话式安装器（Session-based installation）在本地释放安装内藏于 `assets` 或 `JSON Packer` 中的核心恶意载荷。
  3. **不可见 Unicode 字符与空标签对抗静态检索**：本地 `GodFather` 实样（`3bbef6f3`、`75cc07a1`）在显示名中逐字插入 7–9 个 `U+200E`（LRM）控制符及 `U+00A0` 空格以规避关键词查杀，或直接将 `app_name` 设为空串并在弹窗内冒充系统 `Ayarlar（设置）`。
* **真实诱骗原话 / 界面文案**：

> **【`GodFather` Dropper 首屏与安装诱导原话（Zimperium 实拍图 3）】**
> * `"Müzik Yükle — Uygulamanın tüm özelliklerini kullanmak için izin vermeniz gerekiyor."`（Zimperium 报告英文引述：`"You need to grant permission to use all the features of the application"` / 安装音乐下载：您需要授予权限才能使用应用程序的全部功能。）
> * 本地安装插件提示：`"Müzik indirip dinleyebilmek için eklentiyi kurup aktif etmeniz gerekmektedir. Eklentiyi kurduktan sonra ayarlar kısmında bulunan 'Erişilebilirlik' seçeneğinden indirilen veya yüklenen uygulamalar bölümündeki Müzik İndir seçeneğini aktif ediniz."` / 按钮：`"Eklenti kuruluyor lütfen bekleyiniz."`（为了下载并收听音乐，您需要安装并激活该插件。安装插件后，请在设置中的“无障碍”选项里启用已下载应用中的“Müzik İndir”选项。/ 正在安装插件，请稍候。）
>
> **【本地 `Hook` 实样（`Ultraviewer`）首次启动协议界面（实拍图）】**
> * `"Welcome to UltraViewer"` / `"By using UltraViewer, you agree to the UltraViewer Terms of Service, and the UltraViewer UltraViewer and UltraViewer OS Additional Terms of Service"` / `"Help make UltraViewer better by sending usage statistics and crash reports to Google."` / 按钮：`"Accept & Continue"`

![阶段 1 实景（报告原图）：GodFather 土耳其语 Dropper（Müzik Yükle）以使用全部功能为由诱导开启未知来源安装权限，并通过会话安装器静默引导安装内置载荷 Müzik](../../assets/report_screenshots/p2_cred/zimperium-com-af4df0fc4d_63836568.png)

![阶段 1 实景（本机实拍）：Hook 同源投递器样本 Ultraviewer（com.half.powder）首次启动呈现高仿协议同意界面与 Accept & Continue 按钮](../../assets/samples/android/6ca691c97ab0_emu_step1.png)

#### 阶段 2：图文教程引导、拒权死循环重拉与无障碍/无线调试自授全权

* **行为序列与强迫交互**：
  1. **内置图文教程强迫开启无障碍服务**：载荷安装启动后，`GodFather` 直接加载图文引导页（命令 `gif`），用红框标出系统 `Ayarlar -> Erişilebilirlik -> Yüklü uygulamalar -> Müzik İndir` 的点击路径；`Herodotus`、`Klopatra` 与 `Sturnus` 同样在启动后立即跳转至系统无障碍设置页。
  2. **拒绝授权即死循环重拉设置页**：根据本地对 `GodFather` 两份在野样本（`75cc07a1` `Şarkı Evreni` 与 `3d4f63fc` `MYT Müzik`）的真机动态 UTG 实测，当用户在系统全权控制警告框点击 `Deny` 拒权返回桌面/启动页后，样本仅 2 秒便再次弹出提示通知并自动重拉 `Settings$AccessibilitySettingsActivity`（`RELAUNCHED_A11Y_SETTINGS`），反复胁迫直至用户妥协。
  3. **自授权限与 ADB 无线调试桥接**：一旦获得无障碍权限，木马立即自动点击系统弹框中的 `"Allow"` / `"OK"` 为自身授予读取/发送短信、通知访问、设备管理器（`Sturnus`）、电池优化白名单（`Klopatra` `pil_opt`）及忽略卸载拦截。前沿家族 `Bazuka` 更在核心模块中集成内嵌 ADB 客户端（`self_adb`）：不仅可通过无障碍打开系统“开发者选项”与“无线调试（Wireless Debugging）”并截获配对 PIN 码建立本地 TLS ADB 连接，还可直接向自身下发 Shell 命令或执行 `rebind_accessibility` 重新绑定无障碍服务。
* **真实诱骗原话 / 界面文案**：

> **【`GodFather` 图文引导页与常驻通知诱骗原话（Zimperium 实拍图与本地 UTG 实测）】**
> * 图文引导文案：`"Please follow the steps below on the next screen: 1. On the Accessibility screen, find Download Music and tap on it. Attention: may be different for each device. 2. Enable the Download Music switch."`（请按以下屏幕步骤操作：1. 在无障碍屏幕中找到“Download Music”并点击；注意：不同设备界面可能不同。2. 开启“Download Music”开关。）
> * 本地实样常驻横幅通知：`"Şarkı Evreni — Please activate for updates to be active"` / `"MYT Müzik — Please activate for updates to be active"`（请激活以保持更新生效。）
> * 系统全权控制弹窗（真机截图）：`"Allow Müzik to have full control of your device?"` / `"Allow Şarkı Evreni to have full control of your device?"` / `"Allow MYT Müzik to have full control of your device?"`

![阶段 2 实景（报告原图）：GodFather 展示系统级无障碍图文步骤教程诱导授权 Download Music，并在后台呈现 Müzik Listesi Güncelleniyor.. %0 假加载界面掩护权限收割](../../assets/report_screenshots/p2_cred/zimperium-com-af4df0fc4d_6f6df533.png)

![阶段 2 实景（本机实拍）：GodFather 样本 Şarkı Evreni（75cc07a1）真机 UTG 实测，持续弹出 Please activate for updates to be active 通知并在点击 Deny 后 2 秒重拉无障碍设置页](../../assets/samples/android/75cc07a1af57_utg_storyboard.png)

![阶段 2 实景（本机实拍）：GodFather 样本 MYT Müzik（3d4f63fc）真机 UTG 实测，以伪更新通知循环胁迫开启无障碍服务](../../assets/samples/android/3d4f63fc88ec_utg_storyboard.png)

#### 阶段 3：应用虚拟化宿主劫持、高仿密码框/锁屏覆盖与截图伪装遮罩

* **行为序列与强迫交互**：
  1. **`GodFather` 首创端侧应用虚拟化宿主劫持（Virtualization Hijack）**：针对土耳其 12 家银行客户端（`Akbank`、`Garanti BBVA`、`İşCep`、`Ziraat`、`Yapı Kredi` 等），新版 `GodFather` 放弃仅靠假 HTML 仿冒，而是内置基于 `VirtualApp` 与 `Xposed` 的虚拟化宿主进程 `com.heb.reb:va_core`。它先扫描设备已安装的银行 App，在私有虚拟空间下载 `Google Play Services` 等基础组件并提取正版银行 APK 元数据生成 `package.ini` 与 `certificate.ini`；当受害者点击桌面真实银行图标时，无障碍服务截获原始 Intent 并无缝重定向至宿主内的 `StubActivity`，运行**正版未篡改的银行 App 副本**。受害者面对完全真实的官方页面输入账号、密码与交易信息，同时 `Xposed` 钩子已注入 `OkHttpClient.Builder.build()` 记录全部明文请求响应，并钩取 `getEnabledAccessibilityServiceList` 返回空列表以绕过银行客户端的屏幕阅读器/风控检测。
  2. **动态 HTML 覆盖层、锁屏 PIN 窃取与桌面截图遮罩**：
     * 针对全球其余近 `484` 款金融、电商、社交与 100+ 加密钱包应用，`GodFather`、`Herodotus`、`Sturnus` 与 `Klopatra` 均支持在目标 App 切前台时弹出动态 WebView 覆盖层（如 `Sturnus` 将模板存于 `/data/user/0/<package>/files/overlays/`，填写后即禁用防二次暴露；`GodFather` 本地实样则无需 `SYSTEM_ALERT_WINDOW` 即可直接调用 `TYPE_ACCESSIBILITY_OVERLAY` 置顶覆盖）；此外，`GodFather`（`phonelock` 命令）、`Herodotus`（`INJPATTERNPKG`）与 `Bazuka`（`screen_control`）均可伪造系统锁屏界面窃取设备图形解锁、PIN 码或口令。
     * `Bazuka` 进一步引入新型欺骗遮罩：截取受害者真实手机桌面或锁屏画面，并在后台作案时按指令直接作为覆盖层铺在屏幕上。
     * `Herodotus`、`Sturnus`、`Klopatra` 与 `GodFather` 均配备“阻断覆盖层（Block Overlay / Black Screen）”——向受害者展示全黑屏或“系统更新/正在校验”提示页，遮掩后台操作。
* **真实诱骗原话 / 界面文案**：

> **【`GodFather` 与 `Herodotus` 阻断/更新覆盖层真实文案】**
> * `GodFather`（`sunblack` 命令黑屏假更新遮罩）：`"Güncelleme kuruluyor.."`（正在安装更新..）
> * `GodFather`（`gif` 引导后假加载页）：`"Müzik Listesi Güncelleniyor.. %0"`（音乐列表正在更新.. %0）
> * `Herodotus`（意大利语半透明/不透明等待阻断覆盖层）：`"PLEASE WAIT — The online bank is verifying the information you requested. Please wait a few moments... Verifying your credentials..."`（请稍候——网上银行正在验证您请求的信息。请稍候片刻……正在验证您的凭据……）

#### 阶段 4：拟人延时输入、E2EE 聊天明文读取、夜间黑屏 VNC 转账与 AI 辅助收割

* **行为序列与强迫交互**：
  1. **`Herodotus` 拟人化击键延时对抗行为风控**：传统远控木马使用 `ACTION_SET_TEXT` 或剪贴板一次性注入收款账号，极易触发银行行为生物识别的“机器速度异常”告警。`Herodotus` 控制面板专门提供 `"Delayed text"` 勾选框，将操作员输入的字符串拆分为单个字符，并在每个字符输入事件之间加入 **`300 – 3000 毫秒（0.3–3 秒）`** 的随机延迟，模拟真实人类打字节奏规避风控。
  2. **`Sturnus` 绕过端到端加密（E2EE）实时窃听**：每当受害者打开 `WhatsApp`、`Telegram` 或 `Signal`，`Sturnus` 自动激活无障碍 UI 树采集与键盘记录（`TYPE_VIEW_TEXT_CHANGED`、`TYPE_WINDOW_CONTENT_CHANGED` 等），直接在内容解密渲染到屏幕后读取全部联系人、完整对话串及收发消息明文，即使遇到 `FLAG_SECURE` 禁止截屏仍可通过结构化 UI 树还原全部页面信息。
  3. **`Klopatra` 夜间休眠充电窗口 HVNC 静默盗转**：`Klopatra` 利用 `BatteryManager` 和 `PowerManager.isInteractive()` 探测受害者夜间入睡且手机正在充电灭屏的时机，下发 `action_blackscreen` 将亮度设为 `0.0f` 并覆盖黑屏资源 `R.drawable.blsc`；随后依据运营人员在 C2 备注字段 `bot_notu` 中提前记录的锁屏图形/PIN（如 `"7k atılan piç şifre z"`、`"desen M"`、`"4758"`、`"12369"`），发送 `unlock_pin` 解锁手机，启动 `start_hvnc` 隐藏 VNC 会话手动打开银行 App 发起多笔即时转账（记录显示单笔尝试达 7,000 欧元）。
  4. **AI 赋能 C2 与防清理**：`Bazuka` 在控制面板直接集成 LLM 对话代理（支持本地模型与外部 API），允许操作员用自然语言指令筛选高价值肉鸡并生成系统权限点击策略；`PromptSpy`（ESET 2026-02 归档摘要）则在端侧调用 Gemini 实时解析屏幕 UI 元素并锁定自身在最近任务列表中以防止被系统或用户清理。
* **真实诱骗原话 / 界面文案**：

> **【`Bazuka` 后端 AI C2 提示词示例（ThreatFabric 提取俄语控制台原话）】**
> * `"Спроси: почему тело оффлайн? / статус / integrity / score / grant-стратег"`（询问：为什么该设备离线？/ 状态 / 完整性 / 价值评分 / 授权点击策略）
>
> **【`Klopatra` C2 面板运营人员内部备注原文（Cleafy 数据转储）】**
> * `"7k atılan piç şifre z"`（指尝试转账 7,000 欧元失败，受害者设备解锁图案为 Z 形；另有 `"desen M"`、`"4758"`、`"12369"` 等窃取的锁屏凭据记录）

---

### 真实样本静态逆向与代码对抗特征

* **`GodFather` ZIP 头部篡改与反静态解析（Zimperium 实证）**：
  * 篡改 `AndroidManifest.xml` 的 ZIP Local File Header：开启通用位标志（General Purpose Flag bit 00，图 1 中 `GPF 2569`），欺骗静态分析工具误判 APK 已加密需密码解压；同时写入额外扩展字段名 `JADXBLOCK`（如 `JADXBLOCK_EXT_8756REF_650`）干扰 `jadx` 等开源反编译器解析。
  * 在 `AndroidManifest.xml` 中注入大量无关权限和冗余字符串，并将核心恶意代码从 Native 层迁移至 Java 层，C2 地址以 Base64 写入 `SharedPreferences`；在虚拟化方案中通过自定义 ActivityManager 代理接管启动模式与虚拟进程 ID（`vpid`），并利用 Xposed 钩子篡改 `OkHttpClient.Builder.build()` 及 `getEnabledAccessibilityServiceList()` 返回空列表。

![静态逆向实景（报告原图）：GodFather 篡改 AndroidManifest.xml 的 ZIP 本地文件头，开启 GPF 加密标志位并植入 JADXBLOCK 额外字段以阻断反编译分析](../../assets/report_screenshots/p2_cred/zimperium-com-af4df0fc4d_056cf7d5.png)

* **本地 `GodFather` 实样（`3bbef6f3` / `75cc07a1` / `3d4f63fc`）共性静态铁证**：
  * **Unicode `Cf` 控制符混淆**：`3bbef6f3` 应用名 `'D\u200eE\u200eH\u200eA\xa0M\u200eü\u200ez\u200ei\u200ek'` 插入 7 枚 `U+200E` 与 `U+00A0`；`75cc07a1` 应用名 `'Ş\u200ea\u200er\u200ek\u200eı\xa0E\u200ev\u200er\u200ee\u200en\u200ei'` 插入 9 枚 `U+200E` 与 `U+00A0`。
  * **同源无障碍配置与 `TYPE_ACCESSIBILITY_OVERLAY` 绕过悬浮窗**：`res/xml/serviceconfig.xml` 与 `preferences.xml` 直接配置全事件监听、读取窗口内容与手势注入：
    ```xml
    <accessibility-service
        android:accessibilityEventTypes="0xFFFFFFFF"
        android:accessibilityFeedbackType="0x00000010"
        android:notificationTimeout="50"
        android:accessibilityFlags="0x00000001"
        android:canRetrieveWindowContent="true"
        android:canRequestEnhancedWebAccessibility="true"
        android:canPerformGestures="true" />
    ```
    凭借 `TYPE_ACCESSIBILITY_OVERLAY` 窗口类型，无需向用户单独索取 `SYSTEM_ALERT_WINDOW` 权限即可在银行应用上方叠加全屏覆盖层；跨样本共同伪造 `com.viber.voip.InputService` 服务名，并使用公开泄露的 AOSP 测试证书（`android@android.com`）签名。
* **`Klopatra`、`Sturnus` 与 `Bazuka` 架构对抗特征**：
  * **`Klopatra`**：采用中国商业加壳工具 `Virbox` 保护核心 C/C++ Native 库，后期版本叠加 `NP Manager` 字符串加密；代码内含土耳其语函数名 `ArkaUcKomutIsleyicisi`（后端命令处理器）及硬编码安全/杀软包名黑名单。
  * **`Sturnus`**：使用混杂明文与加密的双信道通信（HTTP POST 注册获取 UUID 与 RSA 公钥后，本地生成 256 位 AES 密钥经 `RSA/ECB/OAEPWithSHA-1AndMGF1Padding` 回传，后续业务使用 `AES/CBC/PKCS5Padding` + 16 字节随机 IV 封装二进制帧，VNC 会话走 WebSocket）；内置 12 个环境监测广播接收器实时检测开发者模式、ADB、SELinux 与模拟器状态。
  * **`Bazuka`**：Stager 通过 `InMemoryDexClassLoader` 直接从字节数组内存加载 Core 与 23 个功能 DEX（无需落地文件），经 `DualWebSocketManager` 建立 Control / Data 双 WebSocket 通道并采用 `ChaCha20-Poly1305` 轮换密钥加密；`clip_monitor` 模块正则替换剪贴板中的 `BTC`、`ETH`、`TRC20`、`SOL` 钱包地址。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Zimperium: GodFather Virtualization Dark Side (2025-06-18)](https://zimperium.com/blog/your-mobile-app-their-playground-the-dark-side-of-the-virtualization)
  * [ThreatFabric: Herodotus Mimics Human Behaviour (2025-10-28)](https://www.threatfabric.com/blogs/new-android-malware-herodotus-mimics-human-behaviour-to-evade-detection)
  * [ThreatFabric: Sturnus Bypassing E2EE Messengers (2025-11-20)](https://www.threatfabric.com/blogs/sturnus-banking-trojan-bypassing-whatsapp-telegram-and-signal)
  * [ESET: PromptSpy Android Threat Using GenAI (2026-02-19)](https://www.welivesecurity.com/en/eset-research/promptspy-ushers-in-era-of-android-threats-using-genai)
  * [ThreatFabric: Bazuka Fraud Framework (2026-11-18)](https://www.threatfabric.com/blogs/bazuka-the-fraud-framework-that-can-do-it-all)
  * [Cleafy: Klopatra Banking Trojan (2025-09-30)](https://www.cleafy.com/cleafy-labs/klopatra-exposing-a-new-android-banking-trojan-operation-with-roots-in-turkey)
* **真实下载样本**：
  * `GodFather` (`com.hiby.music`，[MalwareBazaar 3bbef6f3...](https://bazaar.abuse.ch/sample/3bbef6f36e2e673df2620a01463f9b598d0f70c76f450601ec29873d8eba5b7a/))：SHA-256 `3bbef6f36e2e673df2620a01463f9b598d0f70c76f450601ec29873d8eba5b7a` | 本地路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/GodFather_3bbef6f36e2e_3bbef6f36e2e673df2620a01463f9b598d0f70c76f450601ec29873d8eba5b7a.zip`；解包 APK：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/GodFather_3bbef6f36e2e673d.apk`
  * `GodFather` (`com.alphainventor.filemanager`，[MalwareBazaar 75cc07a1...](https://bazaar.abuse.ch/sample/75cc07a1af57d9d2a9a06840a25d1b9b368b1ddd57d98bac9a5a5f2f4d0d931d/))：SHA-256 `75cc07a1af57d9d2a9a06840a25d1b9b368b1ddd57d98bac9a5a5f2f4d0d931d` | 本地路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/GodFather_75cc07a1af57_75cc07a1af57d9d2a9a06840a25d1b9b368b1ddd57d98bac9a5a5f2f4d0d931d.zip`；解包 APK：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/GodFather_75cc07a1af57d9d2.apk`
  * `GodFather` (`com.snaperfect.inframe1`，[MalwareBazaar 3d4f63fc...](https://bazaar.abuse.ch/sample/3d4f63fc88ec8a4dfc9a5c3fee1a59ded40bbb2f4f04ed937c135b144e8a166d/))：SHA-256 `3d4f63fc88ec8a4dfc9a5c3fee1a59ded40bbb2f4f04ed937c135b144e8a166d` | 本地路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/GodFather_3d4f63fc88ec_3d4f63fc88ec8a4dfc9a5c3fee1a59ded40bbb2f4f04ed937c135b144e8a166d.zip`；解包 APK：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/GodFather_3d4f63fc88ec8a4d.apk`
  * `Hook` (`com.half.powder` / `Ultraviewer`，[MalwareBazaar 6ca691c9...](https://bazaar.abuse.ch/sample/6ca691c97ab0028ce9acade5d079289668b1d0339ad330181c84fc7e7114c509/))：SHA-256 `6ca691c97ab0028ce9acade5d079289668b1d0339ad330181c84fc7e7114c509` | 本地路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Hook_6ca691c97ab0_6ca691c97ab0028ce9acade5d079289668b1d0339ad330181c84fc7e7114c509.zip`；解包 APK：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Hook_6ca691c97ab0028c.apk`
