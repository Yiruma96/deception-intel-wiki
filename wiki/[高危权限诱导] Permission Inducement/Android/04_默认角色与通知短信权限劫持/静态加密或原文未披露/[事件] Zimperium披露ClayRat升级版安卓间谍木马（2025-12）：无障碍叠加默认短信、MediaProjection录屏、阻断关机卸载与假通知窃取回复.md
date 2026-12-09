# [事件] Zimperium披露ClayRat升级版安卓间谍木马（2025-12）：无障碍叠加默认短信、MediaProjection录屏、阻断关机卸载与假通知窃取回复

* **攻击类型**：安卓间谍木马与远控窃密——仿冒钓鱼站/网盘侧载、释放器绕过系统限制、默认短信叠加无障碍服务接管、MediaProjection 录屏、伪造覆盖层/交互通知钓密及防关机卸载驻留
* **活跃时间与地区**：2025 年 10 月首次发现，2025 年 12 月披露升级版 `ClayRat v3.0.8` · 主要针对俄罗斯 Android 用户 · 活跃托管超 25 个钓鱼域名，短期内观测到超 700 个独立恶意 APK 样本
* **涉事软件与样本**：恶意家族 `ClayRat`（v3.0.8，远控 WebSocket User-Agent 标识 `ClayRemoteDesktop`）；伪装应用包括热门视频/通讯平台（`YouTube` / `YouTube Pro`、`WhatsApp`）、俄罗斯本地打车与停车应用及 OBD2 汽车诊断工具 `Car Scanner ELM`；分发平台含钓鱼网站与 `Dropbox`；高危权限组合涵盖默认短信（Default SMS）、无障碍服务（Accessibility Services）、`MediaProjection` 录屏、前台服务（ForegroundService）、通知读取/回复拦截及摄像头/通话权限；完整 IOC 归档于 Zimperium GitHub 仓库（正文未逐一列举单包哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒热门应用钓鱼站与网盘分发引流

* **行为序列与强迫交互**：
  1. 攻击者搭建超 25 个仿冒钓鱼网站，并结合 `Dropbox` 云存储托管分发超 700 个恶意 APK，伪装为 `YouTube Pro`、`Car Scanner ELM` 以及俄罗斯本地打车、停车和社交工具。
  2. 钓鱼页面通过免广告/4K 高清卖点或伪造 Google Play 徽章、高评分与百万下载量诱导受害者直接下载 APK 安装。
* **真实诱骗原话 / 界面文案**：

> **【仿冒 YouTube Pro 钓鱼下载页文案】**
> * `"YouTube Pro — Качество, скорость и тишина. Смотрите в 4K HDR, слушайте в Hi-Fi и оставьте рекламу в прошлом."`（YouTube Pro——画质、速度与静谧。观看 4K HDR、聆听 Hi-Fi，彻底告别广告。）
> * `"Перейдите на Pro-уровень: Скачайте YouTube Pro бесплатно — без регистрации и ограничений."`（升级至 Pro 级别：免费下载 YouTube Pro——无需注册且无限制。）
> * `"Скачать YouTube Pro"` / `"Скачать APK"`（下载 YouTube Pro / 下载 APK）
>
> **【仿冒 Car Scanner ELM 钓鱼下载页文案】**
> * `"Профессиональная диагностика OBD2 на Android — Подключайтесь и получайте точные показания в реальном времени."`（Android 端专业 OBD2 诊断——连接并实时获取精准读数。）
> * `"Высокий рейтинг в Google Play* · 1M+ Скачиваний · 11/2025 Последнее обновление"`（Google Play 高评分 · 100 万+ 次下载 · 2025/11 最新更新）
> * `"Скачать APK (при необходимости)"`（下载 APK（如需要））

![阶段 1 实景（报告原图）：仿冒 YouTube Pro 的俄文钓鱼下载页，以 4K HDR、Hi-Fi 音效与免广告卖点诱导下载 APK](../../../../assets/report_screenshots/p1_perm/zimperium-com-3c615da70d_40531782.png)

