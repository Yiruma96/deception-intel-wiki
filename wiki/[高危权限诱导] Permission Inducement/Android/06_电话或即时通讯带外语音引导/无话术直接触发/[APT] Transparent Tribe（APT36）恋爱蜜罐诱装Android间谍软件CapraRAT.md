# [APT] Transparent Tribe（APT36）恋爱蜜罐诱装Android间谍软件CapraRAT

* **攻击类型**：高危权限诱导 · 恋爱蜜罐社交工程（Honey-trap Romance Scam）× 仿冒“安全加密聊天软件”官网侧载 × 合法通讯功能掩护全权监控
* **活跃时间与地区**：2022 年 7 月 – 2025 年（ESET 于 2023 年 3 月披露 `MeetsApp`/`MeetUp` 行动，SentinelOne 于 2023 年 9 月披露后续 `CapraTube` 变体） · 印度、巴基斯坦（主要针对具军事或政治背景的公民），因攻击者 OpSec 失误泄露的受害者 PII 数据中还定位到俄罗斯、阿曼和埃及地区用户 · 仅 ESET 追踪的此轮行动即定位到超过 **150 名** 受害者地理位置。
* **涉事软件与样本**：
  * **伪装“安全通讯”应用及仿冒官网**：
    * `MeetsApp`（包名 `com.meetup.app`，分发官网 `meetsapp[.]org` 解析 IP `34.102.136[.]180`，APK 实际托管下载链接 `https://phone-drive[.]online/download.php?file=MeetsApp.apk` 解析 IP `198.37.123[.]126`）
    * `MeetUp`（包名 `com.meetup.app` / `com.meetup.chat`，分发官网 `meetup-chat[.]com` 解析 IP `194.233.70[.]54`，APK 托管站点 `share-lienk[.]info` 同解析至 `194.233.70[.]54`）
  * **后续伪装 YouTube 客户端（`CapraTube` 序列）**：`yt.apk`、`YouTube_052647.apk`、`Piya Sharma.apk`
  * **恶意家族**：`CapraRAT`（ESET 检出名 `Android/Spy.CapraRAT.A`，由开源 `AndroRAT` 改造演化，网络流量同时触发 `CrimsonRAT` 与 `AndroRAT` Snort 规则）
  * **样本哈希（SHA-1）**：
    * `4C6741660AFED4A0E68EF622AA1598D903C10A01`（`com.meetup.chat` / `Android/Spy.CapraRAT.A`）
    * `542A2BC469E617252F60925AE1F3D3AB0C1F53B6`（`com.meetup.chat` / `Android/Spy.CapraRAT.A`）
    * `14110facecceb016c694f04814b5e504dc6cde61`（`Piya Sharma.apk`）
    * `83412f9d757937f2719ebd7e5f509956ab43c3ce`（`YouTube_052647.apk`）
    * `8beab9e454b5283e892aeca6bca9afb608fa8718`（`yt.apk`）
  * **C2 与托管基础设施**：`66.235.175[.]91:4098`（TCP 4098 非标端口，两个 `MeetUp`/`MeetsApp` 变体共用同一 C2 与同一开发者签名证书）；历史关联域名 `phone-drive.online.geo-news[.]tv`（同指向 `198.37.123[.]126`）
  * **涉事高危权限与 API**：通讯录（Contacts）、通话记录（Call Logs）、短信读写与拦截（SMS）、外呼电话（Call Control）、外部存储读写（External Storage）、麦克风与通话录音（Audio Capture）、相机拍照（Video/Photo Capture）、系统精确定位（Location Tracking）、所有应用通知监听（Access Notifications）、基于 `MediaProjectionManager` 的屏幕录制与截图（Screen Capture），以及 `BOOT_COMPLETED` 开机自启与系统状态广播监听。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：恋爱蜜罐搭讪与建立信任（平台切流铺垫）

* **行为序列与强迫交互**：
  1. 巴基斯坦关联组织 Transparent Tribe（APT36）通过非公开渠道或日常信息获取印巴军政背景目标的手机号或电子邮箱，在其他主流即时通讯或社交平台主动发起第一轮接触。
  2. 攻击者以“恋爱交友蜜罐（honey-trap romance scam）”人设与受害者持续互动并博取信任；待关系升温后，以当前平台不够隐私或需要换用“更安全（more secure）”的加密通讯软件进行私密交流为由，诱导目标切换至攻击者指定的第三方应用。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 受害者在其他平台被初步接触并陷入恋爱诈骗话术后，攻击者说服对方转而使用所谓 `"more secure"`（“更安全”）的私密聊天与通话应用继续沟通（并在后续保持在该恶意聊天应用内与受害者持续对话，以留住受害者并保持设备在线受控）。

#### 阶段 2：引导访问仿冒“官方分发官网”手动下载侧载 APK

* **行为序列与强迫交互**：
  1. 攻击者向目标发送自建的仿冒官方下载网站链接（2022 年 7 月注册上线的 `meetsapp[.]org` 或 `meetup-chat[.]com`），全程不伪装该应用存在于 Google Play 商店，而是直接引导用户在网页点击醒目的蓝色 `DOWNLOAD` 按钮。
  2. 点击下载后，页面跳转至独立的 APK 托管域名（如 `phone-drive[.]online/download.php?file=MeetsApp.apk` 或 `share-lienk[.]info`）下载安装包，受害者须在 Android 端手动允许“安装未知应用”并完成安装。
* **真实诱骗原话 / 界面文案**：

