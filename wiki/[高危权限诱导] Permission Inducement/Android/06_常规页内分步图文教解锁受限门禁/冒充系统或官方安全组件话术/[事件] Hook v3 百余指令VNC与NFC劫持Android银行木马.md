# [事件] Hook v3 百余指令 VNC 与 NFC 劫持 Android 银行木马

* **攻击类型**：高危权限诱导 · MaaS 租用制 Android 银行木马、无障碍服务与设备管理器劫持、实时 VNC / 隐蔽 HVNC 远程控屏、HTML 覆盖层窃密与模拟勒索欺诈
* **活跃时间与地区**：2023-01（Hook v1）至 2026-08 持续活跃（2025-08 Zimperium 披露 Hook v3、2025-08 ERMAC 3.0 / HookBot 源码泄露、2026-06 仍见新型构建器出包） · 覆盖 **全球 40+ 个国家**（含土耳其、西班牙、波兰、葡萄牙、日本、巴西及多国金融与加密货币生态） · 披露定量指标：
  * 家族演进与租用定价：`Cerberus`（2019-08，约 30 个目标，约 2,000 美元/月）→ `ERMAC 1.0`（2021-07，378 个目标，3,000 美元/月，10 名租户）→ `ERMAC 2.0`（2022-05，467 个目标，5,000 美元/月）→ `Hook`（2023-01，430+ / Netcraft 统计约 460 个仿冒品牌，7,000 美元/月；2023-04 源码以 70,000 美元兜售）→ 后 Hook 时代 `ERMAC 3.0 / HookBot`（目标扩展至 **700+ 款**应用）。
  * Hook v3 远控指令集：总计支持 **107 条**远控指令，其中 **38 条**为本版本新增。
  * 泄露面板与在野基础设施（Censys 2025-08 至 2026-08 全年观测）：泄露面板内置 **484 个**手写覆盖层（覆盖 **40+ 国家**的日本银行与钱包、巴西银行、土耳其银行及 **30+ 款**加密货币钱包）；全年观测到 **266 个** HookBot 标记独立 IP（2025-09 源码公开次月峰值达 **58 台**活跃主机，启用 IP 白名单门控后至 2026-06 降至 6 台，2026-07 至 2026-08 分别回升至 9 台与 16 台）与 **55 个** ERMAC 标记 IP；识别 **91 台**运行 `workerman/4.1.9` 的主机。
