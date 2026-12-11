# [事件] Godfather Tech 2026安卓欺诈套件借设备管理员防卸载、14家支付商假PIN盘、通知监听截OTP与相册OCR活体录像案

* **攻击类型**：高危权限诱导（设备管理员防卸载、六大厂商自启/电池白名单诱导、无障碍键盘记录、通知与短信监听、支付覆盖与假 PIN 盘、相册 OCR 及前置活体录像重放）
* **活跃时间与地区**：2026 年 11 月披露（源自暴露的 149,000 文件镜像开发目录） · 全球范围（内置目录配置覆盖 **56 个国家与地区 182 家银行** 及 **38 家加密货币与支付平台** 的预设覆盖层，仅体现既定攻击目标清单，并不代表对应机构已被攻破）
* **涉事软件与样本**：
  * **恶意运营方与代码血统**：`Godfather Tech（教父科技）`（在 Telegram 活动、使用中文的商业 Android 欺诈套件卖家），核心载荷基于 `Flying Eagle（飞鹰）` RAT 代码库（关联面板及构建含 `Galaxy V6`、`com.se.lfi` 加载器等）
  * **伪装应用与下载分发域名**：仿冒 `Chrome`、`Google Play`、`UnionPay（银联）`、`TradingView` 及成人、约会、赌博主题诱饵页；诱饵模板托管于 `esou[.]bond` 编号子域名（`1–102`），下载宿主包括 `alidown3[.]com`、`zj410wtg7.apkdown1[.]lol`
  * **核心模板包名与 SHA-256 哈希**：
    * `source.apk`（V6 载荷模板，包名 `com.node.quick.pure`）：`f55c4621bf09b497b71beb55da8fa16ed1a7c8b5f60b2274f9289f4de4166ffe`
    * `kiss_template.apk`（包名 `com.tool.move.good`）：`749a7ad0e6135b08ec594a1b909563e850b443bf6a20c3f890b6296bbb77b7ca`
    * `ghost_template.apk`（Flutter 释放器外壳，包名 `com.ninja.magic.safe`）：`b5c1612bb553597105ad39c2bdb8f29daf94563c54889731cd0b6ee2aff05a13`
    * `migrator_full.apk`（木马化 PicsArt，包名 `com.acjvxogy.dfmtdk`）：`fd813ab6570c596784b460e8d4006041b0480df29aef6b331c75d47f73d6b4d2`
    * `apkstub.zip`（Flying Eagle 载荷存根模板）：`93015d97897b2eb2be35c5b9c787515a0531aacaf4f2da3987272dbcdfe689b3`
    * `com.se.lfi.p01.apk`（配置壳）：`6395097d1684d2e738b7356c7c8f444faccf2252643dc1037525c13897c49a3c`
  * **C2 与基础设施**：开发工作区镜像主机 `14.128.50.149`、`14.128.50.253`；Flying Eagle 面板与 WebSocket 通信 `ts5025[.]cc`（`wss://ts5025[.]cc/ws/session`、`/api/ws/`）及 MQTT、每设备独立 FRP 反向隧道；`beta666888[.]cc`（`com.se.lfi` 加载器）；`xfxf.liconsinc[.]top`（Galaxy V6 站点）；`mc.333[.]autos`（nginx 配置面板部署）；`s95[.]cn`（关联 `source.apk` 配置）
  * **高危权限**：`AccessibilityService`（无障碍服务）、`Device Admin`（设备管理员）、`SMS_RECEIVED` 短信读取、Notification Access（`NotificationListenerService`）、`QUERY_ALL_PACKAGES`、`RECEIVE_BOOT_COMPLETED`、`MediaProjection`、前置摄像头与 `MediaStore` 相册读取

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触、诱饵页引导与飞行模式侧载

* **行为序列与强迫交互**：
  1. 攻击者利用生成器将特洛伊木马化 APK 与基于 `esou[.]bond`（1–102 号子域名）打造的 102 套诱饵模板捆绑，经由 `alidown3[.]com` 或 `zj410wtg7.apkdown1[.]lol` 等下载域名分发。
  2. 诱饵页面以成人、交友、赌博或品牌仿冒主题吸引点击，将恶意应用伪装成 `Chrome`、`Google Play`、`UnionPay` 或 `TradingView` 等常见应用名称与图标。
  3. 针对系统安全拦截，安装页面明确引导受害者忽略系统弹出的安全警告，并在**开启飞行模式（断网状态）**下完成恶意 APK 的侧载安装（MDM 设备遥测可见飞行模式下新侧载 APK 安装事件）。
