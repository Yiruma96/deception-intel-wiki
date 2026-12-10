# [sample] SpyNote 盗用微信包名（com.tencent.mm）与零 DEX 加壳远控样本（19cbb79d）

* **攻击类型**：Android 远控木马 / 伪装包名与高危权限诱导（无障碍服务滥用、悬浮窗诱导、短信与通话拦截）
* **活跃时间与地区**：2026 年 11 月 19 日（MalwareBazaar 首次捕获时间 `2026-11-19 14:26:24`） · 目标面向微信生态用户（归档元数据未披露具体地域受害人数与涉案金额）
* **涉事软件与样本**：伪装包名 `com.tencent.mm`（盗用微信官方包名，应用显示名 `app_name` 为空字符串 `""`） · 恶意家族 `SpyNote`（`SpyNote / SpyMax` 系） · 原始样本文件名 `c878f4fd98ccf64775a0b0a6e9f558b0.apk`（体积 `3,100,520` 字节） · 签名文件 `META-INF/CERT.RSA` · 高危权限涵盖 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`REQUEST_INSTALL_PACKAGES`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`CALL_PHONE`、`PROCESS_OUTGOING_CALLS`、`CAMERA`、`RECORD_AUDIO`、`NFC`、`QUERY_ALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`WRITE_SETTINGS` · SHA-256 `19cbb79dabd98b893fdfb56aa6c053abad9bb6c1e99b76f70daae9cfad2bfbe4` · 本地归档路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SpyNote_19cbb79dabd9_19cbb79dabd98b893fdfb56aa6c053abad9bb6c1e99b76f70daae9cfad2bfbe4.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyNote_19cbb79dabd98b89.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：包名伪装与侧载分发

* **行为序列与强迫交互**：
  1. 攻击者构建并分发恶意 APK（`c878f4fd98ccf64775a0b0a6e9f558b0.apk`），将清单包名硬编码设置为微信官方包名 `com.tencent.mm`，但使用非腾讯官方证书（`META-INF/CERT.RSA`）签署，并把应用显示名称 `app_name` 留空。
  2. 受害者通过第三方渠道侧载安装后，由于应用显示名称为空且系统列表中易被误认为正常应用或难以辨识，增加了后续人工排查与卸载定位的难度。
  3. 静态样本包内 `dex_count=0` 且无 `.so` 文件，明文载荷与外联 C2 地址未直接暴露在未加密资源中，须在运行期加载释放。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：启动诱导与前置告警引导（同行为序列界面参照）

* **行为序列与强迫交互**：
  1. 样本静态资源及元数据检索命中 `accessibility`、`pin`、`install`、`overlay` 等诱骗语义关键词，资源侧密码框特征仅检出 `login` 单串。
  2. 结合 `SpyNote` 家族在同行为序列下的交互模式，木马启动后通常以系统安全故障告警、版本更新或设备性能优化提示制造紧迫感，引导受害者点击确认并跳转至系统权限设置页面（由于本样本静态包内 `dex_count=0`，实际渲染文案未能从字节码直接提取）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（本机实拍 · 同行为序列界面参照）：伪造系统安全扫描与设备告警前置诱导流转参照（画面实景：8 步真机状态流转，伪装杀毒扫描告警页显示 RISKY/IN DANGER 风险提示并诱导点击底部 GRANT/ENABLE NOW 开启高危防护权限）](../../../../assets/samples/android/282a4dcdc285_utg_storyboard.png)

#### 阶段 3：高危权限请求与系统无障碍/悬浮窗接管

* **行为序列与强迫交互**：
  1. 样本 `targetSdk=28`（`minSdk=16`），并在 `AndroidManifest.xml` 中声明高达 99 项权限，底层权限关键词同时命中 `BIND_ACCESSIBILITY_SERVICE` 与 `AccessibilityService`。
  2. 在申请 `SYSTEM_ALERT_WINDOW`（悬浮窗）及 `REQUEST_INSTALL_PACKAGES`（未知来源安装）等能力后，引导或迫使受害者为该无名条目开启系统无障碍服务或多项敏感运行时权限。
  3. 配合 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 与 `FOREGROUND_SERVICE`，将进程维持在后台高优先驻留状态，降低被系统回收或用户感知的概率。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：远控指令执行与多维敏感数据窃密能力

* **行为序列与强迫交互**：
  1. 从清单注册的组件拓扑可见，样本包含远控与载荷服务组件（如 `com.example.reverseshell2.Payloads.audioManager`、`genoms.filter.mega.SCRActivity`、`android.support.dexpro.CopyClip`、`com.system.myapplication.Godzilla` 等），具备屏幕活动、剪贴板与音频采集相关模块命名特征。
  2. 依据清单声明的 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`CALL_PHONE`、`PROCESS_OUTGOING_CALLS`、`CAMERA`、`RECORD_AUDIO` 与 `NFC` 等权限，木马在获权后具备拦截短信验证码、窃取通讯录、劫持通话、录制音视频及静默派发二次载荷的能力（注：受限于 `dex_count=0`，上述组件的具体运行期调用逻辑尚未在静态反编译阶段直接还原）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **基础包体与零 DEX 对抗边界**：
  * 归档共 `714` 个 ZIP 条目，体积 `3,100,520` 字节；`minSdk=16`、`targetSdk=28`；`Flutter libapp.so = False`、`UniApp = False`、内置 WebView 资产 = `False`。
  * 静态特征显示 `dex_count=0` 且无 `.so` 原生库文件，仅包含 `META-INF/CERT.RSA` 签名文件；外联 URL 在静态文本层面无明文命中，诱骗及远控代码处于静态不可见遮蔽状态。
* **声明的高危权限清单（共 99 项，关键项摘录）**：
  * `BIND_ACCESSIBILITY_SERVICE` / `AccessibilityService`（底层权限关键词命中，但常规 Manifest 服务字段标示为 `False` 且无独立 XML 配置文件）
  * `android.permission.SYSTEM_ALERT_WINDOW`、`android.permission.REQUEST_INSTALL_PACKAGES`、`android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`android.permission.FOREGROUND_SERVICE`
  * `android.permission.READ_SMS`、`android.permission.RECEIVE_SMS`、`android.permission.SEND_SMS`、`android.permission.READ_CONTACTS`
  * `android.permission.CALL_PHONE`、`android.permission.PROCESS_OUTGOING_CALLS`、`android.permission.CAMERA`、`android.permission.RECORD_AUDIO`、`android.permission.NFC`、`android.permission.QUERY_ALL_PACKAGES`、`android.permission.WRITE_SETTINGS`
