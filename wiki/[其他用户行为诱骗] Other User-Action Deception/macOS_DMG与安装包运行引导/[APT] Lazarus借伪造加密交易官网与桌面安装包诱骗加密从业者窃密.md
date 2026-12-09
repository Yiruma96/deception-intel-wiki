# [APT] Lazarus借伪造加密交易官网与桌面安装包诱骗加密从业者窃密

* **攻击类型**：国家级 APT 社工与供应链伪装攻击（高仿加密货币交易/钱包官网 + 鱼叉式钓鱼/社工引流 + Windows/macOS 桌面端安装包诱导授权与静默植马）
* **活跃时间与地区**：2018 年 5 月/8 月首次曝光并持续演化至 2021 年 2 月（CISA 联合通告 AA21-048A 发布，2021 年 4 月修订）；自 2020 年 1 月起的一年内针对全球 **30 余个国家**（涵盖阿根廷、澳大利亚、比利时、巴西、加拿大、中国、丹麦、爱沙尼亚、德国、香港、匈牙利、印度、爱尔兰、以色列、意大利、日本、卢森堡、马耳他、荷兰、新西兰、波兰、俄罗斯、沙特阿拉伯、新加坡、斯洛文尼亚、韩国、西班牙、瑞典、土耳其、英国、乌克兰、美国）的能源、金融、政府、工业、科技与电信等行业发起攻击，重点渗透加密货币交易所与金融服务公司，意图窃取并清洗数亿美元（hundreds of millions of dollars）加密货币；共确认至少 7 个迭代版本
* **涉事软件与样本**：
  * **7 代伪装品牌、官网与核心组件**：
    1. **Celas Trade Pro**（`Celas LLC` / `Celas Limited`）：`celasllc[.]com`（解析至 `185.142.236[.]213` 等 9 个 IP）；Windows 包 `celastradepro_win_installer_1.00.00.msi`（MD5 `9e740241ca2acdc79f30ad2c3f50990a` / `4126e1f34cf282c354e17587bb6e8da3`）、`CelasTradePro-Installer.msi`（MD5 `0bdb652bbe15942e866083f29fb6dd62`）及 `Updater.exe`（MD5 `b054a7382adf6b774b15f52d971f3799` 等）；macOS 包 `celastradepro_mac_installer_1.00.00.dmg`（MD5 `48ded52752de9f9b73c6bf9ae81cb429`，Bundle ID `com.celasllc.CelasTradePro`）；携带同源采购的有效 Sectigo/Comodo 代码签名证书（`CELAS LLC`）与 DCV SSL 证书
    2. **JMT Trading / JMT Trader**（2019 年 10 月）：`jmttrading[.]org`（通过 GitHub 页面分发）；Windows 释放 `JMTTrader.exe` 与 `CrashReporter.exe`（计划任务 `JMTCrashReporter`）；macOS 释放 `JMTTrader`、隐藏 `.CrashReporter` 及 `.com.jmttrading.plist`；C2 `beastgoc[.]com`；Windows MSI 带有效 Sectigo 签名，macOS DMG 无签名
    3. **Union Crypto / UnionCryptoTrader**（2019 年 12 月）：`unioncrypto[.]vip`（macOS 下载链 `unioncrypto[.]vip/download/W6c2dq8By7luMhCmya2v97YeN`，Windows 版疑似经 Telegram 投递）；Windows 提取 `UnionCryptoTrader.msi` / `UnionCryptoUpdater.msi` 并注册服务 `UnionCryptoUpdater.exe`；macOS 释放 `UnionCryptoTrader`、ad-hoc 签名的 `.unioncryptoupdater` 及 `.vip.unioncrypto.plist`
    4. **Kupay Wallet**（2020 年 3 月）：`kupaywallet[.]com`（IP `104.200.67[.]96`）；Windows 释放 `Kupay.exe` 与 `KupayUpgrade.exe`；macOS 释放 `Kupay`、`kupay_upgrade` 及 `com.kupay.pkg.wallet.plist`（macOS 无签名）
    5. **CoinGoTrade**（2020 年初）：`coingotrade[.]com`（IP `198.54.114[.]175`）；Windows 释放 `CoinGoTrade.exe` 与 `CoinGoTradeUpdate.exe`；macOS 释放 `CoinGoTrade`、`CoinGoTradeUpgradeDaemon` 及 `com.coingotrade.pkg.product.plist`（二阶段疑似关联 64 位 Mach-O 样本 `prtspool`）
    6. **Dorusio**（2020 年 3 月）：`dorusio[.]com`（IP `198.54.115[.]51`）；Windows 释放 `Dorusio.exe` 与 `DorusioUpgrade.exe`；macOS 释放 `Dorusio`、`Dorusio_upgrade` 及 `com.dorusio.pkg.wallet.plist`
    7. **Ants2Whale**（2020 年末）：`ants2whale[.]com`（IP `198.54.114[.]237`）；macOS 释放 `Ants2whale`、`Ants2WhaleHelper` 及 `com.Ants2whale.pkg.wallet.plist`（macOS 无签名）
  * **恶意家族与终极载荷**：AppleJeus（归因朝鲜 Lazarus Group / HIDDEN COBRA）；Celas 版本实锤下发 **FALLCHILL** RAT（`msn.exe` MD5 `0a15a33844c9df11f12a4889ae7b7e4b`、`uploadmgrsvc.dll` MD5 `e1ed584a672cab33af29114576ad6cce`、`uploadmgr.dat` MD5 `d8484469587756ce0d10a09027044808`、`d7089e6bc8bd137a7241a7ad297f975d`），FALLCHILL C2 IP `196.38.48[.]121`、`185.142.236[.]226`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：虚构正规加密公司官网与多渠道精准引流

