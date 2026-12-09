# [事件] Sturnus借HTML覆盖层与无障碍窃取欧洲网银凭据及加密聊天

* **攻击类型**：密码框诱导 / 移动银行木马（Android 银行应用 HTML WebView 覆盖层钓鱼、无障碍按键与 UI 树窃密、端到端加密聊天明文读取及黑屏/假系统更新遮罩后台盗刷）
* **活跃时间与地区**：2025年10月–2025年11月（ThreatFabric 于 2025年11月20日披露，在野样本 `0cf970d2ee94c444...` 证书签发时间为 2025年10月14日） · 主要针对南欧与中欧地区金融机构（区域化 HTML 银行覆盖层模板）；当时尚处于早期评估与调优阶段（样本量较少、呈短时断续投放）
* **涉事软件与样本**：
  * **恶意家族**：`Sturnus`（私有运营 Android 银行木马，别名 `TrojanSpy.AndroidOS.STURNUS.A`）
  * **涉案伪装应用与包名**：
    * `Google Chrome` / 包名 `com.klivkfbky.izaybebnx` / SHA-256 `045a15df1121ec2a6387ba15ae72f8e658c52af852405890d989623cf7f6b0e5` / C2 `amoled[.]multicoloredhdrsupport[.]xyz`
    * `Preemix Box` / 包名 `com.uvxuthoq.noscjahae`（内部组件包名伪装为 `com.chrome.wupdater.*`，自签证书主题冒充 `CN=Google Chrome, OU=Google, O=Google Inc, L=Mountain View, ST=California, C=US`，签发时间 `2025-10-14`） / SHA-256 `0cf970d2ee94c44408ab6cbcaabfee468ac202346b9980f240c2feb9f6eb246d` / C2 `walnut[.]almondcollections[.]com`（本地已核验实样，归档路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Sturnus_0cf970d2ee94_0cf970d2ee94c44408ab6cbcaabfee468ac202346b9980f240c2feb9f6eb246d.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Sturnus_0cf970d2ee94c444.apk`）
  * **同行为序列关联在野参考样本**：`Alien`（伪装健身应用 `Gym and Fitness Trainer` / 包名 `com.dream.caution` / SHA-256 `d0c32e4c17de29509486482e515956033a27982c41c54392f9e0ce826840daec` / 内置开发测试端点 `hxxp://10[.]237[.]14[.]141:9085/pass/v2/register` / 归档路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Alien_d0c32e4c17de_d0c32e4c17de29509486482e515956033a27982c41c54392f9e0ce826840daec.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Alien_d0c32e4c17de2950.apk`）
  * **受监控加密通讯与金融目标**：南欧及中欧移动网银应用、WhatsApp、Telegram、Signal（本地样本亦探测 OPPO ColorOS 安全支付组件 `com.coloros.securepay`）
  * **高危权限与特权组件**：`BIND_ACCESSIBILITY_SERVICE`（无障碍服务）、`BIND_DEVICE_ADMIN`（设备管理器）、通知监听服务（`NotificationListenerService`）、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`MediaProjection` / 屏幕捕获与虚拟显示接口

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装与侧载投放

* **行为序列与强迫交互**：
  1. 攻击者将木马打包为日常实用工具或浏览器伪装应用（如 `Google Chrome` 或 `Preemix Box`），通过自签证书将颁发者/主体字段伪造为 `CN=Google Chrome, OU=Google, O=Google Inc, L=Mountain View, ST=California, C=US`，诱导受害者侧载安装。
  2. 样本内部服务组件与包名进一步伪装成 Chrome 更新模块（`com.chrome.wupdater.acsb.accs`、`com.chrome.wupdater.rcvs.dar`、`com.chrome.wupdater.srcv.ntfy`），且无障碍服务描述（`accessibility_service_description`）仅填写极简字符串 `"App"` 以降低用户在系统设置中的警觉。
  3. 设备首次激活后，木马通过 HTTP POST 向 C2 端点发送占位载荷完成注册，获取服务器下发的 UUID（客户端标识）与 RSA 公钥；随后本地生成 256 位 AES 密钥，经 `RSA/ECB/OAEPWithSHA-1AndMGF1Padding` 加密回传 C2，后续通信切换为 `AES/CBC/PKCS5Padding` 二进制协议并同步建立 WebSocket（WSS）实时远控通道。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段应用商店或短信引流话术，本地实样包名与证书主题伪装文本如下：

