# [事件] Manic 透明穿透键盘窃 PIN 加近场离线中继与 Android.Phantom 视觉点击木马

* **攻击类型**：复合型 Android 银行木马、间谍窃密与智能点击欺诈（`Manic`：透明键盘穿透层无感窃取 PIN + 无障碍 UI 键盘记录与 WebRTC 控屏 + 4 跳 Wi-Fi/蓝牙近场离线网状中继；`Android.Phantom`：商店合规应用后期更新投毒 + 破解流媒体侧载 + 隐藏 WebView 虚拟屏幕配 TensorFlowJS 视觉识别与 WebRTC 远控点击）
* **活跃时间与地区**：
  * **`Manic`**：攻击基础设施最早注册于 `2026 年 2 月`，`2026 年 3 月末至 4 月`完成开发与正式环境部署，`2026 年 5 月底`出现首批封装包装器与恶意植入程序，`2026 年 7 月`上线新版（`2026 年 8 月`由安全内参、ThreatFabric/eSecurity Planet 与 Kaspersky 陆续披露） · 重点针对 **乌克兰**，覆盖 **俄罗斯、奥地利、捷克、爱沙尼亚、法国、德国、立陶宛、荷兰、波兰、斯洛伐克、西班牙、英国** 金融与政务 App 及全球金融科技/加密货币服务 · 监控列表包含 **169** 个应用包名（ThreatFabric 未披露具体感染设备台数）
  * **`Android.Phantom`**：早期官方商店上架游戏干净，开发者于 `2025 年 9 月 28–29 日`与 `10 月 15–16 日`通过版本更新分批植入木马，Dr.Web 于 `2026 年 1 月 21 日`公开披露 · 经小米 `GetApps` 商店分发的 6 款涉事游戏合计超 **15.5 万**次下载；第三方修改版分发频道订阅量达 **87,653**（`Moddroid.com`）、**54,400**（`Spotify Pro`）、**15,057**（`Spotify Plus – Official`）、**6,297**（`Apkmody Chat`）及 Discord `Spotify X` 约 **24,000** 订阅者（活跃用户以西班牙语、法语、德语、波兰语、意大利语及默认英语为主；`Moddroid` 编辑推荐 20 款应用中 **16** 款含木马）
* **涉事软件与样本**：
  * **`Manic` 恶意家族与核心模块**：`Manic`（整合银行木马、间谍软件与远控能力；内部含 `pinPadOverlay` 透明键盘捕获层、`autoEnterPin` 锁屏自动解锁模块，恶意包名含华为与荣耀标识；目标涵盖 169 个银行/P2P/先买后付/跨境汇款/政务 eID/加密钱包交易所/2FA 验证器/商业及军事通讯软件/浏览器/邮件客户端包名；滥用无障碍服务、通知读取、短信读写、全部文件访问、悬浮窗、电池优化豁免及 `MediaProjection`）
  * **`Android.Phantom` 恶意家族与分发渠道**：`Android.Phantom.1.origin`、`Android.Phantom.2.origin`、`Android.Phantom.3`、`Android.Phantom.4.origin`、`Android.Phantom.5`、`Android.Phantom.5.origin`（IOC 归档：`https://github.com/DoctorWebLtd/malware-iocs/blob/master/Android.Phantom/README.adoc`）
  * **`Android.Phantom` 涉事商店应用（开发者 `SHENZHEN RUIREN NETWORK CO., LTD.`，小米 `GetApps`）**：`Creation Magic World`（超 3.2 万下载）、`Cute Pet House`（超 3.4 万下载）、`Amazing Unicorn Party`（超 1.3 万下载）、`Sakura Dream Academy`（超 4 千下载）、`Theft Auto Mafia`（超 6.1 万下载）、`Open World Gangsters`（超 1.1 万下载）
  * **`Android.Phantom` 涉事第三方修改应用与站点**：`Spotify Plus`、`Spotify Pro`、`Spotify X`、`YouTube`、`Deezer`、`Netflix` 修改版 APK；分发门户 `Apkmody`、`Moddroid`（共用 CDN `hxxps[:]//cdn[.]topmongo[.]com`）及同名 Telegram/Discord 频道
  * **`Android.Phantom` C2 与模型托管域名**：`hxxps[:]//dllpgd[.]click`（主控与 WebRTC 信令/模式调度）、`hxxps[:]//playstations[.]click`（点击欺诈任务下发）、`hxxps[:]//app-download[.]cn-wlcb[.]ufileos[.]com`（TensorFlowJS 模型下载源）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：商店外侧载封装与商店内合规更新投毒（双源入口）

