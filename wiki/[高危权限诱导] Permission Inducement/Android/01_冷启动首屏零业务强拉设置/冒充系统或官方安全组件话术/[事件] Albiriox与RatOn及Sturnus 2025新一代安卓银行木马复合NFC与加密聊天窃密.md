# [事件] Albiriox与RatOn及Sturnus 2025新一代安卓银行木马复合NFC与加密聊天窃密

* **攻击类型**：Android 移动银行木马与端侧欺诈（On-Device Fraud, ODF / 钓鱼短信与仿冒 Google Play 侧载滴管 / 诱导开启无障碍与设备管理器权限 / 黑屏 VNC 与 AcVNC 绕过 `FLAG_SECURE` / 端到端加密聊天明文屏幕窃取 / 覆盖层窃密与防卸载自保护；注：原案摘要同时提及同期在捷克/斯洛伐克融合 NFC 中继与 ATS 的 RatOn 家族，本档案主线依据已归档权威技术报告详细还原 Albiriox 与 Sturnus）
* **活跃时间与地区**：2025 年 9 月—2025 年 11 月（Albiriox 于 2025 年 9 月下旬在 Telegram 与俄语地下论坛内测，2025 年 10 月转向公开 MaaS 运营，早期实战活动重点针对奥地利/DACH 德语区受害者；Sturnus 于 2025 年 11 月披露，处于测试与定向投递阶段，重点针对南欧与中欧金融机构）· Albiriox 硬编码监控全球 **400+ 款**传统银行、金融科技、支付机构、加密货币交易所与数字钱包应用；Albiriox MaaS 订阅定价在 2025 年 10 月 21 日前为 **650 美元/月**，之后涨至 **720 美元/月**。
* **涉事软件与样本**：
  * **恶意家族**：`Albiriox`（俄语背景 MaaS 银行木马，集成 `Golden Crypt` 加密混淆服务提供 FUD 定制生成器）、`Sturnus` / `Sturnus.A`（私有运营的高隐蔽性银行木马）
  * **伪装应用与包名**：
    * Albiriox 伪装：`PENNY` / `Penny Market`（滴管包名 `com.example.myapplication`，MD5：`b6bae028ce6b0eff784de1c5e766ee33`、`61b59eb41c0ae7fc94f800812860b22a`、`f09b82182a5935a27566cdb570ce668f`）；载荷 `nmz.nmz`（包名 `com.nmz.nmz`，MD5：`f5b501e3d766f3024eb532893acc8c6c`）
    * Sturnus 伪装：`Google Chrome`（包名 `com.klivkfbky.izaybebnx`，SHA-256：`045a15df1121ec2a6387ba15ae72f8e658c52af852405890d989623cf7f6b0e5`）；`Preemix Box`（包名 `com.uvxuthoq.noscjahae`，SHA-256：`0cf970d2ee94c44408ab6cbcaabfee468ac202346b9980f240c2feb9f6eb246d`）
  * **钓鱼投递域名（Albiriox）**：`google-app-download[.]download`、`google-get[.]download`、`google-aplication[.]download`、`play.google-get[.]store`、`google-app-get[.]com`、`google-get-app[.]com`、`google-app-install[.]com`
  * **C2 服务器**：Albiriox `194.32.79.94:5555`（TCP Socket）；Sturnus `amoled[.]multicoloredhdrsupport[.]xyz`、`walnut[.]almondcollections[.]com`（HTTP + WebSocket WSS）
  * **高危权限**：`REQUEST_INSTALL_PACKAGES`（允许安装未知应用）、`BIND_ACCESSIBILITY_SERVICE`（无障碍服务，用于 UI 树读取与注入操作）、`BIND_DEVICE_ADMIN`（设备管理器，防卸载与锁屏监控）、`SYSTEM_ALERT_WINDOW`（悬浮窗覆盖层）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：短信/社工引流与仿冒应用商店投递

* **行为序列与强迫交互**：
  1. **Albiriox 第一波直接下载链**：攻击者向奥地利受害者发送带有短链接的诱导短信，点击后跳转至高度仿冒 Google Play 视觉界面的德语钓鱼网页，伪装提供 DACH 地区知名折扣连锁超市 `"Penny Market"` 官方应用（附带伪造的评分、应用简介与安装提示），受害者点击 `"Install"` 后绕过官方商店直接下载滴管 APK。
  2. **Albiriox 第二波 WhatsApp 分流链**：随后钓鱼基建升级为四步互动表单以规避静态链接查杀——受害者先选择燃油供应商，再转动促销“幸运转盘”（`"wheel of fortune"`），随后页面要求输入手机号（前端脚本 `isValidAustrianNumber` 严格校验仅接收奥地利号码），数据直接回传至攻击者控制的 Telegram Bot，页面提示安装包将“通过 WhatsApp”发送并由专人联系。
  3. **Sturnus 侧载投递**：以私有渠道向南欧与中欧目标投递伪装为 `Google Chrome` 或 `Preemix Box` 的恶意安装包。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼落地页界面文案】（Albiriox 仿冒 Google Play 与四步抽奖表单）**
