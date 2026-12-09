# [APT] APT28组织XAgentOSX后门配合诱饵文档驻留Mac终端开启键盘监听并窃取本地iPhone全量备份案

* **攻击类型**：APT 多阶段 macOS 后门投递与终端深度窃密（研判承接 `OSX.Komplex` 伪装文档捆绑器完成初始落盘与持久化，随后拉取全功能二阶段后门 `XAgentOSX`，挂钩全局键盘事件监听输入、定时截取桌面画面、窃取 Firefox 密码库并专项探测提取本地 iPhone/iPad `MobileSync` 备份）
* **活跃时间与地区**：2017 年 2 月 14 日由 Palo Alto Networks Unit 42 首次披露 `XAgentOSX`（承接 2016 年 9 月披露的 `OSX.Komplex` 诱饵捆绑器分析） · 针对运行 macOS（OS X）系统的个人目标（Unit 42 注明缺乏该样本直接被害遥测数据，但其主 C2 IP `23.227.196[.]215` 与 Sofacy 在美国民主党全国委员会行动中使用的 `XTunnel` C2 `23.227.196[.]217` 位于同一托管段，且与 `Komplex` 共享同一开发者本地工程目录） · 定量指标：分析 1 个完整 `XAgentOSX` 样本（SHA-256 `2a854997...`），其命令分发 `switch` 结构包含 `101–119` 共 19 个指令分支（披露 16 个完整命令函数），键盘记录器默认每累计 50 次按键回传一次日志，连续截屏默认每 10 秒抓图一次
* **涉事软件与样本**：
  * **威胁组织**：Sofacy（别名 APT28、Fighting Ursa）
  * **恶意家族与同源工程路径**：`XAgentOSX`（Mach-O 二进制内残留工程路径 `/Users/kazak/Desktop/Project/XAgentOSX`，与前置诱饵 `Komplex` 的 `/Users/kazak/Desktop/Project/komplex` 同源；与 Windows 版 `XAgent` 共用命名及相似 HTTP C2 通信架构）
  * **关联前置诱饵与持久化组件（`Komplex`）**：`roskosmos_2015-2025.app`、真实 17 页诱饵文档 `roskosmos_2015-2025.pdf`、`/tmp/content`、`/Users/Shared/.local/kextd`、`$HOME/Library/LaunchAgents/com.apple.updates.plist`
  * **C2 基础设施与仿冒苹果域名**：`23.227.196[.]215`、`apple-iclods[.]org`、`apple-checker[.]org`、`apple-uptoday[.]org`、`apple-search[.]info`（因末项漏写结尾 `/` 导致运行时产生 `apple-search.infoclose` 异常 DNS 查询；分析时备用域名尚未注册）
  * **高危系统接口与窃密目标**：全局事件钩子 `CGEventTapCreate`（回调 `_myCGEventTapCallBack`）；屏幕捕获 `CGGetActiveDisplayList` / `CGDisplayCreateImage`；硬件识别 `IOService` 读取 `IOPlatformUUID`；iOS 本地备份检测目录 `~/Library/Application Support/MobileSync/Backup/`；Firefox 凭据文件 `logins.json` 与 `signons.sqlite`；交互式 Shell `/bin/sh`；FTP 外传接口 `FTPManager:uploadFile`
  * **样本哈希（SHA-256）**：
    * `XAgentOSX` 主样本：`2a854997a44f4ba7e307d408ea2d9c1d84dde035c5dab830689aa45c5b5746ea`
    * 前置 `Komplex` 关联样本：通用二进制绑定器 `cffa1d9fc336a1ad89af90443b15c98b71e679aeb03b3a68a5e9c3e7ecabc3d4`；释放器 `96a19a90caa41406b632a2046f3a39b5579fbf730aca2357f84bf23f2cbc1fd3`；驻留载荷 `227b7fe495ad9951aebf0aae3c317c1ac526cdd255953f111341b0b11be3bbc5`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：前置 Komplex 诱饵捆绑器诱导双击并掩护驻留

* **行为序列与强迫交互**：
  1. Unit 42 依据 `Komplex` 与 `XAgentOSX` 高度一致的开发者工程路径（`/Users/kazak/Desktop/Project/komplex` 与 `/Users/kazak/Desktop/Project/XAgentOSX`）以及 `Komplex` 具备从 C2 响应下载（`[file]`/`[/file]`）并执行（`Execute`）任意二阶段文件的能力，研判 Sofacy 先通过 `Komplex` 诱饵打开目标 Mac 的持久化落脚点。
  2. 目标双击伪装为俄罗斯航天规划文档的应用捆绑包 `roskosmos_2015-2025.app` 后，前台立即由 `Preview.app` 打开 17 页真实 PDF 文档 `roskosmos_2015-2025.pdf` 稳住受害者，后台同步通过 `/tmp/content` 写出 `/Users/Shared/.local/kextd` 并注册仿冒苹果更新的启动项 `com.apple.updates.plist`。
* **真实诱骗原话 / 界面文案**：

