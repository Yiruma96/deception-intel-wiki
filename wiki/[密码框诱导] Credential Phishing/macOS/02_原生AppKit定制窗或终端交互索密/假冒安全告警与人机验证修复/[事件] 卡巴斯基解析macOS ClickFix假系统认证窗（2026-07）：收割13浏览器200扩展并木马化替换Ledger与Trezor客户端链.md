# [事件] 卡巴斯基解析macOS ClickFix假系统认证窗（2026-07）：收割13浏览器200扩展并木马化替换Ledger与Trezor客户端链

* **攻击类型**：社会工程终端命令诱导（ClickFix）；macOS 信息窃取木马与伪造系统认证弹窗
* **活跃时间与地区**：2026 年 7 月 27 日（卡巴斯基官方博客深度解析） · 全球范围（面向 macOS 桌面及加密资产用户；卡巴斯基实测对应终端命令在 macOS Tahoe 26.5.2 粘贴时未触发系统风险警告）
* **涉事软件与样本**：恶意载荷为 `Atomic macOS Stealer (AMOS)` 信息窃取木马（经远端恶意 `.dmg` 磁盘镜像投递）；收割范围涵盖 8 款 Chromium 内核浏览器（Chrome、Edge、Brave、Opera、Arc、Vivaldi、CocCoc、Yandex）、5 款 Firefox 内核浏览器（LibreWolf、SeaMonkey、Tor Browser、Waterfox、Zen Browser）、200+ 款加密货币浏览器扩展、11 款桌面钱包（Exodus、Electrum、Atomic Wallet、Wasabi Wallet、Bitcoin Core、Litecoin Core、DashCore、Guarda、Binance Wallet、Dogecoin Wallet、Tonkeeper）、Telegram/Discord、Safari/Apple Notes/Apple Keychain 及本地文档；原地掉包正版 `Ledger Wallet` 与 `Trezor Suite` 客户端；原文未披露具体钓鱼域名、签名证书/TeamID 或样本哈希。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假人机验证 / 浏览器报错页诱导终端粘贴（ClickFix）

* **行为序列与强迫交互**：
  1. 受害者访问被入侵或伪造的网站，页面并不呈现预期内容，而是弹出伪造的人机验证（CAPTCHA）、浏览器更新提示或页面显示故障警告。
  2. 利用用户习惯于按技术排错指引操作的心理，页面引导 macOS 受害者点击复制网页提供的文本指令，手动打开系统 Terminal（终端）粘贴并按回车执行。
  3. 由于操作完全由用户自行发起，受害者往往将系统安全提示误视为正常验证流程的一部分；卡巴斯基亦验证该 macOS 变体命令在 macOS Tahoe 26.5.2 中粘贴至终端时未触发内置安全拦截警告。
* **真实诱骗原话 / 界面文案**：

> **【经典 ClickFix 假 Google Chrome 网页报错弹窗文案（报告示例图）】**
> * `"Something went wrong while displaying this webpage. There was an error during the latest update of browser version, causing some web pages to malfunction. Follow these instructions to resolve the issue: 1. Click the 'Copy fix' button below..."`（显示此网页时出错。最新浏览器版本更新过程中发生错误，导致部分网页无法正常工作。请按照以下说明解决此问题：1. 点击下方“Copy fix（复制修复）”按钮……）
>
> **【原文转述话术（macOS ClickFix 场景）】**
> * 网页以完成人机身份验证（proof-of-humanity check / CAPTCHA）为由，提示 macOS 用户复制指定文本并打开 Terminal 粘贴运行。

![阶段 1 实景（报告原图）：卡巴斯基报告展示的经典 ClickFix 仿冒浏览器报错及步骤诱导弹窗界面](../../../../assets/report_screenshots/p1_perm/www-kaspersky-com-3b8d3de74c_570ec7b9.png)

#### 阶段 2：静默下载隐藏挂载恶意 DMG 并启动 AMOS 载荷

* **行为序列与强迫交互**：
  1. 终端指令执行后，静默从攻击者远端服务器拉取恶意 macOS 磁盘镜像（`.dmg`），以随机文件名保存至系统临时目录。
  2. 脚本以隐藏模式挂载该磁盘镜像，使其既不在 Finder 中显示也不生成桌面磁盘图标，进而自动检索其中的应用程序或安装包并直接拉起运行。
  3. 落地载荷为 `Atomic macOS Stealer (AMOS)`，启动后立即派生子进程脱离终端会话并关闭终端窗口以消除视觉异常。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：伪造 macOS 系统认证弹窗诱骗输入管理员密码

* **行为序列与强迫交互**：
  1. 为获取更高系统访问权限并解锁受系统保护的凭据库，`AMOS` 向桌面弹出高度仿真的伪造 macOS 系统认证对话框。
  2. 受害者误以为系正常系统授权提示而主动键入本机登录/管理员密码；木马在本地校验口令有效性后即进入全量数据窃取阶段。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * `AMOS` 窃密木马弹出高仿 macOS 原生系统认证/系统偏好设置密码窗口，诱导用户主动输入本机账户密码以完成授权。

#### 阶段 4：全量数据打包外传与正版硬件钱包客户端原地掉包

* **行为序列与强迫交互**：
  1. 完成鉴权后，`AMOS` 批量提取 13 款 Chromium/Firefox 内核浏览器的 Cookie、已保存账号密码、自动填充数据、银行卡信息及配置文件，并同步扫描 200+ 款加密货币浏览器扩展与 11 款桌面加密钱包数据。
  2. 同时窃取 Telegram 与 Discord 桌面端数据、Safari Cookie、Apple Notes 备忘录、Apple Keychain 钥匙串密码，以及本机存储的 PDF、TXT 与 RTF 文档。
  3. 所有收割内容经本地打包压缩为 ZIP 归档后上传至攻击者控制服务器。
  4. 除建立驻留机制外，木马还将受害者设备中的正版 `Ledger Wallet` 与 `Trezor Suite` 硬件钱包桌面客户端原地替换为恶意仿冒版本，以在后续使用中持续实施资产窃取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（报告原图）：卡巴斯基报告绘制的 Atomic macOS Stealer（AMOS）感染后完整执行链路图，展示假系统认证窗校验、跨浏览器/钥匙串/钱包数据收割与硬件钱包客户端替换](../../../../assets/report_screenshots/p1_perm/www-kaspersky-com-3b8d3de74c_68fa4709.png)

---

### 真实样本静态逆向与代码对抗特征

* **隐蔽镜像投递与防感知挂载**：ClickFix 终端投递链采用临时目录随机落盘、非可视化静默挂载镜像及自动定位执行包体的组合设计，在不暴露常规挂载图标的前提下绕过用户直觉判断，且在部分新版 macOS 终端粘贴检测中未触发预警。
* **会话脱离与仿冒系统凭据弹窗**：`AMOS` 通过子进程脱离并终止原终端窗口掩盖异常执行痕迹，随后依托脚本化界面渲染高仿系统偏好认证窗并校验用户口令，从而打通对浏览器安全存储与系统钥匙串的访问链路。
* **硬件钱包配套应用替换与防御启示**：载荷在完成一次性归档外传后直接覆盖 `/Applications` 下的正版硬件钱包客户端，借此突破冷钱包硬件隔离防线；防御侧需重点审计非官方安装渠道对应用目录的写入、异常伪造凭据弹窗以及核心金融/钱包客户端的代码签名完整性变化。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ClickFix on macOS: how Apple users are being scammed - Kaspersky](https://www.kaspersky.com/blog/macos-clickfix-attack/56187)
