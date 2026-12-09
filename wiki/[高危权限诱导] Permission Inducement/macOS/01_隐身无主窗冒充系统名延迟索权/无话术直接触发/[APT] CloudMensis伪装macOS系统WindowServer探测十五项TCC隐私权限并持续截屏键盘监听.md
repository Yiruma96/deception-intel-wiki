# [APT] CloudMensis伪装macOS系统WindowServer探测十五项TCC隐私权限并持续截屏键盘监听

* **攻击类型**：高危权限诱导 · 冒充 macOS 系统进程与 TCC 隐私保护绕过间谍软件（Targeted macOS Spyware / TCC Bypass & Cloud-C2 Exfiltration）
* **活跃时间与地区**：2022-01-19 创建首批 pCloud 云盘账户 · 2022-02-04 出现首例感染主机 · 2022-03 初集中爆发 · 2022-04 被 ESET 发现（截至 2022-04-22 云盘 `/Febrary/` 目录共记录 51 个独立 Bot ID）· 2022-07-19 公开披露 · 定向高价值个人目标（默认配置关注韩文办公格式 `.hwp`/`.hwpx` 及 `.amr`/`.3ga` 语音文件，具体受害国家与人数未公开）
* **涉事软件与样本**：
  * 恶意家族：`CloudMensis`（ESET 检出名 `OSX/CloudMensis.A`；内部工程路径含 `BaD` / `LeonWork` / `v29`）
  * 伪装系统文件与持久化项：一阶段下载器 `mdworker3`（内部名 `execute`）、二阶段间谍代理 `WindowServer` / `WindowServer_2` / `MyExecute`（内部名 `Client`）；伪造 `com.apple.windowServer` 标识与 `execute-555549449477763ad1e93566978b8d1de49835fb` ad-hoc 临时签名；写入 `/Library/WebServer/share/httpd/manual/WindowServer`、`/Library/LaunchDaemons/.com.apple.WindowServer.plist`、`~/Library/LaunchAgents/com.apple.windowServer.plist`、`~/Library/LaunchAgents/.com.apple.loginwindow.plist`、`~/Library/LaunchAgents/.com.apple.softwareupdate.plist` 及 FaceTime/Notes/languageassetd/Spotlight 沙箱隐藏目录
  * 云存储 C2 与外传通道：pCloud（`api.pcloud.com`）、Yandex Disk、Dropbox（内部划分为 `CloudCmd`、`CloudData`、`CloudShell` 三个存储槽位）
  * 涉及系统敏感权限与能力：macOS TCC 机制保护的屏幕捕获（Screen Capture）、键盘事件监控（Keylogging）、可移动存储、本地文档与邮件附件访问
  * 核心哈希与本地归档：
    * 归档包 `CloudMensis_1c2ee16e7871be0a.zip` SHA-256：`1c2ee16e7871be0ada7f12289d337e1305f86dd053312ecf1d5fe745787fd9ba`（本地总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/CloudMensis_1c2ee16e7871be0a.zip`）
    * `WindowServer`（fat Mach-O，1,425,456 B）SHA-256：`317ce26cae14dc9a5e4d4667f00fee771b4543e91c944580bbb136e7fe339427`（ESET 披露同系列 `Client` SHA-1：`0AA94D8DF1840D734F25426926E529588502BC08`、`C3E48C2A2D43C752121E55B909FC705FE4FDAEF6`）
    * `WindowServer_2`（1,392,512 B）SHA-256：`b8a61adccefb13b7058e47edcd10a127c483403cf38f7ece126954e95e86f2bd`
    * `mdworker3`（157,392 B，下载器 `execute`）SHA-1：`D7BF702F56CA53140F4F03B590E9AFCBC83809DB`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：初始投递与一阶段下载器执行

* **行为序列与强迫交互**：
  1. 攻击者面向特定高价值目标实施定向入侵（ESET 报告说明初始投递入口尚未完全明确，但一旦在目标 Mac 上获得代码执行与管理员权限，即启动两阶段部署流程）。
  2. 一阶段 Objective-C 下载器组件（内部称 `execute`，文件名为 `mdworker3`，支持 Intel x86_64 与 Apple Silicon arm64 双架构）携硬编码访问令牌连接 pCloud 云盘，拉取二阶段主载荷 `MyExecute`。
  3. 下载器源码中还残留 `removeRegistration` 方法，用于清理 2017 年披露的 Safari 沙箱逃逸与提权漏洞利用痕迹（删除 EFI 分区 `root` 文件、向 `speechsynthesisd` 发送 XPC 消息并清理 Safari 缓存），表明该家族早期可能曾结合浏览器漏洞链分发。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：系统进程伪装与持久化驻留

* **行为序列与强迫交互**：
  1. 一阶段下载器利用管理员（root）权限将二阶段间谍代理写入系统路径 `/Library/WebServer/share/httpd/manual/WindowServer`，直接借用 macOS 核心窗口合成服务 `WindowServer` 的名称降低用户与管理员排查警惕。
  2. 写入隐藏点文件守护进程配置 `/Library/LaunchDaemons/.com.apple.WindowServer.plist`，实现开机自启与全局后台驻留；本地样本字符串同时观测到仿冒系统命名的 `~/Library/LaunchAgents/com.apple.windowServer.plist`、`.com.apple.loginwindow.plist` 及 `.com.apple.softwareupdate.plist`（部分临时启动项在被 `launchd` 加载后即从磁盘删除）。
  3. 样本内置 `xattr -c` 与 `chmod +x`、`launchctl load -w` 命令模板，用于剥离下载隔离属性（Quarantine）并强制注册后台服务，避免触发常规 Gatekeeper 拦截提示。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：静默绕过 TCC 隐私防护获取录屏与输入访问权

* **行为序列与强迫交互**：
  1. 自 macOS Mojave（10.14）起，屏幕捕获、摄像头、麦克风及键盘事件等高敏能力受 TCC（Transparency, Consent, and Control）与系统完整性保护（SIP）约束，正常应用需弹窗征得用户同意。
  2. CloudMensis 优先采用免交互技术路径绕过用户授权弹窗：若目标主机已关闭 SIP，木马直接向受保护的系统 `TCC.db` 写入自身授权条目；若 SIP 开启且系统版本低于 macOS Catalina 10.15.6，则利用漏洞 CVE-2020-9934 在 `~/Library/Application Support/com.apple.spotlight/Library/Application Support/com.apple.TCC/` 下创建可写恶意数据库。
  3. 木马随后借助 `NSTask` 调用 `launchctl setenv` 修改 `launchd` 的 `HOME` 环境变量指向伪造路径并重启 `tccd` 守护进程，诱导系统加载受控数据库，从而在不弹授权提示的情况下获得屏幕截取、外接存储扫描与键盘监听能力（若在受限环境未能静默绕过，则需依赖既得权限或引导授权补齐）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：云盘双通道 C2 控制、持续窃屏、击键记录与文档外传

* **行为序列与强迫交互**：
  1. 二阶段代理 `Client` 启动后读取加密配置文件 `~/Library/Preferences/com.apple.iTunesInfo29.plist`（14,972 字节，兼容导入旧版 `iTunesInfo28` / `iTunesInfo` 配置），并将经 RSA-2048 公钥加密的初始主机报告（含随机 Bot ID 与后续解压口令）上传至 `CloudCmd` 云盘 `/January/` 目录。
  2. 代理持续轮询云盘 `/Febrary/<bot_id>/May/` 目录接收指令，解密后分发至 `AnalizeCMDFileName` 执行；共实现 39 条数值编号指令（49–93，不含 57、78、87、90–92），涵盖变更云盘令牌与轮询频率、枚举运行进程与 `launchctl list` 任务、截屏、读取 Mail 邮件及附件、扫描可移动磁盘、执行 Shell 命令并回传 `CloudShell`。
  3. 针对屏幕监控（命令 60 `startScreenCapture`），木马可从指定 URL 拉取外部截屏模块保存至 FaceTime 沙箱容器 `~/Library/Containers/com.apple.FaceTime/Data/Library/windowserver` 并运行；同时结合全局键盘记录捕获口令与击键输入。
  4. 按默认扩展名清单全盘搜刮文档、表格、图片、邮件及 `.amr`/`.3ga` 语音录音、韩文 `.hwp`/`.hwpx` 文档，通过 `SSZipArchive` 打包为加密 ZIP 压缩包后上传至 `CloudData` 对应的 pCloud、Yandex Disk 或 Dropbox 账户。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（报告原图）：CloudMensis 两阶段载荷与 pCloud、Yandex、Dropbox 云盘双通道 C2 及数据回传架构图](../../../../assets/report_screenshots/p1_perm/www-welivesecurity-com-6c835f38c1_4c184c5f.png)

---


![阶段 2 实景（同序列系统授权弹窗参照）：macOS 系统针对伪装 `com.apple.*` 组件弹出「请求更改」管理员密码验证框的真实界面形态（画面为同类 `com.apple.audio.driver2` 提示 `"com.apple.audio.driver2 wants to make changes. Enter your password to allow this."`）](../../../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

![阶段 2 实景（macOS 官方设置页参照）：macOS「隐私与安全性 → 输入监听（Input Monitoring）」界面，标注引导用户开启允许应用在使用其他应用时监听键盘输入的开关](../../../../assets/samples/macos/ref_tcc_macos_settings_input_monitoring.png)

### 真实样本静态逆向与代码对抗特征

* **通用二进制与签名伪装**：本地留存样本 `WindowServer` 与 `WindowServer_2` 均为 `cafebabe` 魔数标识的 x86_64/arm64 通用二进制（fat Mach-O），采用 ad-hoc 临时签名（`signing_id=execute-555549449477763ad1e93566978b8d1de49835fb`），携带 `com.apple.security.get-task-allow` 授权声明，无 Apple 官方开发者证书链。
* **本地磁盘静态提取的高危路径与执行原语**：
  ```text
  # 伪装 Apple 系统命名的持久化 plist 路径
  /Users/%@/Library/LaunchAgents/com.apple.windowServer.plist
  /Users/%@/Library/LaunchAgents/.com.apple.loginwindow.plist
  /Users/%@/Library/LaunchAgents/.com.apple.softwareupdate.plist
  /Library/LaunchDaemons/.com.apple.WindowServer.plist

  # 沙箱容器隐藏驻留路径（ESET IoC 披露）
  ~/Library/Containers/com.apple.FaceTime/Data/Library/windowserver
  ~/Library/Containers/com.apple.Notes/Data/Library/.CFUserTextDecoding
  ~/Library/Containers/com.apple.languageassetd/loginwindow
  ~/Library/Application Support/com.apple.spotlight/Resources_V3/.CrashRep

  # 隔离属性清理、服务装载与云盘 API 端点模板（本地样本字符串核验）
  xattr -c %@
  chmod +x %@
  launchctl load -w %@
  osascript %@
  hxxps://api[.]pcloud[.]com/uploadfile?path=%@&filename=%@&nopartial=1&renameifexists=1
  hxxps://api[.]pcloud[.]com/listfolder?path=%@
  hxxps://api[.]pcloud[.]com/getfilelink?path=%@&forcedownload=1
  hxxps://api[.]dropboxapi[.]com/2/files/list_folder
  ```
* **自定义加密与配置文件保护**：配置结构采用 `FlowEncrypt` 方法进行单字节种子递推密钥流异或加密（由于单字节状态空间有限，密钥流最终会进入循环，等价于短前缀后接静态密钥异或）；初始上线报告使用内置 RSA-2048 公钥加密。
* **静态实证边界说明**：本地留存归档样本字节层直接验证了 `com.apple.*` 伪装 LaunchAgent/LaunchDaemon 路径、`xattr -c`、`launchctl load -w`、`osascript`、`NSTask` 及 pCloud/Dropbox API 端点；ESET 报告还进一步披露了 Yandex Disk 令牌配置、`CVE-2020-9934`（`tccd` 数据库路径重定向）以及 `startScreenCapture` 等 39 条远控指令机制。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ESET WeLiveSecurity: I see what you did there — A look at the CloudMensis macOS spyware (2022-07)](https://www.welivesecurity.com/2022/07/19/i-see-what-you-did-there-look-cloudmensis-macos-spyware)
  * [Objective-See macOS Malware Collection: CloudMensis](https://objective-see.org/malware.html)
* **真实下载样本**：
  * `CloudMensis` 归档包（Objective-See 样本库，SHA-256：`1c2ee16e7871be0ada7f12289d337e1305f86dd053312ecf1d5fe745787fd9ba`）| 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/CloudMensis_1c2ee16e7871be0a.zip`
* 本地归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/CloudMensis_1c2ee16e7871be0a.zip`