* **涉事软件与样本**：
  * **威胁家族与运营者**：`Hook` / `HookBot` / `ERMAC 3.0`（代码谱系 `Cerberus → ERMAC → Hook → ERMAC 3.0`；早期开发者/运营者代号 `DukeEugene` 与编码者 `RedDragon`，2025-08 源码公开后由多支跨语种团队接手复用）。
  * **伪装应用与面板组件**：在野安装包常伪装为 `Chrome Update`、`Chrome`、`Google Play`、`WhatsApp`、`Instagram`、`Telegram`、`TikTok`、`Facebook`、`Gmail`、`Youtube`、`Contacts`、快递应用（如 DPD）、政务应用（如波兰 `mObywatel`）、`waptap`、`king`、`ProjectAppV2.apk`、`GDEDPS.apk`、`ShtrafaNet47.apk` 等；后端为 Laravel 10 + React + TypeScript + Docker Compose 栈（面板常呈 `HOOKBOT PANEL`、`HOOKBOT PANEL V5.5`、`ERMAC 3.0 PANEL`、`E.R.M.V.C`、`ERMVK PVNEL` 等标题，含 `asp.net/TelegramInjectionBot` 与 `security/` 门控服务）。
  * **C2 与基础设施**：面板及服务常用端口 `:80`（面板）、`:8089`（Laravel `/api/v1/`）、`:8088` / `:9090`（Obfuscapk 构建器）、`:8000`（Workerman Socket）、`:3434`（WebSocket 中继）、`:3306`（MySQL）、`:50555`（面板别名端口）、`:50000`（IP 白名单门控，返回 `PROTECTED AREA`）；代表性 C2 / 面板指示器包括 `havijmail[.]com`、`www.racon[.]online`、`vps-d798fb0f.vps.ovh[.]net`（`51.38.113[.]113`）、`orapopo[.]store`、`ces.yeyr[.]lol`、`errr.onllee[.]com`（`137.220.219[.]244`）、`77.73.135[.]34`、`82.158.90[.]131` / `.133` / `.134`、`118.107.45[.]29` / `.70` / `.73`、`185.99.255[.]17`、`45.207.206[.]169`、`103[.]67[.]163[.]33:3434` 等；代码内出现尚未全面启用的 `RABBITMQ_SERVER` 与 Telegram 回传模块字符串。
  * **高危权限**：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`NotificationListenerService`、`SYSTEM_ALERT_WINDOW`（`ACTION_MANAGE_OVERLAY_PERMISSION`）、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CALL_LOG`、`CALL_PHONE`、`CAMERA`、`RECORD_AUDIO`、`READ_CONTACTS`、`QUERY_ALL_PACKAGES`、`GET_ACCOUNTS`、`REQUEST_DELETE_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`READ_CLIPS` / `WRITE_CLIPS` / `GET_CLIPS`、`DISABLE_KEYGUARD` 与默认短信应用接管请求。
  * **关键样本哈希（SHA-256）**：
    * Censys 披露 `ERMAC/HookBot` 构建器产物（2026-06）：`54536eda036ae8d15baba8e6f7236a5a895e49fe4fe00413cf8e61ffe9ec8353`（`ermac_built_20260609_230202.apk`）、`3991246a9f124baef285f53fa1bf63f325bcf2f16a5ef02dd055349caf5b1dab`（`ermac_built_20260609_230453.apk`）、`a8b0ee73d386fe7dbd9be196197421cd87a0672a20b34fc7bbaf2c6016b2f5f6`（未签名基础包）及多版重打包签名产物 `8f2b1ddb...` 等 8 例。
    * 本地已核验实样（4 份）：
      1. `Hook`（`com.jejisinepebuxo.cunenu` / `king`）SHA-256：`0968f706d92da8fa371cf88aeb4ba60e44733035e3311c60f9d36addb1c9d5b3`（`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hook_0968f706d92da8fa.apk`）
      2. `Hook`（`com.taramasdan.cm` / `Chrome` / `ermak.apk`）SHA-256：`e29def53e832ca9ca4d5a6c80d1c3c6d4f801c5f3f2ba50cc7f528fafee21b65`（`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Hook_e29def53e832_e29def53e832ca9ca4d5a6c80d1c3c6d4f801c5f3f2ba50cc7f528fafee21b65.zip`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hook_e29def53e832ca9c.apk`）
      3. `Hook-Banker`（2025-01-09 `Chrome Update` / `Bosnianrainfall` 自签证书）SHA-256：`26db08ef808409eb973a698d26ac83d99f46c8aa7fa35c96bf8140fd94cb2ca1`（`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Hook-Banker_26db08ef8084_26db08ef808409eb973a698d26ac83d99f46c8aa7fa35c96bf8140fd94cb2ca1.zip`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hook-Banker_26db08ef808409eb.apk`）
      4. `Hook`（2025-01-09 `04.apk` / `FOOLISHS.RSA` 自签证书）SHA-256：`19b8bf21956aed58b1ba425824afd0e2bbb77dc9688f930360da87035c94b735`（`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Hook_19b8bf21956a_19b8bf21956aed58b1ba425824afd0e2bbb77dc9688f930360da87035c94b735.zip`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hook_19b8bf21956aed58.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（钓鱼页、GitHub 恶意仓库与 WhatsApp 蠕虫式传播）

