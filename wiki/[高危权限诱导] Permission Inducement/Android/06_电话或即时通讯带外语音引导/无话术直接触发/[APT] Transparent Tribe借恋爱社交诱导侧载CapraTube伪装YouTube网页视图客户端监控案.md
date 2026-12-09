# [APT] Transparent Tribe借恋爱社交诱导侧载CapraTube伪装YouTube网页视图客户端监控案

* **攻击类型**：高危权限诱导 · 恋爱社交工程（Romance-based Phishing / Honey-trap）× 商店外伪装流媒体应用侧载 × WebView 掩护下高危敏感权限滥用
* **活跃时间与地区**：2023 年 4 月 – 2023 年 9 月（SentinelLABS 与尼日利亚国家计算机应急响应小组 ngCERT 于 2023 年 9 月公开披露；该组织自 2018 年起持续活跃） · 印度、巴基斯坦军政、外交与活动人士群体（及南亚教育部门拓展目标，ngCERT 亦面向敏感岗位人员与机构发布紧急安全通告） · 报告披露 3 个仿冒 YouTube / 女性博主主题的武器化 Android APK 样本。
* **涉事软件与样本**：
  * **伪装应用名称与样本（SHA-1）**：
    * `yt.apk`：SHA-1 `8beab9e454b5283e892aeca6bca9afb608fa8718`（2023 年 7 月上传至 VirusTotal，版本标识 `MSK-2023`，主活动 `com/media/gallery/service/MainActivity`，恶意类 `com/media/gallery/service/TPSClient`，配置类 `com/media/gallery/service/settings`）
    * `YouTube_052647.apk`：SHA-1 `83412f9d757937f2719ebd7e5f509956ab43c3ce`（2023 年 8 月上传至 VirusTotal，版本标识 `A.F.U.3`，主活动 `com/Base/media/service/MainActivity`，恶意类 `com/Base/media/service/TCHPClient`，配置类 `com/Base/media/service/setting`）
    * `Piya Sharma.apk`：SHA-1 `14110facecceb016c694f04814b5e504dc6cde61`（2023 年 4 月上传至 VirusTotal，版本标识 `V.U.H.3`，主活动 `com/videos/watchs/share/MainActivity`，恶意类 `com/videos/watchs/share/TCPClient`，配置类 `com/videos/watchs/share/setting`，关联 YouTube 频道 `Piya Sharma`：`UC3q06Ws0fhFftO9Ioor_m-w`）
  * **恶意家族**：`CapraRAT`（Transparent Tribe / APT36 定制移动远控木马框架，早期松散基于开源 `AndroRAT` 代码演化）
  * **C2 域名、IP 与端口**：
    * `newsbizshow[.]net`、`ptzbubble[.]shop`（解析至 `84[.]46.251.145`）、`shareboxs[.]net`（2019 年起即与 Transparent Tribe 关联）
    * `95[.]111.247.73`、`209[.]127.19.241`（`Piya Sharma.apk` 的 C2 IP，TLS 证书 Common Name 为长期关联 CrimsonRAT 基础设施的 `WIN-P9NRMH5G6M8`；双 YouTube 样本 C2 IP 均开放 TCP 3389 Windows RDP 服务）
    * 十六进制大端序编码后的 C2 通信高端口：`14862`（`yt.apk`）、`18892`（`YouTube_052647.apk`）、`10284`（`Piya Sharma.apk`）
  * **涉事高危权限**：`READ_EXTERNAL_STORAGE`、`READ_CALL_LOG`、`CAMERA`（前后置摄像头）、`READ_CONTACTS`、`ACCESS_FINE_LOCATION`、`RECORD_AUDIO`（麦克风录音）、`READ_PHONE_STATE`，以及短信收发/拦截、拨打电话、屏幕截图与系统 GPS/网络设置覆写权限。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：虚假女性人设搭建与恋爱社交钓鱼引流

* **行为序列与强迫交互**：
  1. 巴基斯坦背景 APT 组织 Transparent Tribe（APT36）长期针对印巴军政、外交人员、克什米尔事务知情者、人权活动人士及印度教育部门实施鱼叉式社工渗透。
  2. 攻击者通过社交媒体与即时通讯平台建立恋爱关系诱饵（romance-based social engineering）：例如在 `Piya Sharma.apk` 变体中，直接借用一名真实或虚构女性博主 `"Piya Sharma"` 的姓名与肖像，并对应运营一个包含多段女性在不同地点出镜短视频的 YouTube 频道（`channel/UC3q06Ws0fhFftO9Ioor_m-w`），以此增强人设真实感并博取目标信任。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者利用基于婚恋交友的社交工程话术与目标建立私人联系，依托女性人设 `"Piya Sharma"` 及配套短视频频道诱导对方下载查看专属视频或特定 YouTube 客户端安装包。

#### 阶段 2：Google Play 商店外侧载仿冒 YouTube / 主播专属 APK

* **行为序列与强迫交互**：
  1. Transparent Tribe 不通过 Google Play 官方商店分发恶意载荷，而是依赖自建网站与社交私信分发下载链接，诱导目标手动绕过商店安全机制侧载安装第三方 APK（`yt.apk`、`YouTube_052647.apk` 或 `Piya Sharma.apk`）。
  2. 为降低受害者安装后的疑心，攻击者将 `yt.apk` 与 `YouTube_052647.apk` 的桌面图标与名称直接伪装为正版红色 `YouTube` 图标，而 `Piya Sharma.apk` 则使用女性人设名字与肖像作为应用标识。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（应用图标与应用名称直接冒用 `"YouTube"` 或人物名 `"Piya Sharma"`）。

