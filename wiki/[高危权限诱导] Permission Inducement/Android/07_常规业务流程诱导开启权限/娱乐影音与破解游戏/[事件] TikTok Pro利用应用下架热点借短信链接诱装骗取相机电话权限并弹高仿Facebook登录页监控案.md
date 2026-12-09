# [事件] TikTok Pro利用应用下架热点借短信链接诱装骗取相机电话权限并弹高仿Facebook登录页监控案

* **攻击类型**：高危权限诱导 / 借热点禁令传闻短信钓鱼（Smishing）+ 仿冒应用更新侧载 + 高仿社交登录页钓鱼与全功能 Android 间谍木马
* **活跃时间与地区**：2020 年 8–9 月活跃（紧随美国发布 TikTok/WeChat 行政禁令舆情；另有 2026 年 2 月捕获的关联同源诱饵样本）；主要波及北美及全球 Android 用户
* **涉事软件与样本**：
  * **2020 年传播诱饵与间谍软件本体（Zscaler 披露）**：
    * 初代广告/窃密变体扩散短链：`hxxp://tiny[.]cc/TiktokPro`
    * 全功能间谍软件本体：应用名 `TikTok Pro`，包名 `com.example.dat.a8andoserverx`，MD5：`9fed52ee7312e217bd10d6a156c8b988`；声明并滥用相机（`CAMERA`）、通话（`CALL_PHONE` / 电话状态）、短信读写、定位、录音、外部存储读写及开机自启等权限
  * **2026 年 2 月关联同源诱饵样本（本地样本库归档）**：
    * 伪装应用：`FantasyHub` / `18+` TikTok 诱饵，SHA-256：`2a5f808f305334a0cfec1daa7290ace649079ab9c6dbed43f77ffdccb55c6e31`；本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/FantasyHub_2a5f808f3053_2a5f808f305334a0cfec1daa7290ace649079ab9c6dbed43f77ffdccb55c6e31.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/FantasyHub_2a5f808f305334a0.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（借 TikTok 下架禁令恐慌群发短信与 WhatsApp 短链）

* **行为序列与强迫交互**：
  1. 2020 年 8 月，美国政府发布针对 TikTok 与 WeChat 的行政禁令威胁并引发全网热议后，大量普通用户担忧官方应用商店下架后无法继续使用。
  2. 攻击者趁机发起大规模短信与 WhatsApp 消息轰炸，声称可通过专属链接下载“最新版 TikTok”（`TikTok Pro`），诱骗用户绕过 Google Play 点击外部短链（如 `hxxp://tiny[.]cc/TiktokPro` 传播的初代版本，以及随后出现的功能更完备的 `TikTok Pro` 间谍软件变体 `com.example.dat.a8andoserverx`）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（短信与 WhatsApp 诱骗内容）】**
> * 借助 TikTok 面临封禁下架的新闻热点，通过短信和 WhatsApp 大规模发送包含短链接的消息，要求用户点击链接下载所谓“最新版 TikTok / TikTok Pro”。

#### 阶段 2：诱导进入与侧载（仿冒应用图标及假商店更新弹窗驱动安装）

* **行为序列与强迫交互**：
  1. 受害者通过外部链接下载并侧载安装伪装为 `TikTok Pro`（高仿知名短视频图标）的 APK 安装包；初代变体还会借“开启未知来源安装”并引导授予权限后推送大量广告与收集凭据。
  2. 在本地样本库归档的 2026 年 2 月同源 TikTok 主题诱饵样本（`FantasyHub` / `2a5f808f3053`）中，应用启动后先以 WebView 尝试加载官方 TikTok 商店页（`https://play.google.com/store/apps/details?id=com.zhiliaoapp.musically&pli=1`），并在底部弹出高度仿真的 Google Play「有可用更新（Update available）」半屏卡片，展示 `18+` TikTok 图标与 `Unknown application (Size: 2.2 MB)`，迫使受害者点击 `Update` 触发二阶段投放安装。
* **真实诱骗原话 / 界面文案**：

> **【2026 年关联同源实样（`2a5f808f3053`）真机实拍假 Google Play 更新弹窗原话】**
> * `"Google Play"` / `"Update available"` / `"You need to install the update to use the application."`（Google Play / 有可用更新 / 您需要安装此更新才能使用该应用。）
> * 应用标示与按钮：`"Unknown application"` / `"Size: 2.2 MB"` / `"Details"` / `"Update"`（未知应用 / 大小：2.2 MB / 详情 / 更新）

![阶段 2 关联实景（本机实拍）：2026 年同源 TikTok18 诱饵样本伪造 Google Play 底部“Update available”更新弹窗强制引导安装](../../../../assets/samples/android/2a5f808f3053_emu_step1.png)

#### 阶段 3：端内强迫交互与假故障隐身（骗取相机电话短信权限并消除桌面图标）

* **行为序列与强迫交互**：
  1. 在 2020 年 `TikTok Pro` 间谍样本中，应用以短视频拍摄与社交账号关联功能为名义，在安装与初次启动时索取相机拍照、电话拨打与通话监听、短信读写、定位及外部存储访问等广泛权限。
  2. 一旦受害者打开 `TikTok Pro`，主活动 `MainActivity` 立即弹出一条**虚假通知（fake notification）**分散受害者注意力，随后迅速消除该通知并隐藏自身桌面应用图标（hide icon），使受害者误以为应用存在故障闪退或无法运行。
  3. 与此同时，`MainActivity` 在后台静默拉起核心控制服务 `MainService`，并注册三类广播接收器确保持活：`MyReceiver`（开机自启）、`InterceptCall`（监听呼入呼出电话）与 `AlarmReceiver`（每 3 分钟定时唤醒）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（假通知与诱导授权）】**
