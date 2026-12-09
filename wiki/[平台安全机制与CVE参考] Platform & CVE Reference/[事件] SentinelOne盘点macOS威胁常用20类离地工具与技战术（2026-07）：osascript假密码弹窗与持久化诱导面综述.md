# [事件] SentinelOne盘点macOS威胁常用20类离地工具与技战术（2026-07）：osascript假密码弹窗与持久化诱导面综述

* **攻击类型**：高危权限诱导与离地攻击（Living-off-the-Land, LOTL） / macOS 系统内置工具链滥用、伪造界面凭据弹窗与持久化驻留（执行、持久化与防御规避）
* **活跃时间与地区**：SentinelOne Labs 针对历年 macOS 在野恶意软件活动的系统性技术盘点（本档案追踪收录于 2026-07） · 全球（macOS 企业与个人终端；原文为跨家族技术综述，未统计单一活动感染数或涉案金额）
* **涉事软件与样本**：梳理 20 类高频被滥用的 macOS 原生系统工具（`chmod`、`chown`、`crontab`、`csrutil`、`curl`、`dirname`/`basename`、`ioreg`、`kill`/`pkill`/`killall`、`launchctl`、`mktemp`、`openssl`、`osacompile`、`osascript`、`ps`、`sw_vers`、`sysctl`、`system_profiler`、`touch`、`whoami`、`xattr`）；原文引用的代表性在野家族与后渗透工具包含 `EvilOSX`、`Pupy RAT`、`EggShell`、`Elite Keylogger`、`Bundlore`、`Shlayer`、`ZShlayer`、`XCSSET`、`SearchMine.Adware`、`OSX.Dummy`、`MMInstall`、`Empyre`、`GravityRAT`、`VindInstaller`、`Bella`、`MacSearch`、`OSX.Proton.C`、`OSX.GMERA`、`OSX.Mami`、`OceanLotus`、`OSX.CpuMeaner`、`OSX.Fruitfly`、`macOS.OSAMiner`、`OSX.CoinMiner`、`Lazarus`（含 `NukeSped`）、`FinFisher/FinSpy`、`Pirrit`、`Genieo`、`SearchPageInstaller` 与 `AMC.PUA`；原文披露的 C2 域名示例含 `owpqkszz.info`（OSX.GMERA）、`flixprice.com`（XCSSET）；关联样本 SHA-256 含 `6f8d55aa6188a98b668f7aaa5adb20c0773a97dc1735bdfd7cd6e9d61a28280a`（MacSearch）、`34b793005bbec0e9eca805c712f6a37b38ba6b8e58b571b61e6bfe8f9c53a197`（OSX.Proton.C）、`42f982cde3d7aa9c5b86abe6c94119f7e4351fe84fe5ede41a1f1f2e0ab45be0`（OSX.CoinMiner）、`e8b32253cce202d3f7227f88c6cfeb3b7aab6daf1d8e5971598c51a20a4975bb`（Elite Keylogger）、`ef6b3b0ba726d627c645032cb8115b8ce97d2ecc3778c0646f5897f739b9be27`（Pirrit）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：初始载荷拉取、解密落地与信任控制绕过

* **行为序列与强迫交互**：
  1. 在野 macOS 广告软件、木马与 APT 载荷落地后，普遍复用系统原生网络传输、临时目录生成及加解密工具拉取并解包后续组件（如 `Bundlore`、`Shlayer`、`ZShlayer`、`OSX.Mami`），并结合路径解析工具定位相对资源目录。
  2. 为规避系统拦阻与安全校验，攻击载荷在无需管理员权限的前提下调用扩展属性工具剥离文件隔离标记以绕过 Gatekeeper 与公证核查（如 `OceanLotus`、`XCSSET`），并修改文件执行权限与属主（如 `OSX.Dummy`、`MMInstall`）以保障执行或阻碍用户清除。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：主机环境侦察、虚拟机规避与安全进程干扰

