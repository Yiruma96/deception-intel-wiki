# [APT] 乌克兰政务水坑关联后门ChillyHell借四年未吊销Apple公证签名零告警穿透Gatekeeper并三路驻留爆破本机账户密码案

* **攻击类型**：APT 跨平台定向渗透与系统信任机制滥用（借助持有真实 Apple 开发者签名及官方 Notarization 公证的模块化 macOS C++ 后门，无告警绕过 Gatekeeper 拦截，落地后以伪系统名 `com.apple.qtop` 建立三路持久化、篡改时间戳并本地暴力破解账户口令）
* **活跃时间与地区**：2021 年完成 Apple 官方签名公证并公开托管于 Dropbox（2022 年关联乌克兰政务车险水坑攻击 `UNC4487`；2023 年 Mandiant 内部报告首次披露家族名 `ChillyHell`；2025 年 5 月 2 日 `applet.app` 样本现身 VirusTotal 且零杀软报毒；2025 年 9 月 8–10 日 Jamf Threat Labs 与 Dark Reading 公开披露，Apple 接报后吊销了关联开发者证书的公证） · 乌克兰（针对乌克兰政府公务人员）及跨国政企目标 · 共披露 3 个核心 macOS 样本（其中 2 个在长达约四年内保持合法公证有效，VirusTotal 初始零检出）
* **涉事软件与样本**：
  * **恶意家族与关联威胁组织**：`ChillyHell`（Intel 架构模块化 C++ 后门），最初由 Mandiant 在追踪 2022 年攻击乌克兰官员的威胁组织 `UNC4487` 时，通过比对与 `MATANBUCHUS` 恶意软件相同的签名证书而发现
  * **伪装载体、哈希与 Apple 开发者 TeamID / 公证状态**：
    1. `eDrawMaxBeta2023.app/Contents/macOS/eDrawMaxBeta2023`（SHA-1：`c52e03b9a9625023a255f051f179143c4c5e5636`，`TEAMID: F645668Q3H`，**已通过 Apple 公证**；内置直接编译进二进制的 SSH 服务端）
    2. `chrome_render.app/Contents/MacOS/chrome_render`（SHA-1：`87dcb891aa324dcb0f4f406deebb1098b8838b96`，`TEAMID: R868N47FV5`，未公证）
    3. `applet.app/Contents/MacOS/applet`（SHA-1：`6a144aa70128ddb6be28b39f0c1c3c57d3bf2438`，`TEAMID: R868N47FV5`，**2021 年已通过 Apple 公证且至 2025 年 9 月前一直有效**；自 2021 年起公开托管于 Dropbox 链接 `https://dropbox[.]com/s/2fncbp2rv134z6y/applet.zip`）
  * **驻留伪装标识与落盘路径**：
    * 用户态 LaunchAgent：`~/Library/LaunchAgents/com.apple.qtop.plist`（落盘主程序 `~/Library/com.apple.qtop/qtop`）
    * 系统态 LaunchDaemon：`/Library/LaunchDaemons/com.apple.qtop.plist`（落盘主程序 `/usr/local/bin/qtop`）
    * Shell 配置文件注入：`.zshrc`、`.bash_profile`、`.profile`
    * 载荷加载临时路径：`/tmp/kworker`；口令爆破工具与命中文件：`./kerberos`、`good.txt`
  * **硬编码 C2 基础设施**：IP `93[.]88.75.252` 与 `148[.]72.172.53`，搭配端口 `53`、`80`、`1001`、`8080`（分别对应 DNS TXT 隧道传输类型 `1` 与 HTTP 传输类型 `2`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：政务必用网站水坑渗透与云盘合法包体诱饵分发

* **行为序列与强迫交互**：
  1. Mandiant 2023 年报告记录了 2022 年针对乌克兰官员的攻击行动：威胁组织 `UNC4487` 攻陷了一个乌克兰政府雇员公务出行必须使用的汽车保险网站，作为水坑分发 `MATANBUCHUS` 恶意软件并在黑产渠道高价出售受损系统权限。
  2. 研究人员在检索与 `MATANBUCHUS` 签名证书匹配的关联样本时，发现了面向 macOS 平台的 `ChillyHell` 家族样本，包括伪装为办公绘图软件测试版的 `eDrawMaxBeta2023.app` 与伪装为 Chrome 渲染组件的 `chrome_render.app`。
  3. 2025 年 5 月 2 日，又一变体 `applet.app`（伪装为 macOS 原生 AppleScript 小程序包，实则完全剥离了合法小程序 `Contents/Resources/Scripts/` 下的编译脚本）现身 VirusTotal，且经核实其打包压缩包 `applet.zip` 自 2021 年起便持续公开托管在 Dropbox 公共分享链接上等待目标下载执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：借四年未吊销 Apple 官方公证零告警穿透 Gatekeeper 并弹出诱饵网页

