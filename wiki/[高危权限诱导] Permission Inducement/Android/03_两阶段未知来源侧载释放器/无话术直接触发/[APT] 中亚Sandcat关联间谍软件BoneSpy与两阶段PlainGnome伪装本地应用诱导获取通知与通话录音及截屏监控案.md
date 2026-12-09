# [APT] 中亚Sandcat关联间谍软件BoneSpy与两阶段PlainGnome伪装本地应用诱导获取通知与通话录音及截屏监控案

* **攻击类型**：APT 移动间谍监控与两阶段权限诱导（关联中亚情报机构的 Android 监控家族：基于 `DroidWatcher` 演进的单包 `BoneSpy` 与采用释放器拆包安装的全新两阶段框架 `PlainGnome`，借助伪装本土实用工具与企业管理应用诱导授予通知、通话、录音、相机及媒体投影截屏权限）
* **活跃时间与地区**：`BoneSpy` 自 2021 年 12 月起持续活跃（2022 年 1–10 月经历高频迭代，2022 年底趋于稳定，2022 年初曾出现企业定向攻击迹象）；`PlainGnome` 于 2024 年 1 月首次被发现（2024 年 1–10 月代码持续演进，2025 年 2 月研究人员自攻击者构建面板生成的新样本仍显示在持续演化） · 乌兹别克斯坦（主要）、哈萨克斯坦、塔吉克斯坦、吉尔吉斯斯坦及东欧俄语目标群体 · Lookout 公开披露 36 个样本 SHA-256 哈希、3 个关联样本 SHA-1 哈希与 9 个 C2 域名（文章最初误归因于 Gamaredon，经安全社区线索复核后已更正归因至与乌兹别克斯坦国家安全局关联的 APT 组织 `Sandcat`）
* **涉事软件与样本**：
  * **恶意家族**：`BoneSpy`（衍生自 2013–2014 年俄罗斯开源监控软件 `DroidWatcher`）、`PlainGnome`（全新自研两阶段间谍框架，后续演化出单阶段变体与独立「活动启动器 / activity launcher」辅助应用）
  * **伪装应用与诱饵主题**：
    * `BoneSpy`：电量监控应用、图片库（image gallery）应用、仿冒企业移动管理（EMM）软件 `Samsung Knox Manage` 的 `KnoxSystemManager`、以及带「Beta」字样且功能完整的木马化 `Telegram` 客户端（2022 年早期样本使用俄语 APK 文件名）
    * `PlainGnome`：一阶段与二阶段包名均采用 `Telegram` 包名变体（构建面板可生成名为 `Force`、`Test`、`Telegram`、`Tasbih`〔乌兹别克语「念珠」〕、`App Release`、`Image Force` 的载荷，部分启动器包名为 `com.sjapps.settingswidget`），向受害者展示的界面主题为图片库风格
  * **高危权限与监控能力**：
    * `PlainGnome` 一阶段请求 `REQUEST_INSTALL_PACKAGES`（允许安装未知应用）；二阶段共声明 **38 项权限**，并循环强制索取最低核心权限集合：`READ_SMS`、`READ_CALL_LOG`、`READ_CONTACTS`、`CAMERA`
    * `BoneSpy` 除短信/通讯录/通话记录/定位/相机/剪贴板/文件系统/已安装应用列表外，还窃取跨应用通知内容、双向通话录音，并滥用 `MediaProjection` 截屏
  * **C2 域名与控制面板**：
    * 动态域名（No-IP DDNS）与 `.pw` 域名：`llkeyvost.ddns[.]net`、`fiordmoss.ddns[.]net`、`winterknowing.ddns[.]net`、`weeklyoptional.ddns[.]net`、`ltkwark.ddns[.]net`、`ollymap[.]pw`、`wleak[.]pw`、`wstak[.]pw`、`goos[.]pw`
    * 托管与构建面板基础设施：防弹托管商 `Global Internet Solutions LLC`（ООО Глобал Интернет Решения，塞瓦斯托波尔/彼尔姆，IP 如 `89.185.84[.]81`、`81.19.140[.]71`、`89.185.84[.]46`、`212.192.14[.]34`、`89.23.113[.]10`）与 `Global Connectivity Solutions, LLP`（ASN 215540，实控人 Yevgeniy Valentinovich Marinko，别名 Rustam Yangirov / dimetr50）；`185.139.136[.]92` 端口 `8888/builder` 托管 `PlainGnome` 样本构建面板、端口 `5000` 托管 `TG Bot` 面板；特定 HTTP 响应头 `ETag: 62580d5e-3`；早期 `goos[.]pw` 解析至 `34.98.99[.]30`
  * **重点分析样本 SHA-1 哈希**：
    * `5bf384e687da92562fcbabac390a88110ddb2755`（`BoneSpy` 早期尝试向 `/system/sd/tmp.txt` 写入 `"ZZZ"` 探测 root 权限的样本）
    * `cd6ee49b224ccb169d5d7f1b85c476cfc253540f`（含俄语文件名与推广字符串的早期 `BoneSpy` 样本）
    * `39efa0d20b740cd45feaac4d25981d72d3e2fa7b`（`PlainGnome` 构建面板提供的独立 activity starter 启动器样本，拉起 `com.sjapps.settingswidget` 的 `MainActivity`）
  * **Lookout Appendix A 公开样本 SHA-256 哈希清单（共 36 个）**：
    * `2c7827f92a103db1b299f334043fbdc73805bbee11f4bfac195f672ba0464d22`、`114d2a25bb4c296f8ef5bfca4e8192b5aca9b169099ac6291139e68cfc7e37dc`、`8af63d7aa2142701116207f61e3e01c9e0239731e5bbbdf79114889b56ca46ea`、`ce6e5838f3ada452b64ffc6261e9bf74479bd31e83f77c7409c89564846db6a3`、`8407fed605805f0e7ef9628767d0aff1014e7231549b09f3c0d0cb723f07c48a`、`cb648ba5cce810e5ba17b89ca2c346bd3f0ad612834c225ec7b55871c4acc085`、`39cb17cb03a794e69eb4f0694e90e41a8cfb8480b82da82fcbd4a88dfe49930d`、`fd5fa718a7411b18845b76d7007db6b4431b1a2ce2f8b2cc047c0fff7c46161f`、`f0acf9558b7a4fcdaa119731ad5fb5bbdf5a704c9be9e929735a4679735989db`、`7de055018723b612dfa66a90c83a69afce7db918fb7fa88619833557c4fc61c3`、`551b8917f57c5cf8cd0a34c1d500db1dd4aed8ec8f31d28a5fabc4720e5b89a3`、`533ff7ba5eb5329cb860486a952259a4dfc0d74654831eb08dbcadc1ae5ca333`、`acede5fa46e09803adf9de5e731ca690dc7b02b69a63bacd4836429d289ec4f0`、`a3b0c178ab5e6e4b3442d358a78df7409461fa48f6ca8e63b730b0a455a89b18`、`7a8ec25f3d4a5c6b4fbdb1002ce22ff0352ce65c0f4ddc9567458e8fcb964845`、`86e51f1cc8213e173e47080ab45577e922e624006954de73ebae531589c912f4`、`2ef72c67cf76e8162f5e4bf0a743ac4ed756e153593c430cedf2043a310b24e8`、`5b7b5a2995c102121695225797f12f0b860500150472126b3b465b51ccad07bd`、`9dd73c9caa547358b6fe5acddf59443d7bf0ffc5b92867e9b67edd5bb2a9f786`、`3b5794ca6051740fff6e1b449db06f169df2749f81aaf4c329e18b12afb9a5c7`、`dfaa47ed20021c4f84bf68820a618f9e8a2e077d36b6d7281e8724b2124c7825`、`f948b650bdc63cf9b1781d651974a9c54d2b2981d3bf4b882f48c3a406272470`、`c82f0a1546bf7025993f2e7da33d1a741d91c78b01268a2d44afa31e66eb2fe8`、`de3a0b30b8976da933fe6bf88e6e7ab2386a967ada2599ef1dc1b12100a37694`、`bd65dbd61f27a90c0770d5f8cc02cfa7d9552f0fb300868611d69972b42d3f1c`、`bed2cf8758d86daaf25475cc6ed1c71fd3f9a922247c42fe246f8542c76d8c15`、`255996e1aa2a7514b167d9c940d7c8ff3c34393e97e43bda319eb92ea626c4eb`、`46b10de13887c36d61517125bec87c4557f325114221291a3ac7142cbc15de29`、`6bfdc285dee8ae3e3dade52a34f5d178163e4a08904b651ff5c906e78ddccec0`、`e0c5656ca9877b37e92f5208caf9c65365e9d35ea6eb351915eb3efee235db31`、`30429e95b9318816709e23488c77e364a294b6f5f7e3ee414a6a2bef74620ca6`、`278c9819583ce64913882d425c1d7634307b290709e0143e9268f8f999dacfba`、`3a4fa698536111f377030a5d794851d2e23b18d67e6d440ce883b9906d65037d`、`629ca39d2c90ff8b343ba1f4cfae11bbc2f61ca6bae80bd093f22efbcf4e4770`、`633875ce353391ea8bd4c92d8f3f57a525ff0abf9eba8d78528de616b1ee7118`、`eadd9c3e3f7a1c5e008ca157cb850aa72d283f702da2ab4daf0e4af4d926ab3e`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：中亚俄语目标定向投放与伪装日常/企业应用诱骗