* **行为序列与强迫交互**：
  1. 载荷密集调用原生系统信息与硬件查询工具收集 macOS 版本、硬件型号、序列号、系统完整性保护（SIP）状态及网络/USB 配置（如 `Bella`、`OSX.Proton.C`、`FinFisher/FinSpy`、`OceanLotus`、`Lazarus/NukeSped`），既用于构建受害主机唯一追踪标识并适配 API，也用于识别虚拟机或沙箱环境实现逃逸。
  2. 部分家族进一步枚举当前运行进程（如 `macOS.OSAMiner`、`Pirrit`、`OSX.Fruitfly`），并在检测到安全软件、活动监视器或终端窗口时直接调用进程终止工具将其关闭，干扰分析与排查。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：调用原生脚本引擎伪造应用弹窗诱骗凭据

* **行为序列与强迫交互**：
  1. 攻击者借助 macOS 内建脚本编译与执行引擎（`osacompile` 与 `osascript`）在端侧动态编译或直接执行 AppleScript，利用其跨应用界面控制与伪造交互能力开展凭据钓鱼（如 `XCSSET` 动态编译应用，`EvilOSX`、`Pupy RAT`、`EggShell` 及 `Elite Keylogger` 调用脚本引擎操控界面）。
  2. 典型案例中，`EvilOSX` 通过脚本先激活目标官方应用 `iTunes`，随即弹出高仿原生样式的错误提示框，诱导受害者在无防备状态下输入账户密码；部分后渗透工具（如 `EggShell`）还会将窃得凭据用于提权验证与当前用户身份确认。
* **真实诱骗原话 / 界面文案**：

> **【EvilOSX 冒充 iTunes 密码验证弹窗】**
> * `"Error connecting to iTunes. Please verify your password"`（连接 iTunes 出错。请验证您的密码。）

#### 阶段 4：持久化部署、时间痕迹篡改与静默外传

* **行为序列与强迫交互**：
  1. 为维持重启后驻留，恶意软件借助原生服务管理与计划任务工具加载自定义 Launch Agents、Launch Daemons 或写入 Cron 定时规则（如 `OSX.CoinMiner`、`Lazarus`、`FinFisher/FinSpy`、`OSX.Dummy`、`GravityRAT`、`Empyre`）。
  2. 攻击者同时利用文件时间戳修改能力实施痕迹伪装（如 `OceanLotus`、`Pirrit`），并借助原生无交互网络工具持续与 C2 通信及外传敏感用户数据（如 `OSX.GMERA`、`XCSSET`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **20 类 macOS 原生离地工具的战术聚类**：
  * **执行与界面诱骗类**：`osascript` 与 `osacompile` 负责投递后编译、应用控制与仿冒弹窗钓鱼；`chmod`、`chown` 与 `openssl` 负责载荷解密及执行权限配置。
  * **持久化与防御规避类**：`launchctl` 与 `crontab` 构成核心驻留通道；`xattr` 用于无提权剥离隔离属性以绕过 Gatekeeper/公证；`mktemp`、`touch` 与 `kill`/`pkill`/`killall` 分别用于隐藏临时载荷、篡改时间戳及终止终端或安全监控进程。
  * **环境发现与外传类**：`sw_vers`、`sysctl`、`system_profiler`、`ioreg`、`csrutil`、`ps`、`whoami` 及 `dirname`/`basename` 组合实现主机指纹采集、SIP 检查与沙箱识别；`curl` 承担跨家族通用的二阶段拉取与静默外传。
* **端侧防御启示**：不同 macOS 威胁家族高度复用同一组系统内置二进制文件，围绕这些工具的异常父子进程链、非系统进程触发 `osascript` 弹窗、无合理来源的隔离属性清除以及非常规持久化注册建立行为基线，可覆盖广泛的跨家族攻击面。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [20 Common Tools & Techniques Used by macOS Threat Actors & Malware - SentinelOne Labs](https://www.sentinelone.com/labs/20-common-tools-techniques-used-by-macos-threat-actors-malware)
