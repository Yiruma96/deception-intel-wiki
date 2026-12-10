# [事件] macOS MonetaStealer伪装求职作品集触发钥匙串与WiFi密码框窃密（Iru）

* **攻击类型**：高危权限诱导 · 伪装求职作品集执行与 macOS 钥匙串/Wi-Fi 密码弹窗窃密（凭证访问 / 信息收集 / 数据外传）
* **活跃时间与地区**：2026-01-06（Iru 研究人员首次发现样本）· 2026-01-14（Iru 发布分析报告）· 面向全球 macOS 招聘方与从业者（样本内含俄语注释，疑似早期 AI 辅助开发）；报告发布时在 VirusTotal 保持 0 检出率，原文未披露受害规模与资金损失
* **涉事软件与样本**：恶意家族 `MonetaStealer`；伪装未签名 Mach-O 文件 `Portfolio_Review.exe`（及含失效 Windows 载荷的变体 `Portfolio_review.exe`），内嵌 PyInstaller 打包核心字节码 `portfolio_app.pyc`；外传基础设施 `api.telegram.org`（Telegram 机器人 `B746 Mac Collector` / `@b746_mac_collector_bot`）；原文披露 SHA-256 哈希：`4885adc9de7e91b74a3ac01187775459acf3e4e026ee2fa776b3419cf8dbaf00`（Mach-O `Portfolio_Review.exe`）、`1a5027adf99076470444c5ffdd83a4313ab1d21827700699d0ee6ab1337beb70`（Mach-O `Portfolio_Review.exe`）、`6f746388853178a3b4c2c91a6bd98438fb59e760caa273a8d6a4c03936498c39`（`Portfolio_app.pyc` Mach-O 版）、`a01e57611537699d85e9767023638dbd88a224075a866c17509dc17d7e5ddbde`（`Portfolio_app.pyc` Windows 变体）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：作品集社工伪装与 `.exe` 扩展名障眼法

* **行为序列与强迫交互**：
  1. 攻击者将未签名的 macOS Mach-O 可执行文件伪装命名为 `Portfolio_Review.exe`，借助「求职作品集评审」题材并利用 macOS 用户误以为 Windows `.exe` 文件在 Mac 上无害的认知盲区诱导下载与打开。
  2. 研究人员同时发现另一同源变体试图通过 Tkinter 界面展示假冒「Portfolio（作品集）」窗口以欺骗招聘人员，并计划延迟 3 分钟后再触发窃密模块（该变体因存在占位符与死代码未能运行）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术 / 伪装命名】**
> * 恶意样本以 `"Portfolio_Review.exe"`（“作品集评审”）命名，关联变体意图呈现名为 `"Portfolio"`（“作品集”）的伪造界面以误导招聘人员。

#### 阶段 2：载荷解压与目标平台校验

* **行为序列与强迫交互**：
  1. 用户运行该伪装二进制后，PyInstaller 封装层释放并执行核心 Python 字节码 `portfolio_app.pyc`（样本当前不含反分析或持久化机制）。
  2. 载荷首先校验当前运行环境是否为 macOS（`darwin`），确认匹配后启动多模块数据窃取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：高频触发原生钥匙串与 Wi-Fi 密码提示框

* **行为序列与强迫交互**：
  1. 窃密器调用系统原生钥匙串工具获取 Chrome 浏览器主密钥以解密本地凭据，并先枚举本机已保存的无线网络列表，再循环针对每个 Wi-Fi SSID 调用钥匙串查询密码。
  2. 上述针对 Chrome 主密钥与逐个 Wi-Fi SSID 的查询会持续触发 macOS 原生密码授权弹窗，形成显著的交互轰炸噪音；同时载荷还按金融与加密货币相关关键词筛查钥匙串条目。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 原文未披露弹窗逐字文本，仅指出载荷查询 Chrome 主密钥及循环遍历每个 Wi-Fi SSID 时均会触发 macOS 系统密码提示框（password prompt）。

#### 阶段 4：多源敏感数据搜集、打包与 Telegram 外传

* **行为序列与强迫交互**：
  1. 载荷通过复制临时 SQLite 数据库绕过文件锁，窃取 Chrome 密码、高价值金融/交易平台 Cookie 与浏览历史；随后扫描用户常用目录中的主流加密货币钱包（含 Chrome MetaMask 扩展）助记词与私钥、本地 `.ssh` 目录私钥、含财务关键词的文档片段，并调用系统工具抓取剪贴板前 5,000 个字符。
  2. 窃取内容暂存为桌面目录下的压缩包 `STOLEN{sessionID}.zip`，再向 `api.telegram.org` 发送简短的 POST 汇报消息（研究人员在分析中未观测到压缩包本体完成上传）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **封装逃逸与代码成熟度特征**：恶意逻辑被压缩封装于未签名 Mach-O 尾部的 PyInstaller CArchive 内，可规避仅检测表层 Mach-O 结构的静态查杀；反编译 `portfolio_app.pyc` 显示其未做混淆，残留俄语注释与运行打印输出，且部分模块存在逻辑缺陷（如财务文档模块仅统计命中数并截取前 500 字符），整体呈现早期 AI 辅助开发特征。
* **端侧高噪声行为与缓解要点**：样本以平台判定（`darwin`）为入口，集中调用原生钥匙串、网络配置与剪贴板工具，循环触发密码弹窗极易暴露异常；防御侧可重点限制未公证且使用欺骗性扩展名的 Mach-O 执行，并对非系统进程高频访问钥匙串及外联 Telegram API 的行为链实施阻断。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Iru (2026-01-14) — Analyzing the MonetaStealer macOS Threat](https://www.iru.com/blog/monetastealer-threat)
* 本地真实样本总库归档（SHA-256 `1a5027adf99076470444c5ffdd83a4313ab1d21827700699d0ee6ab1337beb70`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/Unknown_1a5027adf99076470444c5ffdd83a4313ab1d21827700699d0ee6ab1337beb70.zip`
* 本地真实样本总库归档（SHA-256 `4885adc9de7e91b74a3ac01187775459acf3e4e026ee2fa776b3419cf8dbaf00`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/Unknown_4885adc9de7e91b74a3ac01187775459acf3e4e026ee2fa776b3419cf8dbaf00.zip`
