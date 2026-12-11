# [事件] PureLand入侵知名元宇宙员工邮箱群发假链游PKG安装器触发钥匙串弹窗窃取钱包与Zoom加密库案

* **攻击类型**：高危权限诱导 · 伪装链游安装包诱导系统钥匙串授权与端侧凭据窃密
* **活跃时间与地区**：2023 年 3 月首次由安全研究者 `@Iamdeadlyz` 披露（2023 年 7 月起更名为 `Pearl Land Metaverse` 并关联衍生 `Realst` 假链游系列活动） · 全球 Web3 用户与企业办公终端 · 公开报告未披露具体感染规模与涉案金额。
* **涉事软件与样本**：伪装项目为假冒“边玩边赚（Play to Earn, P2E）”链游 `PureLand`（后更名为 `Pearl Land Metaverse`），借知名元宇宙平台 `The Sandbox`（`@TheSandboxGame`）被入侵员工账号对外传播；钓鱼落地页 `thepureland.io/metaverse/`（亦见托管于 Dropbox 的分发样本）；macOS 载荷载体为 `.pkg` 安装包，在 `/Applications/` 目录释放伪装安装器 `Installer.app`；恶意家族为 macOS 端 `PureLand`（同次诱骗在 Windows 端配合分发 `RedLineStealer`）；核心外联服务器 `193.168.141.107:8888`；代表性样本 SHA-256 为 `845ef90acc34abfce89e3e630265f23c03581918d30256c9e3c3d65250464933`（VirusTotal / SentinelOne 收录）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借被控元宇宙员工账号群发邮件与私信引流

* **行为序列与强迫交互**：
  1. 攻击者先行入侵元宇宙游戏平台 `The Sandbox` 一名员工的真实账号，利用企业可信身份对外群发钓鱼邮件；同时通过私信（Direct Messages）直接定向触达目标用户。
  2. 受害者点击邮件或私信中的推广链接，跳转至高仿元宇宙链游官网 `thepureland.io/metaverse/`，页面将其包装为与 `The Sandbox` 关联的新兴 P2E 链游项目。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 冒用 `The Sandbox` 在职员工邮箱与社交私信，向目标用户推介名为 `PureLand` 的新元宇宙“边玩边赚（Play to Earn）”游戏项目，并引导访问 `thepureland.io/metaverse/` 参与体验。

#### 阶段 2：诱导下载并运行假链游 PKG 安装包

* **行为序列与强迫交互**：
  1. 钓鱼站点根据终端环境分发伪装成游戏客户端的恶意安装包（macOS 端为 `.pkg` 安装包，部分分发变体托管于 Dropbox）。
  2. 受害者在 macOS 端双击运行 `.pkg` 安装器后，安装流程将其伪装的 P2E 游戏安装程序 `Installer.app` 释放至 `/Applications/` 目录并启动执行。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 将恶意 `.pkg` 安装包及释放出的 `Installer.app` 伪装为合法 P2E 链游安装向导，诱导 macOS 用户完成下载并运行。

#### 阶段 3：弹出密码框并触发 Chrome 钥匙串访问确认

* **行为序列与强迫交互**：
  1. `Installer.app` 启动后向用户呈现密码输入提示框以获取登录口令，并借助系统接口尝试解锁登录钥匙串。
  2. 当木马进一步尝试读取 Chrome 浏览器安全存储凭据时，触发 macOS 原生钥匙串访问授权弹窗，借用户对“游戏安装/初始化”的心理预期诱导点击放行。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 进程在安装运行过程中弹出系统风格对话框索取用户登录密码，并在访问 Chrome 登录凭据时触发 macOS 钥匙串授权提示，诱导受害者输入口令或点击允许。

#### 阶段 4：无持久化批量搜刮钱包、浏览器凭据与 Zoom 加密库

* **行为序列与强迫交互**：
  1. 获取凭据与权限后，木马不部署开机自启持久化机制，直接一次性枚举系统硬件信息、桌面与文档目录下的文本文件。
  2. 批量窃取 Chrome 的登录数据（`Login Data`）、会话 Cookie 与多款加密货币浏览器扩展目录，以及 `Atomic`、`Exodus`、`Electrum` 等本地钱包数据。
  3. 同步定向搜索并打包企业办公软件 Zoom 的本地加密数据库（`~/Library/Application Support/zoom.us/data/zoomus.enc.db`），连同窃取的登录密码一并回传至攻击者服务器（`193.168.141.107:8888`），随后清理本地临时文件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **核心架构与窃密机制**：`PureLand` 属于无持久化的 macOS 信息窃密器，通过 `.pkg` 载体将 Mach-O 主程序以泛化名称 `Installer.app` 落地至 `/Applications/`。其关键对抗逻辑在于绕开纯离线破解难题——先通过前台弹窗骗取用户登录口令，再调用 `SecKeychainUnlock` 等原生钥匙串接口与浏览器凭据检索模块（如 `getChromeSSPass`）读取敏感凭据，并结合明文口令增强对 Zoom 本地加密数据库等企业应用数据的离线解密能力。
* **行为特征与防御重点**：静态分析与行为层面可归类为“凭据访问”与“本地数据收集”两大高危战术。端侧防护应重点监控由 `.pkg` 释放至 `/Applications/` 的未公证/泛化命名应用调用钥匙串解锁接口、检索 Chrome 安全存储及跨目录遍历加密货币钱包与 `zoomus.enc.db` 的异常行为链，并在终端侧对非预期钥匙串访问弹窗提供进程来源核验。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [The Mac Malware of 2023: PureLand P2E Game PKG Installer & Keychain Prompt - Objective-See](https://objective-see.org/blog/blog_0x77.html)
  * [7 Kinds of Data Malware Steals from macOS Users: PureLand Targeting Zoom & Keychains - SentinelOne](https://www.sentinelone.com/blog/session-cookies-keychains-ssh-keys-and-more-7-kinds-of-data-malware-steals-from-macos-users)