> **【前置诱饵文档与仿冒系统启动项名称】**
> * `roskosmos_2015-2025.app` / `roskosmos_2015-2025.pdf`（标题：`"Проект Федеральной космической программы России на 2016 - 2025 годы"`，《2016–2025 年俄罗斯联邦航天计划草案》）
> * 后台持久化标签：`com.apple.updates`（`$HOME/Library/LaunchAgents/com.apple.updates.plist`）

![阶段 1 实景（报告原图）：前置 Komplex 诱饵通过系统 Preview.app 展示的 17 页俄罗斯联邦航天计划 PDF 文档](../../assets/report_screenshots/p1_perm/unit42-paloaltonetworks--a0876e7ce1_78f0a2a9.png)

#### 阶段 2：投递二阶段 XAgentOSX 后门并提取硬件标识建立 C2 信道

* **行为序列与强迫交互**：
  1. `XAgentOSX` 在受控 Mac 上启动后，调用 `IOService` 读取系统属性 `IOPlatformUUID`（对应“系统信息”中的 Hardware UUID），截取其前 4 个字节作为该主机的唯一标识 `agent_id`。
  2. 木马将 4 字节随机 XOR 密钥、7 字节固定常量 `\x56\x0E\x9F\xF0\xEB\x98\x43` 与 `agent_id` 拼接为 15 字节结构并异或加密，随后使用 RFC 4648 URL 安全字母表（`-_` 替代 `+/`）进行 Base64 编码，并在头部拼接 9 个随机字符作为 HTTP 参数发送至 C2。
  3. 通信全面伪装为常规 Web 搜索/访问路径：随机选取路径（`watch/?`、`search/?`、`find/?`、`results/?`、`open/?`、`close/?`）与参数名（`itwm=`、`text=`、`from=`、`ags=`、`oe=`、`aq=`、`btnG=`、`oprnd=`、`utm=`、`channel=`），通过 HTTP GET 获取控制指令，通过 RC4 加密 HTTP POST 回传收集数据。
* **真实诱骗原话 / 界面文案**：

> **【仿冒苹果官方域名与 URL 伪装路径】**
> * 备用 C2 域名列表：`apple-iclods[.]org`、`apple-checker[.]org`、`apple-uptoday[.]org`、`apple-search[.]info`
> * HTTP 请求路径与参数伪装：`watch/?`、`search/?`、`find/?`、`results/?`、`open/?`、`close/?` 搭配 `text=`、`utm=`、`channel=` 等常见查询参数

![阶段 2 实景（报告原图）：XAgentOSX 通过 IOService 读取 macOS 硬件 UUID（IOPlatformUUID）作为受控主机唯一 agent_id 的对照演示](../../assets/report_screenshots/p1_perm/unit42-paloaltonetworks--3862b89cac_2e30ec77.png)

#### 阶段 3：全局键盘监听、屏幕持续抓图与主机/浏览器信息侦察

* **行为序列与强迫交互**：
  1. **后台全局键盘监听（Keylogger）**：`XAgentOSX` 调用 macOS 底层 API `CGEventTapCreate` 注册全局键盘事件钩子与回调函数 `_myCGEventTapCallBack`（内部调用 `pressedKeyWithKeyCode`），实时追踪当前激活的应用程序窗口名称、普通按键字符及功能/回车等特殊按键，默认每累计 **50 次按键** 自动批量加密回传 C2。
  2. **按需与定时桌面截屏**：支持单次截屏（`takeScreenShot`）与后台线程持续定时截屏（`startTakeScreenShot`，默认每 **10 秒** 截取一次，直至收到 `stopTakeScreenShot` 指令），调用 `CGGetActiveDisplayList`、`CGDisplayCreateImage` 与 `NSImage:initWithCGImage` 将桌面图像编码为 JPEG Base64，以 `<img src='data:image/jpeg;base64,...' width=800 height=500 />` 格式回传。
  3. **系统环境、进程与浏览器凭据采集**：响应指令收集 OS X 版本与用户名（`getInfoOSX`）、运行进程列表（`ps aux`）、`/Applications` 已安装应用清单（`getInstalledAPP`），并检索 `/Firefox/Profiles` 目录读取 `logins.json` 及查询 `signons.sqlite` 中的 `moz_logins` 表窃取保存的账号与加密口令。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段前端界面诱骗文案（`XAgentOSX` 在获得执行权限后全程在后台静默挂载事件钩子与截屏线程）。

#### 阶段 4：专项探测 iPhone 本地全量备份并经 RC4/FTP 外传收割

