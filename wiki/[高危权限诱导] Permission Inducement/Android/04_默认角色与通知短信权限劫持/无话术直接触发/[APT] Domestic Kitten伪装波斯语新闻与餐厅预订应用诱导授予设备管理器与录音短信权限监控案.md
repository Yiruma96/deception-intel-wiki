# [APT] Domestic Kitten伪装波斯语餐厅在线点餐、新闻与安全工具应用诱导高危权限监控案

* **攻击类型**：APT 移动监控软件投递 · 伪装应用诱骗与高危权限窃密（通过伊朗博客、Telegram 频道及短信链接投放重打包或仿冒 Android 应用，在前台正常展示餐厅点餐、壁纸、波斯语诗歌/宗教或新闻内容作掩护，后台借助 `FurBall` 植入体窃取短信、通知、通话/环境录音、位置与本地媒体文件）
* **活跃时间与地区**：2017 年 6 月至 2021 年 2 月 8 日 Check Point 披露（该行动最早于 2018 年被 Check Point 首次披露；报告发布时含 10 轮独立战役，其中 `hass`、`oth`、`mmh`、`msd` 共 4 轮仍处于活跃状态，最近一轮 `hass` 战役始于 2020 年 11 月） · 伊朗及全球多地（主要监控伊朗国内异见人士、反对派力量、ISIS 支持者、伊朗库尔德少数族裔等群体，受害者亦分布于美国、英国、巴基斯坦、阿富汗、土耳其等；追踪到 2 个位于伊朗德黑兰 `94.182.215.98` 和卡拉季 `188.158.60.100` 的 IP 疑用于向 C2 下发指令） · 原文披露定量指标：10 轮独立战役累计针对 **1,200 余名个人目标**，造成 **600 余次成功感染**；附录披露 **18 个伪装载体/包名** 与 **27 个样本 SHA-256 哈希**
* **涉事软件与样本**：
  * **威胁组织与恶意家族**：APT-C-50（`Domestic Kitten` 监控行动，归因关联伊朗政府），植入体 **FurBall**（基于 GitHub 开源商业家长控制软件 **KidLogger** 源码改造）
  * **伪装应用载体与包名（Check Point Appendix 1 完整清单）**：
    * `com.mohsen`：仿冒伊朗德黑兰餐厅 `Mohsen Restaurant` 在线点餐应用（`hass` 战役）
    * `com.intense.pub1.sbgs`：`Islamic Caliphate`（伊斯兰哈里发国）壁纸应用
    * `com.clem.isisnews`：`ISIS News Watch` 新闻应用
    * `com.apps.amaq`：`Amaq News Agency Application`（阿马克新闻社应用，报道 ISIS Amaq 动态）
    * `com.majorityapps.exoticflowers`：重打包自 Google Play 合法游戏 `Exotic Flowers`（`mmh` 战役）
    * `com.ssd.vipre`：仿冒安全产品 `VIPRE Mobile Security`
    * `com.andriod.browser`：仿冒 `"mobile secured browser"` 安全浏览器
    * `ir.mservices.market`：仿冒伊朗 Android 应用市场 `MyKet`
    * `Iranian Woman Ninja`：壁纸应用
    * 波斯语诗歌、文化与宗教题材应用：`air.com.arsnetworks.poems.moshiri`（波斯诗歌）、`air.com.arsnetworks.poems.sohrab`（波斯诗歌）、`ir.hawijapp.myhafez`（波斯诗歌）、`com.nidayehaq`（宗教应用）、`com.ramadan.kareem.app`（斋月图片）、`ir.hukmi.moanzalalloh`（“Judgment by what Alla has revealed”）、`org.microemu.android.ir.mjface.toolkit.Midlet`（“Omar Farouq”）、`com.hamgaam.shahnamef`（“The Book of Kings”）、`ir.korosh.kabir` 与 `com.kabood.koroshkabir`（“Cyrus the Great”）
  * **C2 基础设施**：`hXXp://www[.]firmwaresystemupdate[.]com/<campaign>/`（按 URI 路径区分各轮战役，如 `hass`、`or`、`mat`、`hj`、`oth`、`hr`、`maj`、`mmh`、`msd`、`grt`，包含接口 `answer.php`、`get-function.php`、`upload-file.php`）、`appsoftupdate[.]com`；操作者关联 IP `94.182.215.98`（德黑兰）、`188.158.60.100`（卡拉季）
  * **关键权限与系统机制**：`BOOT_COMPLETED` 开机自启广播、`NotificationListenerService`（`NotificationObserverService` 监听设备全量通知）、麦克风环境录音、指定摄像头视频录制、通话录音、短信读取及指定号码记录删除、通话记录/通讯录/浏览器历史/设备账号/定位/外置存储（SD 卡）文件窃取与剪贴板监控
  * **27 个样本 SHA-256 哈希**：
    * `b1df569ad4686e16ec0c661733d56778f59cdb78207a3c2ad66df9b9828c84ab`、`68a1452172636b081873b9f7c1ae3794035c4ff50d5538b656caf07016b74d07`、`02d6ca25b2057f181af96d2837486b26231eaa496defdf39785b5222014ef209`、`290d70472f4b00a1cf01f5c1311aacffaa39057bb1c826c99419999ccef7ae53`、`039fc34ace1012eff687f864369540b9085b167f0d66023f3b94f280a7fdf8b7`、`7f603216a0a7bae2c8cec65a800608ac22cfff8cd98c699677e44d36267a9798`、`54479fbb2f3c8c16714e526925537e738b1b586310c8d15ce10f33327392e879`、`d90168d1f3568b5909d2e14288300ede298f6c663b51e883e7eb5d8d70277423`、`ccef7ca705b899fe337eda462d38216c414c0cfe41052dec102c8f6d8876ad8a`、`8324266e25d6a8dbc6e561e035b9e713c3bd339ba9bb5e5b9d4f0821a0262510`、`3d41830f943c31f69eb6ed7804cc18b289ba2172d258bd118a8503d120318d63`、`53e00f1e8d2d6aa2d8a0eda2bf2d924fbc6f67db12ac3238d7c4b4520de7fadc`、`ca730b8b355e44919629a958d940e77eb1b4cd0c1bbe2ab94a963222f2723f57`、`f1728125f37ca8738b19b418a3fe896e9bdcde5aed6559db3eea55f4e17602c4`、`5787723b2221464337e6bbe4200aab912f1f711447224e4e6c4c96c451ff41bf`、`e069bcd473c83b937db46243dd53e8856b5be6d0ade880c0ec61107054a7e32e`、`48d642c2c77eeabff36249c59ce397a9ee5f3d825d735f839c5c05939499406e`、`1dc12c6a44852023f1687f9f31a9e58dc7ce96d492a58a3e87dec5aa8f45ba92`、`4580980a6fb65ea1501464d36306c24d341189e84500562c5a3ac844f9a79525`、`a5b5f6027b463d82fded3c38153086d5accc466df33123070ea541e62124b943`、`a3797856766fef6651f8c679febd12378fc3196c5cc74923d90377045107700d`、`9156f5bd322306c9038a3bc830e53e7b13c272e121fb70b3b8d7d9968fb97e4f`、`88d03e683c01d9979c752844579bd367892edbbdc876b03df8e1d09412f761c5`、`bd7779e6100e07b3eae67bfcdc53f1f08468651240229e284cca60e2b953496b`、`62a48bcb2d2f22017ce67b853654903464c19892a07a3c0ca020048cb049f0cd`、`e7a6925f0fe03108b965a3cf9f2fe1204add376ecde68bafd872e9d828d762e9`、`53ed971b48ae0b2ff6bcdd7bf4e8970d6eac3e7cdcd3ae6fa05860b9e5ac58ee`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：多渠道定向投递与话题诱饵分流

