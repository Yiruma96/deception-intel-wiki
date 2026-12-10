# [sample] macOS 平台 OverLord 窃密木马仿冒 ZoomMeetings 会议客户端静默弹窗索密实样分析

* **攻击类型**：密码框诱导（仿冒视频会议客户端前置弹出系统级模态密码框窃取开机口令）
* **活跃时间与地区**：2026 年 12 月归档核验（原始在野捕获时间未披露） · 面向 Apple Silicon (`arm64`) 架构 macOS 桌面用户的会议社工投毒场景（波及范围及具体发案数未披露）
* **涉事软件与样本**：
  * **伪装应用 / 文件名**：`ZoomMeetings`（仿冒正版 `Zoom Video Communications, Inc.` 会议客户端；加密归档包 `OverLord.zip`）
  * **恶意家族**：`OverLord-macOS`
  * **架构与代码签名**：`arm64` Mach-O 单架构可执行文件（`40,384,898` 字节，约 40.4 MB）；`CodeDirectory signing_id="a.out"`、`adhoc=true`（Ad-Hoc 临时签名，无正式开发者证书链与 entitlements）
  * **链接框架与导入符号**：`CoreFoundation`、`/System/Library/Frameworks/Security.framework/Versions/A/Security`；导入 `_execve`、`_ptrace`、`_sysctl`、`_sysctlbyname`
  * **样本哈希**：
    * 主载荷 `ZoomMeetings` SHA-256：`7878031f2bd907e7300133b3e8ce640f3cdcba56686eaca3539d4c22773bc233`
    * 归档包 `OverLord.zip` SHA-256：`23dd71a145890129e13f3a99780bd9a39f64f9112f8145db12b0d7b49fced603`
  * **本地样本总库路径**：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/OverLord-macOS_7878031f2bd907_OverLord.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/OverLord-macOS_7878031f2bd907e7.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：会议场景接触与客户端安装包引流

* **行为序列与强迫交互**：
  1. 攻击者以视频会议邀请、会议音频/网络组件异常或客户端紧急升级为由，将恶意 Mach-O 载荷直接命名为高频办公软件名 `ZoomMeetings`，打包为 `OverLord.zip` 投递给 Apple Silicon (`arm64`) macOS 用户。
  2. 借助商务会议即刻接入的紧迫感，诱导受害者下载并解压后双击或右键打开该伪造的 `ZoomMeetings` 客户端。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 原文档案转述该家族常结合会议音频故障或客户端升级提示，在会议场景下催促用户立即安装或运行名为 `ZoomMeetings` 的客户端以加入会议。

![图 1：步骤 1（同序列假视频会议安装包引导参照，非本包品牌界面）：展示攻击者借商务通话/远程会议紧迫感诱导安装桌面会议客户端并触发系统索密的通用前置入口（画面实景：macOS 端 Werkbit Setup 安装引导窗，大字提示打开安装器，下方两步图示：先右键点击安装包文件，再从菜单选择打开并确认，末尾带勾选图标。）](../../../../assets/samples/macos/ref_lab_jamf_werkbit_meeting_dmg.png)

#### 阶段 2：大体积二进制伪装与环境探测

* **行为序列与强迫交互**：
  1. `ZoomMeetings` 可执行文件静态膨胀至 `40,384,898` 字节（约 40.4 MB），在文件体积上模仿正规大型视频会议客户端，降低用户对轻量可执行文件的怀疑。
  2. 启动后程序不呈现任何真实的 Zoom 会议主界面，而是优先利用 `_ptrace` 与 `_sysctl` / `_sysctlbyname` 检测调试器与运行环境指纹，同时以 `adhoc` 签名标识 `a.out` 规避传统证书签名特征依赖。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：前置系统级模态密码框索密

* **行为序列与强迫交互**：
  1. 样本仅作为前景伪装的会议更新/安装助手，在展示任何真实应用界面之前先行触发系统风格模态密码输入框（依据 OverLord 家族动态行为分析，通过 Go 主体调用 `/usr/bin/osascript` 的 `display dialog` 隐藏回显框或原生前置弹窗实现；因该 40.4 MB Go 编译二进制内部字符串未以明文形式保留，具体逐字文案系依据同家族动态行为还原）。
  2. 对话框借「允许软件更改」或「安装会议组件」名义要求用户输入 macOS 本机登录密码，迫使用户在未完成安装前提交系统凭据。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 本样本二进制静态未提取到明文弹窗字符串；依据 OverLord 家族同族动态行为转述，其常仿冒 `Zoom Meetings` 弹窗提示需要安装会议组件才能加入会议或称软件想要进行更改，要求用户输入登录密码并点击确认以允许操作。

