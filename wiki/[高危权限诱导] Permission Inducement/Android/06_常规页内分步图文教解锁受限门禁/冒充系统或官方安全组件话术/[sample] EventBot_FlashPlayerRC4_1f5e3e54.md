# [sample] EventBot 银行木马冒充 Flash Player 借 RC4 加密二阶段与本地图文截图教学死锁无障碍诱导页案（FlashPlayerRC4 / 1f5e3e54）

* **攻击类型**：高危权限诱导 · 假冒已停服插件（Flash Player）+ RC4 加密二阶段 DEX + 本地 HTML 图文教学与拒权死锁闭环
* **活跃时间与地区**：2020 年（MalRadar `MR_173`，属 EventBot 银行木马样本；母事件主要针对 200 余家欧美金融机构用户）
* **涉事软件与样本**：桌面名与无障碍服务名均伪装为 `Flash Player`（冒充已停止支持 Android 平台的 Adobe Flash Player）；包名 `com.bf4eba1fcde137.dc20a2a5.bcc9909d03e33ddf0b3d`；关联随机混淆类名/服务名 `erhesr`、`tblvifn`、`tvpeqghuln`、`vkiiukmqt`；恶意家族 `EventBot`；Manifest 声明 18 项权限（含 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`REQUEST_INSTALL_PACKAGES`、`READ_SMS`、`RECEIVE_SMS` 与 `MediaProjection`）；SHA-256 `1f5e3e5465c6d10ea80960a908dd75c123a295a4a49edf593f458a6253a3b773`；样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/EventBot_1f5e3e5465c6d10e.apk`（原归档本地实体路径 `c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\EventBot__1f5e3e5465.apk`，`1,472,591` 字节）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：首屏基础权限审核收割与旧版兼容性提示

* **行为序列与强迫交互**：
  1. 样本以 `Flash Player` 图标和名称启动后，首先呈现 `ReviewPermissionsActivity` 权限审核界面，诱导用户放行 `Files and media` 与 `SMS`（发送和查看短信）权限，底部提供 `Cancel` 与 `Continue` 按钮。
  2. 点击继续回到桌面（`NexusLauncherActivity`）时弹出旧版 Android 兼容性提醒；同时应用后台静默启动服务并 RC4 解密加载内嵌的 `eventBot` 二阶段 DEX 载荷。
* **真实诱骗原话 / 界面文案**：

> **【首屏权限审核与系统兼容弹窗文案】**
> * `"Choose what to allow Flash Player to access"` / `"Files and media: access photos, media, and files on your device"` / `"SMS: send and view SMS messages"`（直译：选择允许 Flash Player 访问的内容 / 文件和媒体：访问您设备上的照片、媒体内容和文件 / 短信：发送和查看短信）
> * `"Flash Player: This app was built for an older version of Android and may not work properly. Try checking for updates, or contact the developer."`（直译：Flash Player：此应用专为旧版 Android 构建，可能无法正常运行。请尝试检查更新或联系开发者。）

![阶段 1 实景（本机实拍）：Flash Player 启动后首先展示权限审核页面，申请“Files and media”与“SMS”权限](../../../../assets/samples/android/1f5e3e5465c6_raw_frame.png)

#### 阶段 2：全屏本地 HTML 截图教学与假系统更新旋转掩护

* **行为序列与强迫交互**：
  1. 解密后的二阶段载荷启动 `tvpeqghuln` 组件，在全屏 Activity 中展示内嵌本地 HTML 与设置实景截图的分步引导弹窗，无任何取消或跳过按钮。
  2. 页面通过两步图文演示指引用户在系统设置中选择 `Flash Player` 并打开 `Use service` 开关，底部仅设单一按钮 `"Open Flash Player"`；此外包内配备 `banner_text` 旋转加载页（`"System updating, please wait..."`）作为假更新掩护。
* **真实诱骗原话 / 界面文案**：

> **【本地 HTML 图文引导页与假更新旋转遮罩文案】**
> * `"Select Flash Player in Settings"` / `"Downloaded services: Flash Player Off"` / `"2. Turn on it"` / `"Open Flash Player"`（直译：在设置中选择 Flash Player / 已下载的服务：Flash Player 已关闭 / 2. 开启它 / 打开 Flash Player）
> * `"System updating, please wait..."`（直译：系统正在更新，请稍候……）

#### 阶段 3：跳转系统无障碍详情页施压与拒权死锁闭环

* **行为序列与强迫交互**：
  1. 点击 `"Open Flash Player"` 跳转至系统 `Accessibility` 列表，在 `DOWNLOADED APPS` 下展示 `Flash Player (Off)`；进入服务详情页后可见 `Use Flash Player` 开关与 `Flash Player shortcut`（`Hold volume keys`），服务说明框以功能不可用进行胁迫。
  2. 开启开关后系统弹出高危确认框 `"Allow Flash Player to have full control of your device?"`（含 `Allow` 与 `Deny`）。
  3. 真机 UTG 实测点击 `Deny` 拒绝授权后，页面被强行打回并死锁滞留于 `"Select Flash Player in Settings"` / `"Open Flash Player"` 图文引导页，在 `+2.0s` 与 `+10.5s` 连续采样中均无法退出，形成完整闭环。
* **真实诱骗原话 / 界面文案**：

> **【无障碍服务说明文案（`android:description`）】**
> * `"You must enable Flash Player in order to get full functionality of the application. Flash Player will not work correctly."`（直译：您必须启用 Flash Player 才能获得应用的完整功能。Flash Player 将无法正常运行。）

![阶段 3 实景（本机实拍）：12 步真机 UTG 完整流转记录，涵盖首屏文件/短信审核、Flash Player 本地图文引导页、系统无障碍列表与详情页确认框，以及点 Deny 后 +2.0s/+10.5s 仍被锁死于引导页的闭环过程](../../../../assets/samples/android/1f5e3e5465c6_utg_storyboard.png)

#### 阶段 4：获权后延迟激活金融监控与锁屏 PIN 窃取

* **行为序列与强迫交互**：
  1. 样本采用“未获无障碍权限绝不激活核心监控载荷”的延迟唤醒策略；一旦无障碍服务被用户开启，二阶段核心远控逻辑才正式启动。
  2. 依托无障碍窗口内容读取、`MediaProjection` 屏幕捕获与短信拦截能力，对 200 余款金融与银行应用实施覆盖监控，窃取银行凭证、短信验证码及设备锁屏 PIN 码。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **基础结构与权限组合**：标准未加壳 APK，含 1 个 DEX（`1,302,132` 字节，`packer_hits` 为空）；Manifest 声明 18 项权限，与 DEX 明文共同命中 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`MediaProjection`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_INSTALL_PACKAGES`、`SYSTEM_ALERT_WINDOW`。
