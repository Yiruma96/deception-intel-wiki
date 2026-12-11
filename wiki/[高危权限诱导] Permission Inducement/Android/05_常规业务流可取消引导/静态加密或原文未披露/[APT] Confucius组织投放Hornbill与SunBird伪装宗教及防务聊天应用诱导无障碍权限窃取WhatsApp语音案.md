# [APT] Confucius组织投放Hornbill与SunBird伪装宗教及防务聊天应用诱导无障碍权限窃取WhatsApp语音案

* **攻击类型**：国家级 APT 组织移动端定向间谍软件与远控木马（Targeted Android Spyware / RAT） · 第三方商店与直链侧载伪装应用 + 诱导开启无障碍服务（Accessibility Services）与设备管理器权限实现免 Root 窃密与通话录音
* **活跃时间与地区**：Confucius 组织自 2013 年起活跃；移动侧 `SunBird` 最早于 2017 年（甚至较 2017 年 `ChatSpy` 早最多一年）出现并持续至 2018–2019 年，截至 2021 年 2 月已停用；`Hornbill` 截至 2020 年 12 月仍活跃（Lookout 于 2021 年 2 月 11 日联合披露） · 南亚地区（主要针对巴基斯坦本土及赴阿联酋 UAE、印度旅行的巴基斯坦公民，涉及巴基斯坦空军 PAF、巴基斯坦原子能委员会 Pakistan Atomic Energy Commission 等军方与核机构人员，以及克什米尔地区选举官员） · 定量指标：研究者在配置不当的 `SunBird` C2 服务器上获取了 **18 GB** 公开暴露的窃密数据（涵盖 2018–2019 年 5 场行动；其中 6 GB 样本分类统计显示通话记录占 42.4%、收件箱短信占 17.4%、图库照片占 14.0%、WhatsApp 数据库占 12.1%、联系人占 5.4%、通话录音占 4.1% 等）
* **涉事软件与样本**：
  * **威胁组织与恶意家族**：`Confucius` APT（亲印度国家支持威胁组织）；Android 家族 `Hornbill`（疑似源自商业监控工具 `MobileSpy` 同一代码库）、`SunBird`（可溯源至商业间谍软件 `BuzzOut` 的印度开发者，兼具间谍软件与 RAT 能力）及早期移动样本 `ChatSpy`（2017 年）。
  * **伪装应用名称**：`Google Security Framework`、`Falconry Connect`、`Mania Soccer`、`Quran Majeed`（以及伪装宗教阅读、安全聊天与政府通知类应用；均通过第三方应用商店或直接下载链接分发，未上架 Google Play）。
  * **高危权限与机制**：Android 无障碍服务（Accessibility Services）、设备管理器权限（Device Administrator）、麦克风录音、摄像头拍照、地理位置、外部存储读写、通话记录/短信/联系人访问，以及可行时的 `root` 任意命令执行。
  * **C2 基础设施**：
    * Hornbill：`pieupdate[.]online`、`chatk.goldenbirdcoin[.]com`、`cucuchat[.]com`、`samaatv[.]online`、`tea-time[.]link`、`184.154.203[.]90`、`69.175.35[.]98`
    * SunBird：`data10.000webhostapp[.]com`、`global134.000webhostapp[.]com`、`wixten.000webhostapp[.]com`、`sunshinereal.000webhostapp[.]com`、`23.82.19[.]250`
    * Confucius 关联（Windows 协同载荷）：`mlservices[.]online`（`hxxp://mlservices[.]online/content/upgrade`）、`msoffice.user-assist[.]site`、`wordupdate[.]com`（`hxxp://wordupdate[.]com/refresh/content`、`hxxp://wordupdate[.]com/recent/update`）
  * **样本哈希**：
    * Hornbill（SHA-1）：`b6b239ccef57a261a254f5167357dc9096618939`、`1f1bab3c5a60275384083ef9e2a5b9fe6c194a35`、`704579a14a2ee80c89ad12019e19e50eb27dffea`、`3372458b73d3d5c3957a75dfe6cff62c5cd3cd4f`、`77867ddb68b68a340ccdb79bd9d46281d5956fa5`、`c504cef5e0e04b15d21388e6f9cc2c320071d50b`、`0cc49097778372fdf1ba2143e31a8f235342f9c9`
    * SunBird（SHA-1）：`9b684cff07f98083bdb085cb846929ebca2c3df1`、`2ecb5b88b12ba44cfce2f51df7f16fbd4754aea2`、`665d23eda84cd008ccde013bde6a836976bcc4fc`、`a38931d68b26f04a94241f2155bcbf465b3fa99a`、`df5188225ab6de0a6e71635e997c4473c02d6527`、`e01729e5ceb827318e5198a24a12ae6d6bbc4ab3`、`8ae67888befb4f01f216d94f07051fc047150ceb`、`41268c45dc2453469ea8a0a0c615bdb562d1d9de`、`a4161cfe2d6146566094ee979ea893cd2fe3ae72`、`03d199cff2be8667932933d1bcb6bb58d364545a`、`fc2929a021ca1e83f0d87ca9c9c85df0057373e5`、`a6128100cd9c505e12af16a163d4fea35c42808a`、`6b75e6df7744a232a350658ad06e9574483a0b8b`、`be524a5a42b4b3f48f5571311f9be683024b6939`
    * Confucius 关联样本（SHA-256）：`8b535452727edf06280c495b190c10eb0a90522fad1c61cae8bfeef9b84a4879`（`bing.dll`）、`8ecf1c276e10e3f3e9f7bc9e728fde9abea23348a2af6ce70269008d632a412d`、`3ce48f371129a086935b031333387ea73282bda5f22ff78c85ee7f0f5e4625fe`、`1c41a03c65108e0d965b250dc9b3388a267909df9f36c3fefffbd26d512a2126`、`07277c9f33d0ae873c2be3742669594acc18c7aa93ecadb8b2ce9b870baceb2f`、`ea52d6358d53fc79e1ab61f64cb77bb47f773f0aa29223b115811e2f339e85f5`、`686847b331ace1b93b48528ba50507cbf0f9b59aef5b5f539a7d6f2246135424`、`2f5fc653550b0b5d093427263b26892e3468e125686eb41206319c7060212c40`、`b9b5a9fa0ad7f802899e82e103a6c2c699c09390b1a79ae2b357cacc68f1ca8e`、`4500851dad1ac87165fc938fe5034983c10423f800bbc2661741f39e43ab8c8d`、`a3cd781b14d75de94e5263ce37a572cdf5fe5013ec85ff8daeee3783ff95b073`、`59ccfff73bdb8567e7673a57b73f86fc082b0e4eeaa3faf7e92875c35bf4f62c`、`59cd62ad204e536b178db3e2ea10b36c782be4aa4849c10eef8484433a524297`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：定向社会工程诱骗与第三方渠道侧载分发

