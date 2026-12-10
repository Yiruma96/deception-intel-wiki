# [APT] BouldSpy监控木马植入安卓终端获取录屏与通话音视频权限持续抓取加密聊天截图与视频通话案

* **攻击类型**：高危权限诱导与定向移动监控（APT Spyware）——依托设备暂扣期间物理近源侧载及伪装系统通话服务/流行应用木马化（Trojanization），授予 Android 无障碍服务（Accessibility Services）、屏幕捕获（Screen Capture / `MediaProjectionManager`）、音视频录制及电池优化豁免权限，长期驻留后台窃取加密聊天截图与双向视频通话内容。
* **活跃时间与地区**：2020 年 3 月起持续追踪至 2023 年 4 月 27 日公开披露（2022 年末伊朗马赫萨·阿米尼抗议活动高峰期活动尤为集中） · 伊朗（主要针对库尔德人、俾路支人、阿塞拜疆人及疑似亚美尼亚基督徒等少数族裔群体，同时亦涉及武器、毒品与酒精走私监测目标；首批外泄定位高度集中于省级警察局、伊朗网络警察局、执法指挥部设施及边境检查站周边，如亚兹德省执法指挥部与边境公路检查站） · 已确认波及超过 300 名受害者；从 C2 服务器恢复的外泄数据量至少包括 400,000 条短信、100,000 条联系人、66,000 条通话记录、15,000 条已安装应用记录、9,000 条键盘记录（keylogs）、3,700 个用户账号、3,000 个下载文件、2,500 张照片及 900 条定位记录（由于 C2 服务器外泄数据常被定期清理，实际受害规模与窃取数据量可能更高）。
* **涉事软件与样本**：
  * 恶意家族与归因：`BouldSpy`（以配置 C2 的 `BoulderApplication` 类命名；Lookout 以中等置信度归因于伊朗伊斯兰共和国执法指挥部 FARAJA）
  * 伪装应用与包名：默认伪装为 Android 系统通话服务 `com.android.callservice`（应用名 `Call Service`）；亦可对合法应用进行木马化改造（注入 `com.android.callservice` 模块），已确认伪装/被木马化的应用包括 `CPU-Z`（手机 CPU 性能测试工具）、`Currency Converter Pro`（货币换算工具）、波斯语版 `Interest Calculator`（利息计算器）、`Fake Call`（虚假来电/短信恶作剧应用）及 `Psiphon`（流行 VPN 应用，2023 年 4 月捕获，原版下载量超 5,000 万）
  * 混杂干扰代码：样本内置源自开源安卓勒索软件项目 `CryDroid` 的代码，但处于未启用且不可运行状态（疑似开发中残留或用于误导威胁归因）
  * 分发方式：未通过 Google Play 分发，主要在受害者被拘留或盘查期间通过物理接触设备近源侧载安装
  * C2 基础设施：Web 面板均于 `3000` 端口提供需认证的设备管理与样本构建后台，通信采用明文 HTTP POST，已知 C2 IP 为 `192.99.251[.]51`（活跃）、`84.234.96[.]117`（活跃）、`192.99.251[.]49`、`192.99.251[.]50`、`192.99.251[.]54`、`149.56.92[.]127`；另支持通过控制端手机号发送特定格式 SMS 短信指令
  * 高危权限与能力：Android 无障碍服务（Accessibility Services）、屏幕捕获（`MediaProjectionManager` / 无障碍截屏）、摄像头拍照与录像、麦克风录音、标准电话及 16 款 VoIP 应用双向通话录制、键盘记录（Keylogging）、剪贴板读取、短信（已发送/已接收/草稿）与通话记录读取、联系人与全盘文件目录枚举、GPS/网络/基站定位、CPU 唤醒锁（Wake Lock）及禁用电池优化
  * 已知样本 SHA-1 哈希（共 22 个）：`5168610b73f50661b998e95a74be25bfe749b6ef`、`af999714aec75a64529c59f1e8de4c669adfa97a`、`965d118cb80ccdbc6e95e530a314cb4b85ae1b42`、`f3b135555ae731b5499502f3b69724944ab367d5`、`02ac97b090a6b2a1b14bad839deec7d966f5642c`、`da3c0cfd432b53a602ce7dc5165848b88411d9c9`、`75a6c724f43168346b177a60c81ca179a436246f`、`08fd24e4514793b29b7bd2c29f9e5c15ffc9bada`、`73c93be188f88755ed690266063223e141fdb9ff`、`7537ac1658100efaf6558eed4a3f732208b393ab`、`7208dc915a800fe5c5eaf599084147a8afeba991`、`8afc495b6632ce9ef812a971f71ae82d39d7e7e9`、`43f5506b960914ab76ffaf531cdd51dd86df22f2`、`dd66dcb8db678d10f9589a12745ec2e575e4f5eb`、`69894818ba1dc8bfffe9fb384abf77d991379aaa`、`db650b0eaffa21b63ce84d31b2bd09720da9491e`、`67a3def7ad736df94c8c50947f785c0926142b69`、`63ff362f58c7b6dec8ea365a5dbc6a88ec09dacf`、`bc826967c90acc08f1f70aa018f5d13f31521b92`、`02c4969c45fd7ac913770f9db075eadf9785d3a7`、`5446e0cf2de0a888571ef1d521b9ada7b34ef33e`、`43a92743c8264a8d06724ab80139c0d31e8292ee`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：设备扣押接触与低门槛定制木马化植入