> **【仿冒官网 `meetsapp[.]org` 下载引导界面文案】**
> * `"MeetsApp"`
> * `"MeetsApp a secure messaging and calling app. With MeetsApp all of the features you expect."`（MeetsApp 是一款安全的即时通讯与通话应用。MeetsApp 具备你期望的所有功能。）
> * `"DOWNLOAD"`（下载按钮）

![阶段 2 实景（报告原图）：Transparent Tribe 仿冒安全通讯软件官网 meetsapp.org 移动端下载页面](../../../../assets/report_screenshots/p1_perm/www-welivesecurity-com-c40d2af22b_f978d298.png)

#### 阶段 3：手机号短信验证注册与合法聊天掩护下的全权诱导

* **行为序列与强迫交互**：
  1. 受害者打开安装后的 `MeetsApp` 或 `MeetUp`（均含可用聊天与通话界面，基于疑似自研或外购的合法即时通讯源码二次打包），应用首先要求受害者使用真实手机号码创建账号，并通过短信验证码完成绑定验证（此举亦直接将设备与受害者真实手机号关联）。
  2. 账号注册完成后，应用以支持“安全聊天、语音通话、发送媒体文件”等预期功能为名，连续弹窗索取通讯录、通话记录、短信、外部存储以及麦克风录音等高危权限。
  3. 受害者在应用内确实可以正常与蜜罐对象聊天互动，从而在无戒备状态下放行全部高危权限；后续阶段，该应用还可由 C2 远程下发指令下载“更新包”并主动弹窗请求受害者手动点击安装更新。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者向目标宣称 `MeetsApp` 与 `MeetUp` 为“安全的聊天与通话服务”（`"secure messaging and calling services"`），并在使用前强制要求手机号码关联与短信验证注册，随后以聊天/通话功能所需诱导批准全套敏感权限。

#### 阶段 4：后台唤醒、全维度军政窃密与反向通信劫持

* **行为序列与强迫交互**：
  1. 受害者登录进入应用后，植入的 `CapraRAT` 恶意模块立即启动，向 C2 服务器 `66.235.175[.]91:4098` 发送基础设备指纹（IMEI、IMSI、IP 地址、手机号、国家、SIM 卡序列号、设备 ID 及系统版本等）并待命接收指令。
  2. 借助在注册阶段获得的授权，木马不仅可通过 `BOOT_COMPLETED` 实现开机自启，还监听 `PHONE_STATE`、`NEW_OUTGOING_CALL`、`BATTERY_CHANGED` 与 `CONNECTIVITY_CHANGE` 系统广播按事件触发。
  3. 攻击者通过 C2 下发命令实施全维度间谍监控与设备劫持：
     * 窃取并外传通话记录、通讯录联系人、历史 SMS 短信、设备文件列表及任意指定文件、实时地理位置与运行中应用列表；
     * 静默录制通话双向语音、采集周围环境录音、拍照以及调用 `MediaProjectionManager` 截取设备屏幕画面；
     * 收集手机上所有其他第三方应用弹出的通知文本内容（`Access Notifications`）；
     * 主动控制设备下载文件、启动或杀死任意应用、发起外呼电话、向外发送短信以及拦截收到的 SMS 短信。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **同源归因与包内代码特征**：
  * `MeetsApp` 与 `MeetUp` 两个渠道下载的样本使用相同的包名体系（`com.meetup.app` / `com.meetup.chat`）、嵌入完全一致的 `CapraRAT` 后门代码、使用同一枚开发者证书签名，并共同回连同一 C2 端口 `66.235.175[.]91:4098`。
  * 2022–2023 年新版 `CapraRAT` 样本在恶意类名与核心功能上与 2022 年 1 月早期版本一脉相承（包含 `Extra_Class` 核心控制活动类，在 2023 年末 `CapraTube` 变体中进一步演变为 `TPSClient` / `TCHPClient` / `TCPClient`）。
* **Android 系统行为与权限滥用特征（对应 ATT&CK Mobile v12 技术点）**：
  * **持久化与事件触发**：接收 `BOOT_COMPLETED` 广播实现开机自启；注册广播接收器监听 `PHONE_STATE`、`NEW_OUTGOING_CALL`、`BATTERY_CHANGED`、`CONNECTIVITY_CHANGE`。
  * **屏幕与多媒体窃密**：利用 Android `MediaProjectionManager` API 实现屏幕捕获；调用麦克风与摄像头接口实施通话/环境录音及拍照。
  * **系统指纹与通知窃取**：提取 IMEI、IMSI、SIM 卡序列号、手机号码与国家信息；监听并采集来自其他全部应用的系统通知文本。
  * **非标端口通信与流量特征**：使用 TCP 非标端口 `4098` 与 C2 通信，其通信载荷可同时命中 `CrimsonRAT`（Transparent Tribe 专用 Windows 木马）与 `AndroRAT` 的 Snort 检测规则。
* **攻击者 OpSec 失误**：由于 `MeetsApp`/`MeetUp` 后端及应用配置存在运维安全缺陷，受害者个人身份信息（PII）在公网上发生暴露，使 ESET 研究人员得以反向定位印度、巴基斯坦、俄罗斯、阿曼和埃及等地逾 150 名受害者分布。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Love scam or espionage? Transparent Tribe lures Indian and Pakistani officials - ESET](https://www.welivesecurity.com/2023/03/07/love-scam-espionage-transparent-tribe-lures-indian-pakistani-officials)
  * [CapraTube: Transparent Tribe's CapraRAT Mimics YouTube to Hijack Android Phones - SentinelOne](https://www.sentinelone.com/labs/capratube-transparent-tribes-caprarat-mimics-youtube-to-hijack-android-phones)
