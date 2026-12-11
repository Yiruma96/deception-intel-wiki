# [事件] Group-IB首发披露Vwork武器化开源Shelter克隆器（2026-09）：Gigabud跨工作资料隔离银行App反风控链

* **攻击类型**：手机银行远控木马与 Android Work Profile 隔离反风控逃逸（开源工作资料克隆工具 `Shelter` 武器化改造 + 仿冒国家航司/税务/政务门户诱导侧载 + 无障碍/悬浮窗/设备管理器权限诱导 + 虚假银行登录与锁屏密码覆盖层窃密 + 跨工作资料克隆与黑屏静音自动转账 `ATS`）
* **活跃时间与地区**：`Gigabud` 自 2022 年起持续活跃；`Vwork` 首次发现于 **2025 年 7 月**；2026 年 2 月–7 月在印度尼西亚观测到集中爆发，本报告首发于 2026 年 9 月 9 日 · 东南亚、南亚、中东、非洲与拉丁美洲（已在印度尼西亚确认完整感染链落地；兼容 Vwork 的 Gigabud 样本瞄准巴西、哥伦比亚、埃及、印度尼西亚、老挝、墨西哥、摩洛哥、菲律宾、泰国、土耳其及一个海湾合作委员会成员国） · 仅印度尼西亚一国在 **2026 年 2 月至 7 月**期间观测到约 **1,469 台**受感染设备及 **1,281 个**潜在泄露登录凭据，估算经济损失约 **960,939 美元（USD $960,939）**
* **涉事软件与样本**：
  * **威胁团伙**：GoldFactory（中文背景网络犯罪团伙）
  * **恶意家族与插件**：`Gigabud`（Android 远程访问银行木马）、`Vwork`（武器化分叉自开源应用 `Shelter` 的工作资料克隆插件，包名 `net.yy.vwork`，无独立 C2，受 Gigabud 跨应用 API 驱动）、被克隆的篡改版银行应用（Modified Banking Application）
  * **伪装诱饵类型**：各国国家航空公司（national airlines）、税务机关（tax authorities，团伙历史行动亦曾仿冒泰国 Digital Pension、印尼 Coretax 等）或政府政务服务门户应用
  * **高危权限与系统机制**：`AccessibilityService`（无障碍服务）、`SYSTEM_ALERT_WINDOW`（悬浮窗/draw over other apps）、电池优化豁免（battery saving exemption）、`QUERY_ALL_PACKAGES` 与 Manifest `<queries>` 声明 `net.yy.vwork`、设备管理器权限（Device Administrator）、Android Work Profile（`managed profile` 工作资料创建与跨资料克隆）、`dpt-shell` 加壳保护
  * **通信协议与端口**：HTTPS（端口 `9000`，C2 载荷采用 AES-ECB 对称加密）、WebSocket（端口 `8888`，视频流传输）、RTMP（视频推流）
  * **SHA-256 哈希**：
    * **Gigabud**：
      * `b769721621aed0418b193e4a00e51bc772c8383a4149d23a5425b13475e2d501`
      * `ae6f6eeba2bd4cc948d24610d9447986e52f913f4b5ff960ddea26075ff621ae`
      * `4fff28eecc0ab6303e4948df77671009dda5b93ed3d1cead527b02d1317426bc`
      * `112fefc9348fa4acbb82d54d9688c96dd5671bcb2e6288c1f7f384baa8d2fdcf`
      * `9ca27df7938f12794bab0847434482955ca9adea714a34afd315c7a7be522611`
      * `1f5d99864564c088a3260e54ad1728a3eadc0b509386cae200993b33673b343c`
      * `0710ca983741bf6a95db1b6960c1985e45b10f276e5b26f4fae3157db283d1f3`
    * **Vwork**：
      * `66499653c0fff78d81db5dc319b9aaa0288dc5d76f555a5eba73660c0ee810eb`
    * **Modified Banking Application（篡改银行应用）**：
      * `61274cf9f49e04e559b267d18617d352c48ba3b1f453773ee9f30e5a4e25dbbc`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触、区域化仿冒与侧载投递（Delivery）

