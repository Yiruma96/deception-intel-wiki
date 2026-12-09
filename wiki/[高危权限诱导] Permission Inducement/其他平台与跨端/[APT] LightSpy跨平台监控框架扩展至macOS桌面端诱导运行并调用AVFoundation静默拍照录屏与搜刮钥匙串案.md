# [APT] LightSpy跨平台监控框架扩展至macOS桌面端调用AVFoundation静默拍照录屏与搜刮钥匙串案

* **攻击类型**：跨平台间谍监控框架 · 浏览器漏洞驱动投递 / WebKit RCE 结合本地提权植入模块化 macOS 监控后门
* **活跃时间与地区**：漏洞利用与目标感染活动可追溯至 2018–2020 年及 2022 年 10 月；2024 年 1 月 11 日起相关含路径 `"96382741"` 的漏洞利用 URL 上传至 VirusTotal，2024 年 3 月 21–22 日 C2 面板内容及 URL 现身 VirusTotal，2024 年 5 月 29 日由 ThreatFabric 披露技术细节；归类于亚太地区（APAC）定向监控活动，C2 面板后台呈现中文管理界面与调试日志
* **涉事软件与样本**：
  * **攻击链组件**：
    * Stage 0（Safari WebKit RCE，CVE-2018-4233）：`index.html`、`Int64.js`、`offsets.js`、`utils.js`
    * Stage 1（初始 Mach-O x86_64 下载器与解密器）：`20004312341.png`（伪装 `.png` 后缀的 Mach-O 二进制，含 `_injection` 函数）、`ssudo`（本地提权漏洞利用程序，可能对应 CVE-2018-4404 / `saelo/pwn2own2018/stage4/ssudo.c`）、`ddss`（XOR 加解密 Mach-O）
    * Stage 2（更新器与核心编排器）：`mac.zip`、解压后的 `update`（内部命名 `macircloader`）与 `update.plist`、Core 核心文件 `C40F0D27`（Framework Plugin ID `10000`）
    * Stage 3（10 款 macOS 监控插件）：`soundrecord`（ID `18000` v2.3.1）、`browser`（ID `14000` v3.2.13）、`cameramodule`（ID `19000` v1.5.1）、`FileManage`（ID `15000` v1.3.2）、`keychain`（ID `31000` v3.1.1）、`LanDevices`（ID `33000` v4.2.2）、`softlist`（ID `16000` v4.2.2）、`ScreenRecorder`（ID `34000` v2.1.2）、`ShellCommand`（ID `20000` v1.3.2）、`wifi`（ID `17000` v1.3.2）
  * **C2 与基础设施**：`103.27.109[.]217`（与 Android/iOS 版 LightSpy 共用 WebSocket 及 HTTP API 基础设施，托管 `"DNS Traffic traction analysis system"` 与 `"Remote control platform"` 后台面板）
  * **落地目录与配置文件**：`/var/containers/Bundle/AppleAppLit/`、`/Users/Shared/update.app/Contents`、`config.json`、`macversion.json`、`macmanifest.json`
  * **关键 SHA-256 哈希**：
    * Stage 0 `index.html`：`8a4f8a755ca123e9c3aa77b525f59ce99f1f2e288afc2e29afb6d15573776a16`、`4cbc70b1c7d4ccc593fad895299e88a6734c8f4687f37f43850996f7fa076df9`、`4e7c9bd8c623d7de9dc225fbdc9305f32c961f473acb99256012ccf6d45ba494`
    * Stage 1 `20004312341.png`：`65dee715b928f07da356e8bce7a762b0ab4c140ebea63e4bd66c2eb85e0fa2dc`、`87cd75344a6826feac6d21b053f6816700b4b349ffd397addb4e244633edcc42`、`848e4e30987d526413d80c450652d4cef55d931c932edd722c1055b8b1450502`
    * Stage 1 `ddss`：`048ab442a2617f37c3145c0c2bdda057baa09e017a29e649f17d43c95a34e69f`
    * Stage 2 `mac.zip`：`97607d1b12d7234a42a62cdff4d6a7b2b5b93bf38d827b9e4448b0d7bd5da464`、`eb3f5decdbe71fe95cb8cbda5749ec6c43232069f8ce812d454d0c9432045b38`、`fcd864b79d6108c7e6615a5e1202669098ea34ab431624f6b0ab762229937552`
    * Stage 2 `update.plist`：`23d0b9ae73145106cffe56719526801e024092cd6d25b9628ae3d9995b0b5395`
    * Stage 2 Core `C40F0D27`：`ba4d77387c7b5761893ca2b1e75b2d05733d3fbfb1bb3a2bad81cfc8f641545b`（XOR 解码后 `0f66a4daba647486d2c9d838592cba298df2dbf38f2008b6571af8a562bc306c`）
    * Stage 3 原始加密插件：`WifiList` `4607dfdd78fcb8d6bf94ecc34cf125f20e4ea94ac9fce002d9e7cd7956a707dd`、`LanDevices` `9aae47b5c3673e7dd3f542913f91abbea3cc93f01275583169e33f6e1e443260`、`CameraShot` `75a571d33a7c11fb5515a08a46fcb67dabbcb3fd4cbf69894ab82e394e68679c`、`FileManage` `adf5a55988a457a8de234b652eae8fd2a0f0c2187cb9ede28ee5e22aba252d70`、`AudioRecorder` `21b099c7eadd1d6895e025f670fc660769e617794400f35c52b4726fc546cb68`、`KeyChains` `e3735950775fbdae7bbcc4a49c09372f605ae021fff8ff32340c794af14a7e47`、`ScreenRecorder` `7ed786a259982cce0fad8a704547c72690970145b9587d84ee6205b7c578b663`、`ProcessAndApp` `fbd3f8c8f4b2f4a0c73855e35f96797ef3c5aa6fa11d89081cdacd942e18c933`、`BrowserHistory` `22b0f53bb7ff5047b2d2f77f9cc4f1a503bde2fa2b279fa999e48fb656c42782`、`ShellCommand` `8d729aa29db506f1abe4ed8ab7406e0017dc3f5fc1b3c7c8e7b59af41f07c650`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：漏洞页面触发与伪装图片二进制投递

