# [事件] ArcticRAT启用VlockPJO全局VPN会话接管流量并结合NsdManager自动扫描无线调试端口案

* **攻击类型**：高危权限诱导（Android `VpnService` 全局黑洞流量拦截 + WebView 仿冒安装诱骗 + `NsdManager` 无线 ADB 自动扫描配对提权 + 无障碍与覆屏接管）
* **活跃时间与地区**：2026-01 至 2026-11 持续活跃并演进（2026-07 起进入集成 AI 的第一阶段转折点；Zimperium zLabs 于 2026-11 披露） · 全球多语言地区（配置块按受害者语言本地化攻击；分析的 17 个核心 C2 IP 中三分之二位于中国香港，20% 位于德国，其余分布于多国） · 定量指标：共捕获 **78 个唯一恶意样本**（含 **42 个独立投放器 Dropper** 与 **36 个二阶段载荷 Payload**）、**21 个 C2 IP 地址**（网络层深度分析 17 个）、**129 条控制指令**，版本覆盖 `v6.3` 至 `v6.5.2`，初期定向瞄准 **11 款加密货币钱包应用**
* **涉事软件与样本**：恶意家族 `ArcticRAT`；代表性包名 `net.iceflow.arcticlink`、`net.frostlink.iceforge`；伪装品牌与诱饵包括高仿 Google Play 页面（伪装 `Amazon Shopping` / `Amazon Mobile LLC`）、通用文件管理器、TikTok 及多款热门加密货币应用，并利用 AWS S3 存储桶直链分发；核心涉权组件：`VpnService`（会话名 `VlockPJO`，注入双栈默认路由 `0.0.0.0/0` 与 `::/0`）、`NsdManager`（发现 `_adb-tls-pairing._tcp`）、`AccessibilityService`（无障碍服务）、`MediaProjection` / `VirtualDisplay`；多端口 C2 通道：`9999`（`mainport`）、`8888`（HVNC）、`5058`（`scren_redrport`）、`5055`（`sc_cast_serverPort`）、`5000`（麦克风音频流）；外联 AI 接口 `https://api.x.ai/v1/chat/completions`（模型 `grok-4.20-0309-non-reasoning`）；IOC 与指令仓库 `github.com/Zimperium/IOC/tree/master/2026-11-ArticRAT`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（恶意广告/短信钓鱼与高仿 Google Play 页面投递）

* **行为序列与强迫交互**：
  1. 攻击者通过恶意广告（malvertising）、短信钓鱼（smishing）及第三方论坛扩散恶意落地页链接，同时利用 Amazon Web Services（AWS）存储桶直接托管并分发安装包。
  2. 受害者跳转至高仿 Google Play 商店页面（如伪装 `Amazon Shopping` 商店详情页，展示 `4.4 ★`、`4.59M reviews`、`1B+ Downloads` 统计数据及 2026 年 4 月的伪造用户评价），诱导受害者点击绿色 `Install` 按钮侧载下载 `ArcticRAT` 投放器（Dropper）。
  3. 2026 年 1 月至 8 月期间，在野捕获的哈希样本量在 2026 年 6 月达到单月 22 个的高峰，并于 2026 年 7 月起转向集成大模型解析能力的新波次。
* **真实诱骗原话 / 界面文案**：

> **【高仿 Google Play 应用商店钓鱼页面文案】**
> * `"Amazon Shopping"`（"Amazon 购物"）
> * `"Amazon Mobile LLC"`（伪造官方开发者名）
> * `"4.4 ★ · 4.59M reviews · 1B+ Downloads"` / `"Install"`（"4.4 星 · 459 万条评价 · 10 亿+次下载" / "安装"）

![阶段 1 实景（报告原图）：2026年1月至8月ArcticRAT月度在野哈希样本数量趋势及2026-07进入Phase 1转折点](../../../../assets/report_screenshots/p1_perm/zimperium-com-e075a9c532_37311781.png)

![阶段 1 实景（报告原图）：高仿Google Play商店分发ArcticRAT投放器的Amazon Shopping钓鱼落地页](../../../../assets/report_screenshots/p1_perm/zimperium-com-e075a9c532_a4464815.png)

#### 阶段 2：端内诱导开启 `VlockPJO` 全局 VPN 隧道与静默释放二阶段载荷

* **行为序列与强迫交互**：
  1. 受害者安装并启动 `ArcticRAT` 投放器（如伪装成亚马逊应用的 Dropper）后，应用通过内嵌 `WebView` 渲染伪造的安装引导界面，诱导用户批准系统级 VPN 网络连接请求。
  2. 一旦用户放行，投放器立即调用 `VpnService.Builder` 创建名为 `VlockPJO` 的本地虚拟网卡会话，同时注入 IPv4 全网段默认路由 `0.0.0.0/0`（地址 `10.0.0.2/24`）与 IPv6 全网段默认路由 `::/0`（地址 `fd00:1:1:1::1/64`），形成全局网络黑洞，在载荷释放阶段彻底阻断 Google Play Protect 的安全遥测上报。
  3. 在建立网络隔离环境后，投放器从应用内部 `assets` 目录解密核心二阶段载荷（Payload），调用 Android 原生会话安装器（Session Installer）执行二阶段安装；二阶段载荷安装完成并接管后，投放器随即终止 `VlockPJO` VPN 会话以恢复设备正常联网与 C2 回连。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 投放器通过 WebView 向受害者渲染仿冒亚马逊应用更新/组件安装的引导界面（报告 Fig.3 所示），以此掩护系统弹出建立 `VlockPJO` VPN 连接的授权框及后续二阶段载荷安装过程。

