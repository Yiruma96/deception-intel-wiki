# [APT] Skygofree仿冒移动运营商网络提速页面诱装监控端诱导无障碍与受控无线网连接案

* **攻击类型**：商业间谍软件 / 多阶段移动监控植入体（仿冒移动运营商提速页引导关闭未知来源限制、伪造配置更新前台通知隐藏图标、钓鱼话术诱导开启 `AccessibilityService` 及强制接入受控 Wi-Fi 嗅探）
* **活跃时间与地区**：早期版本开发于 2014 年底，2015 年起批量注册仿冒域名且分发最活跃，最新域名注册于 2017 年 10 月 31 日、最新样本签名有效期始于 2017 年 9 月 14 日，2017 年 10 月初被发现并于 2018 年 1 月由 Kaspersky 公开披露 · 仅在意大利境内观测到数名实际感染者（代码与基础设施线索指向意大利本土监控软件研发公司 `negg`）
* **涉事软件与样本**：
  * **仿冒运营商与诱饵安装包**：仿冒意大利主流电信运营商 Vodafone、Three（Tre）、TIM 与 Wind 的网络配置/4G LTE 提速更新工具，包括 `VODAFONE Configuratore v5_4_2.apk`、`Vodafone Configuratore.apk`、`Configuratore_3.apk`、`Configuratore_TIM.apk`、`Internet-TIM-4G-LTE.apk`、`WIND Configuratore v5_4_2.apk`、`appPro_AC.apk`；二阶段解析载荷 `parser.apk`
  * **分发站点与下载链接**：`217.194.13.133`（`/tre/internet/`、`/190/configurazione/vodafone/smartphone/index.html`）、`vodafoneinfinity.sytes.net`、`windupdate.serveftp.com`、`119.network`
  * **C2 与基础设施**：`url.plus`（`url.plus:5223` XMPP 通道、`url.plus/app/pro/` HTTP 注册）、`54.67.109.199`（Android 反弹 Shell 端口 `30010`、Windows 端口 `6500`）、`negg.ddns[.]net`、`negg1.ddns[.]net`、`negg2.ddns[.]net`；FCM 主题 `ngglobal`
  * **样本哈希（MD5）与证书**：Android 调试版样本 `70a937b2504b3ad6c623581424c7e53d`；签名证书签发者 `Issuer: CN = negg`；关联 Windows 间谍组件（2017 年初构建，尚不确定是否在野使用）：`msconf.exe`（`55fb01048b6287eadcbd9a0f86d21adf`）、`network.exe`（`f673bb1d519138ced7659484c0b66c5b`）、`system.exe`（`d3baa45ed342fbc5a56d974d36d5f73f`）、`update.exe`（`395f9f87df728134b5e3c1ca4d48e9fa`）、`wow.exe`（`16311b16fd48c1c87c6476a455093e7a`）、`skype_sync2.exe`（`6bcc3559d7405f25ea403317353d905f`）
  * **高危权限与系统白名单滥用**：Android `AccessibilityService`（无障碍服务）、设备管理员/华为手机「受保护应用（Protected Apps）」白名单、系统未知来源安装（Unknown Sources）及 Wi-Fi 配置写入权

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒电信运营商配置更新页诱导解除侧载限制

* **行为序列与强迫交互**：
  1. 攻击者自 2015 年起注册与移动运营商高度相似的域名并架设网页，在域名和页面视觉上完整仿冒 Vodafone、Three、TIM 与 Wind 等移动运营商官方门户（Kaspersky 研判此类页面极适于结合受控 Wi-Fi 中间人劫持或恶意重定向投递）。
  2. 网页以“避免网络连接故障、维持最高网速接入 4G 快速网络”为借口，诱导用户点击 `DOWNLOAD NOW` 下载伪装为运营商网络配置器的 APK 安装包。
  3. 页面专门附带图文分步「Installation Guide（安装指南）」，强迫诱导受害者进入手机系统路径开启「未知来源（Unknown Sources）」应用安装开关，随后从通知栏或下载目录点击 `Vodafone Configuration Update` 完成侧载安装，并要求重启设备等待确认短信。
* **真实诱骗原话 / 界面文案**：