![阶段 2 实景（报告原图）：Android 应用抽屉中伪装为官方图标与名称的恶意 YouTube_052647.apk](../../../../assets/report_screenshots/p1_perm/www-sentinelone-com-898728abbb_11f1fb0a.png)

#### 阶段 3：安装/启动阶段诱导批复全套敏感权限与 WebView 观影掩护

* **行为序列与强迫交互**：
  1. 应用安装及首次启动时，系统连续弹出多项高危运行时权限请求弹窗。攻击者借“流媒体/视频软件”的合理性掩护（例如麦克风看似用于语音搜索或录制），将非视频播放必需的高危权限（如收发与查看短信、读取通话记录与通讯录、前后置摄像头、精确定位、读取电话状态及外部存储）混杂其中一并诱导用户点击允许。
  2. 授权完成后，应用进入 `MainActivity`，其 `load_web` 方法立即实例化一个内置 `WebView` 组件，直接加载真实的移动端 `YouTube` 网页（`Piya Sharma` 变体则直接跳转至上述 `Piya Sharma` YouTube 频道页面）。
  3. 尽管界面交互体验更接近移动浏览器网页而非原生官方 YouTube Android 客户端（缺少原生应用的多项特性），但能够正常播放视频的假象足以让非技术背景的受害者信以为真，不再怀疑应用安全性。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 安装与启动过程中，应用以媒体流播放应用所需权限为伪装，依次请求看似无害（如麦克风）实则高度越权（如短信收发与读取、通话记录、通讯录、双摄像头与定位）的 Android 系统权限；随后通过内置 WebView 展示真实 YouTube 页面维持正常功能假象。

#### 阶段 4：定时持久化保活与全维度静默远控监控

* **行为序列与强迫交互**：
  1. `MainActivity.onCreate` 调用开源自启动组件 `AutoStarter` 建立持久化能力，初始化 `TPSClient`（或 `TCHPClient`/`TCPClient`）为 `mTCPService`，并通过 `serviceRefresh` 按配置文件中的 `timeForAlarm`（示例中 `0xea60`，即 `60,000` 毫秒 / 每分钟一次）周期性设置闹钟唤醒并拉活后台服务。
  2. 针对 Android 9 及以下版本且配置项 `mehiden` 设为 `False` 的设备，`hideApp` 方法会将桌面应用图标彻底隐藏。
  3. `TPSClient.check_permissions()` 逐一盘点 `READ_EXTERNAL_STORAGE`、`READ_CALL_LOG`、`CAMERA`、`READ_CONTACTS`、`ACCESS_FINE_LOCATION`、`RECORD_AUDIO`、`READ_PHONE_STATE` 的授权状态生成布尔字符串回传至 Windows Server C2 基础设施（经由高端口 TCP 通道）。
  4. 攻击者通过 C2 下发指令按需执行全天候间谍监控：调用麦克风与前后置摄像头静默录影/拾音、截取手机屏幕画面、窃取 SMS 短信与彩信内容及通话记录、主动发送短信并阻断/拦截入站短信、发起外呼电话、覆写 GPS 与网络系统设置，以及读写修改设备文件系统中的任意文件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **变体类结构与伪装路径差异**：
  * `yt.apk`（`MSK-2023`）：配置 `com/media/gallery/service/settings` ｜ 主入口 `com/media/gallery/service/MainActivity` ｜ 恶意核心 `com/media/gallery/service/TPSClient`
  * `YouTube_052647.apk`（`A.F.U.3`）：配置 `com/Base/media/service/setting` ｜ 主入口 `com/Base/media/service/MainActivity` ｜ 恶意核心 `com/Base/media/service/TCHPClient`
  * `Piya Sharma.apk`（`V.U.H.3`）：配置 `com/videos/watchs/share/setting` ｜ 主入口 `com/videos/watchs/share/MainActivity` ｜ 恶意核心 `com/videos/watchs/share/TCPClient`
* **静态配置字段与拼写特征**：
  * 配置文件（`setting` 或 `settings`）中包含固定特征字段名（含固有拼写错误）：`is_phical`、`isCancl`、`isRealNotif`、`SERVERIP`、`smsMoniter`、`smsWhere`、`verion`、`timeForAlarm`（`0xea60`）、`mehiden`。
  * C2 端口以十六进制大端序存储于配置中，转换为十进制分别为 `14862`（`yt.apk`）、`18892`（`YouTube_052647.apk`）和 `10284`（`Piya Sharma.apk`）。
* **反编译体量与逻辑演化**：
  * 核心远控类（`TPSClient` 等，对应早期版本中的 `Extra_Class`）反编译为超过 `10,000` 行 Smali 代码（2023 年 3 月早期版本约 `8,000` 行），通过 `run` 方法中的 `switch` 分支路由字符串命令（如 `smsmons` 短信监控与拦截逻辑）。
  * `MainActivity.load_web` 负责创建 `WebView` 加载目标 YouTube URL 充当视觉掩护；`TPSClient.check_permissions()` 专用于汇总 7 项核心敏感权限授权状态上报 C2；`hideApp` 方法针对 Android 9 及更早版本执行图标隐藏（因开源 `AndroRAT` 文档指出 Android 9 之后该机制不稳定）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [CapraTube | Transparent Tribe's CapraRAT Mimics YouTube to Hijack Android Phones - SentinelOne](https://www.sentinelone.com/labs/capratube-transparent-tribes-caprarat-mimics-youtube-to-hijack-android-phones)
  * [Security Advisory ngCERT-2023-0037: Fake YouTube Android Apps Used to Spread CapraRAT Malware](https://csirt.ncc.gov.ng/index.php/resources/security-advisories/162-fake-youtube-android-apps-used-to-spread-malware)