#### 阶段 3：诱导开启无线调试与 `NsdManager` 自动扫描配对提权

* **行为序列与强迫交互**：
  1. 二阶段载荷启动后，首先诱导用户授予 Android `AccessibilityService`（无障碍服务）权限，并通过 `mainport`（`9999`）向 C2 回传包含电池电量、屏幕状态（`SCREEN_OFF` / `UNLOCKED`）、Wi-Fi 连接及当前壁纸的 `DEVINFO` JSON 设备画像，用于规避沙箱检测。
  2. 为夺取系统级 Shell 特权（无需物理 USB 连接），攻击者进一步诱导用户在「开发者选项」中开启 Android 11+ 原生「无线调试（Wireless Debugging）」并进入配对码界面。
  3. 一旦设备开启无线调试配对广播，C2 立即下发 `adb_search_pair` 指令：恶意代码调用 Android 原生 `NsdManager`（网络服务发现接口）在局域网/本机回环执行多播 DNS（mDNS）扫描，专门检索 `_adb-tls-pairing._tcp` 服务实例，自动解析出设备原始 IP 地址与系统随机分配的动态无线 ADB 配对端口并回传至 C2。
  4. 攻击者通过 C2 控制面板将 6 位无线配对码（由受害者界面获取或社工/无障碍截获）连同下发的 `con_adb_systeam` 指令传回端侧，恶意代码据此与本机动态端口完成 TLS 认证握手，建立高特权本机 ADB Shell 会话，随后触发 `stop_adb_manager`（调用 `disconnect_adb_pair`）清理内存中的配对协程痕迹。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：特权巩固、锁屏接管与自动化窃密收割

* **行为序列与强迫交互**：
  1. **特权持久化与锁屏篡改**：依托已建立的 ADB 特权 Shell，攻击者可通过 `enable_accessibility_services` 静默强制开启自身无障碍权限（亦可通过 `disable_accessibility_services` 关闭），执行 `get_adb_app_info`（解析 `dumpsys lock_settings | grep 'CredentialType:'`）探查设备锁屏类型与安全状态；结合 `<Phsing>` 伪造锁屏覆盖层（可动态下发 `Phsing:PATTERN:[Main_Title]:[Bottom_Title]:[Max_Attempts]` 本地化文案并缓存至 `/storage/emulated/0/config/phis_info/phish_logs.txt`）窃取 PIN 码、图案或密码后，通过 `verify_credential` 执行 `locksettings verify --old "[credential]"` 进行系统级数学校验，再调用 `adb_clear_lock` 彻底剥离锁屏保护或 `adb_set_password`/`adb_set_pin`/`adb_set_pattern` 篡改新密码将受害者反锁门外。
  2. **黑屏掩护与 HVNC 实时控屏**：攻击者调用 `adb_black_sc`（`black_screen`）或无障碍绘制不可关闭的 `"Screen is locked"` 全黑覆盖层并将屏幕亮度调至 0（操作完成后由 `adb_black_hiden` 恢复），同时通过端口 `8888`（`<screen_runrun>` + `<START_CAPTURE>` 借助 `MediaProjection` 与 `VirtualDisplay` 持续回传 JPEG 帧）、端口 `5055`（`<Screen_Cast>`）、端口 `5058`（`<Str_Red_Ser>`）及端口 `5000`（麦克风实时音频）实现完全隐藏的远程交互、防卸载（强制触发 `BACK` 按键）与银行/加密钱包转账操作。
  3. **端侧分类缓存与 AI 自动提纯外传**：无障碍键盘记录、点击序列与自动截图分别按日缓存至 `/storage/emulated/0/config/System/`、`/config/Click_data/` 与 `/config/screenshot/`；自 2026-07 起启用 `<xAI_API>` 指令调用 `https://api.x.ai/v1/chat/completions`（`grok-4.20-0309-non-reasoning`），自动筛选设备内银行/加密/交易应用并从窃取的短信中剔除营销噪声、提取一次性验证码（OTP）、余额变动、转账通知及资产状况评估，生成 JSON 存入 `/storage/emulated/0/config/AI_DATA/` 后由 `<Get_AI_ANA_Data>` 回传 C2；另支持 `<Attack_run>`/`<Attack_costom>` 假勒索锁屏施压、`<apk_remove>`/`<DELETE>` 痕迹销毁以及 `call_snd`（外呼与 USSD 执行）与 `SmsManager` 静默发信。