* **行为序列与强迫交互**：
  1. **构建器定制伪装身份**：Hook 商业化 MaaS 面板内置基于 `Obfuscapk` 与 `apktool` 的自动化 APK 构建器，允许租户按目标地区挑选应用图标与伪装身份。其清单模板预置 20 个常见应用 `activity-alias`（如 Chrome、WhatsApp、Instagram、Telegram、TikTok、Facebook、Gmail、Google Play、Youtube、Contacts 等）。
  2. **多渠道分发（钓鱼站、GitHub 托管、WhatsApp 熟人链）**：
     * 通过仿冒浏览器更新（如 `Chrome Update`）、快递追踪、政府政务页或热门工具类的钓鱼网站引导下载 APK；
     * Zimperium 监测发现大量恶意 APK 被直接托管于 **GitHub 公开仓库**（例如 `skitovads` 仓库托管 `ProjectAppV2.apk`、`ProjectorAndroid3.apk`、`Photo.apk`、`GDEDPS.apk`、`ShtrafaNet47.apk` 等多款伪装包），利用开发者平台域名降低用户戒心；
     * 此外，Hook 具备 `openwhatsapp` 远控指令，可在已感染设备上调用 WhatsApp 向联系人发送钓鱼链接，借助熟人信任实现蠕虫式扩散。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 以「浏览器更新」「视频播放器 / 相册工具」「快递/政务通知」或由已感染好友 WhatsApp 转来的应用安装链接为诱饵，催促用户避开应用商店直接侧载 APK 安装包。

![阶段 1 实景（报告原图）：Zimperium 披露攻击者在 GitHub 公开仓库托管伪装 APK 与恶意载荷](../../../../assets/report_screenshots/p1_perm/zimperium-com-f20bf0b9bf_4a79a7b8.png)

#### 阶段 2：诱导进入与启动引导（动态脱壳、纯视觉动画教学与系统特权前置引导）

* **行为序列与强迫交互**：
  1. **动态加载与系统角色/默认短信诱切**：安装启动后，部分变体（如 `e29def53`、`26db08ef`、`19b8bf21`）先行动态解密载荷，并在首屏直接拉起默认短信应用切换或系统更新提示框（实机捕获 `Chrome Update` 与 `Chrome` 弹出 `"Set Chrome Update as your default SMS app?"` / `"Set Chrome as your default SMS app?"` 对话框）。
  2. **双形态无障碍教学页（分步白底引导卡片 vs. Lottie 全屏矢量动图教学）**：
     * **常规分步卡片引导（Zimperium 实录 `waptap` 变体）**：弹出 `"Permission Required"` 白色模态框，以保证应用正常运行为由列出 3 步开启指南并提供 `"Go to Settings"` 按钮。
     * **纯视觉 Lottie + WebP 动图规避（`com.taramasdan.cm` 实样）**：为躲避纯文本/关键字扫描，该 2025-05 变体直接播放 `assets/guide1.json`（358 帧、30 fps、约 12 秒，720×1432 全屏分辨率），将系统设置真实截图（`images/1.webp`、`images/3.webp`）与手势指示合成为动图教程，引导用户开启无障碍后播放 `assets/complete.json` 完成动效。
     * **Android 13+ 受限设置与 MIUI 专页定向直连（`com.jejisinepebuxo.cunenu` 实样）**：冷启动空白页延迟 `1100ms` 后主动跳转 `android.settings.APPLICATION_DETAILS_SETTINGS` 引导点击右上角「允许受限设置」，并在小米机型利用 `PendingIntent.send()` 直调 MIUI 安全中心权限编辑器 `PermissionsEditorActivity`，同时以 `WindowManager` 铺设 `type=2006` 无关闭按钮全屏 WebView 覆盖教学。
* **真实诱骗原话 / 界面文案**：

