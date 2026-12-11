# [事件] Bazuka二十三模块欺诈框架截取实时主屏渲染静态伪装遮罩并自动配对无线ADB与反向代理案

* **攻击类型**：高危权限诱导 · 模块化安卓欺诈框架（极简权限释放器两阶段投递 + 实时主屏/锁屏截图静态伪装遮罩 + 无障碍自动配对无线 ADB + 23 个热加载 DEX 模块与 LLM 受害者管理面板）
* **活跃时间与地区**：2026 年 10 月下旬（ThreatFabric 移动威胁情报团队在调查 NFC 银行卡中继欺诈案件时首次捕获 Bazuka 样本）→ 2026 年 11 月 18 日（ThreatFabric 公开完整框架与后台面板分析）→ 2026 年 11 月 20 日（The Hacker News 跟进报道）。面向全球投放（自动化点选支持俄语、英语、中文与日语四语种界面元素匹配；C2 控制面板为俄英双语混杂）。
* **涉事软件与样本**：
  * **恶意家族**：Bazuka 全功能安卓欺诈框架（Dropper/Downloader + Core 核心编排器 + 23 个内存热加载 `.dex` 模块 + 集成 LLM 代理的 Web 控制面板）。
  * **伪装应用与包名**：成人版 TikTok 主题诱饵 `TikTok18-Dropper-tiktok18-premium-1793332000-daf6efe2.apk`（`com.tiktok.premium`），两阶段释放的 Stager 包名 `com.tiktok.premium.pro`；核心网络与加载器类命名空间 `com.support.assistant.network`（`DualWebSocketManager`、`WireSessionManager`、`ModuleLoader`），以及无障碍重绑定广播 `com.guidocool.cryptomanager.action.A11Y_REBIND`。面板构建器支持生成不含 `AccessibilityService` 声明的 `thin` 极简权限清单 APK 以图绕过 Google Play 审核，并通过联盟推广员（Traffers）以 IPTV、成人内容等落地页引流。
  * **C2 域名、IP 与端口**：Cloudflare 代理及证书硬编码域名 `c2ws.brokerok[.]org`、`c2data.brokerok[.]org`、`c2proxy.brokerok[.]org`、`c2api.brokerok[.]org`、`gargona[.]cash`；真实服务器 `170.168.61[.]117`（荷兰阿姆斯特丹 GTHost，端口 `8082` HTTP 面板、`8445` HTTPS 面板、`8443` Bot 控制通道、`8444` Bot 数据通道）与 `95.181.213[.]21`（俄罗斯莫斯科 ONE DASH VPS，已下线）。
  * **核心样本哈希（SHA-256）**：
    * Dropper / Downloader：`f046b50166c8229b49839eeebcc7fd14bf3f198e4ec1bfde8a5b271e1407dec5`、`4d572669d6000304a692874c1583021dfdb4f2f113ea487e470f7e4c486e503a`
    - Core 核心协调器：`3cb8711a51331123247476eef768c435d6286a21cd8ac5479a6276349632c82b`
    - 23 个按需热加载 DEX 模块：`call_forwarding.dex` (`c08a5f3df1693b03540db8c6c001b5e7f98ea6121ad4aca9c6904c798f4f4635`)、`clip_monitor.dex` (`84849921d229c4e6c1a43af86582bff7560e938e96ad8b01b0ff13dafe559757`)、`contacts.dex` (`ffc35c48d8a5cb1ee3e5bdc80e0df3e8509e8dd840edd0b9fb0ff5d5880834d0`)、`device_control.dex` (`3da80bbcf6c6e7ff117db4cdfe1422375ecf1db97b61574359f97a1da43566ae`)、`file_manager.dex` (`7361a1ad372367dfc11421385632586da4aaf164c41f67e0acb2ccdb7931e3c1`)、`input_recorder.dex` (`910911b7d1be3f67c926067e923ba86be6100366e52f0fe30484176353bf1701`)、`location.dex` (`38bf5b694512cf14620edc0af700c08e7570fa5a20b4c3c052c7fe8823b2ec5f`)、`media.dex` (`b97b3ca1fdce56ae41418b287ca0e97d93ea16ec7b9182bdde459bba8b09f661`)、`oem_power.dex` (`d0fc542db2602d3a881c825c4d58e5ae34db054496d64c9185a84dceab30a850`)、`optics.dex` (`5cf38406fbed48fe110bcf1e84314429e1f649a2539c00b78216a5808fb53aa0`)、`preflight.dex` (`de97f4864e94eb9fecd018d51c36fc0a2e0d3a67e9bb83ab0e5ac29ad101f292`)、`proxy.dex` (`b7987e06d515fa06751a014a034b680f5a2c185bf0eb1fcf76c29b8626527d53`)、`push.dex` (`2cc693857f47758e974c3ee928a4fe0fdba444b7efe5a284dcfc0d3b47429275`)、`screen_control.dex` (`4dcad3a1547c72d08ccb86dc393e14935c7f06ebe3ca63ba30e51b98ab4930e1`)、`self_adb.dex` (`1c29e14001edcfc548e1ae43572aa17f91ad89ce09a0e9028737077d7af97d30`)、`session_ui.dex` (`d0ba986440b06c4b587690acd3e594cc674c82408cd4f5c59c7f6675a2b4d9c0`)、`smsmessage.dex` (`0785f8ca820ccfb62be61ac4bd55fd5295a771cab9e4cd91fc4eb1e3c43af3db`)、`system_checker.dex` (`ac57a003ad4464ac357ae78e8e4eb24aae9d8442545129f82ad683efa1b2ad99`)、`tapread-nfc_module.dex` (`5be63e04a98988d8d15d12cdf2af8cd6b1b6b8681e511587bb1a22ebcb32583f`)、`toast.dex` (`ac34c61cb7368ba4409311a7492bf14316e1cee1f2984955005915d6ec7336f3`)、`twofa.dex` (`c181d5c6c098f9f4ac6b10e4b1d69a0278bb3e07f260d0013244113c8504f39a`)、`uninstall_shield.dex` (`adf9a4689e4c178a8c8fedef5e0bdf7be6ab443264125efabfadd8e1594bd471`)、`ussd.dex` (`8ee9d88db8874662c7743bb0f7d06e852c372b2bdb1846a12afb71a62b8f0a7b`)。
  * **高危权限与系统机制**：安装未知应用权限（`PackageManager` Session）、`AccessibilityService`（无障碍服务）、`MediaProjection`（屏幕采集）、悬浮窗覆盖层、Android 无线调试（Wireless Debugging）与本机 ADB TLS 配对。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：联盟推广构建极简权限释放器与分流诱装