* **行为序列与强迫交互**：
  1. 当 Mac 受害者下载并双击运行 `eDrawMaxBeta2023.app` 或 `applet.app` 时，由于样本早在 2021 年便使用真实 Apple Developer ID（如 `F645668Q3H`、`R868N47FV5`）签名并**成功通过 Apple 官方公证（Notarization）审查**，且在长达四年的时间内未被安全厂商检出、证书公证亦未遭吊销，macOS 系统级安全机制 Gatekeeper 全程将其视同完全合法的常规软件予以静默放行，不触发任何“无法验证开发者”或拦截告警弹窗。
  2. 在用户手动启动恶意程序后，后门调用 `OS::ForkyDaemon()` 采用传统 Unix 双重分叉（double-fork）方式脱离父进程并重定向标准输入输出至 `/dev/null` 完成后台守护化。
  3. 与此同时，程序会在系统默认浏览器中自动打开一个诱饵正常网页 `https://google.com`，用以转移受害者注意力、降低程序“启动后毫无反应”带来的怀疑。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（仅记录了启动后自动拉起诱饵地址 `https://google.com` 以降低用户疑心）。

#### 阶段 3：主机环境画像、三路持久化部署与罕见时间戳篡改对抗取证

* **行为序列与强迫交互**：
  1. **系统与账户画像**：启动后先运行 `OS::StartupLogic()`，通过 `Utils::GetUsers()` 查询本地目录服务（以 plist 格式获取系统全部用户记录），读取 `$HOME`、`$PATH`、`$SHELL` 环境变量；随后调用 `proc_listpids()` 枚举全部活动 PID 配合 `Utils::ParsePSCommand` 采集各进程 `uid`、`pid` 与命令行参数，并结合 `whoami`、`_getuid()` 及 `Utils::FindUserByUID()` 确认当前执行权限上下文。
  2. **按权限分级实施三路持久化**：
     * **普通用户态（LaunchAgent）**：通过 `StartupInstall::Install()` 写入 `~/Library/LaunchAgents/com.apple.qtop.plist`（设置 `RunAtLoad` 为 `true`），并将主二进制落盘至 `~/Library/com.apple.qtop/qtop` 实现登录自启；
     * **提权系统态（LaunchDaemon）**：若以高权限运行，则调用 `StartupInstall::ReplaceInstallWithElevatedRights()` 写入 `/Library/LaunchDaemons/com.apple.qtop.plist`，并将主体拷贝至 `/usr/local/bin/qtop` 实现系统开机 Root 级驻留；
     * **终端会话兜底注入（Shell Profile）**：调用 `StartupInstall::GetRcFilePath()`、`StartupInstall::InstallToShell()` 及 `StartupInstall::InsertLineToShellRCIfNotExist()`，向用户 `.zshrc`、`.bash_profile` 或 `.profile` 追加启动命令（仅在不存在时写入），确保每次新建终端会话均触发后门。
  3. **文件时间戳回拨（Timestomping）**：写入目录、plist 配置与二进制文件后，木马调用 `_utime()` 直接回拨创建与修改时间；若系统调用权限受限，则回退执行 Shell 命令 `touch -c -a -t`（修改访问时间）与 `touch -c -m -t`（修改变更时间），将历史时间参数写入文件元数据以混淆蓝队取证时间线（在 APFS 文件系统下虽会意外回拨出生时间，但 `change` 时间戳仍会暴露操作瞬间）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：DNS/HTTP 双通道回连 C2 并本地暴力破解本机账户口令