* **行为序列与强迫交互**：
  1. **案例一（`Manic` 商店外侧载链）**：Google 向媒体确认未在 Google Play 商店发现 `Manic` 传播踪迹。攻击者主要通过盗版软件站点、诈骗网页、即时通讯工具与电子邮件中的下载链接分发恶意包装壳（wrapper APK）及植入程序（implant）。2026 年 7 月更新的变种进一步从系统启动器中抹除自身图标，仅依靠 wrapper 封装器或深度链接（deep link）唤醒。
  2. **案例二（`Android.Phantom` 商店更新投毒 + 破解流媒体引流）**：
     * **官方渠道后期投毒**：开发者 `SHENZHEN RUIREN NETWORK CO., LTD.` 先在小米 `GetApps` 上架 6 款完全不含恶意代码的休闲游戏积累超过 15.5 万下载，随后于 2025 年 9 月 28–29 日推送包含 `Android.Phantom.2.origin` 的更新，并于 10 月 15–16 日再次更新植入释放器 `Android.Phantom.5`。
     * **第三方破解渠道引流**：攻击者同时在 `Apkmody`、`Moddroid` 门户、Telegram 频道及 `Spotify X` Discord 服务器投放宣称解锁付费会员功能的修改版 `Spotify`、`YouTube`、`Deezer`、`Netflix` APK（如当 `Spotify` 失效时，Discord 管理员直接向访客推荐下载携带 `Android.Phantom.1.origin` 私有加壳载荷的 `Deezer` 安装包）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段对话或弹窗逐字原话（`Manic` 以盗版/诈骗站及消息链接分发，部分包名带华为/荣耀标识；`Android.Phantom` 借助 `Spotify Pro`、`Spotify Plus`、`Spotify X` 等解锁版音乐流媒体及 Moddroid "Editor's Choice" 栏目吸引下载）。

#### 阶段 2：动态加载隐身与无障碍、通知读取连环索权

* **行为序列与强迫交互**：
  1. **`Manic` 权控与持久化建立**：2026 年 7 月版 `Manic` 加入反分析检测与内存内 DEX 加载机制以规避静态查杀；安装后通过无障碍服务与权限引导逻辑（指令 `get_more_rights`）申请无障碍服务（`Accessibility`）、通知读取（`NotificationListener`）、短信与通话记录读取、全部文件访问、悬浮窗、电池优化豁免及 `MediaProjection` 权限，并可调用 `disable_gp` 尝试通过 UI 自动化关闭 Google Play Protect。驻留依赖后台工作组件、闹钟任务、无障碍与通知监听服务，每 10–15 分钟触发一轮队列同步与指令执行。
  2. **`Android.Phantom` 多阶段模块拉取**：通过破解软件渠道落地的 `Android.Phantom.1.origin` 在接收 `hxxps[:]//dllpgd[.]click` 指令后，继续下载 `Android.Phantom.2.origin`、`Android.Phantom.5`（释放 `Android.Phantom.4.origin` 与 Android 原本未内置的 WebRTC Java API 库）及间谍模块 `Android.Phantom.5.origin`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：透明穿透层无感窃取 PIN（`Manic`）× 虚拟屏幕视觉识别点击（`Android.Phantom`）

* **行为序列与强迫交互**：
  1. **`Manic` 无假界面透明穿透窃密（`pinPadOverlay` & `autoEnterPin`）**：
     * 摒弃容易暴露异常的假银行登录页——当监控到 169 个目标包名中的银行或加密货币应用弹出真实数字密码键盘时，Manic 仅在数字按键上方覆盖一层**完全透明的触控捕获层**，记录点击坐标与对应控件文本，随后短暂关闭触控拦截并通过无障碍服务将同一次点击事件原样透传（replay）给底层真实应用，使正版业务界面正常响应。
     * 无障碍 UI 键盘记录器自动对输入内容分类：锁屏 PIN/图案、4–6 位短信验证码、钱包助记词、密码、邮箱账号、长文本消息，同时标注来源包名、时间戳、手动或自动填充（Autofill）方式及目标列表命中状态；同时截获短信与通知推送中的 2FA 验证码。
     * 利用 `autoEnterPin` 模块在系统锁屏界面自动回放已窃取的 PIN 或图案密码，从而完整解锁手机；操作员还可通过 WebRTC 实时会话观看屏幕并配合黑屏或虚假系统更新弹窗（black screen or fake a system update）掩盖远控操作。
  2. **`Android.Phantom` 双模式后台自动化劫持**：
     * **`phantom` 模式**：接获 `hxxps[:]//playstations[.]click` 下发的点击欺诈目标站任务后，通过隐藏 `WebView` 加载页面并拉取 `"phantom"` JS 脚本及来自 `hxxps[:]//app-download[.]cn-wlcb[.]ufileos[.]com` 的 `TensorFlowJS` 机器学习模型；对特定广告或网页控件，木马将内容渲染至虚拟屏幕（virtual screen）并截图，再由端侧 `TensorFlowJS` 识别控件并自动点击。
     * **`signalling` 模式**：由 `hxxps[:]//dllpgd[.]click` 担任 WebRTC 信令枢纽，将虚拟屏幕上加载的网页视频流秘密回传给攻击者，供远端直接点击、滚动以及向表单输入或粘贴文本。