* **行为序列与强迫交互**：
  1. Bazuka 运营者在控制面板内置 `Create trafer account` 与 `Payload Generator` 功能，支持生成声明极简清单权限（`MANIFEST: thin`，刻意不含无障碍服务声明）的 Dropper 与 `STAGER` 安装包，试图规避应用商店安全审查。
  2. 推广团伙（Traffers）在社交媒体广告或专用落地页投放伪装成人内容（如 `TikTok18-Dropper-tiktok18-premium`）或 IPTV 直播软件的诱饵，诱导急于观看承诺内容的受害者下载并安装第一阶段 APK。
  3. 实际观测到两条投递变体：其一是 Dropper 先向受害者索取「允许安装来自此来源的第三方应用」权限，随后通过 `PackageManager` 会话下载并安装独立第二阶段 APK（`com.tiktok.premium.pro`，代码内称 Stager）；其二是 Downloader 直接拉取核心协调器（Core）及当前战役所需首波模块（如 `tapread-nfc_module`）。
* **真实诱骗原话 / 界面文案**：

> **【控制面板配置与构建标识文案】**
> * 平台标语：`"BAZUKA Through Every Shield"`（直译：「Bazuka 穿透每一道防线」）
> * 构建面板项：`"LAB BUILD: STAGER"` / `"MANIFEST: thin"` / `"DROPPER FLAVOR: CAMPAIGN (DROPPER+STAGER+AGENT)"` / `"BUILD ALL (CAMPAIGN)"`
>
> **【原文转述话术（推广诱导与第三方安装授权）】**
> * 据 ThreatFabric 披露，推广团伙通过搭建专用落地页并以成人版 TikTok（TikTok18+）或 IPTV 等主题吸引受害者，促使其同意下载 APK；随后 Dropper 主动向受害者请求批准安装第三方来源应用的权限（asks the victim for permission to install applications from third-party sources），进而静默释放第二阶段 Stager。