* **行为序列与强迫交互**：
  1. GoldFactory 根据不同目标国家与地区定制社会工程诱饵，通过钓鱼网站、即时通讯软件（direct messenger apps，如 WhatsApp 等）以及社交媒体帖文与受害者接触（结合短信钓鱼 smishing 与语音诱骗 vishing）。
  2. 攻击者将包含 `Gigabud` 木马的恶意 APK 伪装成目标国家的航空公司应用、税务机关应用或政府政务门户服务（例如泰国 Digital Pension、印尼 Coretax 等公共数字服务），诱导受害者绕过官方应用商店直接下载并侧载安装。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 冒充国家航空公司、税务机关或政府政务服务，通过钓鱼页面、即时通讯消息与社媒引流，催促受害者点击外部链接在官方商店之外侧载安装伪装的 `Gigabud` 客户端。

![阶段 1 实景（报告原图）：Group-IB 披露的 GoldFactory 威胁团伙工具集与作案手法总览](../../../../assets/report_screenshots/p1_perm/www-group-ib-com-fc2d646647_fd257f93.png)

#### 阶段 2：端内高危权限请求与设备清单回传（Permission Request & Check-in）

* **行为序列与强迫交互**：
  1. 伪装应用首次启动时，立刻向受害者连续请求三项关键权限：Android **无障碍服务权限（Accessibility access）**、**在其他应用上层显示/悬浮窗权限（draw over other apps）**以及**电池优化豁免（exemption from battery saving）**，此外同时伴随设备管理器权限请求以维持控制与持久化。
  2. 一旦受害者授予无障碍权限，远控操作员即获得对受感染设备的实质性实时读屏、点击与输入控制权。
  3. `Gigabud` 随即收集并向操作员服务器回传手机上全部已安装应用列表，据此精准指纹识别受害者使用的特定银行应用目标（避免无差别撒网），并在个人资料空间（Personal Profile）建立长连接等待进一步指令。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（报告原图）：Group-IB 还原的 Gigabud 与 Vwork 六步欺诈攻击链路图](../../../../assets/report_screenshots/p1_perm/www-group-ib-com-fc2d646647_77f11a68.png)

#### 阶段 3：双层覆盖与击键窃密（Credential Theft）

* **行为序列与强迫交互**：
  1. 当受害者在设备个人空间打开正版银行 App 时，`Gigabud` 立即在真实应用界面上方弹出一层高仿的虚假登录页面（App Overlay），直接截获受害者输入的网银账号与登录密码。
  2. 与此同时，另一层独立的透明/不可见覆盖层（invisible overlay）配合无障碍输入监听与原生锁屏捕获逻辑，专门窃取受害者的手机锁屏密码（PIN/图案）。
  3. 此时 `Gigabud` 仅潜伏在个人资料侧完成凭据搜集与设备摸排，刻意不在个人空间直接发起未授权转账——即便银行应用安全 SDK 在个人资料内检出恶意特征并发出告警，也因尚无实际资金损失关联而容易被风控系统忽略或暂缓阻断。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：数分钟内追加部署 `Vwork` 并 API 驱动跨工作资料克隆（App Cloning）

* **行为序列与强迫交互**：
  1. Group-IB Fraud Protection 遥测证实，在初始感染 `Gigabud` 后的短短数分钟内，操作员下发指令通过 `Gigabud` 安装武器化开源克隆工具 `Vwork`（分叉自开源应用 `Shelter`）。
  2. 与原始 `Shelter` 需要多步人工向导界面确认不同，`Vwork` 将用户引导界面压缩为单一中文提示屏，且安装完成后从桌面启动器隐藏自身图标（仅在文件管理器中作为 Document Provider 留存痕迹），并将内部设置权限完全交由外部应用控制。
  3. `Gigabud` 随后下发 `initVwa`、`cloneApp` 等新 C2 指令，通过暴露的跨进程 API 驱动 `Vwork` 自动配置新建一个隐藏隔离的 Android Work Profile（“虚拟空间”），并将目标银行 App（实测确认病例中曾直接投放并克隆一款仿冒印尼真实银行的篡改版银行应用）克隆进该工作资料中。
  4. `Vwork` 在新建工作资料中放行侧载并限制该工作资料内部的无障碍服务状态，同时利用 Android 跨 Profile 隔离机制，使个人空间触发的银行 SDK 恶意软件告警与新建工作资料侧看似“干净的新设备环境”彻底割裂。
* **真实诱骗原话 / 界面文案**：