* **行为序列与强迫交互**：
  1. Confucius 组织围绕巴基斯坦军方（含巴基斯坦空军 PAF）、核机构（巴基斯坦原子能委员会）及克什米尔地区选举官员等涉密/高敏人群开展社会工程诱骗，向目标发送直接下载链接，或在第三方非官方应用商店托管恶意 APK（两款木马均未上架 Google Play 或官方授权商店）。
  2. 恶意代码被封装于外观看似正常的仿冒应用内，其中 `SunBird` 伪装为 `"Google Security Framework"`（系统安全组件）、`"Falconry Connect"`（行业交流类）、`"Mania Soccer"`（体育游戏）及 `"Quran Majeed"`（宗教经文阅读）等应用，亦覆盖安全聊天及政府部门通知主题，诱使目标手动下载安装。
* **真实诱骗原话 / 界面文案**：

> **【伪装应用门面名称】**
> * `"Google Security Framework"`（伪装谷歌安全框架）
> * `"Falconry Connect"`（伪装猎鹰主题交流应用）
> * `"Mania Soccer"`（伪装足球游戏应用）
> * `"Quran Majeed"`（伪装古兰经宗教阅读应用）

#### 阶段 2：安装启动与无障碍/设备管理器权限诱导授权

* **行为序列与强迫交互**：
  1. 受害者从第三方渠道侧载安装并首次运行伪装应用后，应用以消息同步及系统服务配置为由，向目标弹出高危权限申请提示。
  2. 诱导目标在系统设置中手动开启 **Android 无障碍服务（Accessibility Services）**、授予 **设备管理器权限（Device Administrator privileges）**，并批准麦克风录音、摄像头、地理位置、外部存储读写、通话记录及短信读取等权限，从而在无需获取设备 Root 权限的前提下实现深度控制与跨应用信息窃取。
* **真实诱骗原话 / 界面文案**：原文未披露应用内授权弹窗的逐字原话。

#### 阶段 3：免 Root 无障碍界面抓取与加密通话状态嗅探

