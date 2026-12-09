# [事件] MITRE ATT&CK 输入捕获总览规范（T1056 v1.4，2025-10更新）：击键记录、GUI 假弹窗、Web 门户与凭据 API 钩子统一模型

* **攻击类型**：Collection（信息收集）/ Credential Access（凭据访问）——输入捕获（Input Capture，MITRE ATT&CK `T1056`，下辖 `T1056.001` Keylogging、`T1056.002` GUI Input Capture、`T1056.003` Web Portal Capture 与 `T1056.004` Credential API Hooking）
* **活跃时间与地区**：规范创建于 2017-05-31、最近更新于 2025-10-24（Version 1.4） · 全球跨平台（Linux、Network Devices、Windows、macOS） · 原规范收录 12 项在野恶意软件与攻击活动实施记录（未披露单一汇总发案数或涉案金额）
* **涉事软件与样本**：
  * **受滥用系统机制与界面载体**：登录页面/Web 门户、操作系统鉴权对话框与 GUI 窗体、PowerShell 更新认证弹窗、Windows `Winlogon` 与 `SetWindowsHookEx`/`GetAsyncKeyState` 接口、Linux `/dev/input/*` 与 `evdev` 设备节点、macOS `IOHIDSystem` 与 `Quartz Event Services`（涉及 TCC 隐私保护绕过或未授权访问）、Python `"pyWinhook"` 库及受损 SSH 客户端
  * **原文收录关联组织、战役与恶意家族（12 项）**：`APT39`（`G0087`）、`APT42`（`G1044`）、`Chaes`（`S0631`）、`FlawedAmmyy`（`S0381`）、`InvisibleFerret`（`S1245`）、`Kobalos`（`S0641`）、`Leviathan`（`C0049` Leviathan Australian Intrusions）、`Mafalda`（`S1060`）、`metaMain`（`S1059`）、`NPPSPY`（`S1131`）、`Storm-1811`（`G1046`）与 `Versa Director Zero Day Exploitation`（`C0039`）；无关联本地下载样本与具体文件哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：诱骗界面构造或透明拦截组件部署

* **行为序列与强迫交互**：
  1. **诱骗欺诈型路径（GUI 与 Web 门户捕获）**：攻击者借助高仿认证界面欺骗用户主动输入凭据（如 `T1056.002` GUI 输入捕获与 `T1056.003` Web 门户捕获）。例如 `APT42` 部署专门用于收割凭据的钓鱼网站；`Storm-1811` 将恶意 PowerShell 脚本伪装为合法更新项，弹窗诱导用户进行身份认证以允许执行。
  2. **无感透明型路径（击键记录与 API 挂钩）**：攻击者部署对用户透明的底层输入捕获组件（如 `T1056.001` 击键记录与 `T1056.004` 凭据 API 挂钩），包括注入自定义 API 挂钩模块（如 `Chaes`）、篡改核心登录认证链路（如 `NPPSPY` 注册恶意组件拦截 `Winlogon` RPC 流量）或替换/入侵远程访问客户端（如 `Kobalos` 使用受损 SSH 客户端）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（Storm-1811 实施记录）】**
> * 原文指出，`Storm-1811` 将恶意 PowerShell 脚本伪装为合法更新项目（masquerading as a legitimate update item），通过弹出认证提示框诱导用户输入个人凭据以完成“更新”授权并触发脚本执行。

#### 阶段 2：跨通道输入截获（击键、鼠标、表单与系统登录框）

* **行为序列与强迫交互**：
  1. **系统输入设备与事件监听**：在目标系统上调用底层输入服务或事件钩子捕获击键与鼠标轨迹——`InvisibleFerret` 利用 `"pyWinhook"` 收集鼠标与键盘事件；`APT39`、`FlawedAmmyy`、`Mafalda` 与 `metaMain` 采集或记录鼠标移动与鼠标事件；在 macOS 平台上，恶意程序通过绕过 TCC 或未授权访问 `IOHIDSystem` 及 `Quartz Event Services` 实施击键记录或屏幕监控（`AN0284`）。
  2. **系统登录框与门户表单捕获**：用户在正常操作过程中向伪造系统对话框、受损设备登录入口或仿冒 Web 门户提交凭据时输入被截获，例如 `Leviathan` 在入侵活动中捕获受害者提交的多因素认证（MFA）动态口令及远程访问会话技术凭证，`Versa Director Zero Day Exploitation` 拦截并收割受害者登录受损设备时输入的凭据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：明文凭据解析与远程访问信息结构化收割

* **行为序列与强迫交互**：
  1. 挂接在系统认证链条上的组件将敏感交互内容直接提取为可用明文凭据——例如 `NPPSPY` 将来自操作系统合法监听 DLL 的 `Winlogon` RPC 流量重定向至新注册的恶意项目，以明文形式记录全部登录凭据。
  2. `Kobalos` 借助受损 SSH 客户端同步采集目标在受控主机上发起 SSH 连接时的完整四元组要素（主机名、端口、用户名与密码）；Web 凭据钓鱼页面则通过 HTTP POST 请求将表单凭据外传至攻击者服务器（`AN0285`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：跨端检测策略与预防控制边界（`DET0102`）

* **行为序列与强迫交互**：
  1. **缓解局限性说明**：MITRE 明确指出，由于输入捕获高度依赖对操作系统既有正常功能的滥用，单靠预防性控制措施难以轻易根除该类攻击。
  2. **跨平台行为检测策略（`DET0102`）**：检测体系聚焦四类异常信号：异常进程调用 Windows 输入钩子 API 或轮询输入设备（`AN0282`）、缺乏 GUI 上下文的可疑进程访问 Linux `/dev/input/*` 或 `evdev`（`AN0283`）、macOS 上绕过 TCC 或未授权访问 `IOHIDSystem`/`Quartz Event Services`（`AN0284`），以及向仿冒登录门户的可疑 URL POST 凭据内容（`AN0285`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **跨平台输入捕获 API、设备节点与挂钩机制（MITRE `T1056` & `DET0102`）**：
  * **Windows API 钩子与 Winlogon RPC 重定向（`AN0282` / `NPPSPY` / `InvisibleFerret`）**：
    * 监测目标包括异常进程调用 `SetWindowsHookEx`、`GetAsyncKeyState` 或设备输入轮询，以及第三方库 `"pyWinhook"` 对鼠标与键盘事件的采集。
    * `NPPSPY` 通过将 `Winlogon` 进程的 RPC 流量从操作系统合法监听 DLL 重定向至新注册的恶意组件，实现登录凭据的明文记录。
  * **macOS 输入服务与 TCC 绕过面（`AN0284`）**：
    * 核心监测点为绕过 TCC（Transparency, Consent, and Control）或未经授权访问 `IOHIDSystem` 与 `Quartz Event Services` 以实现击键记录或屏幕监控的进程行为。
  * **Linux 输入设备直读与 Web 钓鱼外传（`AN0283` / `AN0285`）**：
    * 在缺乏图形界面上下文（lacking GUI context）的条件下，监测通过工具或脚本直接读取 `/dev/input/*` 或 `evdev` 输入设备节点的异常进程；针对 Web 门户捕获，则结合网络流量分析识别向仿冒登录页可疑 URL 发起的凭据 POST 传输。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Input Capture, Technique T1056 - Enterprise | MITRE ATT&CK](https://attack.mitre.org/techniques/T1056)
