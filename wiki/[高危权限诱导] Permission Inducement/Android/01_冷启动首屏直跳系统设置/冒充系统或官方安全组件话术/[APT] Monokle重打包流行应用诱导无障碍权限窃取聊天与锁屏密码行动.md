# [APT] Monokle重打包流行应用诱导无障碍权限窃取聊天与锁屏密码行动

* **攻击类型**：定向移动间谍行动（APT）· 重打包流行应用诱导授予 Android 无障碍服务（Accessibility Services）高危权限、窃取第三方加密聊天与锁屏解锁密码及植入受信任根证书
* **活跃时间与地区**：样本打包时间最早可追溯至 2015 年年中，2016 年 3 月起在野观测到活跃样本，2018 年上半年达到活跃峰值，至 2019 年 7 月仍持续部署 · 高加索地区（含北高加索印古什）、叙利亚、中亚（乌兹别克斯坦）及俄罗斯关联目标 · Lookout 公开披露 56 个 Android 恶意样本 SHA-1 哈希（报告摘要称 57 个）、1 条 YARA 检测规则、22 个 C2 服务器域名/IP 及 4 个俄罗斯 `+7` 控制手机号码
* **涉事软件与样本**：
  * **伪装与重打包应用**：`Ahrar Maps`（冒充与叙利亚反政府武装 Ahrar al-Sham 关联的地图应用）、`caucas`（标题及图标以阿拉伯语指向高加索地区）、`UzbekChat`（仿冒基于 AppsGeyser Telegram 模板的即时通讯应用）、`Flashlight`（木马化手电筒应用）、`Google Update`、`Security Update Service`，以及多款保留完整正版功能的安全即时通讯与办公效率重打包应用
  * **开发商关联软件与套件**：俄罗斯圣彼得堡防务承包商 **Special Technology Center, Ltd.（STC，俄文名 OOO Специальный Технологический Центр）** 开发的 Android 安全产品套件——`Defender`（`defender.stc.com.defender`，官方联系人含 `stc-spb.ru`）、`App Control`（`com.android.generalcontrol`，可主动扫描同设备上的 Monokle 样本并通过 Intent 触发监控）、`PathFinder`、`NetMonitor`，以及同证书签名的 Samsung Galaxy Appstore 应用 `TaskEdge`
  * **恶意家族**：`Monokle`（原生组件中残留开发者命名 `monokle-agent`；Android APK 中亦包含未启用的 iOS 客户端 DTO/命令残留，如 `GetKeychain`/`SetKeychain`、`GetHealthKit`、`ShowiCloudLogin`、`GetiWatchAccel`、`ApnsRegistration`、`IOSPermissions`）
  * **高危权限与系统能力**：Android 无障碍服务（`AccessibilityService`）、屏幕录制与解锁事件广播监听（`USER_PRESENT` / `SCREEN_ON` / `SCREEN_OFF`）、短信/通话控制与截获、输入法与用户词典数据库读取、Xposed 框架 Hook（Root 环境下隐藏进程列表）、系统分区重挂载与根证书安装（`/system/etc/security/cacerts/`）
  * **C2 基础设施与控制通联**：
    * IP 地址（18 个）：`136.243.219[.]233`、`149.154.65[.]55`、`178.63.140[.]53`、`185.23.17[.]13`、`77.37.200[.]61`、`185.117.89[.]238`、`185.23.17[.]2`、`185.48.56[.]81`、`188.165.29[.]60`、`192.168.49[.]24`、`88.99.111[.]46`、`188.165.165[.]246`、`212.116.121[.]232`、`217.172.20[.]24`、`37.252.121[.]133`、`46.4.180[.]48`、`185.248.162[.]64`、`109.167.231[.]10`（与 STC 官方 `Defender` 共用）
    * 动态域名（4 个）：`flyinthesky.gotdns[.]ch`、`oldserver.servepics[.]com`、`southparks.servebeer[.]com`、`zebraland.myftp[.]biz`
    * TLS 证书固定（Pinning）CN 字段：`thorn-ca`
    * 俄罗斯控制手机号（Megafon / MTS Mobile）：`+79205916072`（别尔哥罗德/下诺夫哥罗德）、`+79160077334`（莫斯科，关联邮箱 `p****.w**********@mail.ru`）、`+79188107887`（印古什）、`+79817606570`（圣彼得堡与列宁格勒）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：定向伪装重打包与第三方站点投放