> **【Vwork 简化初始化中文界面（报告原文所附英文译文）】**
> * `"Welcome to Vwork. Tap 'Activate now' and it will guide you through setting up the work profile."`（“欢迎使用 Vwork。点击‘立即激活’将引导您完成工作资料设置。”——报告指出 `Vwork` 实际界面为中文，且将原版 `Shelter` 的“工作资料”表述全面替换为“虚拟空间”）。

![阶段 4 实景（报告原图）：Group-IB 披露的 Vwork 恶意软件画像与 MITRE ATT&CK 技术映射](../../../../assets/report_screenshots/p1_perm/www-group-ib-com-fc2d646647_f867b4ff.png)

#### 阶段 5：跨隔离区黑屏静音自动化盗刷与反风控收割（Fraud & Cash-out）

* **行为序列与强迫交互**：
  1. 借助全屏实时投屏（RTMP / WebSocket）与无障碍自动化操作（ATS），操作员直接在受害者本机新建的工作资料克隆银行 App 中发起转账交易。
  2. 执行自动转账期间，`Gigabud` 在屏幕最上层覆盖黑屏遮罩（black screen overlay）并静音设备音频，掩盖正在进行的后台界面点击与资金划转。
  3. 在银行服务端视角下，该笔交易源自一个独立的隔离工作资料空间（表现为类似全新设备环境的交易上下文），由于该工作资料内并无个人资料侧的恶意感染信号，从而绕过传统设备风控关联并完成未授权资金变现。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

1. **`Vwork` 对开源 `Shelter` 的五大武器化改造**：
   * 移除 `Shelter` 原有的跨资料 Intent 签名校验，允许任意第三方应用（即 `Gigabud`）直接向 `Vwork` 发送交互指令；
   * 篡改 `Shelter` 的跨资料文件交换机制，使 `Vwork` 可为同一 Profile 内的任意应用提供文件读写能力；
   * 在初始化后的 Work Profile 内强制允许侧载安装（sideloading allowed）并限制/隔离工作资料内的无障碍服务暴露；
   * 新增两个导出组件（exported components），暴露 4 项核心远控动作：启动 Work Profile 配置（provision）、克隆应用、枚举已克隆应用、启动任意应用；
   * 为 `Vwork` 的克隆功能增设外部服务器鉴权流程：必须由第三方应用（`Gigabud`）向其传入服务器地址、鉴权 Token 以及目标银行包名后方可执行克隆；
   * 架构层面保留针对多款手机厂商的 OEM 适配分支并修复部分上游崩溃，同时全量汉化精简 UI、隐藏桌面启动器图标并采用 `dpt-shell` 加壳保护。
2. **`Gigabud` 与 `Vwork` 的 Manifest 与 C2 联动协议**：
   * `Gigabud` 样本在 `AndroidManifest.xml` 的 `<queries>` 标签中显式声明目标包名 `net.yy.vwork`，并同时保留 `QUERY_ALL_PACKAGES` 权限；
   * `Gigabud` 原有的 `openAPPList` 指令及应用清单收集分支新增对 `Vwork` 的识别逻辑，C2 报文中使用 `vwa-` 前缀标识工作资料内的包名（如 `vwa-com.example.application`）；
   * 新增三条专用于驱动 `Vwork` 的 C2 指令：`initVwa`、`cloneApp`、`uploadCloneApps`，其中 `cloneApp` 所需鉴权 Token 由 `Gigabud` 从数据回传/外泄服务器预先获取；
   * 样本内部开发日志及网络基础设施指标与 `Gigabud` 高度重叠，且包含中文开发者日志；通信层使用 AES-ECB 加密载荷后封装进非标端口 HTTPS（`9000`）与 WebSocket（`8888`），并辅以 `WorkManager` API 与前台服务维持重启后持久化。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Vwork: Weaponized Open-source Software as an Addon for Gigabud - Group-IB](https://www.group-ib.com/blog/vwork-app-cloning-gigabud-goldfactory)
* [Android malware creates a hidden copy of your banking app - Malwarebytes](https://www.malwarebytes.com/blog/mobile/2026/09/android-malware-creates-a-hidden-copy-of-your-banking-app)
* [Gigabud Uses Android App Cloning to Evade Fraud Detection - Infosecurity Magazine](https://www.infosecurity-magazine.com/news/gigabud-android-app-cloning-fraud)