* **核心组件拓扑（Activities 与 Services 实测枚举）**：
  * **Activities（前 12 个）**：
    * `genoms.filter.mega.DJRUDJtRR1951`
    * `genoms.filter.mega.SCRActivity`
    * `genoms.filter.mega.Wakeup`
    * `com.appser.logicmdragisymposiumbkeyboardsxnetworksqbroughtbtrainthereinzmessageychecklistbcharacterizedz19`
    * `genoms.filter.mega.PiJjWUNHQNhO1943`
    * `genoms.filter.mega.esvckhcVx1946`
    * `com.appser.activityadm`
    * `android.support.dexpro.CopyClip`
    * `com.system.myapplication.MainActivty`
    * `com.system.myapplication.Godzilla`
    * `com.system.myapplication.Jvm.LocalFragment`
    * `com.appser.refermwatershedqhelicopterrargumentslhellfownerksurveysespeechzfreighttfireplaceyiraqiqoccurreda18`
  * **Services（前 10 个）**：
    * `com.appser.vegetablenemissionswobjemonroeamarkedvtitlegcrawfordbexportsosubmissionsarefinancekpcsxasciix33`
    * `com.evernote.android.job.gcm.PlatformGcmService`
    * `com.appser.myworker`
    * `com.appser.weddingcmetalliccpositionjsimpsonsnpointeddparentalqlionsgairskypesaluminumaevaluatedntrendq22`
    * `com.appser.missilehdrivesjailsedgarbaffectszfaqsebraceletsxscoringvfeatjreferredworysoftwarecsensitivityc8`
    * `com.example.reverseshell2.Payloads.audioManager`
    * `com.appser.membershipveuropevnoseifeaturedwchiefltahoevtitansasacrificeaendlcombinevkeptbelementaryapreferencew31`
    * `com.system.myapplication.Activities.dcteat`
    * `com.evernote.android.job.v21.PlatformJobService`
    * `com.evernote.android.job.v14.PlatformAlarmService`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MalwareBazaar 样本档案（19cbb79dabd98b893fdfb56aa6c053abad9bb6c1e99b76f70daae9cfad2bfbe4）](https://bazaar.abuse.ch/sample/19cbb79dabd98b893fdfb56aa6c053abad9bb6c1e99b76f70daae9cfad2bfbe4/)
* **真实下载样本**：
  * MalwareBazaar：`https://bazaar.abuse.ch/sample/19cbb79dabd98b893fdfb56aa6c053abad9bb6c1e99b76f70daae9cfad2bfbe4/`
  * 完整 SHA-256：`19cbb79dabd98b893fdfb56aa6c053abad9bb6c1e99b76f70daae9cfad2bfbe4`
  * 本地样本总库路径：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SpyNote_19cbb79dabd9_19cbb79dabd98b893fdfb56aa6c053abad9bb6c1e99b76f70daae9cfad2bfbe4.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyNote_19cbb79dabd98b89.apk`
