# [事件] Mystic Stealer借高仿网盘与破解软件下载页展示解压密码诱导手动解压运行案

* **攻击类型**：黑帽 SEO 投毒与双层加密压缩包诱导手动执行（高仿网盘下载页 + 密码图片绕过静态检测 + 浏览器/钱包窃密木马加载）
* **活跃时间与地区**：2023年9–10月（`Mystic Stealer` 调试构建与新通信协议观测期）至 2024年4月（关联黑帽 SEO 投毒分析披露） · 全球范围（针对破解软件、游戏、旅游与通用搜索用户及加密货币交易者） · Zscaler 披露逾百个托管于 `weebly.com` 的欺诈站点及多套浏览器/钱包窃密配置
* **涉事软件与样本**：
  * **恶意家族与加载链**：`Mystic Stealer`（C++ 信息窃密木马，含调试版本源码路径用户名 `will`）、伪装 GPG 安装包（`setup.exe` + 恶意侧载 DLL `libgcrypt-20.dll`）与伪装 Google Drive 的恶意 Chrome 扩展
  * **高仿下载与托管平台**：依托合法建站平台 `Weebly`（如 `goodclassic.weebly.com`、`cafed0wnload.weebly.com` 等百余个子域名）呈现高仿 `MediaFire` 下载页面
  * **涉案域名与 C2 基础设施**：`aprel88[.]com`、`t9z[.]lol`、`good2-led[.]com`、`1blob[.]monster`、`dark-confusion[.]com`（经由比特币地址 `bc1qnxwt7sr3rqatd6efjyym3nsgxhslyzeqndhjpn` 查询 `blockchain.info` 返回 Base58 字符串解析获得）
  * **样本 MD5 哈希**：`26B980E5A79883830EBE9E588867F9A7`、`E0B000BD86ACE23AB5D94FC44480D8B3`、`2ECE1BB679CB143D84BBA1F114288101`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：黑帽 SEO 投毒与来源引用检测分流

* **行为序列与强迫交互**：
  1. 攻击者利用 `Weebly` 等合法建站与博客平台批量搭建覆盖破解软件、游戏、食谱与旅游等主题的欺诈站点，通过黑帽 SEO 操纵使其跃升至搜索引擎结果前列。
  2. 受害者搜索破解或免费软件并点击搜索结果后，页面加载的混淆 JavaScript 会检查 HTTP 引用来源（Referer）：仅当来源为 Google、Bing、DuckDuckGo、Yahoo 或 AOL 等搜索引擎时才触发跳转；若安全研究人员直接输入 URL 访问则拒绝跳转，以此规避自动化分析。
* **真实诱骗原话 / 界面文案**：

> **【页面信任背书标签】**
> * `"Powered by Weebly"`（利用合法建站平台的品牌标识增强欺诈页面可信度）

#### 阶段 2：高仿 MediaFire 网盘落地与双层密码压缩包诱导解压

* **行为序列与强迫交互**：
  1. 通过来源检测后，页面呈现托管在 `weebly.com` 域名下、视觉界面高度仿冒知名网盘 `MediaFire` 的下载页（仅域名非官方 `mediafire.com`），诱使受害者下载伪装软件压缩包。
  2. 压缩包采用“双层嵌套”设计：解压第一层 ZIP 后，内部包含一个受密码保护的二级 ZIP 压缩包以及一张展示解压密码的图片文件。
  3. 攻击者借此诱导受害者人工读取图片中的密码并手动输入解压，从而绕过邮件网关及终端安全软件对加密归档的静态查杀。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 欺诈站点模拟合法 `MediaFire` 软件下载界面，并在第一层压缩包内附带图片展示二级压缩包的解压密码，引导受害者手动输入密码完成解压。

#### 阶段 3：端内解压执行、DLL 侧载与伪装浏览器扩展驻留