> * 仿冒页面提供德语应用说明、评分及 `"Install"`（安装）按钮，诱导下载 `"Penny Market"` 应用。
> * 升级版四步钓鱼页提示用户转动 `"wheel of fortune"`（幸运转盘）并填写奥地利手机号，宣称下载链接将 `"via WhatsApp"`（通过 WhatsApp）发送且代表人员将很快联系。

#### 阶段 2：两阶段释放与系统更新借口诱导拆盾

* **行为序列与强迫交互**：
  1. Albiriox 滴管采用 `JSONPacker` 技术动态解包以躲避静态特征检测。
  2. 受害者安装并首次打开伪装的 Penny 应用后，应用并未展示超市内容，而是立即弹出高仿系统的“系统更新（System Update）”界面，向受害者施压要求点击同意。
  3. 滴管以此为由引导受害者跳转系统设置授予**“允许安装未知应用（Install Unknown Apps）”**权限，一旦放行，立即在后台释放并诱导安装最终载荷 `Albiriox` 主体（如 `com.nmz.nmz`）。
  4. 随后 Albiriox 与 Sturnus 均进一步诱导用户开启**无障碍服务（Accessibility Service）**与**设备管理器（Device Administrator）**权限。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】（Albiriox 滴管伪造更新拆盾提示）**
> * 滴管启动后立即展示伪造的 `"System Update"`（系统更新）界面，向受害者施压诱导授予 `"Install Unknown Apps"`（允许安装未知应用）权限，随后安装第二阶段木马载荷。
> * Sturnus 支持通过 `REQUEST_PERMISSION` 与 `ENABLE_UPDATE_OVERLAY` 指令向用户弹出权限请求及“正在更新”遮罩提示。

#### 阶段 3：无障碍反制防卸载与通信/金融环境监控

* **行为序列与强迫交互**：
  1. **设备管理器自保护与防撤权回环（Sturnus）**：取得设备管理器权限后，Sturnus 持续监控锁屏密码变更、解锁尝试与锁屏状态；一旦监测到受害者进入系统设置试图取消其设备管理器激活状态，立即通过无障碍服务识别相关控件并**自动执行返回/跳离该设置页**，在权限被手动撤销前同时阻断常规卸载与 `adb` 卸载。
  2. **12 路广播接收器与风控反分析（Sturnus）**：通过 12 个内部广播接收器与专用安全检测线程持续采集设备网络、电池/电源、SIM 卡变更、应用安装、USB 行为、开发者模式、ADB 调试、SELinux 状态及系统补丁级别，识别沙箱或模拟器环境。
  3. **端到端加密聊天实时窃密（Sturnus）**：木马持续监听前台运行应用，每当受害者打开 `WhatsApp`、`Telegram` 或 `Signal` 时，自动激活无障碍 UI 树采集与事件监听（`TYPE_VIEW_TEXT_CHANGED`、`TYPE_VIEW_FOCUSED`、`TYPE_VIEW_CLICKED`、`TYPE_WINDOW_CONTENT_CHANGED`），在应用完成端到端解密并渲染到屏幕后直接抓取联系人、完整对话线程与收发消息明文，使端到端加密在渲染层彻底失效。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段针对受害者的具体对话文案。

#### 阶段 4：黑屏遮罩远控与端侧资金盗转（ODF）

