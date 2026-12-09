# [事件] Red Canary MacSync curl管道osascript无落盘窃取钥匙串与Chrome会话链

* **攻击类型**：高危权限诱导 / macOS 粘贴执行（Paste-and-Run / ClickFix）与无落盘信息窃取
* **活跃时间与地区**：2025 年年中首次以 `Mac.c Stealer` 名称曝光，后更名为 `MacSync Stealer`；2025 年 11 月首次进入 Red Canary 月度十大威胁榜单（位列第 6），2025 年 12 月 18 日披露 · 全球 macOS 终端用户
* **涉事软件与样本**：恶意家族 `MacSync Stealer`（原名 `Mac.c Stealer`）；仿冒钓鱼客户端包括 `Ledger Live` 与 `Trezor Suite`；报告披露示例外联域名 `folkwakes[.]com`；核心依赖 macOS 系统内置工具 `curl`、`osascript` 及 `cat`。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：Paste-and-Run（ClickFix）社会工程诱骗

* **行为序列与强迫交互**：
  1. 攻击者借助粘贴执行（Paste-and-Run / ClickFix）社会工程手法，诱骗 macOS 受害者将远程拉取命令复制到终端执行，借用户主动交互绕过传统下载隔离告警。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：伪造请求头拉取与内存管道无落盘执行

* **行为序列与强迫交互**：
  1. 终端发起网络请求时将 User-Agent 伪装为 `Mac OS X 10_15_7`，先后连接远端恶意域名拉取后续脚本载荷。
  2. 与常规落盘脚本的窃密器不同，MacSync 将远端返回的 AppleScript 内容通过标准输出管道直接送入系统内置解释器 `osascript` 运行，脚本不落盘，借此规避基于磁盘文件和常规命令行模式的检测。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：原生工具凭据采集与硬件钱包应用替换钓鱼

* **行为序列与强迫交互**：
  1. 内存态运行的 AppleScript 调用系统原生命令工具（如 `cat`）读取并汇总受影响用户的 macOS 钥匙串（Keychain）、Chrome 浏览器会话 Cookie、登录凭据、支付卡数据及加密货币钱包信息。
  2. 针对加密货币硬件钱包用户，MacSync 进一步将恶意仿冒版本的 `Ledger Live` 与 `Trezor Suite` 应用写入磁盘，诱导受害者在伪造界面中主动输入凭据。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 落盘的仿冒 `Ledger Live` 与 `Trezor Suite` 客户端向受害者弹出交互输入提示，诱导其提交钱包相关凭据。

#### 阶段 4：HTTP 流量隐蔽外传

* **行为序列与强迫交互**：
  1. 采集完成的钥匙串内容、活跃浏览器会话 Cookie 及仿冒钱包收集的凭据统一通过常规 HTTP 网页流量外传至攻击者控制的服务器，可用于后续账号接管与资产盗转。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **纯内存管道无落盘架构**：通过将网络拉取流直接管道化对接 `osascript` 解释执行，避免在本地磁盘留下脚本载荷文件并绕过基于隔离标记的常规执行校验。
* **请求头伪装与原生工具链复用（LOLBins）**：外联阶段刻意伪造常见 macOS 版本的 User-Agent 字符串以混入常规流量，数据采集阶段仅依托系统自带的 `cat` 与 `osascript` 完成钥匙串与浏览器数据读取，降低行为异常度。
* **双轨窃密结合客户端替换钓鱼**：在后台静默窃取浏览器与系统凭据的同时，通过投递恶意改写版桌面钱包客户端（`Ledger Live`、`Trezor Suite`）补齐无法直接从磁盘静态提取的高敏感交互凭据。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Red Canary — Intelligence Insights: December 2025 (MacSync Stealer curl | osascript Pipeline)](https://redcanary.com/blog/threat-intelligence/intelligence-insights-december-2025)
