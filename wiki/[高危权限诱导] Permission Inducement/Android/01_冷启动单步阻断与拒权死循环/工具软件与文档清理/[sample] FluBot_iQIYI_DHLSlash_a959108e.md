# [sample] FluBot (com.iqiyi.i18n / a959108e) 劫持爱奇艺包名冒充 DHL 快递与斜杠占位描述剖析

* **攻击类型**：高危权限诱导 · 仿冒国际快递（DHL）应用、跨品牌包名劫持、MultidexPacker 静默脱壳、常驻通知栏及 Toast 引导激活无障碍服务
* **活跃时间与地区**：2022 年（`MalwareBazaar_2022_2026` 实测样本 `MB_155`） · 面向全球国际快递（DHL）用户（包名却盗用爱奇艺国际版） · 样本文件大小 `5,252,497` 字节；真机 UTG 完整流转采样 `7` 帧（0 截断），拒权后保持桌面静默降级并持续驻留引导提示（`GRACEFUL_STAY_OR_DEGRADE`）
* **涉事软件与样本**：伪装桌面应用名 `DHL`（冒充 DHL 国际快递品牌） ｜ 恶意家族 `FluBot` ｜ 盗用包名 `com.iqiyi.i18n`（爱奇艺国际版包名） ｜ 随机共享用户 ID `sharedUserId=jxvomWxSCcZRYWSi.uid.shared` ｜ 混淆组件名 `p4c4a83bb`、`p05f9560f` 等（含 5 个无 `intent-filter` 的隐藏 Activity `p7c9f...`） ｜ 无障碍服务描述 `"/ DHL /"`（支持 `typeAllMask` 与 `canRetrieveWindowContent`） ｜ 共现敏感权限与能力：`BIND_ACCESSIBILITY_SERVICE`、`MediaProjection`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、通知监听权限 ｜ SHA-256 `a959108ec8f93ee4c71e588236788d17372f9d61b8f71a509a776f097889f36b` ｜ 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/FluBot_a959108ec8f93ee4.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借壳脱壳与常驻通知引导进入系统无障碍设置

* **行为序列与强迫交互**：
  1. 样本盗用爱奇艺国际版包名 `com.iqiyi.i18n`，在桌面呈现为黄底红字的 `DHL` 快递应用；运行后在 `attachBaseContext` 阶段借助 `MultidexPacker` 静默解密二阶段载荷。
  2. 应用并不像部分 FluBot 变体那样在应用内弹出阻塞式大白框，而是通过顶部状态栏常驻通知提示用户点击激活 `DHL`，将受害者直接引导至系统无障碍设置列表页（`Accessibility`）。
  3. 在系统无障碍列表中，`DOWNLOADED APPS` 栏目显示 `DHL (Off)`；跳转后 `+0.8s` 与 `+2.0s` 探针确认页面停留于系统无障碍设置且未叠加第三方遮罩，但激活通知横幅持续驻留于状态栏。
* **真实诱骗原话 / 界面文案**：

> **【应用伪装身份与常驻通知引导（实测捕获）】**
> * 应用显示名：`"DHL"`
> * 【原文转述话术】顶部常驻通知栏显示英文引导，提示用户「请点击此处激活 DHL」（引导进入系统无障碍设置开启服务）。

![阶段 1 实景（本机实拍）：系统无障碍设置页 DOWNLOADED APPS 列表下呈现冒充 DHL 品牌图标的条目且状态栏持续挂出提示图标](../../../../assets/samples/android/a959108ec8f9_raw_frame.png)

#### 阶段 2：服务详情页斜杠占位符弱化描述与系统完全控制告警

* **行为序列与强迫交互**：
  1. 用户点击 `DHL` 条目进入无障碍服务详情页，界面展示 `Use DHL` 总开关与 `DHL shortcut (Hold volume keys)` 快捷方式开关。
  2. 服务描述栏位（`android:description`）刻意写为斜杠与空格包裹的品牌占位符 `"/ DHL /"`，不披露任何辅助功能说明或真实用途，以近似空白占位的视觉观感弱化用户警觉。
  3. 点击开启 `Use DHL` 后，系统弹出高危权限警示对话框（`Allow DHL to have full control of your device?`，列明 `View and control screen` 与 `View and perform actions`，含 `Allow` / `Deny` 按钮）。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务描述（`android:description` 原文）】**
> * `"/ DHL /"`（/ DHL /）

#### 阶段 3：拒权退回桌面后的 Toast 持续寻路引导

* **行为序列与强迫交互**：
  1. 在真机探针点击系统警告框 `Deny` 并退回桌面后（`+2.0s` 与 `+10.5s` 采样），应用未弹出覆盖层或强制循环弹窗，保持桌面静默停留状态（`GRACEFUL_STAY_OR_DEGRADE`）。
  2. 然而在退回桌面期间，状态栏激活通知依然持续存在，且应用在桌面底部持续弹出英文 Toast 悬浮提示，明确指示用户沿着系统设置菜单路径（`Settings -> Accessibility -> Installed Services / Downloaded Services`）手动激活 `DHL`。
  3. 一旦受害者按提示开启无障碍服务，恶意载荷即可利用 `typeAllMask` 全局事件监听与 `canRetrieveWindowContent` 窗口读取能力，配合短信与通知监听权限窃取验证码、控制界面并实施通讯录蠕虫传播。
* **真实诱骗原话 / 界面文案**：

> **【拒权后桌面底部 Toast 引导文案（真机实拍捕获）】**
> * `"Please activate DHL from Settings -> Accessibility -> Installed Services / Downloaded Services"`（请通过“设置 -> 无障碍 -> 已安装的服务 / 已下载的服务”激活 DHL）

![阶段 3 实景（本机实拍）：完整 7 帧真机交互流转图，记录 DHL 无障碍列表页、/ DHL / 占位描述详情页、系统完全控制警告框及拒权返回桌面后的底部 Toast 引导画面](../../../../assets/samples/android/a959108ec8f9_utg_storyboard.png)

---

### 真实样本静态逆向与代码对抗特征

* **跨品牌包名劫持与随机 `sharedUserId`**：`AndroidManifest.xml` 中包名设为爱奇艺国际版 `com.iqiyi.i18n`，桌面显示名与无障碍名却设为 `DHL`，形成显著身份错配；同时配置随机字符串 `sharedUserId=jxvomWxSCcZRYWSi.uid.shared`。
* **组件名短随机混淆与隐藏 Activity**：全包组件名混淆为 `p4c4a83bb`、`p05f9560f` 等短随机串，并额外注册 `5` 个不带 `intent-filter` 的 Activity（`p7c9f...` 等）用于动态调用与流转伪装。
* **MultidexPacker 静默加载与高敏能力声明**：在 `attachBaseContext` 阶段通过 `MultidexPacker` 解密载荷；Manifest 声明 `21` 项权限，包含 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`MediaProjection`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`，且内嵌 `1` 份 HTML/JS 资产，无障碍服务配置启用 `typeAllMask` 与窗口内容读取。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为本地离线收集并真机逆向核验的单包实样，无独立外部网页报告；关联父事件档案见同目录 `[事件] FluBot与Cabassous假快递短信侧载无障碍覆盖层与通讯录蠕虫.md`。
* **真实下载样本**：
  * SHA-256：`a959108ec8f93ee4c71e588236788d17372f9d61b8f71a509a776f097889f36b`（`MalwareBazaar_2022_2026` / `MB_155`）
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/FluBot_a959108ec8f93ee4.apk`
  * 原始实测归档路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\FluBot__a959108ec8.apk`（真机 UTG 审计目录：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\FluBot__a959108ec8`）