* **行为序列与强迫交互**：
  1. 威胁行为者聚焦乌兹别克斯坦、哈萨克斯坦、塔吉克斯坦与吉尔吉斯斯坦的俄语用户群体（包括政府学术机构、人权活动人士及疑似企业内部人员），投放定制的 Android 监控软件包，并结合乌兹别克斯坦常用 `.pw` 域名及配套 Telegram 机器人面板（`TG Bot`）追踪与分发目标。
  2. `BoneSpy` 针对不同受害场景采取差异化诱饵：面向普通用户投放带有俄语文件名、功能完整且标注「Beta」的木马化 `Telegram`、电量监控或图片库软件；2022 年初还出现名为 `KnoxSystemManager` 的高度定向样本，冒充三星企业移动管理客户端 `Samsung Knox Manage`，攻击者疑似伪装为企业内部 IT 管理员诱导员工安装。
  3. `PlainGnome` 则采用伪装为 `Telegram` 包名变体、界面呈「图片库」或乌兹别克本土主题（如 `Tasbih` 念珠、`Image Force` 等）的极简释放器作为首阶段入口。
* **真实诱骗原话 / 界面文案**：

> **【BoneSpy 企业伪装界面文案（KnoxSystemManager）】**
> * `"Install"`（安装） / `"Exit"`（退出）