* **RC4 二阶段解密与混淆标识**：采用三段十六进制随机包名（`com.bf4eba1fcde137.dc20a2a5.bcc9909d03e33ddf0b3d`）及随机小写类名/服务名（`erhesr`、`tblvifn`、`tvpeqghuln`、`vkiiukmqt`）；启动后静默拉起服务并以 RC4 算法解密加载内嵌 `eventBot` 二阶段 DEX，在获得无障碍权限后方才激活核心银行监控模块。
* **三重品牌伪装与本土化资产**：桌面应用名、无障碍服务 `label` 与引导文案三者统一冒用已停服的 `Flash Player` 品牌，配合本地 HTML 实景截图教学页面与 `"System updating, please wait..."` 旋转遮罩页实现诱骗与作业掩护。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页链接（本篇为本地静态取证与真机 UTG 实测单包档案，关联母事件 `wiki/[高危权限诱导] Permission Inducement/[事件] EventBot伪装办公软件无障碍监听200家银行与锁屏PIN木马.md`）
* **真实下载样本**：
  * 样本 SHA-256：`1f5e3e5465c6d10ea80960a908dd75c123a295a4a49edf593f458a6253a3b773`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/EventBot_1f5e3e5465c6d10e.apk`
  * 原归档本地实体与真机 UTG 目录：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\EventBot__1f5e3e5465.apk`、`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\EventBot__1f5e3e5465`
