# [事件] DroidLock安卓接管木马假冒西班牙运营商门户诱开无障碍自授管理员并投射假系统更新锁机案

* **攻击类型**：高危权限诱导 · 双阶段投放器（Dropper）绕过受限设置 + 无障碍链式自授设备管理员（Device Admin）与录屏/VNC 全权设备接管及勒索锁机木马
* **活跃时间与地区**：2025 年 12 月由 Zimperium zLabs 披露 · 主要针对西班牙语 Android 用户（西班牙及欧洲地区） · 原文未披露具体感染规模与涉案金额，分析识别出其完整支持的 15 条 C2 远控与接管指令
* **涉事软件与样本**：
  * **恶意家族**：DroidLock（Zimperium 指出其具备设备锁定与威胁擦除能力，性质更接近勒索软件，但并不实际加密文件）
  * **伪装应用与诱饵品牌**：仿冒西班牙主流电信运营商 Orange 等品牌应用，通过钓鱼网站投递第一阶段释放器（Dropper）APK 并释放第二阶段载荷
  * **C2 通信机制**：初始阶段通过 HTTP 上报设备基础分析数据，第二阶段切换为 WebSocket 双向通道接收指令与回传窃密数据
  * **涉案高危权限与系统组件**：Android 无障碍服务（Accessibility Services）、设备管理器权限（`BIND_DEVICE_ADMIN` / `DevicePolicyManager.lockNow()`）、`MediaProjection` + `VirtualDisplay` 前台屏幕录制、短信/通话记录/通讯录/录音权限、`NotificationListenerService`（拦截 OTP）、前置摄像头拍照与剪贴板读取

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒运营商钓鱼网站引流与双阶段释放器安装

* **行为序列与强迫交互**：
  1. 攻击者搭建高仿西班牙电信运营商（如 Orange）门户的钓鱼网站，诱骗西班牙语 Android 用户下载并安装第一阶段释放器（Dropper）APK。
  2. 第一阶段释放器运行后，欺骗受害者在界面引导下完成第二阶段载荷（实际包含 DroidLock 恶意主体）的安装，以此绕过 Android 系统对直接侧载应用开启无障碍服务的受限设置（Restricted Setting）限制。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 报告指出，感染链由钓鱼网站分发第一阶段释放器启动，该释放器专门欺骗受害者安装第二阶段载荷应用以绕过 Android 系统的无障碍限制策略。

#### 阶段 2：诱导开启无障碍服务并自动审批系统高危权限

* **行为序列与强迫交互**：
  1. 第二阶段恶意载荷安装启动后，在界面中向受害者请求授予无障碍服务（Accessibility Services）权限。
  2. 一旦受害者手动开启无障碍权限，DroidLock 立即利用自动化点击能力在后台自动批准多项高危系统权限，涵盖读取短信（SMS）、通话记录、通讯录、音频录制以及 `BIND_DEVICE_ADMIN` 设备管理员最高控制权限。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 报告指出，受害者一旦授予无障碍权限，木马即自动代为批准访问短信、通话记录、通讯录与音频等一系列敏感权限，并在安装初期同步索取设备管理员（Device Admin）权限。

#### 阶段 3：窃取锁屏图案、投影假系统更新黑屏遮罩与 VNC 盗刷

* **行为序列与强迫交互**：
  1. 恶意程序通过 WebSocket 持续监听并执行 C2 指令（支持 `VNC`、`BLACK_SCREEN`、`BLACK_SCREEN_UPDATE_SYSTEM`、`INJECT_APP`、`APP_BLOCK_LOCK_PATTERN` 等 15 类命令），同时作为持久前台服务调用 `MediaProjection` 和 `VirtualDisplay` 将屏幕画面编码为 Base64 JPEG 实时传输至远端服务器，借此窃取屏幕上显示的登录凭据与多因素认证（MFA）验证码。
  2. 当无障碍服务监听到来自 C2 目标列表应用包名的 `TYPE_WINDOW_STATE_CHANGED` 事件时，木马触发双轨覆盖层窃密：其一是从 APK 的 `assets` 目录加载内存级「图案解锁（Lock Pattern）」全屏覆盖层（由 `APP_BLOCK_LOCK_PATTERN` 指令下发目标包名与图标），诱骗用户输入手机解锁手势；其二是查询本地数据库，在匹配的目标应用上方弹出全屏 WebView 覆盖层渲染攻击者控制的 HTML 钓鱼页面窃取账户凭据。
  3. 当攻击者准备在后台通过 VNC 远程操控受害者手机界面或实施静默操作时，C2 下发 `BLACK_SCREEN_UPDATE_SYSTEM` 指令，在手机最上层投射逼真的「Android 系统更新」全屏遮罩画面并屏蔽用户触摸交互，阻止受害者发现异常或中断操作。
