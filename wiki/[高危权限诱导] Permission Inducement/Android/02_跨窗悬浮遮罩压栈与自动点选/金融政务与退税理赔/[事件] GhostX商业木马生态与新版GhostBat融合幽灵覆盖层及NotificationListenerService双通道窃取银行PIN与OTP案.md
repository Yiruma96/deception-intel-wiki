# [事件] GhostX商业木马生态与新版GhostBat融合幽灵覆盖层及NotificationListenerService双通道窃取银行PIN与OTP案

* **攻击类型**：Android 商业犯罪生态（MaaS-style）与银行远控木马（Banking Trojan / RAT）· 伪政务违章短信钓鱼（Smishing）+ 多阶原生加壳释放（`libnetbridge.so`）+ 无障碍服务滥用（`Ghost Overlay` 透明触控劫持重放 + 60 款金融应用定向按键记录）+ `NotificationListenerService` 跨应用通知与短信 OTP 窃取
* **活跃时间与地区**：2025 年 10 月首次发现（早期经 `MiningDropper` 分发）持续追踪至 2026 年 10 月（研究结果入选 AVAR 大会）· 主要针对**印度** Android 用户及银行、UPI、电子钱包、金融科技与数字支付生态（覆盖 60 款主流印度金融支付应用，其中 `Ghost Overlay` 默认精确针对 Google Pay 与 MobiKwik）
* **涉事软件与样本**：
  * **生态与恶意家族**：运营者控制生态 `GhostX` + 移动端植入载荷 `GhostBat RAT`
  * **伪装应用与钓鱼域名/平台**：仿冒印度官方交通政务应用 `NextGen mParivahan` 与 `eChallan`（车辆违章查询/缴费应用，安装包示例 `mParivahan.apk` 大小 `12.5 MB`）；观测到的钓鱼网站域名 `go-parivahan.org`、仿 Google Play 风格下载页，以及用于托管分发恶意 APK 的公共 GitHub 仓库与资源
  * **C2 与 Firebase 后端**：
    * 早期 `NextGen mParivahan` 样本关联 Firebase 项目 `ghostx-panel`（通过 Firestore `app_config/network` 文档 `baseUrl` 字段下发后端地址，内含 `clients`、`bot_users`、`admins`、`admin_logins`、`settings`、`All_Users`、`Verify_Device` 等运营管理表）；早期变种亦曾使用 Telegram Bot 上报设备注册
    * 最新变种关联 Firebase 项目 `andromeda-d389d`（通过 Firebase Remote Config `base_url`、`ghost_overlay_enabled`、`ghost_overlay_packages`、`pin_target_packages`、`pin_min_digits` 动态调控），默认 REST C2 为 `hxxps://api[.]cloudsettle[.]org`，并结合 FCM 与可配置安全 WebSocket 通道
  * **加载器与组件**：6 类已识别加载器（原生 AES-CBC 容器、SPKZ/SPK1 格式、Java 内存 DEX 加载器、远程 APK 下载器、多阶 XOR/AES 加载器、最新原生 `libnetbridge.so` 加载器配合加密资产 `assets/isti52q4` 释放 `base.apk` + `split_config.dex.apk`）；核心 Worker `PinUploadWorker`
  * **目标金融应用清单**：`Ghost Overlay` 默认目标包名 `com.mobikwik_new`（MobiKwik）、`com.google.android.apps.nbu.paisa`、`com.google.android.apps.nbu.paisa.user`（Google Pay）；`pin_target_packages` 默认覆盖 60 款印度金融支付应用（包括 Google Pay、PhonePe、Paytm、MobiKwik、BHIM、SBI UPI、Axis Pay、BharatPe、CRED、Freecharge、PayZapp、Groww、Navi、Jupiter、OneCard、JioFinance、Samsung Pay 等）
  * **高危权限**：`Accessibility Service`（`TYPE_ACCESSIBILITY_OVERLAY` 与 `AccessibilityService.dispatchGesture()`）、`NotificationListenerService`、SMS 读取与发送、通话记录、系统悬浮窗、USSD 呼叫转移、开机自启 `BroadcastReceiver` 与前台服务

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：GhostX 后台动态生成违章短信钓鱼诱饵并跨渠道引流

* **行为序列与强迫交互**：
  1. 攻击者依托具备多角色认证（`admins`、`bot_users`、操作员设备指纹与在线状态审计 `admin_logins`）的 `GhostX` 运营后台持续变更钓鱼短信内容、钓鱼链接、车牌号与目标手机号。
  2. 通过短信钓鱼（Smishing）、搜索引擎、社交媒体及即时通讯工具向印度 Android 用户投放含有伪装政务或交通违章缴费链接的消息（如 `eChallan` 罚款查询/处理提示）。

![阶段 1 实景（报告原图）：新版 GhostBat RAT 完整 8 步感染链路总览图](../../../../assets/report_screenshots/p1_perm/cyble-com-79e9659462_db483238.png)