* **行为序列与强迫交互**：
  1. 攻击者通过含特征路径 `"96382741"` 的 URL（与 LightSpy 移动端文件托管路径一致）向 Safari 访客投递由 `index.html`、`Int64.js`、`offsets.js`、`utils.js` 构成的 WebKit 远程代码执行（RCE）漏洞页面，利用 `CVE-2018-4233` 针对 macOS 10.13.3 等版本在浏览器内获取非特权任意代码执行能力；ThreatFabric 同时指出控制端面板名为 `"DNS Traffic traction analysis system"`，存在潜在的 DNS 投毒投放路径。
  2. WebKit 漏洞利用成功后，投放伪装为图片文件名的下一阶段载荷 `20004312341.png`（实际为极简 `Mach-O x86_64` 可执行文件）。
* **真实诱骗原话 / 界面文案**：原文未披露诱导访客点击或触发漏洞页面的具体网页文案。

#### 阶段 2：本地提权、系统自启持久化与 Core 编排器拉取

* **行为序列与强迫交互**：
  1. `20004312341.png` 仅包含单一核心函数 `_injection`（代码复用自 Metasploit 框架），调用 `__spawn_via_launchd`（参数 `net.saelo.hax`）并在内存中 XOR 解密出一段 0x400 字节的 Bash 脚本。
  2. 该 Bash 脚本调用系统自带 `curl` 工具依次下载 3 个组件：`ssudo`（本地提权利用程序，对应 `CVE-2018-4404` / `saelo` 公开提权代码，用于获取系统级 root 权限）、`ddss`（XOR 解密工具）与 `mac.zip`。
  3. 脚本解密解压 `mac.zip` 释放出 `update`（内部称为 `macircloader`）及 `update.plist`，为两者赋予 root 权限并注册 `launchd` 开机自启。
  4. `macircloader` 使用硬编码 AES 密钥 `3e2717e8b3873b29` 解密内嵌配置保存为 `config.json`，随即向 C2（`103.27.109[.]217`）请求 `macversion.json` 与 `macmanifest.json`，下载校验后加载核心调度框架 `C40F0D27`（插件 ID `10000`）。
