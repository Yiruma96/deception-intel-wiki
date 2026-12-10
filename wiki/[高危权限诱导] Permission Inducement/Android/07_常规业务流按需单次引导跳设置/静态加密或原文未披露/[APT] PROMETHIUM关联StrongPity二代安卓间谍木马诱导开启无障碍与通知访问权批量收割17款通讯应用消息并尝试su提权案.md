# [APT] PROMETHIUM关联StrongPity二代安卓间谍木马诱导开启无障碍与通知访问权批量收割17款通讯应用消息并尝试su提权案

* **攻击类型**：APT 移动间谍软件 / 仿冒网站侧载投递与高危权限诱导（应用重打包、仿冒随机视频聊天服务诱导侧载、`AccessibilityService` 与通知监听权滥用）
* **活跃时间与地区**：2021 年 11 月 1 日（仿冒域名注册及 HTTrack 网页抓取时间戳）至 2022 年 7 月 18 日（VirusTotal 检出样本及链接上传），2023 年 1 月 10 日由 ESET Research 公开披露 · 目标高度定向且窄众（截至报告发布时 ESET 遥测尚未发现实际受害者，具体地域未公开；早期关联样本曾针对叙利亚等地区，仿冒域名包含 `"dutch"` 字样）
* **涉事软件与样本**：
  * **仿冒目标与诱饵名义**：仿冒随机视频聊天平台 Shagle（正版站点 `shagle.com` 仅提供网页端视频聊天，并无官方移动应用），伪装为所谓「Shagle」Android 应用（`video.apk`）
  * **真实载体与包名**：基于开源 Android Telegram v7.5.0（22467）重打包的木马化应用，沿用正版包名 `org.telegram.messenger`，内部植入 StrongPity 第二代移动后门（ESET 检出名 `Android/StrongPity.A`）
  * **签名证书**：与 2021 年 Trend Micro 披露的 StrongPity 木马化叙利亚电子政务应用（SHA-1：`5A5910C2C9180382FCF7A939E9909044F0E8918B`）使用同一代码签名证书
  * **核心样本哈希（SHA-1）**：主 APK `video.apk`（`50F79C7DFABECF04522AEB2AC987A800AB5EC6D7`）；11 个动态下发模块：`libarm.jar`（`77D6FE30DAC41E1C90BDFAE3F1CFE7091513FB91`）、`libmpeg4.jar`（`5A15F516D5C58B23E19D6A39325B4B5C5590BDE0`）、`local.jar`（`D44818C061269930E50868445A3418A0780903FE`）、`phone.jar`（`F1A14070D5D50D5A9952F9A0B4F7CA7FED2199EE`）、`resources.jar`（`3BFAD08B9AC63AF5ECF9AA59265ED24D0C76D91E`）、`services.jar`（`5127E75A8FAF1A92D5BD0029AF21548AFA06C1B7`）、`systemui.jar`（`BD40DF3AD0CE0E91ACCA9488A2FE5FEEFE6648A0`）、`timer.jar`（`ED02E16F0D57E4AD2D58F95E88356C17D6396658`）、`toolkit.jar`（`F754874A76E3B75A5A5C7FE849DDAE318946973B`）、`watchkit.jar`（`E46B76CADBD7261FE750DBB9B0A82F262AFEB298`）、`wearkit.jar`（`D9A71B13D3061BE12EE4905647DDC2F1189F00DE`）
  * **C2 基础设施**：`intagrefedcircuitchip[.]com`（解析 IP `141.255.161[.]185`，NameCheap，2022-07-28 首次发现）、`networksoftwaresegment[.]com`（解析 IP `185.12.46[.]138`，Porkbun，2020-04-21 首次发现）
  * **高危权限**：`AccessibilityService`（无障碍服务）、`Notification Access`（通知访问权）、`MediaProjectionManager`（屏幕录制），以及在已 Root 设备上尝试静默授予的 `WRITE_SETTINGS`、`WRITE_SECURE_SETTINGS`、`REBOOT`、`MOUNT_FORMAT_FILESYSTEMS`、`MODIFY_PHONE_STATE`、`PACKAGE_USAGE_STATS`、`READ_PRIVILEGED_PHONE_STATE`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒网站搭建与移动侧载引流