> **【本地实样证书与伪装标识】**
> * 显示应用名：`Preemix Box` / `Google Chrome`
> * 伪造签名证书主题：`CN=Google Chrome, OU=Google, O=Google Inc, L=Mountain View, ST=California, C=US`

#### 阶段 2：假应用更新遮罩掩护与特权权限诱导

* **行为序列与强迫交互**：
  1. 安装并启动 `Preemix Box` 后，应用立即渲染内置 `assets/overlay.html` 假应用更新遮罩页，以“安装最新版本”“增强安全特性”和动态进度条拖延并引导用户配合授权。
  2. 界面弹窗请求后台常驻运行（忽略电池优化），同时引导用户依次进入系统设置开启“已下载的服务（Downloaded Services）”中的 `PreemixBox` 无障碍服务、设备管理器（Device Administrator）及通知监听权限。
* **真实诱骗原话 / 界面文案**：

> **【实测样本假应用更新遮罩页原话（`assets/overlay.html`）】**
> * 页面标题：`"PreemixBox is updating"`（“PreemixBox 正在更新”）
> * 更新提示与进度：`"Please wait while we install the latest version"`（“正在安装最新版本，请稍候”）— `"Preparing update 0%"`（“正在准备更新 0%”）
> * 伪造更新日志：`"What's New: Enhanced security features / Improved performance and stability / New privacy controls / Bug fixes and optimizations"`（“更新内容：增强的安全特性 / 性能与稳定性提升 / 全新隐私控制 / 错误修复与优化”）
> * 防中断恐吓提示：`"⚠ Please don't close this window during the update process"`（“⚠ 更新过程中请勿关闭此窗口”）
> * 界面步骤指引（见实拍截图）：引导用户点击 `"Continue"`（“继续”），并在 `"Accessibility"`（“无障碍”）中打开 `"Downloaded Services"` 或 `"Installed Services"` 激活 `"PreemixBox"`（`"Activate the \"PreemixBox\" option."`），随后弹出系统后台运行授权框：`"Let app always run in background?"`（“允许应用始终在后台运行吗？”）

![阶段 2 实景（本机实拍）：PreemixBox Update 假更新网页提示点击 Continue 并按步骤开启无障碍服务](../../assets/samples/android/0cf970d2ee94_apk_webview_overlay.png)

![阶段 2 实景（本机实拍）：PreemixBox Update 假更新引导页面与后台常驻权限诱导弹窗](../../assets/samples/android/0cf970d2ee94_emu_step2.png)

#### 阶段 3：网银 HTML 覆盖层窃密与加密聊天明文截取

* **行为序列与强迫交互**：
  1. 木马通过 12 个内部广播接收器、安全检测线程及无障碍服务持续监测前台应用包名，并在 `/data/user/0/<malware_package>/files/overlays/` 持久化维护针对南欧与中欧银行的 HTML 钓鱼覆盖层模板。
  2. 当受害者打开目标银行应用时，木马依据指令（`ENABLE_INJECT` / `RELOAD_INJECTS`）立即拉起启用 JavaScript 与 DOM Storage 的全屏 WebView 覆盖层，渲染高仿银行登录页；通过 `WebView.addJavascriptInterface` 实时截获并回传账号、密码及 PIN，窃密完成后立即禁用该目标的覆盖层（`DISABLE_INJECT`）以避免重复弹窗引起怀疑。
  3. 同步利用无障碍事件（`TYPE_VIEW_TEXT_CHANGED`、`TYPE_VIEW_FOCUSED`、`TYPE_VIEW_CLICKED`、`TYPE_WINDOW_CONTENT_CHANGED`）实施全局按键记录与 UI 树结构化采集，并结合 `PIN_SOLVER` / `PIN_SOLVER2` 窃取锁屏 PIN 与解锁口令；即使屏幕存在 `FLAG_SECURE` 标志或网络中断无法实时传图，仍可通过 UI 树重建用户操作。
  4. 当受害者打开 WhatsApp、Telegram 或 Signal 时，木马自动激活无障碍 UI 树采集（`getRootInActiveWindow`），在消息被合法客户端解密呈现于屏幕后直接抄录联系人、完整会话线程及收发消息明文，从而绕过端到端加密（E2EE）。