* **行为序列与强迫交互**：
  1. 攻击者面向特定地缘与宗教/政治兴趣群体定制目标诱饵，将正版安全即时通讯、办公效率或日常工具应用进行重打包，保留原应用的完整合法功能、图标与名称；部分样本则直接伪装为看似无害的系统更新或工具服务。
  2. **案例变体 A（叙利亚 Ahrar al-Sham 关联群体，2016 年 12 月—2017 年初）**：攻击者通过声称与叙利亚武装组织 `Ahrar al-Sham` 关联的第三方网站分发名为 `Ahrar Maps` 的样本，Lookout 遥测于 2017 年初在叙利亚境内观测到该应用运行。
  3. **案例变体 B（高加索地区目标，2017 年 10 月起）**：向高加索地区关联人群投递名为 `caucas` 的样本（图标中含指向高加索地区的阿拉伯语标识），另在一款木马化 `Flashlight` 应用的配置脚本中嵌入指向北高加索印古什（Ingushetia）的俄语控制短语。
  4. **案例变体 C（中亚乌兹别克斯坦目标）**：投递伪装安全即时通讯软件 `UzbekChat`（模仿基于免费安卓建站平台 AppsGeyser Telegram 模板生成的合法应用）。
  5. **案例变体 D（通用系统组件伪装）**：使用 `Google Update`、`Security Update Service`、`Flashlight` 等高信任度常见应用名称降低目标戒心。
* **真实诱骗原话 / 界面文案**：

> **【重打包应用名称与系统服务伪装标签】**
> * `Ahrar Maps` / `caucas` / `UzbekChat` / `Flashlight` / `Google Update` / `Security Update Service`

*(注：原始报告未披露第三方下载站点的具体招揽页面原文。)*

#### 阶段 2：正版功能掩护与无障碍服务（Accessibility Services）授权诱导

* **行为序列与强迫交互**：
  1. 受害者在设备上安装并启动重打包应用后，由于应用内完整保留了原有合法功能（如地图、手电筒或聊天界面），用户不会产生怀疑。
  2. 恶意代码利用正常应用界面作为掩护，诱导受害者为该应用开启 Android **无障碍服务（Accessibility Services）**权限，从而在无需 Root 权限的情况下获得跨应用读取屏幕文本的全局能力。
  3. 若配置中 `needActivation` 标志开启，木马在上线前还需接收来自攻击者控制手机号的激活短信指令（如控制短语 `activate`）；若同设备安装了 STC 的 `App Control`（`com.android.generalcontrol`），该控制台也可主动探测 Monokle 样本并通过发送特定 Intent 触发其监控活动。此外，木马具备 `baseSystem.showMessage`（Task ID 33）指令，可由 C2 远程向用户弹出通知消息。
* **真实诱骗原话 / 界面文案**：原文未披露诱导开启无障碍权限及安装重打包应用时的端内逐字弹窗文案。

#### 阶段 3：免 Root 无障碍实时截屏读字与锁屏密码录制

* **行为序列与强迫交互**：
  1. **全量第三方应用屏幕文本抓取**：一旦无障碍服务启用，Monokle 便在任意时刻读取设备屏幕上展示的文本内容，重点窃取端到端加密聊天与办公软件数据，涵盖 `WhatsApp`、`WeChat`、`Facebook Messenger`、`imo`、`Viber`、`Skype`、`VK`、`Line`、`Snapchat`、`Microsoft Word` 及 `Google Docs`，并通过无障碍服务记录浏览器访问 URL（`baseSystem.getBrowserTracking.visits`）。
  2. **锁屏解锁录屏窃密（PIN / 图案 / 密码）**：样本在初始化时注册 `BroadcastReceiver` 监听 `android.intent.action.USER_PRESENT`、`android.intent.action.SCREEN_ON` 和 `android.intent.action.SCREEN_OFF` 广播事件，调用 `ScreenPassword` 类方法在屏幕点亮时启动屏幕录制；若屏幕在未成功解锁的情况下熄灭，则停止录制并删除视频文件；一旦用户成功解锁，视频将被保留并停止录制后续解锁尝试，从而完整捕获受害者的锁屏 PIN 码、图案或密码。
  3. **预测输入法用户词典画像**：木马将系统与输入法预测词典 SQLite 数据库（`/data/data/com.asus.ime/files/dictionary.dic` 与 `/data/data/com.android.providers.userdictionary/databases/user_dict.db`）复制至临时路径（如 `/data/local/tmp/5f2bqwko.tmp`），提取用户自定义词汇及词频信息并回传 C2，用于分析目标关注话题。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体诱骗话术（此阶段完全在后台静默利用无障碍及系统广播执行）。

