# [事件] macOS CCleaner首装诱导完全磁盘访问与特权Helper遭IPC提权（Quarkslab 2025）

* **攻击类型**：高危权限首装诱导与特权辅助工具未鉴权 IPC 本地提权
* **活跃时间与地区**：2025-03-25 Quarkslab 研究员 Mathieu Farrell 公开披露 · 面向全球使用旧版 macOS CCleaner 的终端用户（原文未披露在野受害规模）
* **涉事软件与样本**：Piriform `CCleaner` for macOS（Bundle ID `com.piriform.ccleaner`，受影响版本 `<= v1.18.30`，v2 及以上新版已重构 IPC 机制）；核心框架 `/Applications/CCleaner.app/Contents/Frameworks/CCleanerLib.framework/CCleanerLib`；特权辅助工具 `com.piriform.ccleaner.CCleanerAgent`（`/Library/PrivilegedHelperTools/com.piriform.ccleaner.CCleanerAgent`）；守护配置 `/Library/LaunchDaemons/com.piriform.ccleaner.CCleanerAgent.plist`；本地 Unix 套接字 `/var/run/com.piriform.ccleaner.CCleanerAgent.socket`；涉及高危权限为完全磁盘访问（Full Disk Access，绕过 TCC）与 Root 特权助手

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：首次启动诱导授予完全磁盘访问与特权助手

* **行为序列与强迫交互**：
  1. 用户安装旧版系统清理工具 `CCleaner`（`<= v1.18.30`）并首次启动运行扫描清理功能。
  2. 应用在启动初期即请求两项最高敏感权限：一是用于绕过 macOS 透明同意与控制（TCC）保护、读写全盘文件的完全磁盘访问权限（FDA）；二是要求用户输入管理员密码安装常驻系统的 Root 特权辅助工具（`CCleanerAgent`）。
* **真实诱骗原话 / 界面文案**：

> **【应用首装特权助手系统授权弹窗界面文案（法语系统实拍）】**
> * `"CCleaner tente d'installer un nouvel utilitaire."`（CCleaner 正在尝试安装新的辅助工具。）
> * `"Saisissez votre mot de passe pour autoriser cette opération."`（请输入您的密码以授权此操作。）
> * 交互按钮：`"Installer un utilitaire"`（安装辅助工具）/ `"Annuler"`（取消）

![阶段 1 实景（报告原图）：CCleaner Free 1.18.30 首次运行期间弹出 macOS 特权辅助工具授权密码框](../assets/report_screenshots/p1_perm/blog-quarkslab-com-85c9539981_a69dc30d.png)

#### 阶段 2：部署全局可写 Unix 域套接字守护进程

* **行为序列与强迫交互**：
  1. 用户输入管理员密码批准后，系统安装 `LaunchDaemon` 服务 `com.piriform.ccleaner.CCleanerAgent`，按需以 Root 权限拉起特权辅助二进制文件。
  2. 该服务在 `/var/run/com.piriform.ccleaner.CCleanerAgent.socket` 创建流式 Unix 域套接字，且权限位配置为全局可读可写（`0666`），允许本机任意低权限用户进程连接通信。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：未鉴权 IPC 通道遭本地低权限进程接管

* **行为序列与强迫交互**：
  1. 本地任意低权限进程无需管理员密码弹窗或签名校验，即可直接连接该 Unix 域套接字并发送符合自定义帧头/帧尾封装格式的 JSON 指令消息。
  2. 特权服务端 `SocketListener::parseMessage:` 在未核验调用方身份与来源的情况下解析消息，依据其中的动作编号与命令字段路由至内部高危处理函数。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：免密复用 Root 权限执行任意系统命令

* **行为序列与强迫交互**：
  1. 当解析到对应任务执行分支时，服务端直接将消息中的程序路径与参数传递给 `SocketListener::runTask:arguments:`，经由 `NSTask` 以 Root 权限执行任意命令。
  2. 除直接命令执行外，服务端亦暴露了库文件及工具路径安装类接口，可被本地非特权进程滥用以获得系统最高控制权并访问受保护文件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Bundle 与守护进程权限暴露**：`Info.plist` 通过 `SMPrivilegedExecutables` 声明 `com.piriform.ccleaner.CCleanerAgent`；对应的 `LaunchDaemon` 配置开启 `ServiceIPC` 与 `OnDemand`，将 `SockPathMode` 设为 `438`（八进制 `0666`），导致任何本地用户均可向 Root 守护套接字写入数据。
* **明文自定义 IPC 协议与未保留鉴权**：逆向 `CCleanerLib.framework` 中的 `CCleanerAgent::sendMessageToRunningAgent:` 与特权二进制中的 `SocketListener::parseMessage:` 可见，双方仅采用固定起止标记包裹的 JSON 结构传递动作字段（`AgentAction`、`Command`、`CommandArgumentsString`），全程缺乏对客户端进程签名或身份的校验。
* **高危执行接口集中**：特权助手保留符号信息，内部包含 `SocketListener::runTask:arguments:`（直接调用 `NSTask` 执行外部程序）以及 `installCCleanerLibFromPath:`、`installCCleanerToolFromPath:` 等高权文件/组件写入接口。
* **修复状态**：CCleaner v2 及后续版本已彻底重构进程架构与 IPC 通信机制，不再受此旧版缺陷影响。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Quarkslab — CCleaner <= v1.18.30 Local Privilege Escalation Vulnerability on macOS (FDA + Privileged Helper IPC)](https://blog.quarkslab.com/ccleaner_lpe_macos.html)