* **真实诱骗原话 / 界面文案**：

> **【全黑遮罩界面文案】**
> * `"Screen is locked"`（"屏幕已锁定"——全黑不可关闭覆盖层，掩护后台 HVNC 转账与提权操作）
>
> **【动态伪造锁屏模板字段（`<Phsing>` 模块）】**
> * 默认占位字符串 `"test"`；运行时由 C2 指令 `Phsing:PATTERN:[Main_Title]:[Bottom_Title]:[Max_Attempts]` 动态覆写 `txtLockTitlePattern` 与 `txtLockSubtitlePattern` 控件文本，按受害者地区语言实时生成诱导重输锁屏凭证的话术。

---


![阶段 2 实景（报告原图）：仿冒 Amazon 投放器依次请求 VPN 连接、允许安装未知应用并在假商店更新页诱导安装二阶段载荷 Files](../../../../assets/report_screenshots/p1_perm/zimperium-com-e075a9c532_642b5bac.png)

### 真实样本静态逆向与代码对抗特征

1. **`VlockPJO` 双栈全路由 VPN 流量黑洞代码**（投放器用于在释放载荷期间拦截 Google Play Protect 遥测）：
```java
ParcelFileDescriptor parcelFileDescriptor0 = new VpnService.Builder(this)
    .setSession("VlockPJO")
    .addAddress("10.0.0.2", 24)
    .addRoute("0.0.0.0", 0)
    .addAddress("fd00:1:1:1::1", 64)
    .addRoute("::", 0)
    .establish();
```

2. **无线 ADB `NsdManager` 发现与特权 Shell 控制指令集**（保留攻击者源码原始拼写）：
   * **配对与握手**：`adb_search_pair`（通过 `NsdManager` 扫描 `_adb-tls-pairing._tcp` 提取 IP 与随机配对端口）、`con_adb_systeam`（结合 6 位配对码完成本地 TLS 握手）、`stop_adb_manager`（调用 `disconnect_adb_pair` 销毁会话内存脚印）。
   * **权限与锁屏对抗**：
     * `get_adb_app_info`：在特权 Shell 执行 `dumpsys lock_settings | grep 'CredentialType:'`，返回锁屏类型、锁屏状态、ADB 与无障碍开启状态的 JSON。
     * `enable_accessibility_services` / `disable_accessibility_services`：通过 ADB Shell 静默启停自身无障碍服务。
     * `verify_credential`：执行 `locksettings verify --old "[credential]"` 校验窃取的 PIN/图案/密码。
     * `adb_clear_lock`：执行 `locksettings clear --old "[password]"` 清除系统锁屏保护。
     * `adb_set_password` / `adb_set_pin` / `adb_set_pattern`：执行 `locksettings set-[type] "[value]"` 重设密码锁定受害者设备。
     * `adb_black_sc` / `adb_black_hiden`：启停持久黑屏遮罩（`black_screen` / `adb_stop_black` 任务）。

3. **多端口 Socket 分离与本地隐蔽持久化机制**：
   * **分端口通道**：`mainport = 9999`（主控制与 `DEVINFO` 上报）、`8888`（HVNC 虚拟屏幕 JPEG 帧流，帧头格式 `[Header]|[Timestamp]|[JPEG Size in Bytes]|[Width]|[Height]`）、`5058`（`scren_redrport`，配合 `<Str_Red_Ser>`、`<layout_spped:661>`、`<STOP.cleanupSock>` 控制视图树重绘轮询）、`5055`（`sc_cast_serverPort`，实时投屏 `<Screen_Cast>`）、`5000`（麦克风实时录音流）。
   * **保活与持久化**：监听标准开机广播及华为、vivo、OPPO 厂商特定自启广播，并监听 `SCREEN_OFF` 与来信广播；使用透明/不可见通知运行前台服务（Foreground Service）防止系统查杀。
   * **本地暂存路径**：`/storage/emulated/0/config/System/`、`/storage/emulated/0/config/Click_data/`、`/storage/emulated/0/config/screenshot/`、`/storage/emulated/0/config/AI_DATA/`、`/storage/emulated/0/config/phis_info/phish_logs.txt`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Uncovering ArcticRAT: VlockPJO VpnService Tunnel and NsdManager Wireless ADB Pairing - Zimperium](https://zimperium.com/blog/arcticrat-ai-powered-android-rat)
* [AI安全专题周报（20261113） - 360 Netlab Blog](https://blog.netlab.360.com/aian-quan-zhuan-ti-zhou-bao-20261113)
* 报告内引原始分析及 IOC 源：[Zimperium - ArcticRAT: AI-Powered Android RAT](https://zimperium.com/blog/arcticrat-ai-powered-android-rat) · [Zimperium GitHub IOC (2026-11-ArticRAT)](https://github.com/Zimperium/IOC/tree/master/2026-11-ArticRAT)