> * 初代与该变体应用以正常运行和登录使用为由要求用户授予凭据及相机、电话、短信等 Android 权限；随后在启动瞬间弹出虚假通知并迅速隐身，制造“应用出错”的假象掩护后台服务驻留。

#### 阶段 4：窃密、高仿 Facebook 登录页钓鱼与全功能远控监控

* **行为序列与强迫交互**：
  1. **通话录音与本地隐藏归档**：每当有电话呼入或呼出时，`InterceptCall` 接收器触发 `calls` 服务，将通话录音以 `.mp3` 格式保存在 `/sdcard/DCIM/.dat/` 隐藏目录中，文件名分别以 `"In_"`（呼入）与 `"Out_"`（呼出）前缀标记。
  2. **高仿 Facebook 登录页按指令弹出钓鱼**：当攻击者从 C2 下发指令 `GUIFXB` 时，木马在受害者手机前台弹出伪造的 Facebook 登录页面诱骗输入账号与密码；受害者一旦尝试登录，凭据立即被保存至 `/storage/0/DCIM/.fdat`，随后由指令 `IODBSSUEEZ` 回传至 C2 服务器。
  3. **29 项远控指令全面监控**：`MainService` 启动两个定时器任务维持 C2 通信，支持静默打开相机（`Fimxmiisx`）与拍照（`Scxreexcv4`）、屏幕截图（`screXmex`）、麦克风录音（`micmokmi8x`）、窃取收件箱短信（`Gxextsxms`）与代发短信（`Msppossag`）、代拨指定电话（`PHOCAs7` 调用 `tel:`）、获取经纬度定位（`Yufsssp` / `L4oclOCMAWS`）、窃取通讯录与通话记录（`Getconstactx` / `GExCaalsss7`）、枚举已安装应用与账户（`Gapxplister` / `Acouxacour`）、打包压缩外传并清除本地痕迹（`DOTRall8xxe` / `dowsizetr` / `Deldatall8`）以及远程执行任意指令（`bithsssp64`）。
* **真实诱骗原话 / 界面文案**：原文未披露高仿 Facebook 登录 Activity 中的逐字静态文本，仅确认该界面在收到 C2 `GUIFXB` 指令后弹出，完全模仿 Facebook 登录框样式以窃取受害者社交凭据。

---

### 真实样本静态逆向与代码对抗特征

* **反分析诱饵载荷与图标隐身逻辑（Zscaler 逆向披露）**：
  * **空包诱饵代码混淆**：`TikTok Pro`（`com.example.dat.a8andoserverx`，MD5：`9fed52ee7312e217bd10d6a156c8b988`）包含尝试从 `/res/raw/` 目录读取并生成附加安装包 `.app.apk` 的代码，但触发条件永远无法满足，且研究者重构运行后确认 `/res/raw/` 内嵌入的 APK 为空文件，用于干扰安全分析人员判断主载荷位置。
  * **图标隐藏与持久化组件**：`MainActivity` 在展示虚假通知后调用图标隐藏逻辑并启动 `MainService`；配合 `MyReceiver`（BOOT 广播）、`InterceptCall`（通话拦截）及 `AlarmReceiver`（3 分钟周期定时拉起）防止后台服务被系统回收。
* **完整 C2 远控指令集摘要（29 条核心指令）**：
  * 凭据钓鱼与拉起类：`GUIFXB`（启动假 Facebook 登录页）、`IODBSSUEEZ`（外传窃取的 Facebook 凭据）、`FdelSRRT`（删除本地凭据文件）、`chkstzeaw`（启动真实 Facebook）、`LUNAPXER`（按包名启动指定应用）。
  * 监控与窃密类：`screXmex`（截屏）、`Fimxmiisx`/`Scxreexcv4`（开启相机并拍照）、`micmokmi8x`（录音）、`Gxextsxms`/`Msppossag`（读取与发送短信）、`PHOCAs7`（拨号）、`Getconstactx`/`GExCaalsss7`（通讯录与通话记录）、`L4oclOCMAWS`/`Yufsssp`（位置与经纬度）、`DOTRall8xxe`/`dowsizetr`/`Deldatall8`（打包外传并清理 `/sdcard/DCIM/.dat/`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Detailed Analysis of TikTok Pro Android Spyware & Fake Facebook Login Lure - Zscaler](https://www.zscaler.com/tw/blogs/security-research/tiktok-spyware)
* **真实下载样本**：
  * SHA-256：`2a5f808f305334a0cfec1daa7290ace649079ab9c6dbed43f77ffdccb55c6e31`（2026 年 2 月关联同源诱饵实样 `FantasyHub` / `TikTok18+`）
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/FantasyHub_2a5f808f3053_2a5f808f305334a0cfec1daa7290ace649079ab9c6dbed43f77ffdccb55c6e31.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/FantasyHub_2a5f808f305334a0.apk`