![图 2：步骤 2（核心密码框序列3 前置索密态 · 启动/安装首屏即弹 `System Preferences` 模态密码框）：`OverLord-macOS` 在展示任何真实应用主界面之前先行弹出模态口令框，借安装初始化或安全组件校验名义套取开机密码（画面实景：灰色系统弹窗，橙色挂锁图标，提示 System Preferences wants to make changes. Type your password to allow this.，下方密码输入框与 OK 按钮。）](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 4：权限窃取、静默驻留与假损坏弹窗退场掩护

* **行为序列与强迫交互**：
  1. 受害者提交登录密码后，程序通过 `_execve` 等外部命令调用通道将所获口令用于后续提权或安装操作；依据 OverLord 家族已知动态特征，木马进一步获取高权限并落盘 `LaunchDaemon` 持久化组件、窃取加密钱包及浏览器凭据并建立远控通道。
  2. 为防止受害者察觉“会议软件未正常打开”，同行为序列样本在完成凭据收割后常主动弹出伪造的「应用已损坏且无法打开，建议推出磁盘映像」系统警告窗口，诱导用户自行关闭并丢弃安装包，掩盖后台静默窃密事实。
* **真实诱骗原话 / 界面文案**：原文未披露本样本静态提取的退场报错具体原话（详见下附同序列参考截图）。

![图 3：步骤 3（核心密码框序列3 退场掩护态 · 窃密完成后弹出假「应用已损坏建议推出映像」报错尾窗）：凭据收割完毕后主动弹出伪造损坏警告诱导用户自行推出 DMG 镜像，掩盖后台已完成静默窃密的事实（画面实景：深色系统警告弹窗，黄色三角图标，文案称 TinkaOTP 已损坏且无法打开、建议推出磁盘映像，并注明该磁盘映像从 www.virustotal.com 下载，含 Eject Disk Image 与 Cancel 按钮。）](../../../../assets/samples/macos/ref_lab_objsee_fake_damaged_alert.png)

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 容器与文件膨胀特征**：
  * 实样为单架构 `arm64` Mach-O 可执行文件，文件魔数为 `cffaedfe0c000001`，文件总大小 `40,384,898` 字节（约 40.4 MB），无 Objective-C 类表与方法表（`__objc_classname` 与 `__objc_methname` 均为空），符合 Go 语言静态编译产物的结构特征。
* **签名伪装与身份反差**：
  * 正版 Zoom 客户端由 `Zoom Video Communications, Inc.` 官方签名并经过 Apple 公证；本样本文件名为 `ZoomMeetings`，但 `LC_CODE_SIGNATURE` 仅包含 `CodeDirectory signing_id="a.out"` 且 `adhoc=true`，无任何合法开发者证书链（`certs=[]`）及权限声明（`entitlements=[]`）。
* **符号表导入与静态取证边界**：
  * `LC_SYMTAB` 共含 142 个符号，显式导入 `_execve`、`_ptrace`、`_sysctl`、`_sysctlbyname`；动态链接框架仅包含 `CoreFoundation` 与 `Security`（`/System/Library/Frameworks/Security.framework/Versions/A/Security`）。
  * 该二进制体积庞大但明文信息面极窄，静态层面未直接提取到弹窗逐字文案、C2 域名或钱包路径明文字符串，其前端弹窗文案与后台窃密/持久化细节归属于 OverLord 家族动态行为情报与同行为序列参照。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为基于本地实样静态逆向与家族序列对照的独立样本档案，原始档案未提供独立外部网页报告 URL（样本归集自 Objective-See 公开恶意样本库 `OverLord.zip`，归属主事件线索：假冒 Zoom 与 Meet 会议界面弹出网络故障更新倒计时静默植入监控木马）。
* **真实下载样本**：
  * 主载荷 `ZoomMeetings` SHA-256：`7878031f2bd907e7300133b3e8ce640f3cdcba56686eaca3539d4c22773bc233`
  * 加密归档包 `OverLord.zip` SHA-256：`23dd71a145890129e13f3a99780bd9a39f64f9112f8145db12b0d7b49fced603`
  * 本地样本总库归档路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/OverLord-macOS_7878031f2bd907_OverLord.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/OverLord-macOS_7878031f2bd907e7.bin`
  * 本地原始解包路径：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\7878031f2bd907e7\ZoomMeetings`、`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\OverLord.zip`
