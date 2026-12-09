# [sample] AhMyth（ahmyth.mine.king.ahmyth / 88166898）伪装 Google Play Service 索取全量通信权限与设备管理器防卸载样本剖析

* **攻击类型**：高危权限诱导 · 仿冒 Google Play 服务名 + 低版本 `targetSdk=22` 打包索权 + `BIND_DEVICE_ADMIN` 设备管理器防卸载远控木马
* **活跃时间与地区**：MalwareBazaar 首次捕获时间 `2026-11-16 10:55:51`（本机分析日期 2026-12-03）· 受害地区与实际感染量未在单包档案中披露
* **涉事软件与样本**：伪装应用名 `Google Play Service`（原始文件名 `Ahmyth-aligned-debugSigned.apk`，`300,055` 字节）；开源远控包名 `ahmyth.mine.king.ahmyth`（`minSdk=16` / `targetSdk=22`）；恶意家族 `AhMyth`；核心组件 `ahmyth.mine.king.ahmyth.MainActivity`、`ahmyth.mine.king.ahmyth.MainService`；C2 地址 `http://23.95.31.196:13467?model=`；提取外联链接 `https://play.google.com/store/apps`；高危权限 `CAMERA`、`FOREGROUND_SERVICE`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`RECORD_AUDIO`、`BIND_DEVICE_ADMIN` 等（无无障碍服务权限）；SHA-256 `881668984b395f281f0b00de22789a13c2b47555721bc0032a68af0665b72861`（本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/AhMyth_881668984b39_881668984b395f281f0b00de22789a13c2b47555721bc0032a68af0665b72861.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/AhMyth_881668984b395f28.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒 Google Play Service 投递安装

* **行为序列与强迫交互**：
  1. 攻击者将开源远控木马 `AhMyth`（保留默认包名 `ahmyth.mine.king.ahmyth`）修改桌面应用名为 `Google Play Service`，并配以拼图风格服务图标进行伪装。
  2. 样本故意将目标 SDK 压低至 `targetSdk=22`（Android 5.1），规避 Android 6.0 及以上版本的逐项运行时动态授权弹窗机制。
* **真实诱骗原话 / 界面文案**：原文未披露投递落地页具体话术。

#### 阶段 2：冷启动触发低版本打包权限复核授权页

* **行为序列与强迫交互**：
  1. 在较新 Android 系统运行该 `targetSdk=22` 样本时，系统启动权限复核界面，将全部危险权限以默认开启（Checked）的状态一次性打包列出，仅提供 `Cancel` 与 `Continue` 两个操作项。
  2. 界面顶部显眼展示伪装名称 `Google Play Service` 与拼图图标，诱导受害者误认为是系统核心服务例行授权而直接点击 `Continue` 放行。
  3. 本样本不注册任何无障碍服务（`BIND_ACCESSIBILITY_SERVICE` 为空），完全依靠低 `targetSdk` 打包授权一次性获取相机、文件与媒体、短信收发与查看、拨号管理、通话记录读写、通讯录、录音及位置全量敏感权限。
* **真实诱骗原话 / 界面文案**：

> **【系统低版本权限复核界面实录（真机实采）】**
> * `"Choose what to allow Google Play Service to access"`（选择允许 Google Play Service 访问的内容）
> * 开关条目清单：`Camera (take pictures and record video)`、`Files and media (access photos, media, and files on your device)`、`SMS (send and view SMS messages)`、`Phone (make and manage phone calls)`、`Call logs (read and write phone call log)`、`Contacts (access your contacts)`、`Microphone (record audio)`、`Location (access this device's location)`

![阶段 2 实景（本机实拍）：系统深色运行时权限复核页顶部显示 Google Play Service，一次性默认勾选相机、文件媒体、短信、电话、通话记录、通讯录、麦克风与位置 8 项高敏权限并引导点击 Continue](../../../../assets/samples/android/881668984b39_emu_step1.png)

#### 阶段 3：诱导激活设备管理器权限防卸载