* **真实诱骗原话 / 界面文案**：

> **【假冒 Android 系统更新全屏遮罩文案（原文转述）】**
> * 全屏弹出伪造的 Android 系统更新界面，明确指示受害者不要关闭电源或重启设备（`"instructing victims not to power off or restart their devices"`），以此在后台 VNC 操控与窃密期间将机主隔离在真实界面之外。

#### 阶段 4：利用设备管理员篡改 PIN 码彻底锁机并投射勒索恐吓页

* **行为序列与强迫交互**：
  1. 攻击者下发 `MUTE` 将手机静音，并利用已获得的设备管理员权限执行 `BLOCK_BIOMETRIC` 锁定设备、修改设备的解锁 PIN 码、密码或生物识别设置，甚至直接将合法机主无限期锁死在设备之外。
  2. 接收到 C2 的 `RANSOMWARE` 指令后，木马通过 WebView 在屏幕最顶层弹出全屏恐吓警告界面（Scary Overlay），列出设备 ID 与攻击者邮箱联系方式，限令受害者在 24 小时内通过邮件联系并支付赎金，威胁逾期将销毁设备上所有文件；尽管 DroidLock 并不真正执行文件加密，但其持有的 `WIPE` 指令可利用设备管理员权限直接触发恢复出厂设置（Factory Reset）彻底擦除全机数据，此外还可通过 `CAMERA` 指令调用前置摄像头拍摄受害者照片。
* **真实诱骗原话 / 界面文案**：

> **【勒索威慑全屏覆盖层（原文转述）】**
> * 全屏 WebView 警告页面要求受害者必须根据屏幕给出的邮箱与设备 ID 立即联系威胁行为者，并发出严厉警告：若未能在 24 小时内照办，设备中的所有文件将被全部销毁（支付赎金否则擦除全机）。

---

### 真实样本静态逆向与代码对抗特征

* **完整 C2 指令集（15 条 WebSocket 控制指令）**：
  * `DEVICE_ADMIN`：请求授予设备管理员权限
  * `BLACK_SCREEN`：在屏幕顶层展示纯黑遮罩覆盖层
  * `NOTIFICATION`：发送带有指定标题、包名与图标的伪造通知
  * `BLOCK_BIOMETRIC`：利用设备管理员权限锁定设备（`DevicePolicyManager.lockNow()`）并阻断生物识别解锁
  * `BLACK_SCREEN_UPDATE_SYSTEM`：投射假冒系统更新覆盖层并阻断用户一切界面交互
  * `VNC`：将 VNC 远控标记置为 `true` 以启用实时屏幕流与远程输入注入
  * `MUTE`：将设备静音
  * `WIPE`：调用设备管理员权限对设备执行恢复出厂设置擦除
  * `RANSOMWARE`：通过 WebView 展示全屏勒索警告覆盖层
  * `APP_BLOCK`：更新本地存储的受阻断应用包名列表
  * `APP_BLOCK_LOCK_PATTERN`：更新需触发锁屏图案窃取覆盖层的目标应用包名及图标列表
  * `TURNSCREENON`：通过 WakeLock 强制点亮设备屏幕
  * `CAMERA`：将相机标记置为 `true`，开启摄像头（含前置拍照）
  * `UNINSTALL_APP`：卸载服务端指定的特定应用
  * `INJECT_APP`：针对目标应用动态存储并投射凭据窃取覆盖层
* **双轨覆盖层与触发条件**：
  * 依托无障碍服务捕获 `TYPE_WINDOW_STATE_CHANGED` 窗口状态变更事件，先核对触发包名是否在动态目标列表中。
  * **分支一（Lock Pattern 窃取）**：直接从 APK `assets` 文件夹快速加载内存级图案绘制 UI 覆于目标应用之上，捕获受害者设备解锁手势。
  * **分支二（WebView 凭证注入）**：查询本地数据库映射表（Package Name → HTML），命中后启动全屏 WebView 渲染攻击者预设的仿冒页面 HTML 窃取口令。
* **持久录屏与敏感数据采集**：
  * 通过 `MediaProjection` 与 `VirtualDisplay` 作为持久前台服务持续抓取屏幕帧，转换为 Base64 编码的 JPEG 数据经 WebSocket 外传；结合 `NotificationListenerService`、SMS BroadcastReceiver、剪贴板监听与键盘记录，覆盖 OTP 拦截、软件列表枚举、位置追踪与 UI 树捕获（MITRE ATT&CK 映射涵盖 `T1660`、`T1626.001`、`T1655.001`、`T1629.002`、`T1516`、`T1517`、`T1513`、`T1512` 等）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Total Takeover: DroidLock Hijacks Your Device](https://zimperium.com/blog/total-takeover-droidlock-hijacks-your-device)