#### 阶段 4：全功能监控回传、短信/来电带外指令与 Root 证书 MITM

* **行为序列与强迫交互**：
  1. **全面信息收割与设备远控**：Monokle 共定义了 78 种任务类型（近期样本已实现 61 种），包括键盘记录、剪贴板与通知栏 `tickerText` 监听、通话记录/短信/通讯录/日历事件/邮件（Lenovo、HTC、LG 及原生邮件客户端）读取、高/中/低音质环境录音与实时音频流、通话录音、前后摄像头拍照录像、GPS/基站/Wi-Fi 定位与地理围栏、重设设备锁屏密码、发起外呼与向指定号码发送短信、下载或删除任意文件、设备重启与“自杀（Suicide）”卸载清理。
  2. **多信道 C2 与带外控制**：除支持 TLS 1.2 TCP 轮询/本地端口监听（`usbTunnelPort` / `UsbSocketThread`）及 POP3/SMTP 邮件控制外，攻击者还可通过 `+7` 控制手机号发送短信触发 6 类核心动作（卸载应用、短信回传 GPS 位置、修改 C2 地址端口、激活代理、配置邮箱参数、启动录音）或发送含 `?p=<base64(ServerCommand)>` 参数的 URL；当控制手机号来电时，木马可自动接听、断开耳机监听环境音并从通话记录中删除来电痕迹，或触发静默拍照。
  3. **Root 环境下的深度驻留与中间人劫持（MITM）**：若目标设备已 Root，木马可执行任意 Root Shell 命令、提取密码存储盐值（salt）以离线破解明文 PIN/密码、加载随包捆绑的 Xposed 模块进行 Hook 并从进程管理器中隐藏自身，并可重新挂载系统分区将攻击者指定的 CA 证书写入 `/system/etc/security/cacerts/`，从而对目标设备的 TLS 加密流量实施中间人拦截。
* **真实诱骗原话 / 界面文案**：

> **【短信带外控制指令短语（`controlPhrases` 配置硬编码）】**
> * 英文及通用触发短语（10 类配置中观察到的短语）：`"connect"`、`"delete"`、`"location"`、`"newaddress"`、`"activate"`、`"email"`、`"audio"`、`",.,.,."`、`"Hi!"`、`"How are you?"`
> * 印古什目标配置中的俄语触发短语：`"МЧС Ингушетии просит Вас находиться дома"`（"印古什紧急情况部请您留在家中"），以及另一条意为 `"Where are you?"`（"你在哪里？"）的俄语短语。

---

### 真实样本静态逆向与代码对抗特征

* **二阶段加密 DEX 动态加载与反工具解析**：
  * 近期 Monokle 样本将核心恶意功能迁移至 `assets/` 目录下的加密二阶段 DEX 文件：`assets/data.d` 为加密载荷，`assets/data.e` 为 512 字节密钥，按每连续 512 字节与 `data.e` 异或解密。部分样本解密后的 DEX 故意带有无效 DEX 文件头签名，使 `dex2jar` 等逆向工具报错崩溃，但仍可被 Android 运行时正常加载执行。
  * 二阶段 DEX 内嵌开源加密库 `spongycastle`、POP3/SMTP 邮件协议栈、Apache Thrift 序列化组件及 Root/Xposed Hook 模块。
