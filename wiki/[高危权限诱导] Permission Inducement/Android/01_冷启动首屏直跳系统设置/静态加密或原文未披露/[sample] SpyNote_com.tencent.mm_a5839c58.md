# [sample] SpyNote 盗用微信包名（com.tencent.mm）与零 DEX 加壳远控样本（a5839c58）

* **攻击类型**：Android 远控木马 / 伪装包名与高危权限诱导（无障碍服务滥用、悬浮窗诱导、短信与通话拦截）
* **活跃时间与地区**：2026 年 11 月 19 日（MalwareBazaar 首次捕获时间 `2026-11-19 14:26:14`） · 目标面向微信生态用户（归档元数据未披露具体地域受害人数与涉案金额）
* **涉事软件与样本**：伪装包名 `com.tencent.mm`（盗用微信官方包名，应用显示名 `app_name` 为空字符串 `""`） · 恶意家族 `SpyNote`（`SpyNote / SpyMax` 系） · 原始样本文件名 `962d4011e0666996c837efa7d750f217.apk`（体积 `3,100,035` 字节） · 签名文件 `META-INF/CERT.RSA` · 高危权限涵盖 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`REQUEST_INSTALL_PACKAGES`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`CALL_PHONE`、`PROCESS_OUTGOING_CALLS`、`CAMERA`、`RECORD_AUDIO`、`NFC`、`QUERY_ALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`WRITE_SETTINGS` · SHA-256 `a5839c587d77a4be3daf4003048adc02a5c65fc52d99bbc349981578f821baa4` · 本地归档路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SpyNote_a5839c587d77_a5839c587d77a4be3daf4003048adc02a5c65fc52d99bbc349981578f821baa4.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyNote_a5839c587d77a4be.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：同批重打包构造与包名伪装侧载

* **行为序列与强迫交互**：
  1. 本样本（`962d4011e0666996c837efa7d750f217.apk`）于 `2026-11-19 14:26:14` 捕获，与同批样本 `19cbb79d` 相比同为 `714` 个归档条目、同一套 99 项权限表、同一伪装包名 `com.tencent.mm` 且均仅保留 `META-INF/CERT.RSA`，体量仅差 `485` 字节，属于同一批次生成的高度同构变体或近似重打包样本。
  2. 样本将应用显示名 `app_name` 置为空字符串 `""`，在侧载安装后于桌面及系统应用列表中实现视觉隐身，降低用户警觉与手动卸载成功率。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：启动诱导与前置风险告警引导（同行为序列界面参照）

* **行为序列与强迫交互**：
  1. 静态资源及元数据检索命中 `accessibility`、`pin`、`install`、`overlay` 等诱骗语义关键词，资源侧密码框特征命中 `login` 单串。
  2. 参照同行为序列的权限诱导流转模式，恶意应用在启动后常以伪造系统安全扫描告警、更新提示或省电清理文案制造风险紧迫感，引导受害者点击跳转至权限设置流程（本样本 `dex_count=0`，实际运行期文案无法从静态包直接解析）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（本机实拍 · 同行为序列界面参照）：伪造系统安全扫描与设备告警前置诱导流转参照（画面实景：8 步真机状态流转，伪装杀毒扫描告警页显示 RISKY/IN DANGER 风险提示并诱导点击底部 GRANT/ENABLE NOW 开启高危防护权限）](../../../../assets/samples/android/282a4dcdc285_utg_storyboard.png)

#### 阶段 3：高危权限申请与系统无障碍/后台保活授权

* **行为序列与强迫交互**：
  1. 样本刻意使用 `minSdk=16`、`targetSdk=25`（低于 Android 8.0 严格后台与运行时权限收紧基线），并声明高达 99 项权限，底层关键字检测命中 `BIND_ACCESSIBILITY_SERVICE` 与 `AccessibilityService`。
  2. 配合 `SYSTEM_ALERT_WINDOW`（悬浮窗）、`REQUEST_INSTALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 与 `WRITE_SETTINGS`，诱导受害者放行后台保活与高危控制权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：远控音视频采集与全量通信窃密能力