* **真实诱骗原话 / 界面文案**：

> **【钓鱼网页跳转卡片与诱饵摘要文案】**
> * `"eChallan Payment"`（电子违章罚款支付）
> * `"Check and pay your vehicle challan online"`（在线查询并缴纳您的车辆违章罚款）
> * `"Download App"`（下载应用）

#### 阶段 2：仿冒印度政务官网与 Google Play 下载页诱导侧载多阶加壳 APK

* **行为序列与强迫交互**：
  1. 受害者点击短信链接后，被跳转至高仿印度官方交通应用 `NextGen mParivahan` 的钓鱼网站（如 `go-parivahan.org`）或仿 Google Play 商店风格安装页，也可直接命中托管在 GitHub 公共仓库上的恶意 APK（如 `mParivahan.apk`，`12.5 MB`）。
  2. 网页以“政府官方认证”“交通警察认可”“100% 合法”等权威背书诱导用户下载并侧载安装外壳加载器 APK。
  3. 安装启动后，外层页面展示 `"Initializing..."` 进度动画掩护，后台由原生库 `libnetbridge.so` 对加密资产 `assets/isti52q4` 依次执行值派生、类 RC4 变换、AES-256-GCM 解密、提取 `MSZ1` 中间对象、`zlib` 解压与 `MSP1` 容器解包，最终释放并安装由 `base.apk` 与 `split_config.dex.apk` 组成的 split-APK 载荷。

![阶段 2 实景（报告原图）：仿冒印度政府官网的 go-parivahan.org 钓鱼下载页，假借“Official Government App”“NIC Verified”诱导点击“Download APK”](../../../../assets/report_screenshots/p1_perm/cyble-com-79e9659462_cf15b547.png)

* **真实诱骗原话 / 界面文案**：

> **【仿冒政务下载页诱导话术（截图 `go-parivahan.org` 实录）】**
> * `"Official Government App"`（政府官方应用）
> * `"mParivahan by Govt. of India"`（印度政府出品 mParivahan）
> * `"Your Vehicle Documents, Now Digital."`（您的车辆证件，现已数字化。）
> * `"Carry your RC, Driving License & vehicle info securely on your phone. Accepted by traffic police across India."`（在手机上安全携带您的行驶证、驾驶证及车辆信息，全印度交警认可。）
> * `"Download APK"`（下载 APK）
> * `"NIC Verified"` / `"Encrypted"` / `"100% Legal"`（NIC 认证 / 已加密 / 100% 合法）
> * `"4.2 Rating"` / `"10Cr+ Downloads"`（4.2 评分 / 1 亿以上下载量）

> **【应用安装初始化掩护界面文案】**
> * `"Initializing..."`（正在初始化…）

#### 阶段 3：伪装正常政务界面并诱导开启无障碍服务与通知监听双特权

* **行为序列与强迫交互**：
  1. 最终载荷安装完成后，向用户展示高度仿真的 `mParivahan` 功能首页（包含 `"Challan Check"`、`"Pay Now"`、`"Vehicle Info"`、`"Services"` 按钮）降低戒心，同时在首屏与权限引导环节请求授予 **Android 无障碍服务（Accessibility Service）**、短信、通话记录、悬浮窗权限，特定变种同步请求开启 **通知监听服务（`NotificationListenerService`）**。
  2. 获权后，木马采集设备标识、SIM 卡与运营商信息、已装应用列表并注册 FCM Token（`/devices/sim-info`、`/devices/update-token`），连接 `GhostX` C2 与 Firebase Remote Config（`andromeda-d389d`），同时注册开机自启 `BroadcastReceiver` 与前台服务保持心跳（`/ping-response`、`/devices/service-status`）。
* **真实诱骗原话 / 界面文案**：

> **【仿冒应用内诱导注册与功能入口文案】**
> * `"Device registered"`（设备已注册）
> * `"Challan Check"` / `"Pay Now"` / `"Vehicle Info"` / `"Services"`（违章查询 / 立即缴费 / 车辆信息 / 服务）

#### 阶段 4：无感 `Ghost Overlay` 透明劫持重放与 `NotificationListenerService` 双通道窃取 PIN 与 OTP