* **行为序列与强迫交互**：
  1. 攻击者通过 C2 管理后台（3000 端口）提供的图形化构建工具快速生成定制版 BouldSpy 安装包，使技术门槛较低的基层人员无需专业开发培训即可批量部署样本。
  2. 生成样本时，操作员既可直接选用默认伪装系统通话服务的包名 `com.android.callservice`（`Call Service`），也可针对受害者手机内原本已安装的合法工具（如 `CPU-Z`、`Currency Converter Pro`、波斯语 `Interest Calculator`、`Fake Call` 或 `Psiphon` VPN）执行木马化改造，将 `com.android.callservice` 注入原应用包中。
  3. 依据外泄位置记录推断，受害者在伊朗各地省级警察局、伊朗网络警察局、执法指挥部或边境检查站遭到拘留或盘查时，其随身 Android 手机被暂扣并由操作员通过物理近源方式侧载植入 BouldSpy（替换或伪装既有常用应用以避免受害者获释后起疑）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 1 实景（报告原图）：BouldSpy 首批外泄定位显示感染地点集中于亚兹德省执法指挥部（左）与边境公路检查站（右）周边](../../../../assets/report_screenshots/p1_perm/www-lookout-com-1a4db01c57_5194a9f1.png)

#### 阶段 2：高危权限集中授予与后台持久化驻留配置

* **行为序列与强迫交互**：
  1. 设备在近源侧载安装阶段或由受害者操作打开伪装应用后，BouldSpy 获取并启用 Android 无障碍服务（Accessibility Services），并被授予屏幕捕获（Screen Capture / `MediaProjectionManager` 权限或无障碍读屏）、麦克风录音、摄像头拍照、短信读取、通话记录、联系人、全盘文件访问及精确定位等高危权限。
  2. 木马主动申请 CPU 唤醒锁（Wake Lock）并禁用系统电池优化（Battery Optimization），防止 Android 系统在锁屏或内存紧张时休眠或终止其后台监控进程，这也导致受害终端耗电速度显著加快。
  3. 当用户打开伪装应用或设备开机/重启时，BouldSpy 立即启动核心后台服务 `MainService` 尝试连接 C2 并回传本地缓存数据；即便主 Activity 被用户划掉或被系统通过 `onDestroy()` 销毁，服务也会立即发送广播 Intent 自我拉起。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：双通道隐蔽回连与增量代码加载

