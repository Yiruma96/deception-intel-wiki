# [事件] Marcher与Exobot银行木马伪装Netflix及运动应用图文引导关停未知来源限制并索取设备管理员投射覆盖层案

* **攻击类型**：高危权限诱导 / 安卓银行木马与动态 WebView 覆盖层钓鱼（Banking Trojan / Device Admin & Overlay Attack）
* **活跃时间与地区**：2017 年 2 月（ThreatFabric 追溯此前 6 个月活动）至 2017 年 6 月（Zscaler 披露 Adobe Flash 变种新波次）；主要覆盖德国、法国、奥地利、英国、美国、澳大利亚、拉美、泰国及土耳其。单一追踪僵尸网络即感染 `11,049` 台终端（德国 `5,696` 台、法国 `2,198` 台，主体为 Android 6.0.1），单 C2 后端留存至少 `1,300` 张信用卡及配套网银账密与短信 TAN；生态内至少存在 `9` 个独立运营的僵尸网络；2017 年 6 月高混淆变种在 VirusTotal 初检率仅 `11/59`（低于 20%）。
* **涉事软件与样本**：
  * **恶意家族**：`Marcher`（又名 `Exobot`，自 2013 年起活跃）
  * **伪装诱饵与代表样本**：冒充 `Netflix BETA`、`Runtastic`、`WhatsApp` / `Whatsapp Security`、`YouPorn`、`Adobe Flash Player`（`Adobe_Flash_2016.apk`）、`Super Mario Run`、`Google Play Services`、`DHL Express Mobile`、`Postbank` 等（采用随机化包名如 `vyn.hhsdzgvoexobmkygffzwuewrbikzud`、`iyq.bmjhaqtqndshhxmrzeyxaaepaxxahy`、`zwhp.nbneaijecxwskcxtlkvmnqkryxgdgq`、`com.wood` 等，代表样本仅 `683 KB` 且无原生库）
  * **代表哈希**：`eb8f02fc30ec49e4af1560e54b53d1a7`（MD5）；`b087728f732ebb11c4a0f06e02c6f8748d621b776522e8c1ed3fb59a3af69729`（SHA-256，Netflix BETA）；`ec4d182b0743dbdedb989d4f4cb2d607034ee1364c30103b2415ea8b90df8775`（SHA-256，Runtastic）；`5a9e3d2c2ef29b76c628e70a91575dc4be3999b60f34cab35ee70867faaff4a0`（SHA-256，Whatsapp Security）；`39d79c177d95290be0c1d21f7bba153d3eddd7bb3b617a9e2ec823996330252f`（SHA-256，VT `11/59` 高混淆 Adobe Flash 样本）
  * **投放与 C2 基础设施**：广告联盟 `popcash.net` 导流至投放域（`hxxp://click-soft[.]ga/flash/`、`hxxp://rockstargamers[.]ru/flash`、`hxxp://optus-mms[.]net/flash`、`hxxp://luxapps[.]ru/flash`、`hxxp://apdate[.]tk/flash/`），连接 C2 节点（如 `hxxp://88[.]99[.]32[.]31`、`hxxp://adminhasdp2123[.]ru` 及 `flexdeonblake`、`angelkelly` 等 9 个僵尸网络多域名集群）
  * **高危权限**：Device Admin（`USES_POLICY_FORCE_LOCK` 强锁屏）、短信收发读写拦截（`RECEIVE_SMS` / `READ_SMS` / `WRITE_SMS` / `SEND_SMS`）、`CALL_PHONE`、`WRITE_SETTINGS`、`READ_CONTACTS`、`READ_PHONE_STATE`、`GET_TASKS`、`RECEIVE_BOOT_COMPLETED` 等

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：短信彩信与弹窗广告伪装热门应用并引导关闭未知来源限制

* **行为序列与强迫交互**：
  1. 攻击者经 SMS/MMS 钓鱼消息、色情站或 `popcash.net` 弹窗广告分发假冒 `Runtastic`、`WhatsApp`、`Netflix`、`YouPorn` 及 `Adobe Flash` 更新的落地页链接。
  2. 在 Flash 诱饵波次中，落地页提示玩家或手机用户 Flash Player 已过期并投递 `Adobe_Flash_2016.apk`，同时配合页面指引步骤引导受害者关闭系统安全限制、允许安装“未知来源”第三方应用。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 钓鱼短信、彩信与网页广告伪装为 `Runtastic`、`WhatsApp`、`Netflix` 等知名应用或色情软件；针对 Flash 诱饵页面则弹出提示宣称设备上的 Flash Player 已过期（"the device's Flash Player is out of date"），并分步引导用户放开“未知来源”安全开关完成侧载安装。

