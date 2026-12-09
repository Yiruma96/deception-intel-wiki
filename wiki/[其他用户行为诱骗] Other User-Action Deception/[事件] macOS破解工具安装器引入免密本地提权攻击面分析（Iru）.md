# [事件] macOS破解工具安装器引入免密本地提权攻击面分析（Iru）

* **攻击类型**：高危权限诱导 / 权限提升（盗版软件破解工具部署无鉴权特权辅助服务，引入任意本地进程免密提权攻击面）
* **活跃时间与地区**：2026 年 1 月 28 日由 Iru 安全研究团队（Nick Zolotko 等）公开披露 · 全球范围（通过 GitHub 发行仓库分发的闭源 macOS 破解工具）
* **涉事软件与样本**：闭源 macOS 破解工具 `AutoHackGUI`（分发仓库 `github.com/marlkiller/AutoHackGUI-Releases`，宣称支持破解 IDA Pro、CleanMyMac、Surge 等付费软件）；内嵌仅采用 Ad-hoc 签名的 root 级 LaunchDaemon 辅助组件 `io.github.marlkiller.AutoHackGUIHelper`（注册同名 Mach/XPC 服务）；报告另以 iOS 越狱默认 SSH 口令及 Windows 游戏外挂内核驱动作为历史对照。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以免费破解商业软件为诱饵吸引下载

* **行为序列与强迫交互**：
  1. 破解工具作者在 GitHub 等渠道分发 `AutoHackGUI` 闭源工具，宣称可免费破解多款昂贵的 macOS 付费软件（包括 IDA Pro、CleanMyMac 与 Surge）。
  2. 用户为绕过正版软件付费门槛而主动下载运行此类非官方破解工具，不仅面临捆绑窃密木马或勒索软件的直接威胁，即便工具本身仅执行破解功能，也会在系统中引入高危漏洞。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * `AutoHackGUI` 发行页宣称可破解多款 macOS 付费商业软件（包括 IDA Pro、CleanMyMac 与 Surge），以此吸引用户下载并授予系统级运行权限。

#### 阶段 2：部署常驻 root 级特权辅助服务

* **行为序列与强迫交互**：
  1. 由于修补目标商业应用需要以 `root` 身份执行命令，`AutoHackGUI` 在安装阶段向系统注册并部署了名为 `io.github.marlkiller.AutoHackGUIHelper` 的 LaunchDaemon 守护进程。
  2. 该特权辅助进程以 `root` 权限运行，并通过 Mach 服务接口向本地暴露跨进程通信（XPC）调用能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：XPC 服务缺乏调用方校验导致免密本地提权

* **行为序列与强迫交互**：
  1. 逆向审计发现，该特权辅助服务的 XPC 接口直接暴露了通用命令执行能力，且在连接受理阶段未对客户端身份或代码签名实施任何校验。
  2. 终端上任意低权限本地进程或后续入侵的恶意软件均可直接连接该 Mach 服务并借其以 `root` 权限执行任意系统命令，无需密码认证或用户交互即可完成本地提权。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **高危 XPC 协议设计缺陷**：对闭源 Mach-O 辅助程序进行类信息与二进制逆向可见，其 `AutoHackGUIHelperProtocol` 协议直接对外提供连通性测试（`testConnectionWithReply:`）及任意命令执行（`executeCommand:withReply:`）方法，形成无边界的 root 命令代执行入口。
* **缺失签名信任链引发的鉴权失效**：在 XPC 连接校验回调（`listener:shouldAcceptNewConnection:`）中未实施有效的客户端代码签名校验；根源在于破解工具只能采用无正式证书的 Ad-hoc 签名（使用正式证书会迅速被 Apple 吊销），导致开发者难以建立严格的跨进程调用白名单。报告同时指出，该模式与历史上 iOS 越狱工具开启默认 root 口令的 SSH 服务、Windows 游戏外挂安装任意内核内存读写驱动在本质上一致，均通过非正规高权限组件大幅扩大终端攻击面。
* **端侧防御缓解方向**：在终端治理层面严格禁止运行未公证或仅具 Ad-hoc 签名的盗版破解工具；持续审计系统 LaunchDaemon 与特权辅助服务清单，重点识别并清除对外暴露通用命令执行接口且缺乏严格代码签名校验的 XPC 服务。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Iru (2026-01-28) — The Dangers of Cracking Tools on macOS](https://www.iru.com/blog/dangers-of-cracking-tools)