![阶段 1 实景（报告原图）：仿冒 Car Scanner ELM OBD2 工具的俄文钓鱼页，以假 Google Play 徽章与 1M+ 下载量背书诱导侧载 APK](../../../../assets/report_screenshots/p1_perm/zimperium-com-3c615da70d_cfe9fbdc.png)

#### 阶段 2：释放器规避限制与双高危权限连环诱导

* **行为序列与强迫交互**：
  1. 样本采用释放器（Dropper）架构规避高版本 Android 侧载与受限设置拦截，运行时从资产目录解密并加载核心载荷。
  2. 安装启动后，木马先诱导受害者授予默认短信（Default SMS）权限，获权后紧接着引导开启 Android 无障碍服务（Accessibility Services）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：自动化削弱系统防护与窃取锁屏凭据

* **行为序列与强迫交互**：
  1. 获得无障碍权限后，木马无需用户交互即自动模拟屏幕点击停用 Google Play 商店，以此削弱 Google Play Protect 防护。
  2. 持续监听 `SystemUI/Keyguard` 无障碍事件，完整记录用户的锁屏 PIN、文本密码或图案轨迹，连同锁屏类型与时间戳持久化存储于 `SharedPreferences`（键名 `lock_password_storage`），供后续自动派发手势解锁设备。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：伪造遮罩、实时录屏、假通知钓密与全量外传

* **行为序列与强迫交互**：
  1. **覆盖层遮罩与钓鱼**：可按远控指令在顶层投放全黑屏遮罩、伪造系统更新/电池非交互界面（掩盖后台操作），或展示交互式 4 位 PIN 输入钓鱼界面窃取口令。
  2. **实时屏幕流录制**：借助 `MediaProjection`、`VirtualDisplay`、`ImageReader` 与前台服务，经 WebSocket 通道持续向远端回传实时画面并支持远程点击/滑动操控。
  3. **假交互通知与通讯窃取**：向通知栏推送仿冒目标应用的自定义交互通知，拦截用户快捷回复内容作为密码外传；同时收集活跃通知、短信、通话记录、已装应用列表、前置摄像头照片，并可借默认短信向联系人批量群发扩散。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 5：无障碍阻断关机与防卸载驻留

* **行为序列与强迫交互**：
  1. 当受害者察觉异常试图关闭电源或进入卸载流程时，木马借无障碍服务执行程序化点击加以干扰，阻断常规关机与卸载自救路径。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **释放器加密解包机制**：核心载荷以加密文件形式隐藏于 APK 的 `assets` 目录（如图中 `jgsjt2_qexm_6562.bin`），运行时调用内嵌密钥经 AES/CBC 算法解密并释放至应用缓存目录加载，以规避静态特征查杀及 Android 侧载受限校验。
* **端侧接管与远控架构**：将无障碍事件捕获（锁屏输入追踪、应用密码字段抓取、模拟点击与手势派发）、`MediaProjection` 持续录屏以及基于 WebSocket（标识 `ClayRemoteDesktop`）的双向指令控制集成于一体，并结合 `BroadcastReceiver` 与 `onNotificationPosted()` 监听短信及通知流。
* **核心安全战术归类**：整体行为集中体现为三大高阶战术——**防御规避与持久化**（应用伪装、运行时解包加载、自动停用 Play 商店及阻断卸载/关机）、**凭据访问与信息收集**（锁屏记录、覆盖层与假通知钓密、录屏与短信/通话/相机采集）及**命令控制与外传**（WebSocket 双向远控与加密数据回传）。

![静态逆向实景（报告原图）：ClayRat 释放器从 assets 读取加密二进制载荷 jgsjt2_qexm_6562.bin 并解密写入缓存目录的反编译逻辑](../../../../assets/report_screenshots/p1_perm/zimperium-com-3c615da70d_441c9c2a.png)

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Return of ClayRat: Expanded Features and Techniques - Zimperium](https://zimperium.com/blog/return-of-clayrat-expanded-features-and-techniques)
  * [Zimperium ClayRat v3 IOCs Repository - GitHub](https://github.com/Zimperium/IOC/tree/master/2025-12-ClayRatv3)