* **真实诱骗原话 / 界面文案**：

> **【C2 后台面板与植入物内部中文控制文案】**
> * Core 启动上报 C2 日志：`"开始启动取证程序"`
> * 后台控制面板标题与分组名称：`"DNS Traffic traction analysis system"`、`"Remote control platform"`、`"支持设备"`

#### 阶段 3：设备指纹上报、权限探测与 10 款监控插件部署

* **行为序列与强迫交互**：
  1. Core（`C40F0D27`）启动后创建 `/var/containers/Bundle/AppleAppLit/` 与 `/Users/Shared/update.app/Contents` 目录，基于 SQLite（`FMDB`）持久化配置与休眠/命令计划，并通过 WebSocket（`SocketRocket`）与 `103.27.109[.]217` 建立长连接。
  2. Core 向 C2 上报主机指纹（`is_root`、`cpuUsage`、`cpuArchitecture`、`system_version`、MAC 地址、磁盘容量、屏幕尺寸、当前用户名与设备名等）及权限清单（其中仍残留 `"CanDrawOverlays"`、`"ProcessOutgoingCalls"` 等源自 Android 同源框架的权限字段）。
  3. 根据 `macmanifest.json` 与 C2 WebSocket 指令（`10005` / `10019`），动态下载并 XOR 解密 10 款 macOS 原生监控插件投入运行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面对终端受害者的弹窗交互话术。

![阶段 3 实景（报告原图）：LightSpy 跨平台管理面板前端代码中定义的各平台支持模块数组，其中 macMod 明确列出 phoneinfo、files、camera、audio、browser、app、wifi、keychain、shell、intranet、command](../../assets/report_screenshots/p1_perm/www-threatfabric-com-4427aa4c67_4b086983.png)

![阶段 3 实景（报告原图）：LightSpy 管理面板前端对不同平台（mac、ios、ipad、android、windows、linux、router 及 Netgear/Linksys/Asus 路由器品牌）插件能力的条件判断逻辑](../../assets/report_screenshots/p1_perm/www-threatfabric-com-4427aa4c67_2153d8bb.png)

#### 阶段 4：音视频监控、屏幕录制、钥匙串与即时通讯软件全量窃密

* **行为序列与强迫交互**：
  1. **摄像头偷拍与桌面录屏**：`cameramodule`（ID `19000`）调用 macOS 已废弃多媒体接口 `AVCaptureStillImageOutput` 触发前置摄像头拍照并按日期时间保存为 JPEG 回传至 `/api/phone_file/`；`ScreenRecorder`（ID `34000`）受控启停主显示器桌面视频录制；`soundrecord`（ID `18000`）按指定时长录制麦克风环境音频。
  2. **钥匙串与浏览器凭据搜刮**：`keychain`（ID `31000`）提取苹果钥匙串中的密码、证书、密钥及 Wi-Fi 密码上传至 `/api/keychain/`；`browser`（ID `14000`）解析 Chrome（`/Library/Application Support/Google/Chrome/Default/History`）与 Safari（`/Library/Safari/History.db`）访问时间、URL 与网页标题上传至 `/api/browser_history/`。
  3. **桌面即时通讯数据库与文件窃取**：`FileManage`（ID `15000`）内置 `GetAppDir` 函数定向定位三款聊天工具本地存储目录——QQ（`com.tencent.mqq` 下的 `Documents`、`image_original`、`image_thumbnail`、`Audio`、`ShortVideo`、`FileRecv`）、Telegram（`group.ph.telegra.Telegraph` 下的 `postbox/media`）与微信（`com.tencent.xin` 下的 `Documents/Audio`、`Img`、`Video`、`OpenData`），并通过 `SendCommandOver` 回传目录树及文件。
  4. **内网测绘、Wi-Fi 与远控指令执行**：`LanDevices`（ID `33000`）基于 `SimplePing` 扫描同网段主机品牌、主机名、IP 与 MAC；`wifi`（ID `17000`）调用 `CWWiFiClient` 读取缓存扫描列表及 `/Library/Preferences/SystemConfiguration/com.apple.airport.preferences.plist`；`softlist`（ID `16000`）采集 `/Applications` 中各 `Info.plist` 与 `sharedWorkspace.runningApplications` 运行进程；`ShellCommand`（ID `20000`）提供远程终端执行任意指令。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向用户的界面提示文案。