* **真实诱骗原话 / 界面文案**：

> **【诱饵下载页引导话术（Spectrum Security 原文转述）】**
> * 成人、约会、赌博及仿冒品牌主题安装页面向用户指示忽略安全警告，并在飞行模式下完成侧载安装。

#### 阶段 2：端内连环提权、隐藏图标与六大 OEM 白名单驻留

* **行为序列与强迫交互**：
  1. 恶意应用启动后向受害者集中申请**无障碍服务（Accessibility）**、**设备管理员（Device Admin）**、**短信权限**及**通知访问权限（Notification Access）**。
  2. 一旦获取设备管理员（Device Admin receiver 激活）权限，样本立即启用**防卸载保护（Anti-uninstall）**，并通过调用 `setComponentEnabledSetting` 隐藏桌面启动器图标，使受害者无法在常规桌面找到并卸载该程序。
  3. 样本同步注册 `RECEIVE_BOOT_COMPLETED` 开机自启广播，并引导配置针对 **小米（Xiaomi）、华为（Huawei）、荣耀（Honor）、OPPO、vivo 及三星（Samsung）** 六大品牌手机 ROM 的自启动与电池优化白名单，保障恶意进程在后台长期存活。
* **真实诱骗原话 / 界面文案**：
  * 原文未披露本阶段具体界面诱骗话术。

#### 阶段 3：枚举机内银行清单、触发 14 家支付商假 PIN 盘与无障碍击键记录

* **行为序列与强迫交互**：
  1. 获取核心权限后，RAT 通过 `QUERY_ALL_PACKAGES` 枚举设备内所有已安装应用并上传至操作员控制面板；设备随后携带网络类型、电量及无障碍权限状态上线注册，每当目录内目标应用被打开时，注入计数器（injection count）随之递增。
  2. 通过监听无障碍窗口状态变化（Accessibility window-state change），当受害者打开清单内目标银行或加密货币钱包时，木马立即在真应用顶层绘制欺诈覆盖层，或弹出仿冒 **14 家主流支付服务商** 品牌的**假 PIN 键盘（Fake PIN Pad）**，套取银行卡号、支付 PIN 码、验证码或钱包助记词（Wallet Recovery Words）。
  3. 与此同时，非当前活跃输入法的恶意无障碍服务持续读取 `TYPE_VIEW_TEXT_CHANGED` 与 `TYPE_VIEW_CLICKED` 事件（基于存根模板中的 `LiveKeysStrok` 键盘记录类谱系），完整记录应用内输入及设备锁屏 PIN 码与解锁图案并回传面板。
* **真实诱骗原话 / 界面文案**：

> **【金融覆盖层与 14 家支付商假 PIN 盘诱导信息（Spectrum Security 原文转述）】**
> * 当列表内的银行或钱包应用开启时，覆盖层及仿冒 14 家支付机构品牌的假 PIN 键盘向受害者弹窗提示输入银行卡号、支付 PIN 码、验证码或加密货币钱包助记词。

#### 阶段 4：双通道截获 OTP、相册 OCR 扫证件与前置活体录像

* **行为序列与强迫交互**：
  1. 恶意包同步监听 `SMS_RECEIVED` 系统广播并绑定 `NotificationListenerService`，双通道实时拦截并转发短信 OTP 验证码、银行动账/支付提醒通知，同时窃取设备通讯录联系人列表。
  2. 非相册类恶意应用在后台批量读取 `MediaStore` 本地图片库，对存储的照片执行**光学字符识别（OCR）**，自动提取受害者保存在手机相册中的银行卡号与身份证件号码。
  3. 针对银行账户等高敏业务的人脸核验防线，木马秘密调用**前置摄像头录制受害者面部活体视频（Liveness Video）**并回传至操作面板，用于后续绕过银行侧人脸识别校验的重放攻击。
* **真实诱骗原话 / 界面文案**：
  * 原文未披露本阶段具体界面诱骗话术。

