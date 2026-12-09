# [sample] SpyNote 盗用微信包名叠加空白应用名与 99 项权限请求变体样本（61f9d847）

* **攻击类型**：Android 远控木马 / 伪装包名与高危权限诱导（无障碍服务滥用、空白名称隐身、全量敏感权限请求）
* **活跃时间与地区**：2026 年 11 月 19 日首发捕获 · 目标面向微信生态用户（本地归档实样未披露具体地域受害人数与涉案金额）
* **涉事软件与样本**：伪装包名 `com.tencent.mm`（盗用微信官方包名，应用显示名 `app_name` 为完全空白字符串 `""`） · 恶意家族 `SpyNote`（`SpyNote / SpyMax` 系） · 无障碍服务类 `genoms.filter.mega.ClassGen12` · v1 签名证书为空（仅高版签名块或剥离 v1 签名） · 声明 99 项权限（涵盖 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`READ_SMS`、`SEND_SMS`、`REQUEST_INSTALL_PACKAGES`、`QUERY_ALL_PACKAGES`、通话接听与外呼劫持、录音/音频捕获、NFC、相机、修改系统设置） · SHA-256 `61f9d847f639a8d693083b01296b37e597f3a0115b3869437fbd49bf33d60736` · 本地归档路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SpyNote_61f9d847f639_61f9d847f639a8d693083b01296b37e597f3a0115b3869437fbd49bf33d60736.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyNote_61f9d847f639a8d6.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：盗用微信包名、空白应用名隐身与侧载安装

* **行为序列与强迫交互**：
  1. 本样本与 2026 年 11 月同批构造的 SpyNote 变体共享盗用微信官方包名 `com.tencent.mm`、空白应用名 `""` 及 `genoms.filter.mega.ClassGen12` 命名特征，通过非官方渠道侧载安装。
  2. 应用显示名称为空白字符串，在系统应用管理及已下载的无障碍服务列表中呈现无标题条目，增加受害者排查和卸载的难度；同时包体内 v1 证书文件为空且 `dex_count=0`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：通讯修复前置阻断弹窗与设置页引导（同行为序列界面参照）

* **行为序列与强迫交互**：
  1. 在同行为序列的通讯/消息修复诱骗场景中，恶意应用启动后常弹出前置阻断对话框，以查看消息、恢复通讯连接或完成安装配置为由，要求用户点击确认跳转至系统设置页。
  2. 因本样本在静态归档层面 `dex_count=0` 且无原生 `.so` 文件，其运行期渲染的具体对话文案未能从静态字节码中直接提取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（本机实拍 · 同行为序列界面参照）：通讯或语音消息修复类 Action Required (1/2) 前置阻断弹窗参照（画面实景：Voicemail 应用界面弹出白色 Action Required (1/2) 对话框，要求用户点击 OK 前往设置开启无障碍服务）](../../../../assets/samples/android/36158735c544_emu_step1.png)

#### 阶段 3：系统无障碍服务开启与 99 项权限级联授权（同行为序列界面参照）

* **行为序列与强迫交互**：
  1. 样本在 `AndroidManifest.xml` 中同时声明 `BIND_ACCESSIBILITY_SERVICE`、`AccessibilityService` 与 `SYSTEM_ALERT_WINDOW` 等共 99 项权限，并将目标 SDK 设为 `targetSdk=28`（`minSdk=16`）。
  2. 跳转至 Android 系统 `Accessibility`（无障碍）服务列表后，诱导用户在系统弹出的全设备控制授权警告框中确认开启服务，从而获得屏幕内容读取、界面元素点击与模拟操作能力，进而自动放行后续敏感权限请求。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 3 实景（本机实拍 · 同行为序列界面参照）：跳转 Android 系统无障碍列表并触发全设备控制授权弹窗流转参照（画面实景：7 步真机状态流转，从系统 Accessibility 列表进入服务详情页并弹出 Allow full control of your device 系统无障碍授权框，列明 View and control screen 与 View and perform actions 权限）](../../../../assets/samples/android/0960616a0aeb_utg_storyboard.png)

#### 阶段 4：全量通信窃密与设备远控能力

* **行为序列与强迫交互**：
  1. 清单声明的 99 项权限覆盖 `READ_SMS`、`SEND_SMS`、`REQUEST_INSTALL_PACKAGES`、`QUERY_ALL_PACKAGES` 以及通话接听、外呼劫持、录音与音频捕获、NFC、相机及修改系统设置。
  2. 获权后攻击者可在能力边界上实现短信拦截、通话监听、屏幕窃看、环境音视频采集及二次载荷安装（注：由于静态样本 `dex_count=0`，具体代码级远控协议尚未经动态脱壳验证）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **包体元数据与静态对抗边界**：
  * 归档共 `712` 个条目，体积 `3,056,759` 字节；`minSdk=16`、`targetSdk=28`。
  * `dex_count=0`，`.so` 文件列表为空，v1 签名证书文件为空（仅存在高版本签名块或经剥离处理），属于零 DEX 加无 v1 证书的静态脱壳遮蔽样本。
* **高危权限与服务声明特征**：
  * 无障碍相关类与声明：`genoms.filter.mega.ClassGen12`，清单命中 `BIND_ACCESSIBILITY_SERVICE` 与 `AccessibilityService`。
  * 声明总计 99 项权限，包含 `SYSTEM_ALERT_WINDOW`、`READ_SMS`、`SEND_SMS`、`REQUEST_INSTALL_PACKAGES`、`QUERY_ALL_PACKAGES`、通话接听/外呼劫持、录音/音频捕获、NFC、相机及修改系统设置权限。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无新增外部网页报告（本篇为本地静态归档单包实样剖析，关联家族总案参见 `[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马.md`）。
* **真实下载样本**：
  * 完整 SHA-256：`61f9d847f639a8d693083b01296b37e597f3a0115b3869437fbd49bf33d60736`
  * 本地样本总库路径：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SpyNote_61f9d847f639_61f9d847f639a8d693083b01296b37e597f3a0115b3869437fbd49bf33d60736.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyNote_61f9d847f639a8d6.apk`
