# [事件] Raccoon Stealer v2 搜索广告加密压缩包破解软件窃密链

* **攻击类型**：恶意广告与加密压缩包诱导执行 / 信息窃取木马（Infostealer，主要涉及初始访问、凭据窃取与数据外传）
* **活跃时间与地区**：2024–2025 年（作者被捕及 C2 基础设施遭查封后活跃度大幅衰减；Recorded Future 2025 年报显示其 C2 规模排名由第 6 位降至第 8 位，并预计于 2026 年退出主流） · 全球 Windows 终端（2025 年全球窃密木马受害者集中于美国 22% 及巴西、印度、墨西哥、德国，五国合计约占 66%）
* **涉事软件与样本**：恶意家族 `Raccoon Stealer v2`（亦称 `RECORDSTEALER`、`RecordBreaker`，C 语言编写）；伪装载体为破解软件安装程序 `setup.exe` 及加密压缩包（命名模式如 `filename_password.zip`、`Latest_Filez_Free_Passw0rdz_4321.rar`）；示例 C2 节点 `2.58.56.247`；按需下载的合法第三方运行库（如 `sqlite3.dll`、`nss3.dll` 等）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：搜索广告引流与破解软件伪装

* **行为序列与强迫交互**：
  1. 攻击者通过搜索引擎恶意广告（Malvertising）及破解软件下载主题页面触达寻求免费软件的用户，将恶意载荷伪装为热门软件安装资源。
  2. 为规避基于常规文件名的静态拦截，攻击者在压缩包文件名中直接嵌入经字符替换混淆的解压密码提示（如 `Latest_Filez_Free_Passw0rdz_4321.rar`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体广告或落地页话术。

#### 阶段 2：加密压缩包手动解压绕过查杀

* **行为序列与强迫交互**：
  1. 下载页向受害者投递受密码保护的 `.zip`、`.rar` 或 `.7z` 压缩包，使边界网关与本地杀软无法在落地前静态扫描包内可执行载荷。
  2. 受害者依据文件名或页面提示手动输入密码解压，释放伪装为合法安装程序的 `setup.exe` 并双击运行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：隐蔽上线与第三方运行库动态补齐

* **行为序列与强迫交互**：
  1. 伪装程序启动后向硬编码解密所得的 C2 地址发起 HTTP POST 上线通信，回传主机标识（`machineGUID`）、用户名及配置 ID。
  2. 根据 C2 返回的指令配置，木马自动拉取 `sqlite3.dll`、`nss3.dll`、`mozglue.dll` 等合法第三方动态链接库并落盘至低可见度用户目录（`LocalLow`），为后续读取浏览器加密数据库做好准备。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：多源凭据、加密钱包与本地敏感文件收割

* **行为序列与强迫交互**：
  1. 木马调用上述合法运行库扫描 Chrome 与 Firefox 配置文件，批量提取已保存密码、会话 Cookie、表单自动填充及信用卡信息。
  2. 同步检索主机上的桌面加密钱包（如 Exodus、Atomic、Electrum、Ledger Live 等）与浏览器钱包扩展（如 MetaMask、TronLink、Ronin 等）配置数据，并采集系统软硬件信息、桌面截图、Telegram/Signal/Discord 应用数据及桌面/文档目录中的近期文件。
  3. 所窃信息经 HTTP POST 外传至 C2 服务器，且配置支持按需下发并执行后续恶意载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **加密配置与模块化指令驱动**：样本以 C 语言实现，硬编码 C2 地址与内部数据库读取语句均经 RC4 加密保护；上线通信携带特征化且定期轮换的异常 `User-Agent` 标识（初期版本含 `"record"`），并依据 C2 返回的前缀型配置动态决定运行库拉取、钱包检索、截屏、文件抓取与二阶段加载范围。
* **滥用合法动态库与低可见度暂存**：木马本体保持精简，运行时按需从 C2 下载合法 SQLite 与 Mozilla NSS 运行库至 `AppData\LocalLow` 目录完成浏览器凭据与 Cookie 解析，借此压缩恶意本体特征面。
* **家族生态共性与防御启示**：Google SecOps 指出其“混淆密码压缩包投递 + 合法运行库落盘 + 浏览器/钱包定向外传”架构在 Vidar、StealC、LummaC2 等活跃窃密家族中高度复用；防御重点应聚焦对可疑加密压缩包解压后执行、非常规用户目录写入并加载运行库以及非浏览器进程访问凭据库的拦截。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Google SecOps Community: Finding Malware — Unveiling RECORDSTEALER (Raccoon v2)](https://security.googlecloudcommunity.com/community-blog-42/finding-malware-unveiling-recordstealer-with-google-security-operations-3901)
  * [Recorded Future: 2025 Year in Review — Malicious Infrastructure Report (PDF)](https://assets.recordedfuture.com/insikt-report-pdfs/2026/cta-2026-0319.pdf)