> **【仿冒运营商网页主视觉及安装引导文案】**
> * `"NETWORK CONFIGURATION"`（网络配置）
> * `"** AGG. 2.3.2015 ***"`（2015 年 3 月 2 日更新）
> * `"Dear Customer, in order to avoid malfunctions to your internet connection, we encourage you to upgrade your configuration. Download the update now and keep on navigating at maximum speed!"`（尊敬的客户，为避免您的网络连接出现故障，我们建议您升级网络配置。立即下载更新，继续以最高速度畅游网络！）
> * `"DOWNLOAD NOW"`（立即下载）
> * `"Do you doubt how to configure your smartphone? Follow the simple steps below and enter the Vodafone Fast Network."`（不确定如何配置您的智能手机？请按照以下简单步骤操作，接入 Vodafone 高速网络。）
> * `"Installation Guide — Download: Click on the DOWNLOAD button you will find on this page and download the application on your smartphone. Set your Smartphone: Go to Settings-> Security for your device and put a check mark on Unknown Sources (some models are called Sources Unknown). Install: Go to notifications on your device (or directly in the Downloads folder) and click Vodafone Configuration Update to install. Try high speed: Restart your device and wait for confirmation sms. Your smartphone is now configured."`（安装指南 — 下载：点击本页面中的 DOWNLOAD 按钮将应用下载至您的手机。设置手机：前往设备“设置 -> 安全”，勾选“未知来源”（部分机型称为“未知来源应用”）。安装：前往设备通知栏（或直接进入“下载”文件夹），点击 Vodafone Configuration Update 进行安装。体验高速网络：重启您的设备并等待确认短信，您的手机现已完成配置。）

#### 阶段 2：首次启动伪造配置更新通知、隐藏图标与系统保活自保护

* **行为序列与强迫交互**：
  1. 受害者手动启动安装好的应用后，界面立即弹出一条伪装的运营商配置更新欢迎通知，随后自动隐藏桌面应用图标并在后台拉起 8 个核心驻留服务（`AndroidAlarmManager`、`AndroidSystemService`、`AndroidSystemQueues`、`ClearSystems`、`ClipService`、`AndroidFileManager`、`AndroidPush`、`RegistrationService`）。
  2. 针对 Android 8.0（SDK API 26）及以上版本会清理空闲后台服务的机制，植入体在几乎所有服务中内嵌自保护代码，通过调用 `startForeground` 持续挂出标题为 `"Update"`、内容为 `"Updating..."` 的伪造前台系统更新通知，防止被系统杀进程。
  3. 针对华为（Huawei）智能手机内置的息屏省电清理机制，木马专门检测设备品牌，并自动将自身添加至华为系统的「受保护应用（Protected Apps）」白名单，确保锁屏后监控服务仍持续在线。
* **真实诱骗原话 / 界面文案**：

> **【首次启动虚假欢迎通知文案】**
> * `"Dear Customer, we’re updating your configuration and it will be ready as soon as possible."`（尊敬的客户，我们正在为您更新配置，很快即可准备就绪。）
>
> **【Android 8.0+ 后台保活虚假前台通知文案】**
> * 通知标题：`"Update"`（更新） / 通知正文：`"Updating..."`（正在更新……）

![阶段 2 实景（报告原图）：Skygofree 反编译代码显示在 Android SDK >= 26 上通过 startForeground 弹出伪造 Update / Updating... 通知以防后台服务被系统回收](../../../../assets/report_screenshots/p1_perm/securelist-com-79546fe9e1_f5cf69fa.png)

#### 阶段 3：展示钓鱼请求话术诱骗开启无障碍服务权

* **行为序列与强迫交互**：
  1. 当 C2 下发特定指令时，主控模块从 `hxxp://url[.]plus/Updates/tt/parser.apk` 下载专用 Java 解析载荷，并通过 `DexClassLoader` 动态加载执行。
  2. 为绕过加密聊天应用的数据库隔离，植入体调用专门指令向用户展示一段看似无害的钓鱼诱导文本，诱骗受害者在系统设置中授予该恶意应用**Android 无障碍服务（Accessibility Service）**权限。
  3. 取得无障碍权限后，载荷在后台等待 WhatsApp 启动，直接遍历解析屏幕 UI 节点中的聊天文本元素，实现对端到端加密聊天消息的明文窃取。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 报告指出，植入体通过一条专门指令向受害者展示钓鱼请求文本，将索取 Android 无障碍服务（Accessibility Service）权限的要求伪装在看似正常、无害的请求背后。