* **行为序列与强迫交互**：
  1. **通道一（`Ghost Overlay` 透明键盘劫持与手势重放）**：当 Firebase Remote Config 下发 `ghost_overlay_enabled` 为开启且无障碍服务检测到前台进入 `ghost_overlay_packages`（Google Pay 或 MobiKwik）的 PIN 输入页面时，木马不在表面覆盖假登录页，而是利用 `TYPE_ACCESSIBILITY_OVERLAY` 在真实数字键盘上方精准铺设 12 个透明触控区（对应数字 0–9 及 `DEL`、`OK`）。受害者点击数字时，透明层先截获触控坐标并记录 PIN 位数至缓冲区，随即临时释放该区域并调用 `AccessibilityService.dispatchGesture()` 在相同屏幕坐标重放完全一致的点击动作，使真实支付应用无感知地正常完成流程。
  2. **通道二（60 款金融应用定向无障碍按键窃密）**：当用户打开 `pin_target_packages` 所列的 60 款印度银行、UPI、钱包与理财应用并处于 PIN 输入上下文时，木马通过无障碍事件流结合 `pin_min_digits` 等长度规则重构用户输入的支付口令。采集到的凭据标记来源（如 `ghost_overlay`）后交由 `PinUploadWorker` 上传至 `hxxps://api[.]cloudsettle[.]org/pin-data`。
  3. **通道三（通知监听与短信/USSD 接管盗刷）**：部分变种通过伪造支付验证弹窗（`"Payment Verification"` / `"Enter UPI PIN"`）直接套取 UPI PIN 与银行卡信息；同时借助 `NotificationListenerService` 监控其他应用弹出的状态栏通知，并配合 `/sms/batch`、`/sms/new` 实时拦截短信 OTP；攻击者还可通过 `/sms/delivery-status` 控制受害者 SIM 卡群发钓鱼短信扩大传播，以及利用 USSD 操作操控呼叫转移（`/commands/call-forward/status`）拦截语音验证码或银行核验来电。
* **真实诱骗原话 / 界面文案**：

> **【伪造支付验证界面文案】**
> * `"Payment Verification"`（支付验证）
> * `"Enter UPI PIN"`（输入 UPI PIN 码）

---

### 真实样本静态逆向与代码对抗特征

* **6 类加载器演进与 `libnetbridge.so` 多阶解包链**：
  * 历史变种涵盖：原生 AES-CBC 保护 APK 容器、自定义 SPKZ/SPK1 格式、Java 内存 DEX 加载器、远程 APK 下载器（拉取二阶段 APK 并校验 SHA-256 后经系统包安装框架安装）、多阶 XOR/AES 加载器。
  * 最新原生加载器 `libnetbridge.so` 解包链：`assets/isti52q4` → 首阶段派生解码参数 → 类 RC4（RC4-like）变换 → AES-256-GCM 解密 → `MSZ1` 中间对象 → `zlib` 解压 → `MSP1` 容器 → 释放 `base.apk` 与 `split_config.dex.apk`（核心恶意代码位于拆分 DEX 中）。
* **动态配置与无障碍配置字段**：
  * Firebase Remote Config（项目 `andromeda-d389d`）：`base_url`（动态替换 REST C2，默认 `hxxps://api[.]cloudsettle[.]org`）、`ghost_overlay_enabled`、`ghost_overlay_packages`（`com.mobikwik_new`、`com.google.android.apps.nbu.paisa`、`com.google.android.apps.nbu.paisa.user`）、`pin_target_packages`（60 个金融应用包名）、`pin_min_digits`。
  * 早期样本 Firebase 项目 `ghostx-panel`：Firestore `app_config/network` 文档 `baseUrl` 字段；后台集合包括 `clients`、`bot_users`、`admins`、`admin_logins`、`settings`、`All_Users`、`Verify_Device`。
* **C2 REST API 端点完整清单（`hxxps://api[.]cloudsettle[.]org`）**：
  * `/sms/batch`（批量上传历史短信）、`/sms/new`（近实时上报新收短信）、`/sms/delivery-status`（回传远程代发短信投递状态）
  * `/call-logs/batch` & `/call-logs/new`（批量与实时上报通话记录）
  * `/devices/sim-info`（上报 SIM 卡与电信信息）、`/devices/update-token`（注册/更新 FCM Token）、`/devices/service-status`（上报服务运行状态）
  * `/commands/ack`（指令回执）、`/commands/call-forward/status`（上报 USSD 呼叫转移结果）
  * `/ping-response`（在线心跳响应）、`/upload-response`（通用上传与操作状态返回）
  * `/pin-data`（`PinUploadWorker` 上传 `ghost_overlay` 与无障碍按键捕获的 PIN 数据）、`/live-keylog/status`（上报/管理实时按键记录状态）

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [The GhostX Ecosystem: GhostBat RAT Introducing Accessibility Ghost Overlay & Notification-Listener OTP Theft - Cyble](https://cyble.com/blog/ghostx-forged-in-transit-licensed-to-deceive)
* [GhostBat Android Malware Targets 60 Banking and Payment Apps in India with Accessibility & Transparent PIN Overlays - Zimperium](https://zimperium.com/blog/mobile-threat-watch/ghostbat-android-malware-targets-60-banking-and-payment-apps-in-india)
* [Weekly Threat Intelligence Advisory (27 October 2026) - GhostBat Android Malware - Tata Communications](https://www.tatacommunications.com/hubfs/library/threat-advisory/documents/threat-intelligence-advisory-27-october-2026.pdf)