#### 阶段 2：安装启动循环强索设备管理员、短信授权并隐标驻留

* **行为序列与强迫交互**：
  1. 安装阶段申请修改系统设置、读取联系人、收发查看短信及直接拨打电话等高危权限组合；首次运行立即弹出设备管理员（Device Admin）授权请求，即使用户点击拒绝或强行杀掉进程也会反复重新弹出，直至用户妥协授权。
  2. 获权并完成初始化后，木马迅速从手机主菜单和桌面移除自身应用图标进入隐蔽驻留状态，并向 C2 回传设备 IMEI、手机号、IP、运营商、通讯录与已安装应用列表。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 启动期间持续以反复弹窗形式强迫用户授予设备管理员权限并请求 SMS/MMS 读写授权，借助系统安装器权限列表要求访问短信、联系人及通话功能。

![阶段 2 实景（报告原图）：伪装 Runtastic 的 Marcher/Exobot 样本安装权限请求界面](../../../../assets/report_screenshots/p1_perm/www-threatfabric-com-ab59184495_0a335b0c.png)

#### 阶段 3：基于 /proc 轮询与内置映射表监测前台金融应用启动

* **行为序列与强迫交互**：
  1. 为绕过 Android 6 对传统前台任务枚举的限制，木马集成 `AndroidProcesses` 库读取 `/proc` 目录中进程 OOM 分数，实时探测用户当前切入前台的包名（该技术后续在 Android 7 上失效）。
  2. 将前台包名与配置表（`main_prefs.xml` 或 2017 年 6 月变种内置的硬编码 JSON 映射表）比对，覆盖逾 110 款国际银行、支付、加密钱包（如 Chase、Wells Fargo、Citi、CommBank、ING、PayPal、Coinbase）及 Google Play / 社交软件，一旦命中主流杀毒软件则强制把设备退回主屏幕，阻断用户确认卸载操作。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的额外文字话术（前台监测与反查杀退回桌面在后台静默触发）。

#### 阶段 4：拉起动态远端 WebView 覆盖层窃取账密、信用卡与短信 OTP

* **行为序列与强迫交互**：
  1. 当目标金融应用或 Google Play 启动时，木马从 C2 动态拉取并加载对应高仿 HTML 登录或信用卡绑定覆盖层（WebView），锁定界面使受害者即便终止窗口并重开原应用也无法绕过，直至提交并验证银行账密、PIN、VBV 密码、出生日期或完整信用卡信息。
  2. 所获凭据本地落库并经 Ajax 提交 PHP 后端，同时木马截获并静默转发包含银行二次验证（TAN/OTP）在内的全部入站短信，且部分 C2 生态提供独立 SOCKS 代理模块以受害者本机 IP 绕过银行风控。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 覆盖层以几乎无法与真应用区分的银行登录页或 Google Play / 社交应用信用卡绑定页呈现，持续锁死目标应用入口直至受害者提交卡号、有效期、安全码及网银认证口令。

---

### 真实样本静态逆向与代码对抗特征

* **纯 Dalvik 轻量化与随机命名**：早期追踪样本仅 `683 KB`、不含原生库（`.so`），包名及内部 Activity/Service 全面随机化以规避静态包名黑名单；2017 年 6 月变种进一步强化代码混淆并采用独立 JSON 表动态映射目标包名与远端伪造页 URL。
* **跨版本前台探测与反卸载机制**：借助 `AndroidProcesses` 解析 `/proc` OOM 评分识别 Android 6 前台应用；内置 20 余款安全/清理软件清单，探测到相关包名运行即强制调用返回主屏幕动作，使安全软件的卸载确认界面无法获得用户点击；持有 Device Admin 后具备远程锁屏、静音及重设解锁密码能力。
* **模块化 C2 架构与生态运营**：支持后台控制端实时增删 Web 注入模板、切换后端 URL，并具备短信拦截转发、USSD 呼叫转移与远程锁屏指令，同时以按次付费插件形式向外提供基于受控端 IP 的 SOCKS 代理交易通道，规避银行设备绑定与 IP 地理风控。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Exobot (Marcher): Android Banking Trojan Requesting Device Admin and Dynamic Overlays - ThreatFabric](https://www.threatfabric.com/blogs/exobot_android_banking_trojan_on_the_rise)
  * [New Wave of Android Marcher Malware Posing as Flash & Popular Apps - Zscaler](https://www.zscaler.com/blogs/security-research/new-android-marcher-variant-posing-adobe-flash-player-update)