![阶段 1 实景（报告原图）：Bazuka 控制面板内的推广员账号创建与流量统计界面，展示 `/dl/` 分发入口及受控资产面板](../../../../assets/report_screenshots/p1_perm/www-threatfabric-com-5aa16e0618_9fcf1985.png)

![阶段 1 实景（报告原图）：Bazuka Payload Generator 的 Quick Controls 构建界面，支持勾选 `MANIFEST: thin` 与 `CAMPAIGN (DROPPER+STAGER+AGENT)` 极简权限释放器](../../../../assets/report_screenshots/p1_perm/www-threatfabric-com-5aa16e0618_ed96ff1a.png)

#### 阶段 2：内存热加载核心、环境评级与覆盖诱导开启无障碍

* **行为序列与强迫交互**：
  1. Stager 从远程下载 Core 核心文件与初始 DEX 模块，不落地写入存储而是直接传入字节数组，调用 `dalvik.system.InMemoryDexClassLoader` 在内存中动态加载 `DualWebSocketManager`、`WireSessionManager` 与 `ModuleLoader`。
  2. Core 与 `preflight`、`system_checker` 模块首先采集 `Build` 类属性、传感器响应、调试器、电池状态及旧版安全软件列表，计算设备风险评级 `ThreatLevel`，随后经由 ChaCha20-Poly1305 加密的 Control（8443）与 Data（8444）双 WebSocket 通道回传至 C2；控制面板内的 LLM 代理可依据俄语预设指令评估目标价值并生成权限点选策略。
  3. Core 通过内置覆盖层诱导机制、发送 `android.settings.ACCESSIBILITY_SETTINGS`（flags 设为 `268435456`）意图跳转无障碍设置页，或借由广播 `com.guidocool.cryptomanager.action.A11Y_REBIND`、修改 `enabled_accessibility_services` 安全设置等方式诱导或强行激活无障碍服务。
  4. 一旦取得无障碍权限，Core 下载来自 C2 的设备机型配置文件（Device Profiles），依据俄语、英语、中文、日语四语种关键词搜索界面按钮，自动点选同意各类敏感权限弹窗，并通过无障碍自动关闭 Google Play 保护机制以防查杀。
* **真实诱骗原话 / 界面文案**：

> **【控制面板 LLM 运营商提示词原话】**
> * `"Спроси: почему тело оффлайн? / статус / integrity / score / grant-стратег"`（直译：「提问：为什么这台机器（黑话：身体/肉鸡）离线了？/ 状态 / 完整性 / 价值评分 / 权限获取策略师」）

#### 阶段 3：主屏截图静态假桌面遮罩致盲与无线 ADB 自动配对

* **行为序列与强迫交互**：
  1. 在后台执行权限篡改、应用操作或敏感交互前，木马会通过 `optics` 模块或核心截图逻辑**实时截取受害者当前真实手机主屏幕（Home Screen）或锁屏界面**，并按 C2 指令将其渲染为置顶且不可关闭的全屏静态图像覆盖层；受害者注视屏幕时以为手机画面正常停留在刚才的桌面或锁屏，完全察觉不到覆盖层下方正在快速跳转的系统设置页面。
  2. 在静态假桌面截图的视觉遮蔽下，Core 与 `self_adb` 模块利用无障碍服务自动打开「系统设置」→ 寻找并激活「开发者选项（Developer options）」→ 开启「无线调试（Wireless Debugging）」。
  3. 木马截获屏幕中弹出的 6 位无线调试配对 PIN 码，随即由内嵌的 `self_adb` 客户端在本机发起 TLS 加密握手连接本地 ADB 守护进程（`adbd`），从而借助 `device_control` 执行 ADB Shell 高特权命令、完成 `rebind_accessibility` 保活甚至为后续独立模块在宿主应用卸载后继续驻留创造条件。
  4. 与此同时，`oem_power` 模块自动打开各厂商定制的省电、后台运行与自启动设置页面放行白名单，最高优先级的 `uninstall_shield` 模块则拦截一切卸载或强行停止（Force-Stop）尝试。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体诱骗文字（核心致盲手段为受害者自身实时主屏/锁屏的静态截图覆层）。

#### 阶段 4：23 模块联动接管与资金/凭据收割

