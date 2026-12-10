# [事件] Netskope披露macOS ClickFix无关闭按钮假密码弹窗（2026-04）：Directory Services实时校验挟持UI与200扩展收割链

* **攻击类型**：跨平台 ClickFix 社会工程投递与 macOS 信息窃密（涵盖初始访问、凭据窃取与信息采集三类高阶战术：UA 分流假验证页诱导 Terminal 执行 + 无关闭按钮 AppleScript 假系统密码弹窗配合本地实时口令校验挟持界面 + 钥匙串与多浏览器/钱包收割）
* **活跃时间与地区**：2026 年 4 月 20 日由 Netskope Threat Labs 披露（延续 2024 年末兴起的 ClickFix 手法及 2026 年 4 月 6 日披露的同源 Windows 模块化 RAT 行动） · 全球桌面端 macOS 与 Windows 用户（脚本过滤忽略移动端访客；原文未披露具体感染数量或涉案金额）
* **涉事软件与样本**：
  * **恶意家族与检出名称**：基于 `AppleScript` 的 macOS 信息窃密器（Netskope 检出名：`Trojan.Generic.39744155`、`Script.Trojan.Heuristic`、`Gen.Detect.By.NSCloudSandbox.tr`）；同系列 Windows 载荷为基于 NodeJS 的模块化 RAT
  * **C2 与本地暂存特征**：C2 地址 `http://172.94.9.250`；活动构建标识 `e12285f507c847b986233991b86b22e3`；本地暂存路径 `/tmp/xdivcmp/`（IoC 归档于 Netskope Threat Labs GitHub 仓库，原文正文未直接刊载样本 SHA-256 哈希）
  * **目标应用与扩展资产**：`macOS Keychain`（`login.keychain-db`）；12 款 Chromium 内核浏览器（Chrome、Brave、Edge、Vivaldi、Opera、OperaGX、Chrome Beta、Chrome Canary、Chromium、Chrome Dev、Arc、CocCoc）与 2 款 Firefox 内核浏览器（Firefox、Waterfox）；内置超 200 个目标扩展 ID（包括 MetaMask、Phantom、Coinbase Wallet、Trust Wallet 等加密钱包，LastPass、1Password、Dashlane、Bitwarden 等密码管理器，Authy、Google Authenticator 扩展等双因素工具及 VPN/SSO 扩展）；16 款独立桌面加密钱包（Exodus、Atomic、Electrum、Coinomi、Guarda、Ledger Live、Trezor Suite、Bitcoin Core、Litecoin Core、Dash Core、Dogecoin Core、Monero、Wasabi、Sparrow、Electron Cash、Electrum-LTC）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：跨平台 User-Agent 筛选与假验证码诱骗分流

* **行为序列与强迫交互**：
  1. 访客进入恶意落地页后，客户端 JavaScript 首先检查 `User-Agent` 并直接忽略移动端设备，仅将桌面端用户导流至伪装成人机验证或浏览器更新的恶意页面。
  2. 诱饵页面执行第二层系统判定：若 `User-Agent` 包含 macOS 特征则展示面向 Terminal 的 `AppleScript` 加载指令，否则默认下发 Windows 窃密与远控载荷。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 落地页将恶意单行命令包装为解决技术故障的“浏览器更新”（"browser update"）或“人机验证”（"CAPTCHA verification"）方案，诱导用户手动复制并粘贴到 macOS Terminal 或 Windows 运行框中执行。

#### 阶段 2：终端静默拉取载荷与无感知后台驻留初始化

* **行为序列与强迫交互**：
  1. 受害者在 macOS Terminal 粘贴运行命令后，终端从 C2 服务器静默下载恶意脚本并以脱离终端生命周期的后台方式启动，即便关闭终端窗口亦持续执行且不输出任何报错或提示。
  2. 脚本随即采集当前系统用户名、创建 `/tmp/xdivcmp/` 暂存目录，并配置硬编码 C2 与活动追踪标识（macOS Tahoe 26.4 与 Sequoia 已针对此类场景新增终端粘贴安全警告）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：无关闭按钮假密码框与 Directory Services 实时口令校验挟持 UI

* **行为序列与强迫交互**：
  1. 初始化完成后，恶意脚本从本地系统资源直接加载正版 macOS 系统锁图标，构造极具迷惑性的仿冒系统密码输入对话框。
  2. 该对话框刻意移除关闭按钮且仅保留单个交互按钮，并被嵌套在结合 150 秒超时的死循环中，变相挟持用户桌面 UI 直至交出凭据。
  3. 用户提交口令后，脚本实时调用 macOS Directory Services 进行本地身份校验；一旦口令错误则立即重弹对话框，模拟系统原生认证重试体验直到获取真实登录密码。
* **真实诱骗原话 / 界面文案**：原文未披露该仿冒对话框内展示的逐字提示文字。

#### 阶段 4：钥匙串解锁、活体会话 Cookie 与钱包全量外传

* **行为序列与强迫交互**：
  1. 取得明文登录密码后，窃密器即可直接解除 `login.keychain-db` 主密钥封装并收割保存密码、Wi-Fi 凭据与加密密钥。
  2. 随后批量扫描 14 款桌面浏览器配置库、200 余款扩展的本地存储目录及 16 款独立加密钱包，重点提取活跃会话 Cookie（可绕过多因素认证劫持企业与个人账户）、表单密码与钱包私钥/助记词。
  3. 采集结果由 macOS 原生 `ditto` 命令压缩为 ZIP 归档并通过 HTTP POST 回传 C2，上传完成后删除本地暂存目录及归档文件以清理痕迹。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **UI 欺骗与本地口令验真闭环**：样本通过 AppleScript 加载本地合法系统图标消除视觉破绽，配合无关闭按钮、150 秒循环超时与 Directory Services 实时校验机制，克服传统假弹窗易被用户取消或填假密码绕过的缺陷。
* **静态配置与凭证解包逻辑**：脚本内嵌 C2 地址 `http://172.94.9.250`、变体标识 `e12285f507c847b986233991b86b22e3` 与暂存目录 `/tmp/xdivcmp/`；在获取系统密码后直接对 `Keychains/login.keychain-db` 进行拷贝解锁，并以原生 `ditto` 打包和自清理策略降低端侧文件驻留暴露面。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [macOS ClickFix Campaign: AppleScript Stealers and New Terminal Protections - Netskope](https://www.netskope.com/jp/blog/macos-clickfix-campaign-applescript-stealers-new-terminal-protections)