> **【假冒权限引导模态框原话（Zimperium 报告 `waptap` 变体）】**
> * `"Permission Required"`（需要权限）
> * `"To ensure the app functions correctly, please complete the following steps:"`（为确保应用正常运行，请完成以下步骤：）
> * `"1 Click the button below to open Settings."`（1 点击下方按钮打开设置。）
> * `"2 Select Installed apps."`（2 选择已安装的应用。）
> * `"3 Find waptap and enable it."`（3 找到 waptap 并启用。）
> * `"Go to Settings"`（前往设置）
>
> **【仿 Chrome 默认短信接管系统框（本地实样 `26db08ef` / `e29def53` 实拍）】**
> * `"Set Chrome Update as your default SMS app?"`（是否将 Chrome Update 设为您的默认短信应用？）
> * `"Set Chrome as your default SMS app?"`（是否将 Chrome 设为您的默认短信应用？）
>
> **【无障碍服务详情页描述原话（本地实样 `e29def53` / `0968f706`）】**
> * `"Turn on Chrome Update, to complete the update"`（开启 Chrome Update 以完成更新）
> * `"If accessibility permission has been on, please turn off then turn on."`（若无障碍权限此前已开启，请先关闭再重新开启。）

![阶段 2 实景（本机实拍）：Hook 实样 26db08ef 弹出 Set Chrome Update as your default SMS app 诱骗框](../../../../assets/samples/android/26db08ef8084_emu_step1.png)

![阶段 2 实景（本机实拍）：Hook 实样 e29def53 弹出 Set Chrome as your default SMS app 诱骗框](../../../../assets/samples/android/e29def53e832_emu_step1.png)

![阶段 2 实景（报告原图）：Hook v3 弹出 Permission Required 三步引导页诱导进入设置启用 waptap](../../../../assets/report_screenshots/p1_perm/zimperium-com-f20bf0b9bf_27ed8740.png)

#### 阶段 3：端内强迫交互与特权闭环（无障碍授全权、黑屏遮罩与 4 连 BACK 防撤权）

* **行为序列与强迫交互**：
  1. **开启无障碍「完全控制设备」与三联权限自授**：受害者在系统无障碍列表点击目标项（如 `waptap` 或实样 `0968f706` 中的 `king` 鱼钩图标）并确认 `"Allow ... to have full control of your device?"` 后，木马即获得读屏、手势注入与窗口监控能力；随后通过 `start_perm`、`startadmin`、通知监听（`NotificationListenerService`）等指令自动或诱导完成设备管理器激活（部分样本将设备管理器显示名设为单空格 `" "` 视觉隐身）。
  2. **黑屏/伪加载遮罩掩护后台操作**：
     * 实样 `0968f706` 在 `onServiceConnected` 连通瞬间立即铺设 `type=2032` 全屏黑屏遮罩并显示 `"Please wait"`，隐藏后台自动点击操作；
     * Hook v3 远控指令集提供 `addview`（全屏纯黑遮罩）、`addwaitview`（自定义配色与进度条的加载等待视图）及 `addviewhvnc`（显示 `"please wait"` 的透明遮罩），使受害者在手机看似卡顿或等待加载期间完全不知后台正被远控。
  3. **监控设置页并执行 4 连 `BACK` + `HOME` 防撤权**：在实样 `0968f706` 中，`onAccessibilityEvent` 持续监听 `accessibilitysettingsactivity`、`installedappdetailstop`、`deviceadminadd` 与 MIUI 安全中心包名；一旦检测到用户试图关闭无障碍或取消设备管理器，立即在 30 秒滑动窗内连发 **4 次 `performGlobalAction(BACK)` + 1 次 `GLOBAL_ACTION_HOME`** 强行踢回桌面。
* **真实诱骗原话 / 界面文案**：

> **【Android 系统无障碍授全权确认框（Zimperium 报告 `waptap` / 本地实样 `0968f706` `king`）】**
> * `"Allow waptap to have full control of your device?"`（允许 waptap 完全控制您的设备吗？）
> * `"Allow king to have full control of your device?"`（允许 king 完全控制您的设备吗？）
>
> **【黑屏/等待遮罩与通知横幅实测文案】**
> * `"Please wait"`（`0968f706` 黑屏遮罩 / Hook v3 `addviewhvnc` 透明 HVNC 遮罩 `"please wait"`）
> * `"String (king) / String (Enable king)"`（`0968f706` 真机实测常驻通知栏模板残留字符串）