* **真实诱骗原话 / 界面文案**：原文与报告未披露具体单家欧洲银行 HTML 覆盖层的逐字钓鱼表单文本（仅披露各银行模板均复制对应合法银行登录界面并通过 WebView JS 桥接回传凭据）。

#### 阶段 4：黑屏/假系统更新遮罩掩护后台盗刷与防卸载对抗

* **行为序列与强迫交互**：
  1. 攻击者通过 C2 下发 `START_VNC` 或 `START_HVNC` 启动远程会话（主通道基于系统显示捕获框架 `MediaProjection` + `VirtualDisplay` 并由原生库实现 VNC RFB 协议流式传输，备用通道使用无障碍截图及 UI 节点指令 `clickNode` / `textSender` / `gensureScroll` / `buttonAction` / `nodesInfo` 直接静默操作界面）。
  2. 执行后台资金划转时，攻击者下发 `ENABLE_BLACK_OVERLAY`（`enableBlackScreen`）或 `ENABLE_UPDATE_OVERLAY`，在受害者屏幕顶层覆盖纯黑全屏遮罩，或渲染内置 `assets/black.html` 假“Android 系统更新”黑屏页面，利用阻断关机提示威慑受害者不要重启或关闭设备。
  3. 木马借助已获取的设备管理器权限（`DeviceAdminReceiver`）监控密码更改与锁屏解锁事件，支持远程锁屏（`LOCK_SCREEN`）并阻止普通卸载与 ADB 卸载；一旦检测到用户打开系统设置试图关闭设备管理器或无障碍权限，无障碍监听立即识别对应控件并自动跳转离开设置页（同时支持 `HIDE_ICON`、`APP_HIDE`、`HIDE_SMS` 隐藏痕迹及短信验证码）。
* **真实诱骗原话 / 界面文案**：

> **【实测样本假系统更新黑屏遮罩页原话（`assets/black.html`）】**
> * 页面标题：`"Android System Update"`（“Android 系统更新”）
> * 假更新状态提示：`"Installing system update..."`（“正在安装系统更新……”）— `"Verifying system files 0%"`（“正在校验系统文件 0%”）— `"System update • Security patches"`（“系统更新 • 安全补丁”）
> * 阻断关机威慑原话：`"Do not turn off your device"`（“请勿关闭您的设备”）

---

### 真实样本静态逆向与代码对抗特征

* **通信与加密协议机制（ThreatFabric 分析）**：
  * 先通过 HTTP POST 注册设备并获取 UUID 与 RSA 公钥，本地生成 256 位 AES 密钥后以 `RSA/ECB/OAEPWithSHA-1AndMGF1Padding` 加密回传（明文 AES 密钥以 Base64 落盘）；后续采用 `AES/CBC/PKCS5Padding`（每条消息随机生成 16 字节 IV 并前置拼接自定义二进制头：消息类型、长度、UUID）与 WSS WebSocket 协同通信。