* **真实诱骗原话 / 界面文案**：原文未披露假更新弹窗或控制页面的具体逐字文字。

![阶段 3 实景（报告原图）：Kaspersky 披露 Manic 在真实银行数字键盘上方叠加透明捕获层（Transparent Capture Layer）并通过无障碍服务将点击透传（Replayed Tap）至底层应用示意](../../../../assets/report_screenshots/p1_perm/www-kaspersky-com-02ffd0100f_3795e5f5.png)

#### 阶段 4：近场 4 跳离线网状中继外传（`Manic`）× 间谍外泄与流量劫持（`Android.Phantom`）

* **行为序列与强迫交互**：
  1. **`Manic` 断网对抗与存储转发中继（Device-to-Device Relay）**：
     * 所有窃取的文件、键盘日志、验证码与指令执行结果均经 `AES-GCM` 加密并存入本地队列。
     * 当受害者察觉异常断开手机 Wi-Fi 与蜂窝移动网络、或终端无法直连 C2 时，`Manic` 自动扫描无线通信范围内的其他已感染手机，优先建立 **Wi-Fi Direct** 对等连接，并结合 **Bluetooth RFCOMM** 与 **BLE GATT** 探测邻近感染设备是否具备互联网连接。
     * 加密载荷经由多跳（默认最多 **4 跳**）存储转发接力传递给联网的中毒设备，再由该邻居设备代为回传至攻击者 C2；若附近暂无可用节点，则保留在本地队列持续重试。
  2. **`Android.Phantom` 多重危害收割**：除点击欺诈消耗电量与流量外，`Android.Phantom.5.origin` 窃取设备手机号、地理位置与已安装应用清单外传；受控终端还可被征用参与 DDoS 攻击、开展在线欺诈或发送垃圾信息。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **`Manic` 核心模块与 23 项 C2 指令集**：
  * **核心模块与配置**：`pinPadOverlay`（透明数字键盘捕获与透传）、`autoEnterPin`（锁屏凭据自动输入）、动态拉取配置文件 `app_config.json`（每 10–15 分钟同步队列、状态与离线网状节点）。
  * **服务端下发指令清单**：涵盖实时屏幕/前摄 `remote_control`、日志与状态回传（`get_logs`、`location`、`screenshot`、`refresh`、`reload_config`、`default`）、隐私窃取（`export_sms`、`export_calls`、`export_contact`、`export_push`、`export_apps`、`export_file`）、主动操作与通信（`send_sms`、`ussd`、`send_push`、`send_file`、`delete_file`）、设备接管与防御破坏（`force_lock`、`geo`、`disable_gp`、`get_more_rights`）及已保留但移除实现逻辑的 `reset_password` 接口。
* **`Android.Phantom` 双运行模式与加载链**：
  * 早期第三方投放样本由私有加壳器保护 `Android.Phantom.1.origin`；核心载荷 `Android.Phantom.2.origin` 在代码中内置 `phantom`（隐藏 `WebView` + 虚拟屏幕截图 + `"phantom"` JS + `TensorFlowJS` 模型本地推理点击）与 `signalling`（WebRTC P2P 视频流外传与远端输入控制）两种模式，由 `dllpgd[.]click` 下发调度切换，并由 `Android.Phantom.5` / `Android.Phantom.4.origin` 补全运行所需的 WebRTC Java API 库与简化 JS 点击器模块。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Kaspersky Blog: No Internet? The Manic Trojan Can Still Steal Your Data (2026-08-31)](https://www.kaspersky.com/blog/manic-android-trojan/56323)
  * [eSecurity Planet（援引 ThreatFabric）：Manic 透明键盘穿透窃取 PIN 与近场设备离线中继解析 (2026-11-30)](https://www.esecurityplanet.com/ja/threats/news-manic-android-malware-device-relay-data-theft-ja)
  * [安全内参：新型安卓恶意软件（Manic）可借附近中毒手机偷偷外传数据 (2026-08-20)](https://www.secrss.com/articles/93263)
  * [Dr.Web: Android.Phantom Trojans Use TensorFlowJS Machine Learning and Virtual Screens (2026-01-21)](https://news.drweb.com/show/?i=15110)