* **行为序列与强迫交互**：
  1. 自 2017 年 6 月起，APT-C-50 在 10 轮独立监控战役（`grt`、`msd`、`mmh`、`maj`、`hr`、`oth`、`hj`、`mat`、`or`、`hass`）中针对伊朗境内异见人士、反对派、ISIS 支持者与库尔德少数族裔等目标群体，量身定制至少 18 类本土化伪装应用，涵盖伊朗餐厅在线点餐（德黑兰 `Mohsen Restaurant`）、安全软件（`VIPRE Mobile Security`、安全浏览器）、本土应用商店（`MyKet`）、重打包休闲游戏（`Exotic Flowers`）、波斯诗歌与宗教读物及 ISIS 新闻/壁纸应用。
  2. 不同战役采用差异化投递渠道：在部分战役中直接向目标手机发送包含恶意 APK 下载链接的短信（SMS）；在另一部分战役中利用伊朗本地博客网站公开托管恶意安装包，或通过 Telegram 频道向特定受众群组传播安装文件。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * Check Point 报告指出，受害者通过多种渠道被诱导安装恶意应用（`victims are lured to install a malicious application by multiple vectors`），包括伊朗本地博客站点、Telegram 频道以及附带恶意应用下载链接的短信，借宗教、波斯文学、知名餐厅服务及安全工具等合法或特定受众关注的外壳掩盖监控意图。