* **行为序列与强迫交互**：
  1. 攻击者通过 C2 控制通道按优先级队列下发指令，并由 `ModuleLoader` 经 `InMemoryDexClassLoader` 热加载其余 23 类子模块，借助核心 `HostBridge` 接口共享无障碍服务、网络、`MediaProjection` 录屏结果与存储权限：
     * **凭据与锁屏窃取**：`screen_control` 借无障碍捕获锁屏 PIN、文本密码与解锁图案；`input_recorder` 作为键盘记录器，在前台运行目标应用时使用正则表达式精准提取银行卡号、钱包地址与密码；`twofa` 与核心通知监听器截获 2FA 验证码与聊天通知；`smsmessage` 读取、监听、代发及删除短信验证码。
     * **钓鱼覆盖与伪造通知**：`session_ui` 投射高仿 HTML 钓鱼覆盖页；`optics` 实施远程控屏（HVNC 式交互）与屏幕流外传；`push` 与 `toast` 生成伪造本地通知或屏幕提示诱导二次上当。
     * **NFC 贴卡中继与资产洗劫**：`tapread-nfc_module` 监听并交互非接触式银行卡实现 NFC 盗刷中继；`clip_monitor` 劫持剪贴板将 BTC、ETH、TRC20 与 SOL 钱包地址悄然替换为攻击者地址；`proxy` 将受害者手机变为反向 TCP 代理出口；`ussd` 与 `call_forwarding` 执行运营商 USSD 指令并设置呼叫转移；`media` 与 `location` 偷拍照片、串流摄像头/麦克风并持续定位。
  2. 完成收割或感知风险时，Core 触发自毁机制清空本地存储与数据库，并调用 `setApplicationEnabledSetting(packageName, 3, 1)` 将自身彻底禁用隐藏。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **核心协调器与双通道加密通信**：
  * Stager 加载 Core 后通过反射/类加载依次初始化 `com.support.assistant.network.DualWebSocketManager.connect()`、`WireSessionManager.setOverrides("7e8f8f2be55855a86ee120382fa4cbdd851f958a06543da80fffa424b89555df", "14e263bd957d")` 与 `ModuleLoader.loadModule("nfc_module", <URL>)`。
  * Control（8443）与 Data（8444）两条 WebSocket 通道均采用 `ChaCha20-Poly1305` 算法加密帧数据，密钥定期轮转后暂存于 `SharedPreferences` 并作为遥测单独上报 C2。
  * 所有热加载 `.dex` 模块均经由 `InMemoryDexClassLoader` 从字节数组直接加载执行，不向文件系统写入 DEX 文件；Core 通过 `HostBridge` 向模块暴露无障碍、网络与 `MediaProjection` 能力，并由 `ModuleEventRelay` 统一汇总上行事件。
* **无障碍自动化与多路径重启机制**：
```text
1. Intent 拉起设置页：android.settings.ACCESSIBILITY_SETTINGS (flags = 268435456)
2. 修改系统安全配置：尝试写入 enabled_accessibility_services
3. 嵌入式 ADB 重绑：self_adb 模块下发 rebind_accessibility 指令
4. 释放器跨应用唤醒：发送广播 com.guidocool.cryptomanager.action.A11Y_REBIND
5. 自毁隐藏调用：setApplicationEnabledSetting(packageName, 3, 1)
```
* **前端未鉴权暴露特征**：ThreatFabric 在后端剖析中发现，Bazuka C2 控制面板前端 HTML/CSS/JS 资源完全未设置访问鉴权（仅后端受害者数据接口受身份认证保护），从而暴露了其 `Payload Generator`、`Create trafer account` 及内置 `AI BZK` 对话接口全貌。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Bazuka: The Fraud Framework That Can Do It All (23 Modules, ADB Bridging & LLM Panel) - ThreatFabric](https://www.threatfabric.com/blogs/bazuka-the-fraud-framework-that-can-do-it-all)
  * [Bazuka Android Malware Uses Fake Screen Overlays and Embedded ADB Client - The Hacker News](https://thehackernews.com/2026/11/bazuka-android-malware-uses-fake-screen.html)
* [Bazuka Android Fraud Framework: 23 Modules and the Defensive Decision - Brandefense](https://brandefense.io/security-news/bazuka-android-fraud-framework)
* [AI-Powered Android Malware: Inside Bazuka and ArcticRAT - Ismail Tasdelen](https://ismailtasdelen.medium.com/ai-powered-android-malware-inside-bazuka-and-arcticrat-a2260a6b2b8d)