* **行为序列与强迫交互**：
  1. **网络可达性探测与双协议 C2 轮询**：`TransportInit()` 调用 `WaitForNetworkReachability()` 借助 Apple System Configuration 框架向 `8.8.8.8` 探测 `SCNetworkReachabilityFlags == 0x2`（间隔 60–120 秒休眠重试），在线后由 `GateServersInit()` 载入 `93[.]88.75.252` 与 `148[.]72.172.53` 的多端口网关清单；`mainCycle()` 每轮随机休眠 60–120 秒，通过 `tasks::getTasks()` 构造包含系统标识 `3`、分组标签 `shadmins`、无连字符小写硬件 UUID、字面量 `0` 与版本号 `114` 的前缀发起 DNS TXT 查询（或 HTTP 请求），识别响应中的 `"[+] Ok"` 与 `TASK:` 标记并解码 Base64 任务载荷，通过 `Utils::pidExists()` 去重后交由 `tasks::execTask()` 分发给 4 类模块。
  2. **四类远控模块协同收割**：
     * `Type 0 - ModuleBackconnectShell`：连接指定 C2 IP 与端口，利用 `forkpty()` 创建伪终端交互式反向 Shell；
     * `Type 1 - ModuleUpdater`：从 C2 下载新版本后门替换自身并调用 `ModuleUpdater::restartProcess()` 重启；
     * `Type 2 - ModuleLoader`：从 C2 拉取附加载荷写入 `/tmp/kworker` 并通过 `startProcess()` 执行，成功启动后等待 5 秒即删除磁盘文件；
     * `Type 4 - ModuleSUBF`（本机账户密码爆破）：调用 `getUsernames()` 解析 `/etc/passwd` 提取系统所有本地用户名；随后调用 `downloadModule()` 从 C2 拉取名为 `./kerberos` 的爆破工具，并调用 `downloadWordlist()` 下载密码字典；接着遍历用户名调用 `tryUser()` 替换配置模板中的 `{USERNAME}` 与 `{WORDLIST_PATH}`，在派生子进程中运行 `./kerberos` 对本地账户实施暴力破解，命中口令写入 `good.txt` 并由 `getFound()` 回收结果，破解完成后校验 PID 并发送 `SIGTERM` 清理进程。
* **真实诱骗原话 / 界面文案**：

> **【后门反向 Shell 连接横幅】**
> * `"\r\n---===Welcome to Paradise!===---\r\n"`（直译：欢迎来到天堂！）

---

### 真实样本静态逆向与代码对抗特征

* **伪装 AppleScript 小程序的打包异常**：
  * 合法 macOS 小程序在 `Contents/MacOS/applet` 之外必须在 `Contents/Resources/Scripts/` 目录下包含编译后的 AppleScript 脚本；而 `ChillyHell` 的 `applet.app` 完全省略了任何脚本文件，证实其应用包结构与文件名纯属伪装；另一早期样本 `eDrawMaxBeta2023.app` 则直接将完整 SSH 服务端编译进主二进制。
* **模块化架构与 C2 协议细节**：
  * 全家桶任务模块均继承自统一基类 `AbstractModule` 并重写 `Execute()` 接口；
  * `Query()` 会记录上次返回 `"[+] Ok"` 的「稳定」网关（stable gate）优先通信，若全部网关均失效才重置列表重新轮询；
  * `QueryGate()` 按传输类型字面量分发：`1` 调用 `QueryTXTRecords()` 通过 DNS TXT 记录拉取编码指令，`2` 调用 `QueryHTTP()` 通过 HTTP(S) 获取指令。
* **时间戳对抗与 Apple 公证盲区教训**：
  * 截至 2025 年 9 月 Jamf Threat Labs 主动通报前，2021 年签发的 `ChillyHell` 开发者证书公证状态持续有效长达四年且 VirusTotal 检出率为 0；通报后 Apple 已协同吊销相关恶意开发者证书公证。此案证明经过 Apple 官方 Notarization 公证的应用同样可能是长潜伏 APT 后门载体。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ChillyHell: A Deep Dive into a Notarized Modular macOS Backdoor Targeting Officials - Jamf Threat Labs](https://www.jamf.com/blog/chillyhell-a-modular-macos-backdoor)
  * [Dormant Notarized macOS Backdoor ChillyHell Resurfaces with Three Persistence Modes & Password Brute-Forcing - Dark Reading](https://www.darkreading.com/endpoint-security/dormant-macos-backdoor-chillyhell-resurfaces)
