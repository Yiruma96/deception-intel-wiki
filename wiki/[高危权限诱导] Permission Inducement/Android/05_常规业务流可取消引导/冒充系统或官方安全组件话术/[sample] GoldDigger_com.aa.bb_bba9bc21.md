# [sample] GoldDigger（com.aa.bb / bba9bc21）仿冒印尼国电 PLN Mobile 诱导无障碍与双密码及证件照窃密样本逆向剖析

* **攻击类型**：Android 高危权限诱导 · 仿冒公共事业应用登录钓鱼、无障碍服务滥用、多密码设置框诱导与音视频/证件照窃密（GoldDigger 家族）
* **活跃时间与地区**：2026-06-30 15:25:27 MalwareBazaar 首次收录（`pln_mobile.apk`，本机分析日期 2026-12-03）· 仿冒印度尼西亚国家电力公司官方应用 `PLN Mobile`；单包档案未单独披露感染量与涉案金额
* **涉事软件与样本**：伪装应用名 `PLN Mobile`；包名 `com.aa.bb`；`minSdk=26 -> targetSdk=32`（体积 `13,750,997` 字节，未加壳 3 DEX 共 `14,987,168` 字节）；恶意家族 `GoldDigger`；无障碍服务类 `hvghfdur.hfbuhgpg.ubjmglfd.service.FocusService`（配置文件 `res/xml/touch_accessibility_service_config.xml`）；核心业务与采集组件包含 `SettingInquirePwdActivity`、`SettingSafePwdActivity`、`UploadIDPhotosActivity`、`CheckPermissionActivity`、`TransplentPermissionActivity`、`DisplayService`、`CameraService`、`AudioService`、`WarmUpService`、`SupportWorkerService`；Manifest 实测声明 35 项权限（初始静态解析记 49 项含派生项），包含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`MediaProjection`、`CALL_PHONE`、`CAMERA`、`RECORD_AUDIO`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`QUERY_ALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`FOREGROUND_SERVICE`；外联提取 URL 含 `http://xxxxxx` 与 `https://issuetracker.google.com/issues/new?component=413107&template=1096568`；SHA-256 `bba9bc21a322ea0e1737c5fa64057d12f133a3ebed6007ffed979b3d6099f6aa`（本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/GoldDigger_bba9bc21a322_bba9bc21a322ea0e1737c5fa64057d12f133a3ebed6007ffed979b3d6099f6aa.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/GoldDigger_bba9bc21a322ea0e.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒印尼国家电力应用 PLN Mobile 登录页窃取凭据

* **行为序列与强迫交互**：
  1. 样本以 `pln_mobile.apk` 分发并伪装为印度尼西亚国家电力公司官方客户端 `PLN Mobile`（占位包名 `com.aa.bb`）。
  2. 用户首次启动后直接进入高仿 `PLN Mobiles` 欢迎登录页面，顶部展示光伏屋顶与电动车充电桩插画及印尼语问候语，下方设置手机号码与登录密码输入框及青绿色 `Gabung` 提交按钮，诱导受害者先行提交个人账号凭证。
* **真实诱骗原话 / 界面文案**：

> **【高仿 PLN Mobiles 登录页面原话（本机实采）】**
> * `"Hai, Electrizen!"`（嗨，Electrizen！）
> * `"Selamat datang di PLN Mobiles"`（欢迎来到 PLN Mobiles）
> * `"Silakan masukkan nomor ponsel Anda"`（请输入您的手机号码）
> * `"Silakan masukkan kata sandi Anda"`（请输入您的密码）
> * `"Gabung"`（加入／登录）

![阶段 1 实景（本机实拍）：高仿 PLN Mobiles 欢迎登录页，顶部展示印尼语问候语与新能源充电插画，下方设置手机号码、密码输入框与 Gabung 登录按钮](../../../../assets/samples/android/bba9bc21a322_emu_step1.png)

#### 阶段 2：多页权限校验诱导与无障碍服务 FocusService 激活

* **行为序列与强迫交互**：
  1. 样本通过 `ActivationActivity`、`CheckPermissionActivity`、`TransplentPermissionActivity` 与 `WaitCheckActivity` 串联多步权限诱导流程，引导受害者跳转至系统 `Accessibility` 设置页开启 `hvghfdur.hfbuhgpg.ubjmglfd.service.FocusService`（绑定配置 `res/xml/touch_accessibility_service_config.xml`）。
  2. 包内静态字符串命中大量中英文双语权限与安全验证诱导关键词（如 `accessibility`、`无障碍`、`辅助功能`、`update`、`更新`、`overlay`、`security`、`verify`），用于配合弹窗与引导页催促授权。
* **真实诱骗原话 / 界面文案**：

> **【样本内提取的中英文诱骗语义关键词】**
> * 英文关键词：`accessibility`、`update`、`password`、`pin`、`cvv`、`otp`、`seed`、`install`、`overlay`、`chrome`、`security`、`verify`、`bank`、`loan`
> * 中文关键词：`无障碍`、`辅助功能`、`服务`、`更新`、`密码`、`验证码`

![阶段 2 实景（同机制系统界面参照）：以同系列无障碍权限诱导真机 UTG（Protezione Cliente 样本）为参照，展示跳转系统 Accessibility 列表、进入服务详情并弹出 Allow ... to have full control of your device? 系统全权控制授权框的流程](../../../../assets/samples/android/0960616a0aeb_utg_storyboard.png)