![阶段 3 实景（报告原图）：Hook v3 诱导触发 Allow waptap to have full control of your device 系统高危授全权对话框](../../../../assets/report_screenshots/p1_perm/zimperium-com-f20bf0b9bf_72578799.png)

![阶段 3 实景（本机实拍）：Hook 实样 0968f706 真机 UTG 完整无障碍诱导与授权流转图](../../../../assets/samples/android/0968f706d92d_utg_storyboard.png)

![阶段 3 实景（本机实拍）：Hook 实样 0968f706 系统无障碍列表显示鱼钩图标 king 服务项](../../../../assets/samples/android/0968f706d92d_raw_frame.png)

#### 阶段 4：百余指令全维控机、多维窃密与资金/勒索双重收割

* **行为序列与强迫交互**：
  1. **VNC 与隐蔽 HVNC 实时远程控屏**：通过 `start_vnc` / `start_vnc_socket` 连续采集屏幕图像（支持 `quality`、`fpslimit`、`imagesize`、`width`、`height` 调节）；通过 `start_hvnc` 模拟滑动唤醒并配合 `addviewhvnc`（`"please wait"` 透明遮罩）及 `tap`、`longpress`、`swipe`、`swipePattern`、`onpointerevent`、`clickat`、`clickattext`、`clickatcontaintext`、`settext` 等手势与输入指令，直接在受害人设备上静默操作银行与钱包应用。
  2. **锁屏凭证窃取与自动解锁**：利用 `pincodep` / `patternp` 弹出高仿设备锁屏 PIN 与九宫格图案覆盖层窃取解锁口令；随后可在锁屏状态下通过 `unlock_pin` 指令申请 `WakeLock` 点亮屏幕、上滑并逐位点击 PIN 码及多语言确认按钮自动解锁设备（另配 `unlock`、`get_unlockpass`）。
  3. **金融覆盖层、NFC 采集、勒索恐吓与加密货币钱包定向收割**：
     * **银行/支付覆盖层（`startinject` / `takencard`）**：利用内置 484+ 款覆盖层模板（涵盖 700+ 目标列表）及伪造 Google Pay 的 `takencard` WebView 表单，套取银行登录凭据与银行卡号/PIN；
     * **NFC 覆盖层（`takenfc` / `delete_nfc`）**：弹出全屏仿 NFC 扫描 WebView 覆盖层（代码已预埋 JS 采集接口，HTML 处于迭代完善中）；
     * **模拟勒索覆盖层（`ransome` / `delete_ransome`）**：下发全屏 `\*WARNING\*` 勒索界面，由 C2 动态填入赎金金额与加密货币钱包地址实施二次敲诈；
     * **加密货币钱包与云端凭证定点定向启动**：内置专用指令直接拉起钱包并配合无障碍读取助记词或会话（如 `exodus` 启动 Exodus 窃取助记词、`metamask`、`trust`、`toshi`、`mycelium`、`piuk`、`safepal`、`samourai`、`bitcoincom`、`startauthenticator2`、`getgmailmessage` / `gmailtitle`、`cookie` 窃取 Google 会话 Cookie、`getvktitles` 等）。
  4. **文件管理、通联劫持与全量资产外传**：通过 `fmmanager`（支持 `ls` 列目录与 `dl` 下载文件）、`getimages` / `downloadimage`、`getsms` / `sendsms` / `sendsmsall` / `forwardsms`、`makecall` / `calling` / `forwardcall`、`getcallhistory`、`getcontacts`、`getlocation`、`takephoto`（前置摄像头拍照）、`cuttext`（剪贴板替换，配合 `READ_CLIPS`/`WRITE_CLIPS` 篡改收款地址）以及 `startussd` 执行全维度监视与资产洗劫，最终经 AES-128-CBC 加密信道传回 Laravel 后端、WebSocket 中继或直接推送至运算符 Telegram Bot（`TelegramInjectionBot` 六大后台 Worker 实时播报 2FA 与表单字段）。