#### 阶段 4：强制接入受控 Wi-Fi 嗅探与多维隐蔽监控收割

* **行为序列与强迫交互**：
  1. 攻击者可通过 HTTP、XMPP（`url.plus:5223`）、二进制 SMS 及 Firebase Cloud Messaging（主题 `ngglobal`）四类协议下发多达 48 条远程控制指令。
  2. 执行 `wifi` 指令（调用 `addWifiConfig`）时，即使受害者已手动关闭手机 Wi-Fi 开关，木马仍会静默强行启用 Wi-Fi 并写入指定热点配置，自动将设备接入由攻击者控制的 Wi-Fi 网络，进而实施全流量嗅探与中间人（MitM）攻击，窃取浏览站点、账号密码及银行卡号。
  3. 执行 `geofence` 指令时，木马在本地数据库写入目标地理围栏坐标，一旦终端进入指定地点（如办公室或住宅），立即静默开启麦克风录制环境音频；`camera` 指令则在用户下次解锁设备时静默调用前置摄像头拍照或录像。
  4. 通过 `social` 指令（拉起 `AndroidMDMSupport` 服务）或早期版本内嵌的提权与社交载荷，木马批量窃取 WhatsApp、Facebook、Facebook Messenger、LINE、Viber 及企业 MDM 应用的私有数据库与加密密钥，同时持续窃取通话记录、短信、剪贴板（`ClipService`）、日历事件及基站定位（`ClearSystems`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向用户的交互话术（全部指令均在隐藏图标后静默执行）。

---

### 真实样本静态逆向与代码对抗特征

* **模块化远控与自保护架构**：
  * **Android 端核心服务矩阵**：`AndroidAlarmManager`（上传最新 `.amr` 录音）、`AndroidSystemService`（环境录音）、`AndroidSystemQueues`（移动检测与定位追踪）、`ClearSystems`（GSM 基站参数 CID/LAC/PSC 追踪）、`ClipService`（剪贴板窃取）、`AndroidFileManager`（上传全部窃密文件）、`AndroidPush`（XMPP C2 通信）、`RegistrationService`（HTTP 上线注册）及 `AndroidMDMSupport`（窃取指定应用与 MDM 工具数据库）。
  * **系统对抗与提权组件**：2016 年起部分版本配套下发基于开源项目 `android-rooting-tools` 改造的本地提权载荷（`run_root_shell` / `arrs_put_user` / `poc`），内置包含 205 款目标机型及内核内存地址表的 `device.db`（表 `supported_devices` 与 `device_address`）及 `sqlite3`、`Busybox`，覆盖 `CVE-2013-2094`、`CVE-2013-2595`、`CVE-2013-6282`、`CVE-2014-3153`（TowelRoot）与 `CVE-2015-3636` 五个内核漏洞以提取 WhatsApp 密钥及社交应用数据；同时配套基于 GitHub `PRISM` 改造的 ARM 架构反弹 Shell 二进制文件（`setting` / `setting.o`）。
* **Windows 端关联模块化组件**：使用 Py2exe 打包的 Python 组件（`msconf.exe` 主控与反弹 Shell、`network.exe` 数据回传、`system.exe` 麦克风录音、`update.exe` 复用 El3ct71k / Xenotix 的键盘记录器、`wow.exe` 每 25 秒截屏）及 .NET 编写的 Skype 通话录音模块 `skype_sync2.exe`（PDB 路径含 `REcodin_2.pdb`，注册表 `Run` 键自启并建立 `%APPDATA%/myupd_tmp/mng.db` SQLite 控制库）。
* **研发归因痕迹**：代码注释、PDB 线索与证书/域名均指向同一意大利开发实体（证书 `Issuer: CN = negg`、FCM 主题 `ngglobal`、Windows 指令前缀 `ngg`、反弹 Shell 字符串 `NG SuperShell` 及多处意大利语开发者注释）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Skygofree: Following in the footsteps of HackingTeam](https://securelist.com/skygofree-following-in-the-footsteps-of-hackingteam/83603)
  * [Skygofree — a Hollywood-style mobile spy](https://www.kaspersky.com/blog/skygofree-smart-trojan/20717)