* **行为序列与强迫交互**：
  1. 清单声明 `BIND_DEVICE_ADMIN` 权限，在核心远控服务 `MainService` 驻留前后，木马可拉起系统「激活设备管理器」页面（`DeviceAdminAdd`），申请擦除数据、锁屏、修改锁屏密码及监控解锁尝试等管理权限。
  2. 一旦受害者点击激活，普通卸载流程将被系统拦截，木马得以在后台持续隐蔽驻留。
* **真实诱骗原话 / 界面文案**：原文未披露应用内自绘弹窗话术；Android 系统设备管理器确认页标准提示流程如以下机制参照图所示（`Activate device admin app?`）。

![阶段 3 实景（机制参照）：Android 低版本 targetSdk 样本经权限复核放行后串联系统 Activate device admin app 设备管理器激活页流程示意（图例主体为同类样本 media player，展示擦除数据与锁屏管理权限确认页面）](../../../../assets/samples/android/0b16d4a64734_utg_storyboard.png)

#### 阶段 4：后台驻留、短信拦截与 C2 远控回传

* **行为序列与强迫交互**：
  1. 获权后，`ahmyth.mine.king.ahmyth.MainService` 借助 `FOREGROUND_SERVICE` 在后台持久运行。
  2. 木马连接明文硬编码 C2 节点 `http://23.95.31.196:13467?model=` 上报设备型号并接收远控指令，持续窃取短信验证码、通话记录、通讯录、录音与拍照数据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **包体与结构特征**：
  * 原始文件 `Ahmyth-aligned-debugSigned.apk`，体积 `300,055` 字节，仅含 1 个未加壳 `classes.dex`（`350,804` 字节）；非 Flutter/UniApp 框架，无内置 WebView 资产。
  * `minSdk=16`、`targetSdk=22`；桌面显示名为 `Google Play Service`，包名为开源木马默认标识 `ahmyth.mine.king.ahmyth`。
* **权限与组件清单**：
  * `AndroidManifest.xml` 声明二十余项权限（含 `CAMERA`、`FOREGROUND_SERVICE`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`RECORD_AUDIO`、`BIND_DEVICE_ADMIN` 等），未注册任何 `AccessibilityService` 或无障碍 XML 配置。
  * 核心组件：`ahmyth.mine.king.ahmyth.MainActivity`、`ahmyth.mine.king.ahmyth.MainService`。
* **外联 C2 与语义字符串**：
  * 硬编码明文 C2 URL：`http://23.95.31.196:13467?model=`。
  * 伴随外联链接：`https://play.google.com/store/apps`。
  * 字符串表命中诱骗语义关键词：`update`、`password`、`pin`、`seed`、`security`、`verify`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告 / 样本源链接**：
  * [MalwareBazaar 样本档案（881668984b39）](https://bazaar.abuse.ch/sample/881668984b395f281f0b00de22789a13c2b47555721bc0032a68af0665b72861/)
  * 样本外联 C2：`http://23.95.31.196:13467?model=`
  * 样本内提取外联 URL：[https://play.google.com/store/apps](https://play.google.com/store/apps)
* **真实下载样本**：
  * `AhMyth` 加密归档（密码 `infected`，SHA-256：`881668984b395f281f0b00de22789a13c2b47555721bc0032a68af0665b72861`）：[AhMyth_881668984b39_881668984b395f281f0b00de22789a13c2b47555721bc0032a68af0665b72861.zip](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/AhMyth_881668984b39_881668984b395f281f0b00de22789a13c2b47555721bc0032a68af0665b72861.zip) / [881668984b39...zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/881668984b395f281f0b00de22789a13c2b47555721bc0032a68af0665b72861.zip)
  * `AhMyth` 解包 APK：[AhMyth_881668984b395f28.apk](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/AhMyth_881668984b395f28.apk) / [881668984b39...apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/881668984b395f28/881668984b395f281f0b00de22789a13c2b47555721bc0032a68af0665b72861.apk)