* **行为序列与强迫交互**：
  1. 受害者手动输入密码解压后双击运行 `setup.exe`，安装程序在正常部署合法 GNU Privacy Guard（GPG）套件的同时，向同级目录释放恶意动态库 `libgcrypt-20.dll` 实现 DLL 侧载执行。
  2. 恶意加载链进一步在挂起的 `explorer.exe` 进程中注入载荷，并通过隐藏窗口模式的 PowerShell 拉取多层混淆脚本（经 `aprel88[.]com`、`good2-led[.]com` 等下载），将伪装成 Google Drive 扩展的文件写入 `C:\Users\{username}\AppData\Local\Default\`，并篡改桌面 Chrome 快捷方式附加 `--load-extension` 参数强制加载。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 落地载荷在系统端伪装为合法 GNU Privacy Guard 安装组件及 Google Drive 浏览器扩展程序，降低用户对后台异常进程的警觉。

#### 阶段 4：C2 协同窃密、加密货币邮箱篡改与二阶段载荷投递

* **行为序列与强迫交互**：
  1. 恶意扩展通过 `blockchain.info` 地址查询与 Base58 解码定位 C2 域名 `dark-confusion[.]com`，窃取系统指纹、Cookie、凭据、浏览历史及扩展权限，并利用 `gmail.js` 与 `main.js` 监控主流加密货币交易所（OKX、Binance、Bybit 等）往来邮件，将提现确认邮件内容篡改为看似普通登录通知（`checkWithdrawalLetter`）并提取 6 位验证码（`getCode`）。
  2. 在 Zscaler 针对 `Mystic Stealer` 的专题剖析中，该窃密木马采用 Base64 编码的 HTTP POST 协议（`/loghub/master`）完成设备注册（`hwid` 与 `build` 字段换取 64 字节会话 `token` 及任务标志位），随后按 C2 下发清单窃取 Chromium/Gecko 浏览器数据库（按需拉取 `sqlite3.dll` 解析）、扩展钱包插件及桌面钱包文件（如 Exodus、Bitcoin Core、Electrum 等），上传屏幕截图 `Screenshot.jpeg` 与 `SystemInformation.txt`，并支持通过 `loader` 指令下发并执行多组 Base64 编码的二阶段恶意可执行程序。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 浏览器注入脚本在监控到加密货币交易所提现邮件时，将邮件外观篡改为登录提醒邮件以掩盖资金异动并窃取六位动态验证码。

---

### 真实样本静态逆向与代码对抗特征

* **抗分析与免杀交付架构**：落地链结合搜索来源（Referer）校验脚本、双层密码保护 ZIP 归档、合法软件 DLL 侧载（`libgcrypt-20.dll`）、进程镂空（Process Hollowing 注入 `explorer.exe`）以及多层字符替换与 Base64/XOR 混淆脚本实现全链路规避。
* **隐蔽 C2 寻址与窃密扩展机制**：通过区块链公开交易地址元数据承载 Base58 编码的 C2 域名，避开传统硬编码域名封堵；在浏览器层面借助 `--load-extension` 快捷方式持久化恶意扩展，实现凭证收集与邮件 DOM 级劫持。
* **Mystic Stealer 协议演进与开发线索**：新版 `Mystic Stealer` 由早期的 RC4 加密自定义二进制 TCP 协议简化为基于 Base64 封装的 HTTP POST 通信架构，以 `token` 与配置标志位按需驱动目标清单拉取与二阶段载荷加载；2023 年秋部分调试版本残留未混淆明文及含开发者用户名 `will` 的绝对源码路径。
* **端侧防御建议**：对下载来源非官方域名的加密压缩包及解压后立即释放可执行文件/DLL 的行为实施动态阻断；审计桌面快捷方式是否被异常追加 `--load-extension` 启动参数，并对异常注入系统进程（如 `explorer.exe`）及调用隐藏 PowerShell 的行为实施终端防护拦截。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Black Hat SEO Leveraged to Distribute Malware | ThreatLabz - Zscaler](https://www.zscaler.com/jp/blogs/security-research/black-hat-seo-leveraged-distribute-malware)
  * [Mystic Stealer Revisited | ThreatLabz - Zscaler](https://www.zscaler.com/blogs/security-research/mystic-stealer-revisited)