#### 阶段 2：安装激活、开机自启挂载与通知监听初始化

* **行为序列与强迫交互**：
  1. 受害者侧载安装恶意应用并首次运行后，`FurBall` 植入体立即注册监听系统开机完成事件（`BOOT_COMPLETED`）的广播接收器；每次设备启动时，该接收器都会调用 `startService` 方法拉起恶意核心服务。
  2. `startService` 同步初始化 `settings` 配置对象（写入主备 C2 地址、功能允许标志位、指令拉取频率及用于隐藏特定号码短信/通话记录的 `HiddenNumber` 参数），并启动基于 Android `NotificationListenerService` 的 `NotificationObserverService` 组件，用于接管并读取设备收到的所有应用通知。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体诱骗弹窗文案。

#### 阶段 3：前台正常渲染掩护界面降低目标戒心

* **行为序列与强迫交互**：
  1. 为长期隐蔽驻留并打消目标怀疑，恶意应用在前台完整呈现与所伪装主题相符的正常界面与交互功能：在 `hass` 战役（2020 年 11 月启动）中，`com.mohsen` 展示伊朗德黑兰 `Mohsen Restaurant` 的波斯语在线点餐品牌页面；在 `mmh` 战役中，重打包的 `Exotic Flowers` 保留 Google Play 原版游戏体验；`com.intense.pub1.sbgs` 则展示宗教极端主义主题图库并提供 `"Set Wallpaper"` 按钮供用户更换壁纸。
  2. 受害者在正常浏览餐厅页面、游玩重打包游戏或设置壁纸期间，完全无法感知后台 `FurBall` 服务已经激活运行。
* **真实诱骗原话 / 界面文案**：

> **【伪装应用前台界面文案】**
> * `com.mohsen` 前台界面：`"mohsen-restaurant"`、`سفارش آنلاین محسن`（波斯语：“Mohsen 在线点餐”）/ `"mohsen restaurant"`
> * `com.intense.pub1.sbgs` 前台界面：`دولة خلافة الاسلامية`（阿拉伯语：“伊斯兰哈里发国”）、`"Set Wallpaper"`（“设为壁纸”）

![阶段 3 实景（报告原图）：hass 战役中伪装德黑兰 Mohsen 餐厅在线点餐应用（com.mohsen）的前台掩护界面](../../../../assets/report_screenshots/p1_perm/research-checkpoint-com-b0c881e120_e8c73809.png)

![阶段 3 实景（报告原图）：mmh 战役中伪装伊斯兰哈里发国壁纸应用（com.intense.pub1.sbgs）的前台掩护界面](../../../../assets/report_screenshots/p1_perm/research-checkpoint-com-b0c881e120_ee56c9d8.png)

#### 阶段 4：后台多线程窃密、音视频拾音与定向痕迹抹除

* **行为序列与强迫交互**：
  1. **启动全量画像回传与剪贴板/顶层窗口监控**：初始化完成后，`FurBall` 调用 `sendStartup` 立即收集设备硬件信息、通讯录、通话记录、已登录账号、浏览器历史记录及 SD 卡文件列表；随后启动剪贴板监控器（实时捕获复制内容）与前台置顶应用监控器（记录当前活跃应用 Activity）。
  2. **三线程维持保活与媒体定时外传**：恶意代码派生 3 个后台线程——线程 1 默认每隔 20 秒定期向 C2 服务器回传本地视频、照片与通话录音等媒体文件；其余 2 个保活线程持续访问 `<C&C Address>/<campaign>/answer.php`，向操作者实时汇报设备在线活跃状态。
  3. **Command Manager 拉取远控指令实施实时监控与消痕**：命令管理器定期请求 `<C&C>/<campaign>/get-function.php` 接收指令，支持按需窃取特定文件上传至 `upload-file.php`（`Get~~~File`）、抓取定位（`Get~~~Location`）、获取全部通知（`Get~~~AllNotif`）与短信（`Get~~~AllSms`）、触发麦克风环境录音（`Take~~~Audio`）、调用指定摄像头录制视频（`Take~~~Video`）及开启通话录音（`Take~~RecordCall`）；此外还可通过 `Delete~~~SMS` 与 `Delete~~~Call` 抹除配置中 `HiddenNumber` 指定号码的短信和通话记录，或通过 `Reset~~~AllCommand` 删除全部日志与媒体缓存并重置配置以逃避追查。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体诱骗话术（均在后台静默或由 C2 指令远程触发）。