* **行为序列与强迫交互**：
  1. 2021 年 11 月 1 日，攻击者使用自动化镜像工具 `HTTrack` 完整抓取正版随机视频聊天网站 `shagle.com` 的 HTML 页面，并在同日注册一个包含 `"dutch"` 字样的仿冒域名部署克隆站点。
  2. 正版 `shagle.com` 纯粹基于网页端提供视频聊天服务，主页按钮为性别选择与 `"Start Chatting!"`，并无任何官方 Android 应用；而攻击者篡改了克隆站点主页交互，将网页端聊天入口替换为仅引导下载 Android 客户端的 `"Download App!"` 按钮，且不提供任何网页端流媒体聊天功能（该应用从未上架 Google Play，仅能通过仿冒站点直接侧载）。
  3. 截至 2022 年 2 月 25 日前后，该仿冒网站仍在提供恶意 APK（`video.apk`）下载，ESET 推测攻击者可能通过定向社工接触潜在受害者并引导其访问该仿冒站点。
* **真实诱骗原话 / 界面文案**：

> **【仿冒 Shagle 网页诱骗文案】**
> * `"Meet New People"`（结识新朋友）
> * `"Start Video Chatting"`（开始视频聊天）
> * `"Download App!"`（下载应用！）
> * `"Terms-of-Use Agreement and Cookie Policy. I certify..."`（使用条款协议与 Cookie 政策。我确认……）

![阶段 1 实景（报告原图）：左侧为正版 shagle.com 网页（提供网页端 Start Chatting! 按钮），右侧为 StrongPity 克隆仿冒页面（将入口替换为 Download App! 按钮强制引导侧载）](../../../../assets/report_screenshots/p1_perm/www-welivesecurity-com-2de7b8e3a1_14caa5ef.png)

#### 阶段 2：重打包替换安装与伪装注册阻塞

* **行为序列与强迫交互**：
  1. 受害者从仿冒网站下载名为 `video.apk` 的安装包并完成侧载安装。该安装包实质上是将 StrongPity 后门代码追加至开源 Telegram Android 客户端（v7.5.0，版本号 22467）的 `org.telegram.messenger` 包名下重新打包而成。
  2. 由于沿用了 Telegram 官方包名 `org.telegram.messenger`，若受害者手机上已安装正版 Telegram，Android 系统会直接拒绝覆盖安装；因此攻击者要么事先社工诱导受害者卸载正版 Telegram，要么将目标锁定在 Telegram 普及率较低的地区。
  3. 应用保留了 Telegram 完整的通讯界面与标准 API 能力作为表面伪装，但因攻击者未申请独立 API ID 而直接沿用了 Telegram 开源测试代码中的示例 API ID，在 2023 年 1 月 ESET 复现分析时，使用手机号注册会触发服务端 `API_ID_PUBLISHED_FLOOD` 报错，导致无法完成注册与后续正常激活（ESET 判断此前未触发限流前的一段窗口期可能已足够其针对特定目标完成部署）。
* **真实诱骗原话 / 界面文案**：

> **【仿冒网站应用介绍（原文转述）】**
> * 仿冒网站将 `video.apk` 描述为免费用于结识新朋友并聊天的工具，实际安装后呈现为修改版 Telegram 客户端流程。

#### 阶段 3：诱导开启无障碍服务与通知访问权（双通道授权）

* **行为序列与强迫交互**：
  1. 恶意应用安装或激活后，通过 `BOOT_COMPLETED`、`BATTERY_LOW` 或 `USER_PRESENT` 广播接收器触发后门逻辑，并动态注册监听 `SCREEN_ON`、`SCREEN_OFF` 与 `CONNECTIVITY_CHANGE` 事件，通过组件间通信（IPC）驱动后台任务。
  2. 相较于 StrongPity 一代移动木马，二代样本在端侧交互上主动向受害者弹出系统权限引导请求，依次诱导受害者开启**通知访问权（Notification Access）**与**无障碍服务（Accessibility Services）**。
  3. 若受害设备本身已处于 Root 状态，木马则在后台尝试执行 `su` 命令，企图静默自授 `WRITE_SETTINGS`、`WRITE_SECURE_SETTINGS`、`PACKAGE_USAGE_STATS` 等高危权限并强制开启无障碍服务与通知访问权（木马本身不包含提权漏洞利用，仅探测既有的 Root 环境）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段权限弹窗中的具体定制诱骗文本。

#### 阶段 4：动态加载 11 个监控模块与 17 款通讯应用收割