#### 阶段 2：极简释放器引导「允许安装未知应用」并解包安装二阶段主载荷

* **行为序列与强迫交互**：
  1. **轻量级首阶段规避查杀**：`PlainGnome` 首阶段 APK 代码极为精简，内嵌基础模拟器检测逻辑，除声明 `REQUEST_INSTALL_PACKAGES`（请求安装未知应用）外几乎不索取敏感权限，从而绕过终端与商店对高危权限组合的初期静态告警。
  2. **极简界面强迫点击释放**：受害者打开首阶段应用后，启动页（splash screen）仅展示一个写有俄语词「目录 / 列表」的孤立按钮，迫使受害者点击该按钮，进而触发系统允许安装未知来源应用提示并从首阶段包体内部解压安装二阶段监控 APK。
  3. **后续演化形态**：至 2025 年 2 月，`PlainGnome` 进一步演化出单阶段版本，以及配合独立「启动器」应用（如 `39efa0d20b740cd45feaac4d25981d72d3e2fa7b`）专职发送 Intent 拉起 `com.sjapps.settingswidget` 主 Activity 的拆分部署模式。
* **真实诱骗原话 / 界面文案**：

> **【PlainGnome 一阶段启动页唯一按钮文案】**
> * `"каталог"`（俄语直译：目录 / 列表 / 图库）

#### 阶段 3：反沙箱检测、循环强迫授全最低权限与 Root 权限探测