* **行为序列与强迫交互**：
  1. 攻击者虚构加密货币交易或钱包软件公司，先后搭建 `celasllc[.]com`、`jmttrading[.]org`、`unioncrypto[.]vip`、`kupaywallet[.]com`、`coingotrade[.]com`、`dorusio[.]com`、`ants2whale[.]com` 等官方网站，并统一申请 Comodo/Sectigo 颁发的域名验证型（Domain Control Validated, DCV）SSL 证书（仅验证域名控制权而不核验公司实体），使浏览器展示正常 HTTPS 锁标。
  2. 网站首页展示专业产品介绍、跨平台下载入口（含 Windows、macOS 及“即将推出”的 Linux 占位按钮）以及历史版本更新说明（例如 Dorusio 下载页列出自 2019 年 4 月 15 日 v1.0.0 起的迭代日志）；`ants2whale[.]com` 则故意存在多处英文语法拼写错误，并将下载包装成需联系管理员获取的“高级套餐（premium package）”。
  3. 攻击者通过鱼叉式钓鱼邮件（如 Celas 案例中冒充 Celas LLC 向某加密货币交易所员工推荐交易应用）、社交网络、社工接触以及即时通讯软件（Union Crypto 的 Windows 安装包发现于受害主机 `Telegram Downloads` 文件夹）向目标从业者投递下载链接。
* **真实诱骗原话 / 界面文案**：

> **【伪造官网下载页面与分发按钮文案（来自报告原图与正文）】**
> * Celas 官网下载页（报告原图）：`"Product Downloads"`（产品下载）—— `"Celas Trade Pro v.1.0 for Windows"` 与 `"Celas Trade Pro v.1.0 for Mac"` 对应 `"DOWNLOAD HERE"`（点击此处下载）；`"Celas Trade Pro v.1.0 for Linux"` 对应 `"DOWNLOAD HERE (COMING SOON)"`（即将推出）
> * JMT Trading 官网下载按钮：`"Download from GitHub"`（从 GitHub 下载）
> * Ants2Whale 官网受控下载话术：`"premium package"`（高级套餐——要求用户联系管理员获取安装包）
>
> **【原文转述话术】**
> * 某受害加密货币交易所的员工收到一封来自 Celas LLC 公司的钓鱼邮件，邮件向其推荐该加密货币交易软件并提供官网链接，诱使其从看似正规的第三方网站主动下载。