* **行为序列与强迫交互**：
  1. 针对目标用户经常将 iPhone 或 iPad 连接至日常办公 Mac 进行本地整机同步备份的特点，`XAgentOSX` 专门内置指令 `105`（`showBackupIosFolder`），执行命令 `ls -la ~/Library/Application\ Support/MobileSync/Backup/` 枚举主机是否存有 iOS 设备本地备份。
  2. 攻击者同时可通过指令 `119`（`readFiles`）配合 `*` 通配符递归检索任意目录的文件类型、属主、POSIX 权限、创建/修改时间与大小，并封装为 HTML 表格回传审阅。
  3. 一旦确认存在高价值 iOS 本地备份或敏感文档，攻击者下发指令 `106`（`downloadFileFromPath`）经 RC4 加密 HTTP POST 通道回传，或调用指令 `117`（`ftpUpload` / `FTPManager:uploadFile`）将海量备份数据直接外传至指定 FTP 服务器；同时还可利用 `/bin/sh` 交互式 Shell（`103`）、文件下载落地（`107`）、`NSTask:launch` 执行新载荷（`108`）及 `NSFileManager:removeFileAtPath` 清理痕迹（`109`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体交互话术（该阶段通过后端指令自动完成移动端本地备份目录探测与全量文件外传）。

---


![阶段 4 实景（报告原图）：Wireshark 捕获的 kextd 向 appleupdate.org 发送系统信息加密 HTTP POST 心跳流](../../assets/report_screenshots/p1_perm/unit42-paloaltonetworks--a0876e7ce1_1917f250.png)

![静态逆向图（报告原图）：IDA Pro 反汇编展示 Komplex 载荷的 11 字节 XOR 字符串解密函数 Coder::decryptString 与 __ZL7XOR_KEY](../../assets/report_screenshots/p1_perm/unit42-paloaltonetworks--a0876e7ce1_8f701fc6.png)

### 真实样本静态逆向与代码对抗特征

* **关键类名、方法名与系统 API 调用**：
  * **主机标识与 C2 通信参数结构**：通过 `IOService` 读取 `IOPlatformUUID` 前 4 字节作为 `agent_id`，封装为 15 字节结构（4 字节随机 XOR 密钥 + 7 字节常量 `\x56\x0E\x9F\xF0\xEB\x98\x43` + 4 字节 `agent_id`），经自定义 URL 安全 Base64（`ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_`）编码后附加 9 位随机前缀；HTTP POST 数据采用 RC4 加密，命令执行结果包裹于 `<font size=4 color=000066><pre>...</pre></font>` HTML 标签中便于操作员后台浏览。
  * **全局键盘钩子与日志格式**：调用 `CGEventTapCreate` 挂接 `_myCGEventTapCallBack` -> `pressedKeyWithKeyCode`，按 `<span class='keylog_process'>[Application Name]</span>`、`<span class='keylog_user_keys'>[logged keystrokes]</span>` 与 `<span class='keylog_spec_key'>[special character]</span>` 格式化输出。
  * **关键命令号映射表（指令码加偏移 `0xFFFFFF9B` 后进入 `101–119` 分支）**：
    * `101` (`getInfoOSX`)：采集 OSX 版本与用户名
    * `102` (`getProcessList`)：执行 `ps aux`
    * `103` (`remoteShell`)：调用 `/bin/sh` 执行任意命令
    * `104` (`getInstalledAPP`)：执行 `ls -la /Applications`
    * `105` (`showBackupIosFolder`)：执行 `ls -la ~/Library/Application\ Support/MobileSync/Backup/` 检测 iOS 设备本地备份
    * `106` / `107` / `108` / `109`：`downloadFileFromPath`、`createFileInSystem`、`execFile`（`NSTask:launch`）、`deletFileFromPath`（`NSFileManager:removeFileAtPath`）
    * `110` / `111` / `112`：`takeScreenShot` / `startTakeScreenShot` / `stopTakeScreenShot`
    * `116` (`getFirefoxPassword`)：读取 Firefox `logins.json` 及查询 `signons.sqlite`
    * `117` / `118`：`ftpUpload`（`FTPManager:uploadFile`）/ `ftpStop`（`stopOperation`，实际未能中止上传）
    * `119` (`readFiles`)：支持 `*` 通配符递归枚举文件元信息
* **关联行为归类**：多阶段协作持久化驻留（Execution / Persistence）、基于全局事件钩子的输入与屏幕窃听（Collection）、面向关联移动设备本地备份的跨端数据收割（Exfiltration）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [XAgentOSX: Sofacy's XAgent macOS Tool Delivered Following Komplex Lures - Unit 42](https://unit42.paloaltonetworks.com/unit42-xagentosx-sofacys-xagent-macos-tool)
  * [Sofacy's Komplex OS X PDF-Decoy Binder Analysis - Unit 42](https://unit42.paloaltonetworks.com/unit42-sofacys-komplex-os-x-trojan)
* 同案合并归档补充哈希（源自合并前同实例条目 `[APT] APT28组织OSX.Komplex将木马封装为航天规划PDF图标应用包诱导双击展示真文档掩护驻留案.md`）：`1f22e8f489abff004a3c47210a9642798e1c53efc9d6f333a1072af4b11d71ef`、`2a06f142d87bd9b66621a30088683d6fcec019ba5cc9e5793e54f8d920ab0134`、`45a93e4b9ae5bece0d53a3a9a83186b8975953344d4dfb340e9de0015a247c54`、`c1b8fc00d815e777e39f34a520342d1942ebd29695c9453951a988c61875bcd7`、`d494e9f885ad2d6a2686424843142ddc680bb5485414023976b4d15e3b6be800`