* **多代配置文件与通信协议架构**：
  * 早期配置位于 `assets/config8261.lmt`，新版改为 `assets/config2.acf`（基于 Thrift Compact 协议序列化 Java 对象并 XOR 加密）；经 C2 或短信更新设置后，新配置以 Java 序列化 + XOR 加密形式写入 `files/setts7465.lmt`，此后启动将忽略初始配置文件。
  * 配置字段涵盖：`agentId`、`period`、`wifiPeriod`、`socketAddr`（含 TLS 证书固定信息，CN=`thorn-ca`）、`emailAddr`、`controlPhones`、`controlPhrases`、`communicationMode`、`usbTunnelPort`、`needActivation`、`transportCrypto`（AES 密钥）、`fileCrypto`（RSA 密钥控制本地录音/截图加密）、`dataStore`。
  * 网络库核心类包括 `NetConnector`（TLS 1.2 `SSLSocket` / 邮件通道）、`Protocol`（Thrift Compact 序列化 `AgentRegistration`、`ServerCommand`、`AgentResponse`）、`SessionManager` 及 `StreamHelper`（AES 加解密；除 `AgentRegistration` 外均走 AES 加密，未实现指令返回 `TErrorType.NOT_SUPPORTED`）。
* **iOS 客户端开发残留证据**：
  * 多个 Android 样本的 `AgentResponse` 与 `ServerCommand` DTO 类中存在未使用的 iOS 专属字段与类定义，包括 `getKeychain`（`KeyChainItem` 列表）、`GetHealthKit`（`HKHealthStore` 数据）、`ShowiCloudLogin`（含布尔字段 `simulateFailedAttempt`）、`GetiWatchAccel`（Apple Watch x/y/z 加速度计数据）、`ApnsRegistration`（`bundle ID`、`device token`、`team ID`）及 `IOSPermissions`。
* **Lookout 公开 YARA 检测规则（`Monokle_Android`）**：

```yara
rule Monokle_Android
{
    meta:
        description = "Rule for Monokle Android samples. Configuration information suggests actor has a presence in Russia. Campaigns appear highly targeted."
        auth = "Flossman - SecInt <threatintel@lookout.com>"
        date = "2018-04-24"
        version = "1.0"
    strings:
        $dex_file = { 64 65 78 0A 30 33 35 00 }
        $seq_security_update = { 00 20 4C 63 6F 6D 2F 73 79 73 74 65 6D 2F 73 65 63 75 72 69 74 79 5F 75 70 64 61 74 65 2F 41 70 70 3B 00 }
        $str_recs_file = "recs233268"
        $str_sound_rec_fname = "nsr516336743.lmt"
        $str_nexus_6_recording = "Nexus 6 startMediaRecorderNexus"
        $str_next_connect_date_fname = "lcd110992264.d"
        $str_app_change_broadcast = "com.system.security.event.APP_CHANGE_STATE"
        $str_remove_presence_flag_1 = "Android/data/serv8202965/log9208846.txt"
        $str_remove_presence_flag_2 = "Android/data/serv8202965"
        $str_user_dict = "/data/local/tmp/5f2bqwko.tmp"
        $seq_failed_to_read_firefox = { 46 61 69 6C 65 64 20 74 6F 20 72 65 61 64 20 46 69 72 65 66 6F 78 20 42 72 6F 77 73 65 72 20 62 6F 6F 6B 6D 61 72 6B 73 20 66 72 6F 6D 20 }
        $str_firefox_temp_default = "/data/local/tmp/fegjrexkk.tmp"
        $seq_failed_to_read_samsung = { 46 61 69 6C 65 64 20 74 6F 20 72 65 61 64 20 53 61 6D 73 75 6E 67 20 42 72 6F 77 73 65 72 20 62 6F 6F 6B 6D 61 72 6B 73 20 66 72 6F 6D 20 }
        $str_get_bookmarks_api_log = "getBookmarksFromSBrowserApi23"
        $str_samsung_browser_temp = "/data/local/tmp/swbkxmsi.tmp"
        $str_samsung_browser_temp_2 = "/data/local/tmp/swnkxmsh.tmp"
    condition:
        $dex_file and (any of ($seq*) or any of ($str*))
}
```

