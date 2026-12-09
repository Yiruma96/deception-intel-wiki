# [事件] SOC Prime披露macOS ClickFix投放Meow与持久化RAT（2026-06）：临时重签绕过Gatekeeper与accountsd驻留窃密链

* **攻击类型**：macOS ClickFix 社会工程诱导 · 终端复制粘贴无文件执行、AppleScript 信息窃密、桌面钱包注入与持久化 RAT
* **活跃时间与地区**：2026 年 5 月 31 日 Netskope Threat Labs 捕获更新版本，2026 年 6 月 24 日 SOC Prime 披露 · 俄语系威胁行为体运营，采用键盘布局地理围栏（geofencing）主动规避俄语受害者，面向全球其余地区 macOS 用户 · 共关联 25 个共享同一注册商联系信息的短命诱饵域名（原文未披露具体感染量与损失金额）
* **涉事软件与样本**：恶意载荷为 AppleScript 信息窃密木马 `Meow (DEBUG)` 及配套持久化远程访问木马（RAT）；已知短命诱饵域名示例 `filesapphirecanvas.sbs`、`filemintcastle.sbs`（仿冒 macOS 工具或 GitHub 仓库）；暂存目录模式 `/tmp/shub_`；仿冒系统持久化项 `com.apple.accountsd`；目标应用覆盖 Chrome、Safari、Firefox、即时通讯会话及 MetaMask、Exodus、Ledger 等加密货币钱包（原文未披露明文哈希与完整 C2 列表）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：短命诱饵站点引流与 ClickFix 终端粘贴诱导

* **行为序列与强迫交互**：
  1. 攻击者批量启用 25 个短命诱饵域名（如 `filesapphirecanvas.sbs`、`filemintcastle.sbs`），伪装成常用 macOS 实用工具下载页或 GitHub 代码仓库吸引受害者访问。
  2. 网页采用 ClickFix 社会工程手法，诱导受害者从页面复制恶意命令并自行粘贴至 macOS 终端（Terminal）中执行，从而绕开传统浏览器下载安全提示与文件落地查杀。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 伪装为 macOS 实用工具或 GitHub 仓库的恶意站点通过 ClickFix 交互页面，诱导受害者复制站点提供的命令并粘贴到 macOS 终端中运行（原文未披露逐字网页文案）。

#### 阶段 2：无文件内存加载、地理围栏校验与 Gatekeeper 绕过

* **行为序列与强迫交互**：
  1. 受害者在终端运行混淆命令后，经压缩与编码封装的一阶段加载器直接在内存中展开，避免产生常规落盘载荷痕迹。
  2. 加载器首先检测 macOS 系统键盘布局执行地理围栏（geofencing）判断，若命中俄语环境则中止执行，以规避俄语区受害者。
  3. 通过校验后，加载器从远端拉取二阶段 AppleScript 并反射式载入内存执行，激活常驻内存的 `Meow (DEBUG)` 载荷；针对被篡改或释放的二进制应用包，采用临时重签名（ad-hoc re-signing）技术绕过 macOS Gatekeeper 拦截。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：伪造系统偏好设置口令钓鱼与钥匙串解锁

* **行为序列与强迫交互**：
  1. 内存中的 `Meow` 载荷向受害者弹出高仿 macOS「系统偏好设置（System Preferences）」的欺骗性图形对话框，诱导用户输入系统登录密码。
  2. 木马结合本地目录服务校验机制确认口令有效性，随后利用窃得的登录密码解锁 macOS 钥匙串（Keychain），提取 Safe Storage 加密密钥。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 载荷弹出伪装成 macOS 系统偏好设置（System Preferences）的提示框，要求用户输入本机登录密码（原文未披露逐字弹窗文案）。

#### 阶段 4：全量窃密、桌面钱包包体注入与 `accountsd` 持久化远控

* **行为序列与强迫交互**：
  1. 扫描 Chrome、Safari 与 Firefox 浏览器数据，窃取本地凭据、网页会话 Cookie 及即时通讯会话数据，并在 `/tmp/shub_` 临时路径下暂存打包。
  2. 针对加密货币资产，同时窃取 MetaMask 浏览器扩展数据及 Exodus、Ledger 等桌面端钱包；更进一步对本地桌面加密钱包应用包实施侵入式代码注入并执行临时重签，以长期劫持用户钱包操作。
  3. 写入仿冒苹果系统账户守护进程命名的持久化配置 `com.apple.accountsd`（LaunchAgent/LaunchDaemon），并建立 60 秒周期的心跳回连通道（结合动态解析），支持远控端持续下发并执行任意代码。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **核心战术归类**：围绕诱骗用户执行（Execution）、伪造界面凭据窃取（Credential Access）与仿冒系统服务持久化（Persistence）三大阶段，完成从一次性信息窃密向持久化 RAT 的能力升级。
* **无文件反射执行与地理过滤**：一阶段利用压缩编码结构在终端内存中直接启动二阶段 AppleScript，降低磁盘取证可见性；借助键盘布局检测实施区域互斥过滤。
* **应用包篡改与临时重签名对抗**：针对桌面加密货币钱包实施应用包级代码注入，并借助临时重签名（ad-hoc re-signing）规避 Gatekeeper 签名校验；因此应急处置时仅清除 `com.apple.accountsd` 持久化项不足以根除风险，受影响的桌面钱包应用需从可信源彻底重装。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [macOS ClickFix Lures Deploy an AppleScript Stealer and Persistent RAT - SOC Prime](https://socprime.com/active-threats/macos-clickfix-lures-deploy-an-applescript-stealer-and-persistent-rat)