* **行为序列与强迫交互**：
  1. 受害者取回手机恢复日常使用后，BouldSpy 在后台通过明文 HTTP POST 请求连接硬编码 C2 服务器（如 `192.99.251[.]51`），向服务端上报 `job ID`、执行状态、模块名（如 `Messages`、`LocationManager`）及打包数据（`data[]` 字段）。
  2. 针对网络覆盖较差、缺乏稳定互联网连接的偏远地区，BouldSpy 额外支持通过普通蜂窝网络接收来自控制端手机号的特定格式 SMS 短信指令（以 `*` 开头、`#` 结尾，通常以三位数字指令码起始并通过 `*` 分隔参数）实施远程控制。
  3. BouldSpy 具备从 C2 动态下载并执行任意自定义代码的能力，甚至可在其他已安装应用上下文中运行代码，以随时扩展数据采集范围或建立跨应用持久化；同时安装包内夹带未启用的开源安卓勒索软件 `CryDroid` 代码以干扰安全人员对真实间谍意图的判断。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：加密通讯截屏、双向通话音视频窃录与全量收割

* **行为序列与强迫交互**：
  1. 受害者每次解锁手机、打开即时通讯软件查看私密对话或发起视频/语音通话时，BouldSpy 滥用无障碍服务与屏幕捕获能力在后台持续截取前台聊天会话屏幕截图，并录制双向视频通话画面（对应 MITRE ATT&CK Mobile T1513）。
  2. 在语音与网络通话监控方面，BouldSpy 除录制标准 Android 电话外，还能针对 16 款主流通讯与办公软件的 VoIP 通话进行实时录音，包括：`WhatsApp`、`Telegram VoIP`、`WeChat`、`Skype`、`LINE`、`Viber`、`Slack VoIP`、`Microsoft Office 365 VoIP`、`Blackberry BBM`、`Turkcell`、`BOTIM`、`Kakao`、`mail.ru VoIP`、`Tango`、`TextNow` 及 `Vonage`。
  3. 后台模块同时持续采集并加密打包外泄：设备已登录账号类型及用户名（Google、Telegram、WhatsApp 等）、已安装应用清单、浏览器历史与书签、键盘记录、剪贴板内容、短信（含已发、已收及草稿箱）、摄像头偷拍照片、本地照片与文件目录树、通话记录、通讯录以及基于 GPS/Wi-Fi/基站的连续位置轨迹。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **核心类名与持久化机制**：
  * 配置控制类：`BoulderApplication`（用于配置 C2 通信参数，家族名即由此而来）。
  * 核心后台服务：`MainService`（承担主要监控与窃密任务；在父 Activity 触发 `onDestroy()` 时构造并发送广播 `Intent` 自动重启 `MainService`，配合 CPU Wake Lock 与禁用电池管理确保长期驻留）。
* **C2 通信与指令特征**：
  * HTTP 明文回传：尽管木马内部包含对拟外泄文件进行加密的功能模块，但其与 C2 之间的 Web 流量采用未加密的明文 HTTP POST 请求（无 TLS 保护），C2 地址与基础设施详情以明文硬编码且缺乏字符串混淆。回传 JSON 载荷包含任务 ID（job ID）、执行成功状态、模块名称（如 `Messages`、`LocationManager`）以及 `data[]` 外泄数据数组。
  * SMS 短信控端协议：支持通过标准短信通道接收遥控指令，指令格式严格以星号 `*` 开头、井号 `#` 结尾，中间主体通常由 3 位数字指令编号起头，并以 `*` 分隔各指令参数。
* **屏幕捕获与无障碍滥用技术（MITRE ATT&CK Mobile T1513）**：
  * 后台应用主要通过滥用 Android 无障碍服务（Accessibility Services）或请求 `MediaProjectionManager` 屏幕投影授权，在目标前台运行加密通讯软件或视频通话时实施跨应用界面截屏与音视频捕获。
* **误导性代码混杂**：
  * 样本内嵌源自开源 Android 勒索软件 `CryDroid` 的完整类/代码片段，但调用链处于休眠且非功能性状态，未参与实际攻击流程，构成典型的分析干扰（False Flag / Misdirection）特征。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [BouldSpy: Android Spyware Capturing Conversation Screenshots and Video Calls - Lookout](https://www.lookout.com/threat-intelligence/article/iranian-spyware-bouldspy)
  * [MITRE ATT&CK Mobile T1513: BOULDSPY Screen Capture Procedure](https://attack.mitre.org/techniques/T1513)