* **报告附录披露的 Monokle APK 样本哈希（SHA-1，共 56 个）**：
  * `722fa5222be0686150bf7ef62097035b35babcb3`、`655e2a59c80c05baabd88b417a078a1f085d2ed9`、`5b9d7d9b8110b245f5d53b4aab4f23a5812c4815`、`72d4863a4df5337621440222a478fbf8fa6d2c9a`、`fe0d426ee22c0a18d0cdcd81d9742a426f30ebcf`、`8034857623f59a3804c7170095e9e792a75c442d`、`b4993b08bbb0482723502c2a52da5d0a30a00f45`、`8fd1211deda8214dc7b1bb81522756aa88e6d116`、`d93f45ae0967c514ec0bf5ccc4987a0bd2b219b4`、`d9bfe9a0bef9c0a0dc021b33cc2d2a7899aa08a0`、`5bcaecf74d242c8b1accbdf20ac91cacb6b5570a`、`60d5d2336321f12041192956b3e9d27ea37e61e7`、`a3af46875934a038e28cbf36153b6dd1a69d1d4b`、`21e8a2aed43b66fbbeb1cf4839996e2d2dc27ed2`、`f910d5a09b2f678df3f56106cef3e9c0c11ce62c`、`9d7c44ef99054a208ce6e05cfd9ce4e16cf6f5fb`、`e8fbf33849250900ea69e4b3cc0be96607d064ac`、`501c295ec2d497ad87daa1d069885b945d372499`、`5354a371c7a936daa26b2410bbf7812a31ae7842`、`d13eda5c914dc5fec7984ff9a2e0987c357141d3`、`9cbad8d15a6c96f8e587d4bf8d57882e57bf26d6`、`b138dee2b40c8f1531098d6fb00b3d841fec5ed8`、`bbbd7f1776bef967b93d7c381617310a62f5f6ff`、`7a5421a20f834402e0ca318b921b7741b0493b34`、`f9ab3ac4b67f512cde8dce50d2797eeddbc102f8`、`f7e948a6100e11064094bf46eb21fb64b53db5d0`、`f3541ce42f4197fd5363756b21c5ff74c7db295c`、`0026ccb2c45f0dc67e41b736d8c0e1f0d8385146`、`b1896570b50aca85af521fa1fb7ae86b8aeb26fe`、`5feada28d38ee41b0b9f1a38458e838445201ef0`、`025c427d354cbc0a2f473972d1b6a3a53f37017c`、`3a350b419e9079c2cc6ec12f2430e4cee5446fa8`、`d7db5c227ad23a43f2d3fe5e3cb7e3b31c82c86a`、`6e186e713f38f3843735f576f5083f4f684cc077`、`c70815dbdec80302d65d8cb46197a1d787479224`、`04c8dcc62704526606d05037e1209b571e504792`、`8ded74c9c7c61273adf9888506870911944ca541`、`4245d4d349152e9706419f03756cc52f1570d255`、`d9114cea50febed7d51e15077a1893494e52f339`、`f4f47c9fec3e85657cfbde92c965913c70c93867`、`b0911d5eeab68723c1d9fcdada2a64b5eace5f54`、`8af9997e20949e0cc8dfcb685b5c1746921ee5d1`、`1e0ac49b78cf2fa5cab093d5a56f15765bbddf31`、`09b4972a6ee426b974e78ca868c1937bd3c83236`、`e288de6ec6759275b1af2c2a353577cc88b8dd93`、`f837a54e761edafd10e7d4872f81e5c57c0585be`、`44b999f4c9284b5c34cec3ffb439cb65f0da5412`、`69a86eb70ebf888fdd13c910e287b3d60393012b`、`01390cd14b0f17efb90d89bdd9ff7de46e008a8f`、`8e34ad5b12783b8c2c5d57ae81d8e3c4fe8bf1f4`、`4f2873780794d654961644fb9c2e2750213a69f8`、`346fe37f451cd61cfc922eafc113798b59c807be`、`ef32335fd5457274ff65437aa1615c62c77772b4`、`1bd8465f5020f75f0a84dfaf6e1e935954533368`、`d618a5be838713d0a117c7db2775e7614a775924`、`720b29792f80c02c42c48b7d085035cd1a28ec68`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Monokle Mobile Surveillanceware Security Research Report - Lookout](https://www.lookout.com/documents/threat-reports/lookout-discovers-monokle-threat-report.pdf)