* **行为序列与强迫交互**：
  1. **覆盖层凭据收割**：Sturnus 在 `/data/user/0/<malware_package>/files/overlays/` 维护对应银行的 HTML 钓鱼模板，监测到目标金融应用启动即弹出高仿 WebView 登录页，通过 JS Bridge 将银行密码或钱包助记词直接传回 C2，得手后自动禁用该目标覆盖层以避免反复弹窗引起怀疑；Albiriox 亦内建 `AppInfos` 硬编码监控全球 400 余款金融与加密应用，并可在建立 VNC 后按需拉起目标覆盖层或系统更新覆盖层。
  2. **绕过 `FLAG_SECURE` 的双模远控与盲操作**：即便银行或加密钱包启用 `FLAG_SECURE` 禁止截屏录屏，Albiriox（支持 `AC VNC` 与标准 `VNC` 切换）与 Sturnus（基于无障碍 UI 树结构化描述与 VNC RFB 协议帧缓冲双通道）仍能完整还原界面节点树，并由攻击者下发精确坐标点击（`click` / `clickNode`）、滑动（`swipe` / `gensureScroll`）、文本注入（`text` / `textSender`）及物理按键模拟完成端侧转账与权限确认。
  3. **黑屏与更新假象掩护盗刷**：攻击者下发 `black_blank_screen` / `blank_screen`（Albiriox）或 `ENABLE_BLACK_OVERLAY` / `ENABLE_UPDATE_OVERLAY`（Sturnus），在受害者手机全屏铺设纯黑遮罩或“系统更新中”假界面屏蔽全部视觉反馈（同时可远程调节音量、隐藏应用图标 `HIDE_ICON`、隐藏拦截短信 `HIDE_SMS`），在受害者毫不知情的情况下于当前已登录金融会话内静默完成端侧资金盗转。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】（恶意木马端侧欺诈与遮罩行为）**
> * 攻击者通过无障碍服务观察用户全部操作、无需物理接触即可向输入框注入文本，并在后台执行欺诈交易时使用高仿银行登录覆盖层、更新样式覆盖层或全屏黑屏遮罩掩盖真实界面，使受害者在黑屏或“系统更新”假象掩护下无法察觉资金被盗转。

---

### 真实样本静态逆向与代码对抗特征

* **Albiriox 架构与 C2 控制协议**：
  * **加壳与混淆**：使用 `JSONPacker` 动态解包，MaaS 生成器整合第三方免杀服务 `Golden Crypt`。
  * **目标清单与握手协议**：目标列表硬编码于 `AppInfos` 类中；通过未加密 TCP Socket 与 C2 通信，启动即调用 `sendHandShake` 上报 HWID、设备型号与 Android 版本，后续以 JSON 格式配合 `ping`/`pong` 心跳维持会话。
  * **核心远控指令集**：包含 `get_phone_password`、`clear_phone_password`、`control`、`click`、`swipe`、`text`、`back`、`home`、`recent`、`power`、`volume_up`、`volume_down`、`blank_screen`、`black_blank_screen`、`live_key`、`live_key_stop`、`set_vnc_mode`、`launch_app`、`uninstall_app`、`get_apps`。
* **Sturnus 混合加密协议、无障碍与指令矩阵**：
  * **复合加密通信**：先通过 HTTP POST 向 C2 注册并获取 UUID 与 RSA 公钥；本地生成 256 位 AES 密钥并用 `RSA/ECB/OAEPWithSHA-1AndMGF1Padding` 加密回传（本地以 Base64 保存明文 AES 密钥）；后续通信采用 `AES/CBC/PKCS5Padding`（每条消息生成独立 16 字节 IV 并前置），封装含消息类型、长度与 UUID 的自定义二进制头；同时建立明文/混合 WebSocket（WSS）通道支撑实时 VNC 会话。
  * **覆盖层与无障碍节点控制**：覆盖层 HTML 模板存于 `/data/user/0/<malware_package>/files/overlays/`，通过带 JavaScript Bridge 的 WebView 窃密；无障碍远控动作包括 `buttonAction`、`clickNode`、`textSender`、`gensureScroll`、`lastClickedNode`、`nodesInfo`、`enableBlackScreen`、`disableBlackScreen`。
  * **完整 Bot 指令集（节选核心对抗与盗刷指令）**：`APP_HIDE`、`HIDE_ICON`、`LOCK_SCREEN`、`UNLOCK_SCREEN`、`PIN_SOLVER`、`PIN_SOLVER2`、`START_VNC`、`STOP_VNC`、`START_HVNC`、`STOP_HVNC`、`ENABLE_BLACK_OVERLAY`、`ENABLE_UPDATE_OVERLAY`、`RELOAD_INJECTS`、`ENABLE_INJECT`、`DISABLE_INJECT`、`REQUEST_PERMISSION`、`HIDE_SMS`、`SEND_SMS`、`CALL_PHONE`、`KILL_SELF`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Cleafy Labs: Albiriox RAT Targeting Global Finance & Crypto](https://www.cleafy.com/cleafy-labs/albiriox-rat-mobile-malware-targeting-global-finance-and-crypto-wallets)
  * [ThreatFabric: Sturnus Bypassing WhatsApp, Telegram & Signal](https://www.threatfabric.com/blogs/sturnus-banking-trojan-bypassing-whatsapp-telegram-and-signal)