* **真实诱骗原话 / 界面文案**：

> **【勒索覆盖层告警原话（Zimperium 报告）】**
> * `"*WARNING*"`（与动态下发的赎金钱包地址及金额同屏显示）
>
> **【透明 HVNC 控屏遮罩原话（Zimperium 报告 `addviewhvnc`）】**
> * `"please wait"`（请稍候）

---


![阶段 2 实景（本机实拍）：Hook 实样 341c5b8d 仿冒 BBVA 银行并在无障碍列表中显示为 BBVA4](../../../../assets/samples/android/341c5b8d7fda_raw_frame.png)

![阶段 3 实景（本机实拍）：Hook 实样 341c5b8d BBVA4 伪装无障碍服务详情页与完整 UTG 状态流转图](../../../../assets/samples/android/341c5b8d7fda_utg_storyboard.png)

### 真实样本静态逆向与代码对抗特征

1. **Hook v3 107 条远控指令核心分类与代表指令（Zimperium 披露）**：
   * **VNC / HVNC 与透明遮罩控屏**：`start_vnc`、`start_vnc_socket`、`stop_vnc`、`start_hvnc`、`stop_hvnc`、`addviewhvnc`（`"please wait"` 透明遮罩）、`addview`、`removeview`、`addwaitview`、`removewaitview`、`start_record_gesture`、`stop_record_gesture`、`action_recorded_gesture`、`quality`、`fpslimit`、`imagesize`、`width`、`height`、`flash_set`。
   * **锁屏解锁与输入模拟**：`pincodep`、`delete_pincodep`、`patternp`、`delete_patternp`、`unlock_pin`、`unlock`、`get_unlockpass`、`tap`、`longpress`、`swipe`、`swipeup`、`swipedown`、`swipeleft`、`swiperight`、`scrollup`、`scrolldown`、`swipePattern`、`onpointerevent`、`clicker`、`clickat`、`clickattext`、`clickatcontaintext`、`settext`、`onkeyevent`。
   * **覆盖层与勒索/卡密/NFC**：`startinject`、`updateinjectandlistapps`、`takencard`、`delete_card`、`takenfc`、`delete_nfc`、`ransome`、`delete_ransome`。
   * **加密钱包、2FA 与应用定点启动**：`exodus`、`metamask`、`trust`、`toshi`、`mycelium`、`piuk`、`safepal`、`samourai`、`bitcoincom`、`startauthenticator2`、`cookie`、`getgmailmessage`、`gmailtitle`、`getvktitles`、`openwhatsapp`、`startapp`、`openapp`、`openurl`。
   * **文件、短信、通话与持久化**：`fmmanager`（`ls` / `dl`）、`takescreenshot`、`takephoto`、`getimages`、`downloadimage`、`getsms`、`sendsms`、`sendsmsall`、`send_sms_many`、`forwardsms`、`makecall`、`calling`、`forwardcall`、`getcallhistory`、`getcontacts`、`addcontact`、`getlocation`、`getinstallapps`、`getaccounts`、`logaccounts`、`getphone`、`getsim`、`cuttext`、`startussd`、`push`、`clearcache`、`start_perm`、`startadmin`、`settransperet`、`restart` / `restart3` / `restart4`、`deleteapplication`、`kill`、`killme`、`stop_textview`。