---

### 真实样本静态逆向与代码对抗特征

* **开源商业监控软件（KidLogger）血缘与架构改造**：
  * Check Point 对比源码确认，`FurBall` 基于 GitHub 上公开的商业家长控制软件 **KidLogger** 源码二次开发，共用大量基础收集逻辑，但做了两项关键改造：① 新增独立 `settings` 配置更新机制，支持通过 C2 指令动态调整配置参数；② 将 KidLogger 原先基于 Android `Service` 组件的运行方式改写为基于普通线程（plain threads）调度执行，以适应后台隐蔽保活与并发上传。
* **10 轮战役时间线与 C2 路径区分机制**：
  * 几乎所有战役共用 `hXXp://www[.]firmwaresystemupdate[.]com` 基础设施（另含备选域名 `appsoftupdate[.]com`），以 URL 路径中的战役标识段区分受害者批次：`grt`（2017-06 至 2019-09）、`msd`（2017-06 起持续活跃）、`mmh`（2017-07 起持续活跃）、`maj`（2017-10 至 2019-06）、`hr`（2017-10 至 2017-11）、`oth`（2018-06 起持续活跃）、`hj`（2019-05 至 2020-04）、`mat`（2019-12 至 2020-07）、`or`（2020-05 至 2020-06）、`hass`（2020-11 起持续活跃）。