#### 阶段 5：黑屏/假更新掩护下远控盗刷、AI 财富分级与面板间转卖

* **行为序列与强迫交互**：
  1. 实施账户接管时，恶意应用开启 `MediaProjection` 屏幕捕获并结合 `minicap` 流式传屏，通过出站 WebSocket（`wss://ts5025[.]cc/ws/session` 或 `/api/ws/`）、MQTT 及每台设备专属的 FRP 反向隧道向操作员提供实时屏幕串流与远程触控/输入注入。
  2. 若手机处于锁定状态，操作员可直接禁用生物识别解锁，并利用此前无障碍捕获的锁屏 PIN 码执行「一键解锁（one-click unlock）」；随后在屏幕上覆以**纯黑屏（pure black screen）**或**虚假「系统更新（system update）」覆盖层**，遮蔽后台真实操作，并在目标银行会话内完成资金盗转。
  3. 面板基础设施侧会将窃取的受害者短信内容发送至预设的**大语言模型（LLM）API**，由 AI 自动评估每位受害者的财务资产状况并优先筛选高净值目标；任务结束后或面临查杀时，操作员可下发「防卸载」「自毁（self-destruct）」抹除痕迹，或通过「设备转移（device transfer）」功能将已感染肉鸡在不同控制面板之间转卖交易。
* **真实诱骗原话 / 界面文案**：

> **【远程欺诈期遮蔽界面文案（Spectrum Security 披露）】**
> * 虚假系统升级遮罩提示：`"system update"`（英文直译：「系统更新」，与纯黑屏遮罩配合隐藏后台远控盗刷行为）

---

### 真实样本静态逆向与代码对抗特征

* **关键日志与行为遥测特征（Android Logcat / Web Proxy / MDM）**：
  * **安装与分发特征**：Web 代理可见向 `esou[.]bond` 编号子域（1–102）或 `alidown3[.]com` / `apkdown1[.]lol` 的 HTTP(S) 请求；MDM 捕获飞行模式（airplane mode）下侧载安装仿冒知名名称/图标且同时索要无障碍、设备管理员、短信与通知权限的 APK。
  * **持久化与防卸载**：Logcat 可见 `Device admin receiver` 激活、调用 `setComponentEnabledSetting` 隐藏启动器图标、`RECEIVE_BOOT_COMPLETED` 监听及小米/华为/荣耀/OPPO/vivo/三星自启白名单配置。
  * **键盘记录与覆盖层**：基于 Flying Eagle 存根模板的类谱系 `LiveKeysStrok`；非活跃输入法读取无障碍 `TYPE_VIEW_TEXT_CHANGED` 与 `TYPE_VIEW_CLICKED` 事件；基于 `QUERY_ALL_PACKAGES` 枚举与无障碍窗口状态变更触发 14 家支付商假 PIN 盘及银行/钱包覆盖层。
  * **多模态窃密与外传**：绑定 `NotificationListenerService` 与 `SMS_RECEIVED`；非图库应用批量读取 `MediaStore` 并执行相册 OCR；前置摄像头录制活体视频；`MediaProjection` + `minicap` 推流至 `wss://ts5025[.]cc/ws/session`、`/api/ws/`、MQTT 及每设备 FRP 反向隧道。
  * **控制面板出站 AI 画像**：操作员面板基础设施将受害者短信正文请求发送至外部配置的 LLM API 以评估财富水平。
* **关联 MITRE ATT&CK 映射**：`T1660`（钓鱼投递）、`T1626.001`（滥用设备管理员权限）、`T1628.001`（隐藏应用图标）、`T1629.001`（防卸载）、`T1418`（已安装软件发现）、`T1417.002`（GUI 覆盖层输入捕获）、`T1417.001`（无障碍键盘记录）、`T1517`（访问通知）、`T1636.004`（短信窃取）、`T1533`（本地相册 OCR 数据采集）、`T1512`（视频录制）、`T1513`（屏幕捕获）、`T1516`（输入注入）、`T1663`（FRP 远控隧道）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Godfather Tech Android fraud toolkit threat: detection, logs and IOCs - Spectrum Security](https://www.spectrum.security/threats/godfather-tech-android-fraud-toolkit)