2. **ERMAC 3.0 / HookBot 泄露后端与安全门控对抗特征（Censys 源码分析）**：
   * **协议沿革与共用密钥**：`Cerberus`（RC4 + raw PHP + `.onion`）→ `ERMAC 3.0 / HookBot`（Laravel 10 + React + Docker Compose + AES-128-CBC）；后者连 `DatabaseSeeder.php` 预置凭证及 `.env.example` 内 AES 密钥/IV 均长期未改。
   * **IP 白名单门控（`security/`，`install.sh`）**：通过 `iptables` 封锁对外扫描端口 `:80`、`:8089`、`:8000`（未命中即 `DROP`），仅在访问 `:50000` Express 认证端点（未认证返回 `401 PROTECTED AREA`）通过 HTTP Basic 认证后将源 IP 加入 `ipset whitelist`（有效期 12 小时）；但遗漏了构建器端口 **`:8088`**，令包含 13 个不可改名 `Obfuscapk` 标志位（`ch_*`）的构建器持续暴露。
```bash
iptables -I DOCKER-USER -i ens3 -m set ! --match-set whitelist src -p tcp --dport 80 -j DROP
iptables -I DOCKER-USER -i ens3 -m set ! --match-set whitelist src -p tcp --dport 8089 -j DROP
iptables -I DOCKER-USER -i ens3 -m set ! --match-set whitelist src -p tcp --dport 8000 -j DROP
```
   * **Telegram 实时回传结构**：Zimperium 分析观察到 Hook v3 预埋的注入回传消息模板（同时泄露源码内 `asp.net/TelegramInjectionBot` 包含 `InjectionToTelegramWorker`、`SendUserAuthorizationCodesToTelegramWorker` 等 6 个 Worker）：
```text
New inject+++++ | UID: #<device_uid> | Application: <application_name> | Type: <type_injects> | Field1: value1 | Field2: value2
```
   * **中文注释重写的中继层**：Censys 回收的一份 2026 年仍在编译产包的实例中，原 Go WebSocket 中继已被重写为使用 `ws` 库的 Node.js `server.js`，源码内包含中文注释。

