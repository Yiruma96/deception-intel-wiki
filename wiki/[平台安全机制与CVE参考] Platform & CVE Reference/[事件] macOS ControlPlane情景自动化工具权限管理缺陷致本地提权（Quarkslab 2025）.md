# [事件] macOS ControlPlane情景自动化工具权限管理缺陷致本地提权（Quarkslab 2025）

* **攻击类型**：高危权限边界失效 · 停止维护（EOL）特权辅助工具缺失运行时加固 + IPC 命令注入致免密本地提权（LPE）
* **活跃时间与地区**：Quarkslab 于 2025 年 7 月 15 日公开披露（作者 Mathieu Farrell）· 影响所有仍安装已停止维护开源自动化工具 **ControlPlane 1.6.7** 的 macOS 终端（项目已不再维护，官方无后续安全补丁）
* **涉事软件与样本**：受影响安装包 `ControlPlane-1.6.7.dmg`；主程序 `/Applications/ControlPlane.app/Contents/MacOS/ControlPlane`（Bundle ID `com.dustinrue.ControlPlane`，64 位 x86_64 Mach-O，签名主体 `Developer ID Application: Dustin Rue`，Team ID `YV4RHGCYFA`，未启用 Hardened Runtime，`flags=0x0(none)`）；特权辅助工具 `com.dustinrue.CPHelperTool`（`/Library/PrivilegedHelperTools/com.dustinrue.CPHelperTool`、LaunchDaemon 配置 `/Library/LaunchDaemons/com.dustinrue.CPHelperTool.plist`、Unix 域套接字 `/var/run/com.dustinrue.CPHelperTool.socket`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：前置部署与一次性高权授权（特权辅助工具安装）

* **行为序列与强迫交互**：
  1. 用户从 GitHub 发布页下载并安装 `ControlPlane-1.6.7.dmg`，将应用拖入 `Applications` 目录。
  2. 首次启动时，应用先弹出默认情景已创建的信息提示，随即触发 macOS 系统授权弹窗，要求用户输入管理员密码以通过 `SMJobBless()` 安装高权限后台服务 `com.dustinrue.CPHelperTool`。
  3. 授权完成后，该特权辅助工具写入 `/Library/PrivilegedHelperTools/` 并交由 `launchd` 以 `root` 身份按需运行，后续调用不再弹出密码提示框。
* **真实诱骗原话 / 界面文案**：原文未披露针对终端用户的社会工程诱骗话术（本案系利用用户已合法安装并授权的停止维护特权工具实现免密本地提权）。

#### 阶段 2：客户端信任边界突破（未启用 Hardened Runtime 引发动态库注入）

* **行为序列与强迫交互**：
  1. `com.dustinrue.CPHelperTool` 通过 `Info.plist` 中的 `SMAuthorizedClients` 校验调用方代码签名与 Team ID（`YV4RHGCYFA`），仅允许同开发者签名的主程序 `com.dustinrue.ControlPlane` 通过授权机制与其通信。
  2. 然而 `ControlPlane.app` 构建时未开启 Apple Hardened Runtime（`CodeDirectory` 标志为 `flags=0x0(none)`），缺乏动态库注入防护。
  3. 本机低权限攻击进程借此向主程序进程空间注入自定义动态库，在无需伪造签名或弹窗的情况下合法继承受信任客户端的身份与 IPC 通信上下文。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：特权 IPC 劫持与命令注入提权（零密码弹窗获取 root）

* **行为序列与强迫交互**：
  1. 注入进 `ControlPlane.app` 的代码无需从零实现底层通信协议，而是直接挂钩主程序内部既有的辅助工具调用路径（如 `ToggleRemoteLoginAction` 类的动作执行方法），复用客户端合法的 `AuthorizationRef` 与 `BetterAuthorizationSample` 通信链路。
  2. 劫持后的请求改向辅助工具发送 `InstallTool` 指令（对应权限项 `com.dustinrue.ControlPlane.InstallTool`），并在 `srcPath` 参数中构造特殊输入。
  3. 以 `root` 运行的辅助工具处理器 `DoInstallTool()` 在校验待安装工具签名时，将外部传入路径直接拼接进系统命令字符串并交给 Shell 执行，最终导致低权限本地进程在不触发任何管理员密码交互的情况下以 `root` 权限执行任意操作。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **特权边界失效的两大架构根因**：
  1. **客户端代码完整性缺失**：虽然辅助工具依赖 `SMJobBless()` 与 `SMAuthorizedClients` 实施签名白名单访问控制，但受信任客户端未启用 Hardened Runtime 与 Library Validation，导致进程内运行时注入可直接绕过调用方身份认证边界。
  2. **高权服务不安全调用外部 Shell**：`Source/CPHelperTool/CPHelperTool.c` 中的 `DoInstallTool()` 未调用原生 Security Framework API（如 `SecStaticCodeCheckValidity`）校验目标二进制，而是将可控文件路径字符串格式化拼接至 `codesign` 命令行字符串并经由 `system()` 执行，形成典型命令注入面。
* **端侧防御与治理要点**：由于 ControlPlane 1.6.7 已停止维护（EOL），企业与个人 macOS 终端应直接卸载主程序并清理 `/Library/PrivilegedHelperTools/com.dustinrue.CPHelperTool` 及 `/Library/LaunchDaemons/com.dustinrue.CPHelperTool.plist`；在开发与审计层面，凡使用 `SMJobBless` 或 `SMAppService` 通信的客户端均须强制开启 Hardened Runtime 与库验证，特权守护进程应严禁向 Shell 传递未校验参数。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Quarkslab — ControlPlane 1.6.7 Local Privilege Escalation Vulnerability on macOS](https://blog.quarkslab.com/controlplane_lpe_macos.html)