* **行为序列与强迫交互**：
  1. 获得无障碍服务权限后，`Hornbill` 与 `SunBird` 利用无障碍节点遍历与事件监听机制，持续抓取用户当前正在浏览的屏幕内容、即时通讯软件消息、联系人信息以及状态栏通知，彻底绕过系统加密沙箱与 Root 限制。
  2. 两款木马针对加密通信监控呈现不同侧重：
     - **Hornbill**：偏向被动隐蔽侦察，高度聚焦监控目标的 WhatsApp 活动，通过滥用 Android 无障碍服务主动识别处于活跃状态的 WhatsApp 语音通话（VoIP）并触发录音。
     - **SunBird**：除通过无障碍服务抓取 WhatsApp 与 BlackBerry Messenger（BBM）的消息、联系人与通知外，还可直接录制 WhatsApp VoIP 通话并采集 IMO 即时通讯软件收发内容。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：全量环境监听、本地 SQLite/ZIP 打包回传与远程命令执行

* **行为序列与强迫交互**：
  1. **敏感数据收集与环境窃听**：两款木马均支持执行后台截屏、调用设备摄像头拍照、录制环境与通话音频，并窃取通话记录、联系人、设备元数据（手机号、IMEI/Android ID、机型厂商、Android 版本）、地理位置、外部存储图片及 WhatsApp 语音笔记。`SunBird` 还可额外窃取已安装应用列表、浏览器历史、日历信息，以及 WhatsApp 音频/文档/数据库/语音笔记/图片和 BBM 音频/文档/图片。
  2. **本地暂存与分策略外传**：采集到的信息首先写入本地 `SQLite` 数据库，随后压缩为 `ZIP` 文件上传至 C2 服务器。`Hornbill` 仅在首次运行时上传全量数据，此后仅增量回传新增数据以控制移动流量与电量消耗；`SunBird` 则按固定时间间隔定期向 C2 回传数据。
  3. **远程控制与持久化（SunBird）**：`SunBird` 兼作远程控制木马（RAT），支持从 FTP 共享下载攻击者指定内容、执行攻击者下发的指令，并在条件允许时尝试以 `root` 权限运行任意命令。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（报告原图）：SunBird C2 服务器暴露的 6GB 窃密数据占比统计图（通话记录 42.4%、收件箱短信 17.4%、图库照片 14.0%、WhatsApp 数据库 12.1%、联系人 5.4%、通话录音 4.1% 等）](../../../../assets/report_screenshots/p1_perm/cyble-com-0909f7d969_ea8cc56d.png)

---

### 真实样本静态逆向与代码对抗特征

* **免 Root 通信窃取与状态触发机制（Hornbill / SunBird）**：
  * 两款木马均不依赖 Root 提权漏洞即可窃取加密聊天数据，核心依托 Android `AccessibilityService` 抓取 WhatsApp / BBM 消息正文、联系人与通知，并在检测到 WhatsApp VoIP 通话激活时联动麦克风执行通话录音。
  * 数据在端侧先落地 `SQLite` 数据库并打包为 `ZIP` 再上传；`Hornbill` 采用首次全量 + 后续增量上传策略降低流量与功耗指纹，而 `SunBird` 采用定时轮询回传并集成 FTP 文件下载及 `root` 命令执行能力。
* **同源组织 Windows 端协同投放链路（Cyble 披露）**：
  * 除移动端木马外，Confucius 同期针对 Windows 平台通过特制 Word 文档触发模板注入（Template Injection）下载 RTF 漏洞利用文档，并在 RTF 的 OLE 对象中嵌入恶意 DLL `bing.dll`（SHA-256：`8b535452727edf06280c495b190c10eb0a90522fad1c61cae8bfeef9b84a4879`）。
  * `bing.dll` 导出函数为 `mark`，执行调试器与虚拟机环境检测后连接 `hxxp://mlservices.online/content/upgrade` 下载载荷并释放 `linknew.dll`；最终在启动目录 `%AppData%\Microsoft\Windows\Start Menu\Programs\Startup` 写入指向 `update.exe` 的快捷方式 `update.lnk` 实现持久化后台窃密。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Lookout Unmasks State-Sponsored Android Spyware Tied to India-Pakistan Conflict - Lookout](https://www.lookout.com/news-release/lookout-unmasks-state-sponsored-android-spyware-tied-to-india-pakistan-conflict)
  * [Confucius APT Android Spyware Targets Pakistani and Other South Asian Regions - Cyble](https://cyble.com/blog/confucius-apt-android-spyware-targets-pakistani-and-other-south-asian-regions)
* [Lookout Discovers Novel Confucius APT Android Spyware SunBird & Hornbill Scraping WhatsApp via Accessibility](https://www.lookout.com/threat-intelligence/article/lookout-discovers-novel-confucius-apt-android-spyware-linked-to-india-pakistan-conflict)