3. **本地已落盘 4 份实样静态与动态逆向特征**：
   * **`com.jejisinepebuxo.cunenu`（`0968f706`，2024，`1,144,840` 字节，未加壳 1 DEX）**：桌面与无障碍标签设为 `king` 并携带 12 个大厂 `activity-alias`；无障碍服务 `com.vatagaziravo.xafo.dizajitotadoha.bivuru`（`res/xml/fametuxikina.xml`，`canRetrieveWindowContent=True`、`canPerformGestures=True`）连接 C2 `hxxp://103[.]67[.]163[.]33:3434`；冷启动 `lupovatana` 延迟 `1100ms` 经 `j1.f#run` 跳转 `APPLICATION_DETAILS_SETTINGS`，小米机型经 `r3.a0#G0` 直调 `com.miui.securitycenter/.../PermissionsEditorActivity`；`gejokelo#r` 铺设 `type=2006` 无关闭按钮 WebView；`bivuru#onServiceConnected` 铺设 `type=2032` `#000000` 黑屏，并通过 `bivuru$b#s`（`blockBack`）在检测到撤权页时连发 **4 次 `BACK` + 1 次 `HOME`**。
   * **`com.taramasdan.cm`（`e29def53`，2025-05-27，`ermak.apk`，未加壳 1 DEX `2,686,852` 字节）**：调试签名 `CN=Android Debug, OU=Android, O=Unknown, C=US`（`FA:C6:17:45:DC:09:03:78...`）；三大特权服务 `AccessibilityService`（`com.kowuzevucine.xomeji.bevonoje.dufi`，服务名 `Google Chrome`）、`DeviceAdminReceiver`（`xohohifu`，单空格标签 `" "`）与 `NotificationListenerService`（`xowafa`）；抛弃 HTML 文本教学页，改用 `assets/guide1.json`（Lottie v5.12.2，`w=720, h=1432, fr=30, op=358`，AE 合成名 `"合成 1"`）拼接 `images/1.webp`、`images/3.webp` 全屏操作截图与 `assets/complete.json` 动效实现纯视觉引导，并混入 `inappstory.ru`、`toponad.com` 广告 SDK 字符串稀释静态特征。
   * **`Hook-Banker`（`26db08ef`，2025-01-09，`4,692,304` 字节）与 `Hook`（`19b8bf21`，2025-01-09，`5,582,002` 字节）**：两份 2025-01 实样均采用 **`AndroidManifest.xml` 加密对抗**（静态解析触发 `File 'AndroidManifest.xml' is encrypted`）与多 DEX 结构（分别为 4 个与 5 个 DEX），并内嵌随机混淆命名的 HTML 资产（如 `26db08ef` 含 `assets/udosadqf/pwfuvjfc.html`、`assets/fuanrjfw.html` 等 4 份，`19b8bf21` 含 `assets/chigluntoujbobiwpeowurskopaeqpathmiphqin/...html` 等 5 份）；自签证书分别为 `META-INF/BOSNIANR.RSA`（`CN=Bosnianrainfall, C=BO`）与 `META-INF/FOOLISHS.RSA`（`CN=foolishsleeping, C=FO`）；真机运行期 `26db08ef` 首屏弹出仿冒 `Chrome Update` 接管默认短信应用的系统请求框。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Hook Version 3: The Banking Trojan With the Most Advanced Capabilities - Zimperium](https://zimperium.com/blog/hook-version-3-the-banking-trojan-with-the-most-advanced-capabilities)
  * [ERMAC Source Leak & HookBot Analysis - Censys](https://censys.com/blog/ermac-source-leak-hookbot)
* **真实下载样本**：
  * `Hook`（`com.jejisinepebuxo.cunenu` / `king`）：SHA-256 `0968f706d92da8fa371cf88aeb4ba60e44733035e3311c60f9d36addb1c9d5b3` | 本地归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hook_0968f706d92da8fa.apk`
  * `Hook`（`com.taramasdan.cm` / `Chrome`）：SHA-256 `e29def53e832ca9ca4d5a6c80d1c3c6d4f801c5f3f2ba50cc7f528fafee21b65` | 本地归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Hook_e29def53e832_e29def53e832ca9ca4d5a6c80d1c3c6d4f801c5f3f2ba50cc7f528fafee21b65.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hook_e29def53e832ca9c.apk`
  * `Hook-Banker`（2025-01-09 `Chrome Update` / `Bosnianrainfall`）：SHA-256 `26db08ef808409eb973a698d26ac83d99f46c8aa7fa35c96bf8140fd94cb2ca1` | 本地归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Hook-Banker_26db08ef8084_26db08ef808409eb973a698d26ac83d99f46c8aa7fa35c96bf8140fd94cb2ca1.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hook-Banker_26db08ef808409eb.apk`
  * `Hook`（2025-01-09 `04.apk` / `FOOLISHS.RSA`）：SHA-256 `19b8bf21956aed58b1ba425824afd0e2bbb77dc9688f930360da87035c94b735` | 本地归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Hook_19b8bf21956a_19b8bf21956aed58b1ba425824afd0e2bbb77dc9688f930360da87035c94b735.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hook_19b8bf21956aed58.apk`
* `Hook`（`com.weruzepufalo.mavimibe` / `BBVA4`）：SHA-256 `341c5b8d7fda09706c39fdb959897e9a983f25bb06cfa9b1a96fbfe54854086a` | 本地归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hook_341c5b8d7fda0970.apk`
* `Hook`（`com.xcytrjoux.cqhfynogu` / 2025-01 5-DEX 清单加密变体）：SHA-256 `9ba6ece1a921ccf5dd5a13e4fcbf4fa64601d3503a5995ea30f6826eff94afa1` | 本地归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Hook_9ba6ece1a921_9ba6ece1a921ccf5dd5a13e4fcbf4fa64601d3503a5995ea30f6826eff94afa1.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hook_9ba6ece1a921ccf5.apk`
