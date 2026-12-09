# [sample] 2025年2月 AhMyth / L3MON 仿进程管理应用通知监听与窃密实样（Process Manager，0c258de0）

* **攻击类型**：Android 移动远控木马（RAT） / 仿系统工具与通知监听权限滥用
* **活跃时间与地区**：2025-02-21 首次在野捕获（MalwareBazaar）；C2 域名 `zoonux[.]nontonlah[.]site`（`nontonlah` 含印尼语特征，指向东南亚地区基础设施），感染量与涉案金额原文未披露。
* **涉事软件与样本**：
  * **恶意家族**：`AhMyth (L3MON)`（`AhMyth` 衍生开源移动监控套件）
  * **原始交付文件名 / 显示名**：`build.apk` / `Process Manager`
  * **包名与目标版本**：`com.etechd.l3mon`（保留 `L3MON` 原始开源包名，未做伪装；`targetSdk=24`）
  * **签名证书**：APK 仅 10 个条目且无证书文件
  * **C2 服务器**：`hxxp://zoonux[.]nontonlah[.]site:22222?model=`（明文域名 + 非标高端口 `22222`）
  * **高危权限与敏感组件（17 项权限，零无障碍声明）**：声明 `BIND_NOTIFICATION_LISTENER_SERVICE` 通知监听服务，以及 `READ_SMS`、`READ_CALL_LOG`、`READ_CONTACTS`、`CAMERA`、`RECORD_AUDIO` 等 17 项权限
  * **文件体积与哈希**：APK 体积 `271,472` 字节（单 `classes.dex` 约 `510,564` 字节）；SHA-256 `0c258de0590aefc9b66be08a33015581373e19fe9887355c57d9fef59153906a`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/AhMyth_(L3MON)_0c258de0590a_0c258de0590aefc9b66be08a33015581373e19fe9887355c57d9fef59153906a.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/AhMyth_(L3MON)_0c258de0590aefc9.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装系统工具与侧载安装

* **行为序列与强迫交互**：
  1. 攻击者使用开源移动监控套件 `L3MON` 生成安装包 `build.apk`（`271,472` 字节），将应用显示名设置为 `Process Manager`（进程管理器），以系统清理/进程优化工具名义诱导侧载安装。
  2. 该样本保留了 `com.etechd.l3mon` 原始包名及默认绿色 Android 图标，未配置专门的商业应用外壳。
* **真实诱骗原话 / 界面文案**：应用显示名伪装为 `"Process Manager"`（进程管理器），前端其余具体诱导文案原文未披露（静态核验未见专门仿冒进程管理器的界面布局资源）。

![阶段 1 实景（本机实拍）：Android 系统应用信息页（App info）显示伪装应用名 Process Manager 与默认 Android 图标](../../../../assets/samples/android/0c258de0590a_emu_step1.png)

#### 阶段 2：通知监听权限替代无障碍与敏感权限申请

* **行为序列与强迫交互**：
  1. 样本在 `AndroidManifest.xml` 中完全放弃 `AccessibilityService` 声明（无障碍命中为零），转而注册 `BIND_NOTIFICATION_LISTENER_SERVICE` 组件与通知跳转原语（`notif_listener_jump`），借优化后台通知为由引导用户前往系统设置开启通知读取权。
  2. 同时在清单中声明包括通话记录（`Call logs`）、相机（`Camera`）、通讯录（`Contacts`）、文件与媒体（`Files and media`）、位置（`Location`）、麦克风（`Microphone`）、电话（`Phone`）与短信读取（`READ_SMS`）在内的 17 项权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体弹窗话术。

![阶段 2 实景（本机实拍）：Android 应用权限总览页（App permissions）列出 Process Manager 所涉及的 Call logs、Camera、Contacts、Files and media、Location、Microphone、Phone 等敏感权限](../../../../assets/samples/android/0c258de0590a_emu_step2.png)

#### 阶段 3：Socket.IO 高端口 C2 上线与通知/OTP 窃取

* **行为序列与强迫交互**：
  1. 开启通知监听及敏感权限后，木马通过 Socket.IO 长连接直连硬编码域名端点 `hxxp://zoonux[.]nontonlah[.]site:22222?model=`，按设备型号上报上线。
  2. 木马无需无障碍权限即可持续截获各类第三方聊天软件弹窗与短信一次性验证码（OTP），同时按远控指令执行录音、定位追踪与通讯录外传。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **通知监听替代无障碍声明**：`AndroidManifest.xml` 声明 `BIND_NOTIFICATION_LISTENER_SERVICE` 及 `READ_SMS`、`READ_CALL_LOG`、`READ_CONTACTS`、`CAMERA`、`RECORD_AUDIO` 等 17 项权限，`AccessibilityService` 与 `BIND_ACCESSIBILITY_SERVICE` 声明数为零，呈现免无障碍的 OTP 与通知截获面。
* **开源包名与明文域名 C2**：保留默认包名 `com.etechd.l3mon`（`targetSdk=24`），APK 仅含 10 个条目且无签名证书文件；单个 `classes.dex`（约 `510,564` 字节）明文包含 `hxxp://zoonux[.]nontonlah[.]site:22222?model=` 上线地址及 `notif_listener_jump` 跳转逻辑。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：本篇为基于本地落盘实样静态逆向与动态观测的独立样本档案，无外部独立网页报告。
* **真实下载样本**：
  * MalwareBazaar 在野样本归档（首次捕获：`2025-02-21`），SHA-256：`0c258de0590aefc9b66be08a33015581373e19fe9887355c57d9fef59153906a`
  * 本地解包样本：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/AhMyth_(L3MON)_0c258de0590aefc9.apk`
  * 本地加密归档包：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/AhMyth_(L3MON)_0c258de0590a_0c258de0590aefc9b66be08a33015581373e19fe9887355c57d9fef59153906a.zip`
