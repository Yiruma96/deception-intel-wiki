# [事件] SOC Prime macOS Mirage Apple Silicon 样本AppleScript密码钓鱼与TCC监控规则

* **攻击类型**：macOS 信息窃取木马 · AppleScript 伪造系统口令弹窗钓鱼与原生工具链窃密持久化
* **活跃时间与地区**：2026 年 10 月 14 日披露（SOC Prime 援引 VirusTotal macOS Mirage 动态分析报告） · 全球 Apple Silicon（ARM64）架构 macOS 26 终端（原文未披露感染规模与涉案金额）
* **涉事软件与样本**：恶意样本标识 `unix51436504`；滥用 macOS 原生组件（AppleScript、`dscl` 目录认证工具、`curl`、`ditto`）；涉及持久化位置 `/Library/LaunchDaemons` 与用户级 `LaunchAgents`；暂存路径 `/tmp/` 及用户主目录；窃取目标包括钥匙串数据库（Keychain）、`TCC.db`、Safari 数据、Apple Notes、浏览器凭据与 SSH 密钥（原文未披露包名、签名、C2 与明文哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：初始执行与多阶段脚本加载

* **行为序列与强迫交互**：
  1. 样本 `unix51436504` 在开启系统完整性保护（SIP）的 Apple Silicon（ARM64）macOS 26 终端上启动执行，并利用多阶段载荷模式展开后续活动。
  2. 恶意逻辑在 `/tmp/` 或用户主目录下产生临时文件，并依托系统自带命令行工具进行后续脚本拉取与调度。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：伪造系统密码弹窗与本地口令验真

* **行为序列与强迫交互**：
  1. 样本通过 AppleScript 弹出仿冒 macOS 系统界面的欺骗性密码提示框，诱导受害者输入本地登录口令。
  2. 获取用户输入后，借助 macOS 本地目录服务认证机制（`dscl` 认证校验模式）验证口令真伪，以确保后续钥匙串与系统级操作能够成功执行。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 样本通过 AppleScript 构造高仿 macOS 系统对话框，以安全更新或继续操作为由要求用户输入 macOS 登录密码（原文报告正文中未附实样原始截图，仅在检测验证示例中给出了仿系统安全更新口令提示的模拟文案）。

#### 阶段 3：LaunchDaemons 持久化与高敏数据探测

* **行为序列与强迫交互**：
  1. 样本在 `/Library/LaunchDaemons` 或用户级 `LaunchAgents` 中建立持久化启动项，确保恶意载荷跨重启存活。
  2. 探测并访问系统敏感数据库与用户隐私存储位置，重点覆盖钥匙串数据库（Keychain）、隐私授权库 `TCC.db`、Safari 浏览器数据、Apple Notes 备忘录与 SSH 密钥。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：原生工具归档打包与数据外传

* **行为序列与强迫交互**：
  1. 调用 macOS 原生归档工具 `ditto` 在临时目录中将采集到的钥匙串凭据、浏览器数据、笔记与密钥文件打包压缩。
  2. 通过原生网络传输工具（如 `curl`）将窃取的凭据与压缩归档外传至远端攻击者基础设施。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **核心战术归类**：围绕凭据获取（Credential Access）、持久化驻留（Persistence）与敏感信息收集外传（Collection / Exfiltration）展开，全程依赖原生系统工具（LOLBins）以规避对第三方恶意二进制的传统检测。
* **AppleScript 特征标识**：报告在检测逻辑说明中指出，实样 AppleScript 密码捕获流程中存在特征变量拼写 `passwen`，成为关联识别该类伪造对话框脚本的关键静态/行为线索。
* **SIP 环境下绕过思路**：样本不依赖内核漏洞突破 SIP，而是通过社会工程诱导获取用户明文口令并辅以本地校验，结合 `LaunchDaemons`/`LaunchAgents` 与 `ditto`/`curl` 完成用户态全链路窃密。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [SOC Prime — macOS Mirage: Dynamic Analysis and Sigma Detections for Apple Silicon](https://socprime.com/active-threats/macos-mirage-dynamic-analysis-and-sigma-detections-for-apple-silicon)