* **本地实样 `Sturnus`（`com.uvxuthoq.noscjahae` / `0cf970d2ee94c444...`）静态取证特征**：
  * 未加壳单 DEX（4,083,312 字节），`minSdk=26` / `targetSdk=35`（适配 Android 15），声明 35 项权限。
  * **三大核心特权组件**（统一伪装在 `com.chrome.wupdater` 包名空间下）：
    * `AccessibilityService`：`com.chrome.wupdater.acsb.accs`
    * `DeviceAdminReceiver`：`com.chrome.wupdater.rcvs.dar`
    * `NotificationListenerService`：`com.chrome.wupdater.srcv.ntfy`
  * **内置原生二进制与诱骗资产**：携带 `libbash.so`、`libxxd.so`；`assets/` 目录含 11 份 HTML/JS 资产，其中包括 `assets/overlay.html`（15,589 字节，假 `PreemixBox` 更新页）与 `assets/black.html`（13,760 字节，纯黑 `#000000` 背景假 `"Android System Update"` 遮罩页）。
  * **关键高危 API 与目标探测**：DEX 命中 `dispatchGesture`、`performGlobalAction`、`findAccessibilityNodeInfosByViewId`、`findAccessibilityNodeInfosByText`、`getRootInActiveWindow`、`lockNow`、`resetPassword`、`KeyguardManager`、`BiometricManager`、`createScreenCaptureIntent`、`createVirtualDisplay`、`ACTION_CHANGE_DEFAULT`、`WebView.addJavascriptInterface`，并主动探测 OPPO ColorOS 安全支付组件 `com.coloros.securepay`。
* **远控指令与无障碍动作集（ThreatFabric 披露）**：
  * 无障碍结构化操控：`buttonAction`、`clickNode`、`textSender`、`gensureScroll`、`lastClickedNode`、`nodesInfo`、`enableBlackScreen`、`disableBlackScreen`。
  * C2 远控指令：涵盖 `START_VNC` / `STOP_VNC`、`START_HVNC` / `STOP_HVNC`、`ENABLE_BLACK_OVERLAY` / `DISABLE_BLACK_OVERLAY`、`ENABLE_UPDATE_OVERLAY` / `DISABLE_UPDATE_OVERLAY`、`ENABLE_INJECT` / `DISABLE_INJECT` / `RELOAD_INJECTS`、`PIN_SOLVER` / `PIN_SOLVER2`、`HIDE_ICON`、`APP_HIDE`、`HIDE_SMS` / `UNHIDE_SMS`、`LOCK_SCREEN` / `UNLOCK_SCREEN` 等 40 余项指令。
* **环境监测与反分析**：部署 12 个内部广播接收器与独立安全检测线程，持续采集并上报网络连接、电池/电源、SIM 变更、应用安装、USB 状态、Root 痕迹、开发者模式、ADB 调试、SELinux 状态与系统补丁级别。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ThreatFabric: Sturnus: Mobile Banking Malware bypassing WhatsApp, Telegram and Signal Encryption](https://www.threatfabric.com/blogs/sturnus-banking-trojan-bypassing-whatsapp-telegram-and-signal)
* **真实下载样本**：
  * `Sturnus`（`com.uvxuthoq.noscjahae` / `Preemix Box`）：[MalwareBazaar 样本归档](https://bazaar.abuse.ch/sample/0cf970d2ee94c44408ab6cbcaabfee468ac202346b9980f240c2feb9f6eb246d/) ｜ SHA-256: `0cf970d2ee94c44408ab6cbcaabfee468ac202346b9980f240c2feb9f6eb246d` ｜ 本地归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Sturnus_0cf970d2ee94_0cf970d2ee94c44408ab6cbcaabfee468ac202346b9980f240c2feb9f6eb246d.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Sturnus_0cf970d2ee94c444.apk`
  * `Alien`（`com.dream.caution` / `Gym and Fitness Trainer`，同序列关联参考实样）：SHA-256: `d0c32e4c17de29509486482e515956033a27982c41c54392f9e0ce826840daec` ｜ 本地归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Alien_d0c32e4c17de_d0c32e4c17de29509486482e515956033a27982c41c54392f9e0ce826840daec.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Alien_d0c32e4c17de2950.apk`
* 本地样本总库路径（归档压缩包）：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Sturnus_0cf970d2ee94_0cf970d2ee94c44408ab6cbcaabfee468ac202346b9980f240c2feb9f6eb246d.zip`
* 本地样本总库路径（APK 载荷）：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Sturnus_0cf970d2ee94c444.apk`