* **C2 通信协议与完整远控指令集**：
  * 心跳与拉取接口：`<C&C>/<campaign>/answer.php`（保活）、`<C&C>/<campaign>/get-function.php`（拉取命令）、`<C&C>/<campaign>/upload-file.php`（文件上传）。
  * 协议分隔符：多条命令间以 `"==="` 分隔，命令名与参数间以 `"~~~"` 分隔（注：`Take~~RecordCall` 原文代码记录为双波浪线 `~~`）。
  * 全量指令映射：`NoCommand`（无操作）、`Time`（获取设备本地时间）、`Set`（将参数 1 指定的配置项更新为参数 2 的值）、`Get~~~AllLog`（日志）、`Get~~~AllNotif`（通知）、`Get~~~AllContact`（通讯录）、`Get~~~AllFile`（SD 卡根目录全文件清单）、`Get~~~AllSms`（短信）、`Get~~~AllCall`（通话记录）、`Get~~~AllApp`（已安装应用列表）、`Get~~~AllBrowser`（浏览历史）、`Get~~~AllAccount`（设备存储用户账号）、`Get~~~AllSettings`（FurBall 当前配置）、`Get~~~Location`（当前位置）、`Get~~~HardwareInfo`（硬件信息）、`Get~~~File`（上传指定文件）、`Take~~~Audio`（按指定时长麦克风录音）、`Take~~~Video`（按指定摄像头 ID 与时长录像）、`Take~~RecordCall`（开启持续通话录音）、`Delete~~~SMS`（删除 `HiddenNumber` 对应短信）、`Delete~~~Call`（删除 `HiddenNumber` 对应通话记录）、`Delete~~~File`（删除指定路径文件）、`Reset~~~AllCommand`（清空所有日志与媒体文件并重置为默认配置）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Domestic Kitten – An Inside Look at the Iranian Surveillance Operations](https://research.checkpoint.com/2021/domestic-kitten-an-inside-look-at-the-iranian-surveillance-operations)
* 本地真实样本总库归档（SHA-256 `039fc34ace1012eff687f864369540b9085b167f0d66023f3b94f280a7fdf8b7`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Unknown_039fc34ace1012eff687f864369540b9085b167f0d66023f3b94f280a7fdf8b7.zip`；静态特征：SYSTEM_ALERT_WINDOW, READ_SMS, READ_CONTACTS, RECEIVE_BOOT_COMPLETED
* 本地真实样本总库归档（SHA-256 `1dc12c6a44852023f1687f9f31a9e58dc7ce96d492a58a3e87dec5aa8f45ba92`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Unknown_1dc12c6a44852023f1687f9f31a9e58dc7ce96d492a58a3e87dec5aa8f45ba92.zip`；静态特征：READ_SMS, READ_CONTACTS, NFC, FOREGROUND_SERVICE, RECEIVE_BOOT_COMPLETED
* 本地真实样本总库归档（SHA-256 `290d70472f4b00a1cf01f5c1311aacffaa39057bb1c826c99419999ccef7ae53`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Unknown_290d70472f4b00a1cf01f5c1311aacffaa39057bb1c826c99419999ccef7ae53.zip`；静态特征：SYSTEM_ALERT_WINDOW, BIND_DEVICE_ADMIN, READ_SMS, RECEIVE_SMS, SEND_SMS, READ_CONTACTS
* 本地真实样本总库归档（SHA-256 `3d41830f943c31f69eb6ed7804cc18b289ba2172d258bd118a8503d120318d63`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Unknown_3d41830f943c31f69eb6ed7804cc18b289ba2172d258bd118a8503d120318d63.zip`；静态特征：READ_SMS, READ_CONTACTS, RECEIVE_BOOT_COMPLETED
* 本地真实样本总库归档（SHA-256 `02d6ca25b2057f181af96d2837486b26231eaa496defdf39785b5222014ef209`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Unknown_02d6ca25b2057f181af96d2837486b26231eaa496defdf39785b5222014ef209.zip`；静态特征：READ_SMS, READ_CONTACTS, FOREGROUND_SERVICE, RECEIVE_BOOT_COMPLETED
* 本地真实样本总库归档（SHA-256 `53ed971b48ae0b2ff6bcdd7bf4e8970d6eac3e7cdcd3ae6fa05860b9e5ac58ee`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Unknown_53ed971b48ae0b2ff6bcdd7bf4e8970d6eac3e7cdcd3ae6fa05860b9e5ac58ee.zip`
* 本地真实样本总库归档（SHA-256 `53e00f1e8d2d6aa2d8a0eda2bf2d924fbc6f67db12ac3238d7c4b4520de7fadc`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Unknown_53e00f1e8d2d6aa2d8a0eda2bf2d924fbc6f67db12ac3238d7c4b4520de7fadc.zip`；静态特征：READ_SMS, READ_CONTACTS, RECEIVE_BOOT_COMPLETED
* 本地真实样本总库归档（SHA-256 `5787723b2221464337e6bbe4200aab912f1f711447224e4e6c4c96c451ff41bf`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Unknown_5787723b2221464337e6bbe4200aab912f1f711447224e4e6c4c96c451ff41bf.zip`；静态特征：READ_SMS, READ_CONTACTS, FOREGROUND_SERVICE, CAMERA, RECEIVE_BOOT_COMPLETED
* 本地真实样本总库归档（SHA-256 `62a48bcb2d2f22017ce67b853654903464c19892a07a3c0ca020048cb049f0cd`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Unknown_62a48bcb2d2f22017ce67b853654903464c19892a07a3c0ca020048cb049f0cd.zip`；静态特征：BIND_NOTIFICATION_LISTENER_SERVICE, READ_SMS, READ_CONTACTS, FOREGROUND_SERVICE, RECEIVE_BOOT_COMPLETED
* 本地真实样本总库归档（SHA-256 `68a1452172636b081873b9f7c1ae3794035c4ff50d5538b656caf07016b74d07`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Unknown_68a1452172636b081873b9f7c1ae3794035c4ff50d5538b656caf07016b74d07.zip`；静态特征：READ_SMS, READ_CONTACTS, NFC, RECORD_AUDIO, CAMERA, RECEIVE_BOOT_COMPLETED
* 本地真实样本总库归档（SHA-256 `8324266e25d6a8dbc6e561e035b9e713c3bd339ba9bb5e5b9d4f0821a0262510`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Unknown_8324266e25d6a8dbc6e561e035b9e713c3bd339ba9bb5e5b9d4f0821a0262510.zip`；静态特征：READ_SMS, READ_CONTACTS, RECEIVE_BOOT_COMPLETED
* 本地真实样本总库归档（SHA-256 `7f603216a0a7bae2c8cec65a800608ac22cfff8cd98c699677e44d36267a9798`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Unknown_7f603216a0a7bae2c8cec65a800608ac22cfff8cd98c699677e44d36267a9798.zip`；静态特征：READ_SMS, READ_CONTACTS, RECORD_AUDIO, CAMERA, RECEIVE_BOOT_COMPLETED
* 本地真实样本总库归档（SHA-256 `9156f5bd322306c9038a3bc830e53e7b13c272e121fb70b3b8d7d9968fb97e4f`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Unknown_9156f5bd322306c9038a3bc830e53e7b13c272e121fb70b3b8d7d9968fb97e4f.zip`；静态特征：READ_SMS, RECEIVE_SMS, READ_CONTACTS, RECORD_AUDIO, CAMERA, RECEIVE_BOOT_COMPLETED
* 本地真实样本总库归档（SHA-256 `88d03e683c01d9979c752844579bd367892edbbdc876b03df8e1d09412f761c5`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Unknown_88d03e683c01d9979c752844579bd367892edbbdc876b03df8e1d09412f761c5.zip`
* 本地真实样本总库归档（SHA-256 `a3797856766fef6651f8c679febd12378fc3196c5cc74923d90377045107700d`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Unknown_a3797856766fef6651f8c679febd12378fc3196c5cc74923d90377045107700d.zip`；静态特征：BIND_NOTIFICATION_LISTENER_SERVICE, READ_SMS, READ_CONTACTS, NFC, FOREGROUND_SERVICE, RECEIVE_BOOT_COMPLETED
* 本地真实样本总库归档（SHA-256 `b1df569ad4686e16ec0c661733d56778f59cdb78207a3c2ad66df9b9828c84ab`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Unknown_b1df569ad4686e16ec0c661733d56778f59cdb78207a3c2ad66df9b9828c84ab.zip`；静态特征：READ_SMS, READ_CONTACTS, FOREGROUND_SERVICE, CAMERA, RECEIVE_BOOT_COMPLETED
* 本地真实样本总库归档（SHA-256 `a5b5f6027b463d82fded3c38153086d5accc466df33123070ea541e62124b943`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Unknown_a5b5f6027b463d82fded3c38153086d5accc466df33123070ea541e62124b943.zip`；静态特征：READ_SMS, READ_CONTACTS, REQUEST_IGNORE_BATTERY_OPTIMIZATIONS, RECEIVE_BOOT_COMPLETED
* 本地真实样本总库归档（SHA-256 `bd7779e6100e07b3eae67bfcdc53f1f08468651240229e284cca60e2b953496b`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Unknown_bd7779e6100e07b3eae67bfcdc53f1f08468651240229e284cca60e2b953496b.zip`
* 本地真实样本总库归档（SHA-256 `ccef7ca705b899fe337eda462d38216c414c0cfe41052dec102c8f6d8876ad8a`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Unknown_ccef7ca705b899fe337eda462d38216c414c0cfe41052dec102c8f6d8876ad8a.zip`；静态特征：SYSTEM_ALERT_WINDOW, READ_SMS, READ_CONTACTS, FOREGROUND_SERVICE, RECEIVE_BOOT_COMPLETED
* 本地真实样本总库归档（SHA-256 `d90168d1f3568b5909d2e14288300ede298f6c663b51e883e7eb5d8d70277423`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Unknown_d90168d1f3568b5909d2e14288300ede298f6c663b51e883e7eb5d8d70277423.zip`；静态特征：READ_SMS, READ_CONTACTS, FOREGROUND_SERVICE, RECEIVE_BOOT_COMPLETED
* 本地真实样本总库归档（SHA-256 `e7a6925f0fe03108b965a3cf9f2fe1204add376ecde68bafd872e9d828d762e9`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Unknown_e7a6925f0fe03108b965a3cf9f2fe1204add376ecde68bafd872e9d828d762e9.zip`；静态特征：BIND_NOTIFICATION_LISTENER_SERVICE, READ_SMS, RECEIVE_SMS, READ_CONTACTS, FOREGROUND_SERVICE, RECORD_AUDIO
* 本地真实样本总库归档（SHA-256 `f1728125f37ca8738b19b418a3fe896e9bdcde5aed6559db3eea55f4e17602c4`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Unknown_f1728125f37ca8738b19b418a3fe896e9bdcde5aed6559db3eea55f4e17602c4.zip`；静态特征：READ_SMS, READ_CONTACTS, NFC, FOREGROUND_SERVICE, RECEIVE_BOOT_COMPLETED
* 本地真实样本总库归档（SHA-256 `e069bcd473c83b937db46243dd53e8856b5be6d0ade880c0ec61107054a7e32e`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Unknown_e069bcd473c83b937db46243dd53e8856b5be6d0ade880c0ec61107054a7e32e.zip`；静态特征：READ_SMS, READ_CONTACTS, RECEIVE_BOOT_COMPLETED