---

### 真实样本静态逆向与代码对抗特征

* **跨平台同源架构与代码复用**：
  * `_injection` 函数与 XOR 解密逻辑直接与 LightSpy Android 插件解密算法一致；`macircloader` 命名及 AES 解密密钥 `3e2717e8b3873b29` 与 LightSpy iOS 版本完全相同。
  * Core 数据库表结构（`t_config`、`t_plugin`、`t_command_record`、`t_transport_control`、`t_dormant_control`、`t_command_plan`）与 Android 版高度一致，仅缺少 Android 专属表 `t_app`，并支持按星期/小时/分钟的休眠调度（`t_dormant_control`）与 Wi-Fi/蜂窝网络传输策略控制（`t_transport_control`）。
* **核心 C2 调度指令集与插件列表**：

| 插件 / 模块 | 插件 ID | 关键指令 ID | 通信接口与核心行为 |
| :--- | :--- | :--- | :--- |
| `Core (C40F0D27)` | `10000` | `10001`–`10019` | 心跳、权限/插件状态上报、网络与命令计划更新、强制更新插件（WebSocket & `/api/phone_file/`） |
| `soundrecord` | `18000` | `18002` | 按指定时长启停麦克风录音并上传 `/api/phone_file/` |
| `browser` | `14000` | `14001` | 提取 Chrome/Safari 浏览历史上传 `/api/browser_history/` |
| `cameramodule` | `19000` | `19001` | 调用 `AVCaptureStillImageOutput` 拍摄摄像头照片上传 `/api/phone_file/` |
| `FileManage` | `15000` | `15001`–`15012` | 目录遍历、文件上传/下载/删除/重命名/移动/复制，命令 `15012` 专项获取 QQ/微信/Telegram 目录树 |
| `keychain` | `31000` | `31001` | 导出钥匙串密码、证书、密钥及 Wi-Fi 凭据至 `/api/keychain/` |
| `LanDevices` | `33000` | `33001` | 基于 `SimplePing` 探测局域网设备信息上传 `/api/lan_devices/` |
| `softlist` | `16000` | `16001`–`16002` | 上报已安装应用列表（`/api/app/`）与运行进程列表（`/api/process/`） |
| `ScreenRecorder` | `34000` | `34001` | 启停主屏幕录制并上传 `/api/phone_file/` |
| `ShellCommand` | `20000` | — | 提供远程 Shell 执行能力 |
| `wifi` | `17000` | `17001`–`17002` | 经 `CWWiFiClient` 与机场偏好 plist 提取附近 Wi-Fi（`/api/wifi_nearby/`）及连接历史（`/api/wifi_connection/`） |

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [LightSpy: Modular Surveillance Implant for macOS Technical Analysis - ThreatFabric](https://www.threatfabric.com/blogs/lightspy-implant-for-macos)
* 同案合并归档补充哈希（源自合并前同实例条目 `[APT] LightSpy跨平台监控框架扩展至macOS桌面端诱导运行并调用AVFoundation静默截屏拍照与搜刮钥匙串案.md`）：`4b973335755bd8d48f34081b6d1bea9ed18ac1f68879d4b0a9211bbab8fa5ff4`