* **行为序列与强迫交互**：
  1. 清单注册的核心组件包含 `com.example.reverseshell2.mainService`、`com.example.reverseshell2.jobScheduler`、`com.example.reverseshell2.Payloads.videoRecorder`、`com.example.reverseshell2.Payloads.audioManager`、`genoms.filter.mega.SCRActivity` 与 `android.support.dexpro.CopyClip` 等远控载荷模块。
  2. 在声明 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`CALL_PHONE`、`PROCESS_OUTGOING_CALLS`、`CAMERA`、`RECORD_AUDIO`、`NFC` 与 `QUERY_ALL_PACKAGES` 后，样本在能力边界上支持环境音视频录制、短信收发拦截、通话劫持及二次载荷投递（受限于 `dex_count=0`，具体远控协议与触发逻辑无法在静态层验证）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **包结构与静态遮蔽特征**：
  * 归档共 `714` 个条目，体积 `3,100,035` 字节；`minSdk=16`、`targetSdk=25`；`Flutter libapp.so = False`、`UniApp = False`、内置 WebView 资产 = `False`。
  * `dex_count=0` 且无 `.so` 原生库，仅含 `META-INF/CERT.RSA` 单签名文件；未提取到明文外联 URL，代码逻辑处于静态遮蔽状态。
* **高危权限清单（共 99 项，关键项摘录）**：
  * `BIND_ACCESSIBILITY_SERVICE`、`AccessibilityService`（底层权限关键字命中；常规清单服务项字段标示 `False`，无独立 XML 配置文件）
  * `android.permission.SYSTEM_ALERT_WINDOW`、`android.permission.REQUEST_INSTALL_PACKAGES`、`android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`android.permission.FOREGROUND_SERVICE`、`WRITE_SETTINGS`
  * `android.permission.READ_SMS`、`android.permission.RECEIVE_SMS`、`android.permission.SEND_SMS`、`android.permission.READ_CONTACTS`
  * `android.permission.CALL_PHONE`、`android.permission.PROCESS_OUTGOING_CALLS`、`android.permission.CAMERA`、`android.permission.RECORD_AUDIO`、`android.permission.NFC`、`android.permission.QUERY_ALL_PACKAGES`
* **核心组件拓扑（Activities 与 Services 实测枚举）**：
  * **Activities（前 12 个）**：
    * `genoms.filter.mega.Wakeup`
    * `com.appser.refermwatershedqhelicopterrargumentslhellfownerksurveysespeechzfreighttfireplaceyiraqiqoccurreda18`
    * `genoms.filter.mega.SCRActivity`
    * `com.appser.logicmdragisymposiumbkeyboardsxnetworksqbroughtbtrainthereinzmessageychecklistbcharacterizedz19`
    * `android.support.dexpro.CopyClip`
    * `genoms.filter.mega.NRWOhDmSyyuhe3281`
    * `genoms.filter.mega.IEgdaMqI3283`
    * `genoms.filter.mega.MnIhJcslC3289`
    * `com.system.myapplication.MainActivty`
    * `com.system.myapplication.Jvm.LocalFragment`
    * `com.appser.fpkintensivefnearestxvirginiaoliableehostedtfathersyspeaklprisoneroinvestigatefcontainereelephante24`
    * `com.appser.straightbgettingcpurpleigoogleklonemlowestbordinarygamateurjalbaniafcapertrainedxbreedwrgh17`
  * **Services（前 10 个）**：
    * `genoms.filter.mega.cSuevkiVJ3290`
    * `com.example.reverseshell2.jobScheduler`
    * `com.example.reverseshell2.Payloads.videoRecorder`
    * `com.appser.vegetablenemissionswobjemonroeamarkedvtitlegcrawfordbexportsosubmissionsarefinancekpcsxasciix33`
    * `com.appser.weddingcmetalliccpositionjsimpsonsnpointeddparentalqlionsgairskypesaluminumaevaluatedntrendq22`
    * `com.example.reverseshell2.mainService`
    * `com.example.reverseshell2.Payloads.audioManager`
    * `com.appser.membershipveuropevnoseifeaturedwchiefltahoevtitansasacrificeaendlcombinevkeptbelementaryapreferencew32`
    * `com.appser.myworker`
    * `genoms.filter.mega.BSRXELBBSihL3285`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MalwareBazaar 样本档案（a5839c587d77a4be3daf4003048adc02a5c65fc52d99bbc349981578f821baa4）](https://bazaar.abuse.ch/sample/a5839c587d77a4be3daf4003048adc02a5c65fc52d99bbc349981578f821baa4/)
* **真实下载样本**：
  * MalwareBazaar：`https://bazaar.abuse.ch/sample/a5839c587d77a4be3daf4003048adc02a5c65fc52d99bbc349981578f821baa4/`
  * 完整 SHA-256：`a5839c587d77a4be3daf4003048adc02a5c65fc52d99bbc349981578f821baa4`
  * 本地样本总库路径：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SpyNote_a5839c587d77_a5839c587d77a4be3daf4003048adc02a5c65fc52d99bbc349981578f821baa4.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyNote_a5839c587d77a4be.apk`