* **行为序列与强迫交互**：
  1. `PlainGnome` 二阶段载荷总共请求 38 项系统权限，启动后即在界面持续循环弹窗索要授权，直到成功获取其最低限度必需的 4 项核心权限：`READ_SMS`、`READ_CALL_LOG`、`READ_CONTACTS` 与 `CAMERA`。
  2. `BoneSpy` 与 `PlainGnome` 均内置反分析与环境检测，并尝试获取设备 Root 权限；例如早期 `BoneSpy` 样本（`5bf384e687da92562fcbabac390a88110ddb2755`）通过 `isPhoneRooted()` 执行 `su` 并向仅提权后可写的系统路径 `/system/sd/tmp.txt` 写入字符串 `"ZZZ"`，以此判定是否已拿到超级用户权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 3 实景（报告原图）：BoneSpy 样本（SHA1: 5bf384e687da92562fcbabac390a88110ddb2755）反编译代码中的 isPhoneRooted() 方法调用 su 并尝试向 /system/sd/tmp.txt 写入 "ZZZ" 以探测 root 权限](../../../../assets/report_screenshots/p1_perm/www-lookout-com-7b746611f2_dd387d21.png)

#### 阶段 4：暗中窃取通知、双向通话录音、截屏及静默回传 C2

* **行为序列与强迫交互**：
  1. **全量隐私收割（`BoneSpy`）**：依托衍生自 `DroidWatcher` 的持久化数据库与服务模块，持续采集浏览器历史、收发件箱短信、GPS 与基站定位、通讯录、通话记录（号码/时长/通话类型/姓名）、文件系统信息、已安装应用列表、IMEI/SIM/运营商信息、剪贴板内容以及跨应用状态栏通知内容。同时借助摄像头静默拍照、录制双向电话通话，并滥用 Android `MediaProjection`（媒体投影）能力截取屏幕画面（类似早期定制 `DroidWatcher` 中的 `Shoter` 类）。此外，`BoneSpy` 还支持通过隐蔽短信指令远程操控。
  2. **防感知静默录音与空闲回传（`PlainGnome`）**：`PlainGnome` 支持 19 条远控指令，重点采集短信、通讯录、GPS 位置、摄像头照片、通话录音与环境录音。为规避高版本 Android 在麦克风激活时于状态栏显示绿色麦克风指示图标引发受害者怀疑，其环境录音提供两种模式——其中一种会在设备点亮屏幕的瞬间自动停止录音，另一模式则不受亮屏状态限制。
  3. **条件触发外传**：`PlainGnome`（2024 年 1 至 10 月演化版）改用 Android `Jetpack WorkManager` 管理数据外传，专门配置执行约束条件，仅在受害设备进入空闲（idle）状态时才将采集数据回传至 C2，最大限度降低用户感知与电量/流量异常。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **`BoneSpy` 与 `DroidWatcher` 的代码传承关系**：
  * `BoneSpy` 深度继承自 2013–2014 年俄罗斯开源监控工具 `DroidWatcher`（Amnesty International 2019 年曾披露乌兹别克斯坦政府对异见人士使用定制版 `DroidWatcher`，通过 XMPP 客户端 `Rooster` 回传微信/WhatsApp/Telegram/Viber/VK 等数据库）。
  * `BoneSpy` 在处理通话记录、位置追踪、短信、通知与浏览器书签外传数据库的多处类中，代码、类名与日志信息几乎与 `DroidWatcher` 完全一致，连大量广播接收器（receivers）、Activity 与 Service 入口类名也保持高度重合；早期曾有两个样本尝试通过 RTMP 实时消息流协议通信。
* **`PlainGnome` 工程架构与攻击者构建面板特征**：
  * 与 `BoneSpy` 不同，`PlainGnome` 未使用其他已知监控软件源码，代码未经过混淆，仅包含基础反分析检测；
  * Lookout 研究人员在 `185.139.136[.]92:8888/builder` 发现了攻击者自建的 `PlainGnome` 生成面板，配置选项采用乌兹别克语命名；若构建时未上传 PNG 图标，后端会抛出包含乌兹别克语的 Python 报错字符串：`"Faqat PNG formatidagi fayllarni yuklash mumkin!"`（仅可上传 PNG 格式文件！）。
  * 构建面板内置下拉菜单可选择 `Force`、`Test`、`Telegram`、`Tasbih`、`App Release` 或 `Image Force` 等预设诱饵产品名，支持配置启动后自动打开攻击者指定的外部链接。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Lookout Discovers PlainGnome Two-Stage Deployment & BoneSpy Central Asian Android Surveillanceware](https://www.lookout.com/threat-intelligence/article/gamaredon-russian-android-surveillanceware)