![阶段 1 实景（报告原图）：Celas LLC 伪造官网的 Product Downloads 页面，同时提供 Windows、macOS 下载入口及“即将推出”的 Linux 占位按钮](../../assets/report_screenshots/p1_perm/securelist-com-40cf06a168_50b11830.png)

#### 阶段 2：提供桌面安装包并在安装向导中诱导提权或绕过未签名拦截

* **行为序列与强迫交互**：
  1. 受害者点击官网、GitHub Release 或 Telegram 链接，下载对应系统的 `.msi`/`.exe`（Windows）或 `.dmg`（macOS）安装程序。
  2. **Windows 侧授权诱导**：Celas Trade Pro 与 JMT Trading 的 Windows MSI 安装包均附带与官网 SSL 证书同源购置的 Sectigo/Comodo 有效代码签名，在弹出管理员权限请求（UAC）时不会出现未知发布者警告；受害者授权后，安装器将交易客户端写入 `Program Files`，并将木马化的更新/崩溃报告程序写入安装目录或 `AppData\Roaming\`。
  3. **macOS 侧安装诱导**：Celas Trade Pro 的 `.dmg` 带有效数字签名，而 JMT Trading、Union Crypto、Kupay、CoinGoTrade、Dorusio 与 Ants2Whale 的 macOS 安装包均无有效代码签名（仅含未签名警告或 ad-hoc 签名）；受害者出于对软件品牌及前序社工接触的信任手动确认放行安装，触发 `postinstall` 脚本执行。
* **真实诱骗原话 / 界面文案**：

> **【Windows 跨变体安装冲突提示与后台服务伪装文案】**
> * 跨版本安装冲突弹窗（系统已装有 Kupay Wallet 时尝试安装 CoinGoTrade 或 Dorusio）：提示系统已安装更新版本的程序（`"a more recent version of the program is already installed"`）。
> * 恶意 Windows 后台服务伪装描述：
>   * Union Crypto：`"Automatically installs updates for Union Crypto Trader."`（自动为 Union Crypto Trader 安装更新。）
>   * Kupay Wallet：`"Automatic Kupay Upgrade"`（Kupay 自动升级）
>   * CoinGoTrade：`"Automatic CoinGoTrade Upgrade"`（CoinGoTrade 自动升级）
>   * Dorusio：`"Automatic Dorusio Upgrade"`（Dorusio 自动升级）

#### 阶段 3：正常运行的开源改造交易客户端掩护后台持久化驻留

* **行为序列与强迫交互**：
  1. 安装完成后，前台正常启动外观专业且功能完整的加密货币交易或钱包程序，要求用户选择交易所或连接账户；经分析，各代客户端均直接基于开源项目微调换皮（Celas Trade Pro 与 JMT Trader 基于 `Q.T. Bitcoin Trader`，Union Crypto 基于套利软件 `Blackbird Bitcoin Arbitrage`，Kupay 与 Dorusio 基于 BitPay 开源钱包 `Copay`），前台运行期间无任何异常表现。
  2. 后台同步完成持久化部署：Windows 端由安装器立即带特定参数拉起更新/报告模块（如 `Updater.exe CheckUpdate`、`CrashReporter.exe Maintain`），或安装为开机自启 Windows 服务及 SYSTEM 权限计划任务（如 `JMTCrashReporter`）。
  3. macOS 端通过 `postinstall` 脚本在 `/Library/LaunchDaemons/` 写入 `.plist` 文件（早期版本如 `.com.celastradepro.plist`、`.com.jmttrading.plist`、`.vip.unioncrypto.plist` 特意以 `.` 开头使其在 Finder 与默认终端列表中隐藏，并附带隐藏文件 `.CrashReporter`/`.unioncryptoupdater`），配置为系统启动时以 `root` 权限为所有用户自动拉起。
* **真实诱骗原话 / 界面文案**：

> **【伪装客户端启动界面文案（来自报告原图）】**
> * Celas Trade Pro 主界面（报告原图）：标题栏 `"john - Celas Trade Pro v1.00.00"`，包含 `"WEX Account"`、`"Balance"`、`"Market"`、`"Your Open Orders"`、`"Order Book"`、`"Buy Bitcoin"` / `"Sell Bitcoin"` 等完整交易面板，右下角标有 `"Powered By CELAS LIMITED"`；启动时引导用户选择所使用的交易平台。

![阶段 3 实景（报告原图）：基于开源 Q.T. Bitcoin Trader 改造的 Celas Trade Pro v1.00.00 桌面端正常看盘与下单界面](../../assets/report_screenshots/p1_perm/securelist-com-40cf06a168_347d21d1.png)

#### 阶段 4：隐蔽参数校验、伪装图像回传指纹并下发远程控制后门

* **行为序列与强迫交互**：
  1. 后台更新模块在接收到特定命令行暗号（如 `CheckUpdate` 或 `Maintain`）后开始采集受害主机信息（主机名、OS 版本、系统架构、内核版本、进程列表等）。
  2. 将采集数据经硬编码 XOR 密钥加密或结合时间戳生成 `auth_signature` MD5 校验串，并在流量中伪装成 `GIF89a` 图像文件上传（如 `temp.gif`）或伪装升级请求名（如 `"Kupay Wallet 9.0.1 (Check Update Osx)"`、`Dorusio Wallet 2.1.0 (Check Update Osx)`）以 HTTP POST 回传至 C2 服务器。
  3. 仅当 C2 返回 HTTP 200（返回 HTTP 300 则立即静默退出）或达到服务端指定延迟时间后，才解码并解密二阶段载荷：macOS 端将载荷写至 `/var/zdiffsec`、`/private/tmp/kupay_update`、`/private/tmp/updatecoingotrade` 等路径赋权运行（具备终端命令执行、文件读写与载荷收发能力）；Windows 端（以 Celas 案例为例）通过 `msn.exe` 释放伪装为系统服务的 `uploadmgrsvc.dll` 与 `uploadmgr.dat` 并在内存中加载 **FALLCHILL** 全功能远控后门，进一步渗透企业内网与窃取加密资产。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的具体界面话术。

---

### 真实样本静态逆向与代码对抗特征

* **多代同源硬编码密钥体系**：Celas Trade Pro（XOR `Moz&Wie;#t/6T!2y`、RC4 `W29ab@ad%Df324V$Yd`）、JMT Trader（Windows 与 macOS 共享前 16 字节 `X,%`PMk--Jj8s+6=`）以及 Union Crypto（16 字节常量 `12GWAPCT1F0I1S14` 拼接时间戳生成 `auth_signature`）均采用 16 字节密钥特征，与 FALLCHILL 后门的 16 字节硬编码 RC4 密钥设计一致。
* **参数门控与延迟触发反分析**：`Updater` / `CrashReporter` 模块在缺少 `CheckUpdate`、`Maintain` 等秘密参数时直接退出不产生任何恶意行为；Union Crypto Windows 端还会按 C2 下发的延迟时间推迟下载二阶段 DLL，macOS 二阶段载荷（如 `/var/zdiffsec`）同样校验秘密参数 `bf6a0c760cc642`，以规避自动化沙箱与研究人员提取样本。
* **macOS `postinstall` 与隐藏点文件持久化**：AppleJeus 各代 macOS 包高度复用相似的 `postinstall` Shell 逻辑，将前导 `.` 隐藏文件名（如 `.com.celastradepro.plist`、`.CrashReporter`）或伪装常规包名的 `plist` 部署至 `/Library/LaunchDaemons/`，并通过 `launchctl load` 或后台直启保证即时生效且重启不丢失。
* **文件体积膨胀与系统服务名伪装**：Windows 端释放器 `msn.exe` 与服务 DLL `uploadmgrsvc.dll` 刻意填充超 10,240 次伪随机块使体积膨胀至约 104 MB，并从注册表 `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Svchost\netsvcs` 随机挑选合法系统服务名进行注册；加载器读取自身末尾 276 字节（16 字节密钥 + 260 字节加密路径）在内存中解密执行 `uploadmgr.dat`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [CISA: AppleJeus: Analysis of North Korea's Cryptocurrency Malware (AA21-048A)](https://www.cisa.gov/news-events/cybersecurity-advisories/aa21-048a)
  * [Kaspersky Securelist: Operation AppleJeus](https://securelist.com/operation-applejeus/87553)