#### 阶段 3：双密码设置框诱导、身份证件上传与多通道窃密驻留

* **行为序列与强迫交互**：
  1. 样本内置独立界面 `SettingInquirePwdActivity`（设置查询密码）、`SettingSafePwdActivity`（设置安全密码）与 `UploadIDPhotosActivity`（上传身份证照片），在业务伪装流程中直接诱骗受害者设置或回填查询密码、安全 PIN 码并拍摄上传个人身份证件照片。
  2. 后台同时启动 `DisplayService`、`CameraService`、`AudioService` 与 `MediaProjection` 录屏服务，并结合 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`CALL_PHONE` 与 `QUERY_ALL_PACKAGES` 收集短信验证码、通讯录及已安装金融应用清单。
  3. 配合 `SupportWorkerService`、`StrategyIDSAAAActivity`、`NewProcessService`、`WarmUpService`（`com.tencent.matrix.backtrace.WarmUpService`）、`AliasActivity` / `GoogleActivity` 以及 `BIND_DEVICE_ADMIN` 设备管理器权限，维持跨进程保活、图标隐身与防卸载驻留。
* **真实诱骗原话 / 界面文案**：原文未披露后台采集与双密码设置界面完整提示句式。

---

### 真实样本静态逆向与代码对抗特征

* **未加壳多 DEX 与包结构特征**：标准未加壳 APK，体积 `13,750,997` 字节，包含 3 个未加密 DEX 文件（总计 `14,987,168` 字节）；`minSdk=26 -> targetSdk=32`，未使用 Flutter（`libapp.so=False`）或 UniApp 框架，无内置 WebView 资产，标签为 `apk, Golddigger, signed`。
* **Manifest 权限与无障碍配置**：清单字节实测声明 35 项权限（初始静态解析计 49 项），明文命中 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`MediaProjection`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW`、`CAMERA`、`RECORD_AUDIO`、`CALL_PHONE`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`FOREGROUND_SERVICE`。无障碍服务配置位于 `res/xml/touch_accessibility_service_config.xml`。
* **核心组件拓扑（Activities & Services）**：
  * **Activities**：`hvghfdur.hfbuhgpg.ubjmglfd.ui.SettingInquirePwdActivity`、`WaitCheckActivity`、`SettingSafePwdActivity`、`ActivationActivity`、`CheckPermissionActivity`、`TransplentPermissionActivity`、`UploadIDPhotosActivity`、`asd.fgh.thaw.TA`、`asd.fgh.thaw.BA`、`asd.fgh.component.AliasActivity`、`asd.fgh.component.GoogleActivity`、`asd.kkalive.com.daemon.activity.StrategyIDSAAAActivity`。
  * **Services**：`hvghfdur.hfbuhgpg.ubjmglfd.service.FocusService`、`DisplayService`、`CameraService`、`AudioService`、`asd.kkdaemon.core.SupportWorkerService`、`asd.fgh.provider.NewProcessService`、`com.tencent.matrix.backtrace.WarmUpService`、`com.blankj.utilcode.util.MessengerUtils$ServerService`、`androidx.work.impl.background.systemjob.SystemJobService`、`androidx.room.MultiInstanceInvalidationService`。
* **外联 URL 提取**：`http://xxxxxx`、`https://issuetracker.google.com/issues/new?component=413107&template=1096568`（未检出疑似 TRC-20 地址）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MalwareBazaar 样本档案（bba9bc21a322ea0e）](https://bazaar.abuse.ch/sample/bba9bc21a322ea0e1737c5fa64057d12f133a3ebed6007ffed979b3d6099f6aa/)
  * [样本外联提取占位地址（http://xxxxxx）](http://xxxxxx)
  * [样本外联提取 Google IssueTracker 模板 URL](https://issuetracker.google.com/issues/new?component=413107&template=1096568)
  * （关联父级事件：`[事件] GoldPickaxe与GoldKefu刷脸活体窃取木马.md`）
* **真实下载样本**：
  * **来源平台**：MalwareBazaar（首次捕获 `2026-06-30 15:25:27`，文件名 `pln_mobile.apk`）
  * **SHA-256**：`bba9bc21a322ea0e1737c5fa64057d12f133a3ebed6007ffed979b3d6099f6aa`
  * **本地样本总库路径**：
    * [GoldDigger_bba9bc21a322...zip](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/GoldDigger_bba9bc21a322_bba9bc21a322ea0e1737c5fa64057d12f133a3ebed6007ffed979b3d6099f6aa.zip)（密码 `infected`）
    * [GoldDigger_bba9bc21a322ea0e.apk](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/GoldDigger_bba9bc21a322ea0e.apk)
  * **原始调研归档与静态审计目录**：
    * [bba9bc21a322ea0e1737c5fa64057d12f133a3ebed6007ffed979b3d6099f6aa.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/bba9bc21a322ea0e/bba9bc21a322ea0e1737c5fa64057d12f133a3ebed6007ffed979b3d6099f6aa.apk)
    * [bba9bc21a322ea0e1737c5fa64057d12f133a3ebed6007ffed979b3d6099f6aa.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/bba9bc21a322ea0e1737c5fa64057d12f133a3ebed6007ffed979b3d6099f6aa.zip)（密码 `infected`）
    * [GoldDigger__bba9bc21a3](file:///C:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/GoldDigger__bba9bc21a3)