* **行为序列与强迫交互**：
  1. 后门通过 HTTPS 向 C2 服务器发送受害设备基本信息，并接收一个经 AES-CBC 加密的文件，解密后将 11 个可执行 `.jar` 模块释放至应用私有目录 `/data/user/0/org.telegram.messenger/files/.li/`，模块清单记录在本地 `sharedconfig.xml` 中，按需由宿主进程动态加载执行。
  2. 获得通知访问权后，模块 `libmpeg4.jar`（`nt` 模块）定向截取来自 17 款主流社交、聊天与邮件应用的传入通知消息正文，覆盖：`Messenger`（`com.facebook.orca`）、`Messenger Lite`（`com.facebook.mlite`）、`Viber`（`com.viber.voip`）、`Skype`（`com.skype.raider`）、`LINE`（`jp.naver.line.android`）、`Kik`（`kik.android`）、`tango`（`com.sgiggle.production`）、`Hangouts`（`com.google.android.talk`）、`Telegram`（`org.telegram.messenger`）、`WeChat`（`com.tencent.mm`）、`Snapchat`（`com.snapchat.android`）、`Tinder`（`com.tinder`）、`Hike`（`com.bsb.hike`）、`Instagram`（`com.instagram.android`）、`Twitter`（`com.twitter.android`）、`Gmail`（`com.google.android.gm`）及 `imo`（`com.imo.android.imoim`）。
  3. 获得无障碍服务权限后，模块 `phone.jar`（`ms` 模块）监听屏幕聊天界面，直接提取联系人姓名、聊天消息内容与日期，并记录击键与通话数据；同时其余模块负责通话录音（`libarm.jar`）、设备文件列表（`local.jar`）、短信（`resources.jar`）、定位（`services.jar`）、系统与 SIM 信息（`systemui.jar`）、已装应用列表（`timer.jar`）、通讯录（`toolkit.jar`）、设备账号列表（`watchkit.jar`）、通话记录（`wearkit.jar`），并具备利用 `MediaProjectionManager` 进行录屏的能力。
  4. 所有窃取数据先以明文暂存至本地数据库 `/data/user/0/org.telegram.messenger/databases/outdata`，再经 AES 加密并通过 HTTPS 回传 C2 服务器。
  5. 若设备存在 Root 权限，木马还会尝试禁用三星官方安全日志组件 `SecurityLogAgent`（`com.samsung.android.securitylogagent`），并屏蔽木马自身可能因错误或崩溃弹出的全部应用通知以维持长期潜伏。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（木马通过屏蔽自身通知及后台静默持久化规避用户感知）。

---

### 真实样本静态逆向与代码对抗特征

* **重打包清单与伪装结构**：恶意组件与权限直接追加至开源 Telegram 的 `AndroidManifest.xml` 中，并将恶意类置于 `org.telegram.messenger` 命名空间内以混充原版代码；其消息分发器结构、混淆类名与签名证书与 2021 年 StrongPity 叙利亚电子政务木马高度一致。
* **硬编码解密配置与持久化路径**：
  * 下载模块采用 AES-CBC 解密，报告披露硬编码密钥为 `aaaanothingimpossiblebbb`，初始化向量（IV）为 `aaaanothingimpos`。
  * 模块存储目录：`/data/user/0/org.telegram.messenger/files/.li/`；模块配置：`sharedconfig.xml`；本地明文暂存数据库：`/data/user/0/org.telegram.messenger/databases/outdata`。
* **动态模块化架构（11 个独立载荷）**：
  * `libarm.jar`（`cm`）：通话录音
  * `libmpeg4.jar`（`nt`）：采集 17 款指定通讯应用传入通知文本
  * `local.jar`（`fm`/`fp`）：采集外部存储文件目录树
  * `phone.jar`（`ms`）：滥用无障碍服务窃取社交聊天界面联系人、消息与时间
  * `resources.jar`（`sm`）：采集设备短信
  * `services.jar`（`lo`）：获取设备地理位置
  * `systemui.jar`（`sy`）：采集设备、IMEI、IMSI、SIM 序列号与网络信息
  * `timer.jar`（`ia`）：采集已安装应用列表
  * `toolkit.jar`（`cn`）：采集通讯录
  * `watchkit.jar`（`ac`）：采集设备账号列表
  * `wearkit.jar`（`cl`）：采集通话记录
* **提权探测与防暴露对抗**：当通过 `su` 获取 Root 权限时，木马自动修改系统设置授予自身权限并开启无障碍与通知访问，同时禁用 `com.samsung.android.securitylogagent` 并关闭自身通知渠道，防止异常报错弹窗惊动用户。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [StrongPity (PROMETHIUM) Espionage Campaign Targeting Android Users via Accessibility Services & Notification Access - ESET WeLiveSecurity](https://www.welivesecurity.com/2023/01/10/strongpity-espionage-campaign-targeting-android-users)
* [StrongPity Espionage Campaign Impersonating Shagle with Trojanized Telegram Android App - ESET](https://www.eset.com/blog/en/research/strongpity-espionage-campaign-targeting-android-users)
* [MITRE ATT&CK Mobile T1517: PROMETHIUM StrongPity Collecting Notifications from 17 Apps](https://attack.mitre.org/techniques/T1517)
