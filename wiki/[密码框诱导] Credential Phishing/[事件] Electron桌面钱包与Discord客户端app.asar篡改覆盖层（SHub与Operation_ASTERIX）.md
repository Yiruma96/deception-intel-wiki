# [事件] Electron 桌面钱包与 Discord 客户端 app.asar 篡改覆盖层（SHub / MacSync / Operation ASTERIX）

* **攻击类型**：密码框诱导
* **活跃时间与地区**：2025–2026 · 全球桌面端（macOS 与 Windows 加密货币持有者及社区用户）
* **涉事软件与样本**：被本地替换篡改 `app.asar` 的正版 `Ledger Live`、`Ledger Wallet`、`Trezor Suite`、`Exodus`、`Atomic Wallet` 与 `Discord` 客户端；关联样本包括 `Operation ASTERIX`（恶意 `app.asar` `ba9d459169a303067a4fe36c8b8582a5ea023b9c270dafe89613bab840501b19`、`Trezor Suite.exe` `961a398a5c71e837626b5fce68e44b14a5d220e3bd74a3d0ecd61a2762c38176`）、伪更新包 `WindowsUpdate.exe`（`13c97012b0df84e6491c1d8c4c5dc85f35ab110d067c05ea503a75488d63be60`）及篡改版 Exodus `jn0101.msi`（`c513a7346484ee69a2931c4a89956ee50aa63e4366ef989315e669d8f10d7485`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 前序通过仿冒清理工具（`cleanmymacos.org`）、假 Windows 支持页（`microsoft-update.support`）或伪装官方硬件钱包通知诱导下载初始安装器。 | **【伪装系统组件密码框与安装弹窗】**<br>弹窗标题：「System Preferences」<br>弹窗正文：「Required Application Helper. Please enter password for continue.」 |
| **2. 诱导进入/下载** | 恶意程序先弹假系统不兼容报错麻痹用户，后台枚举本机已安装的 Electron 硬件钱包或 Discord 目录，强杀原进程并用云端拉取的篡改版 `app.asar` 覆盖原归档（macOS 同步修补 `Info.plist` 并执行本地重签名）。 | **【假兼容性报错掩护后台驻留】**<br>「Your Mac does not support this application. Try reinstalling or downloading the version for your system.」 |
| **3. 端内强迫交互** | 受害者日后自行打开**桌面正版钱包图标**时：`Ledger Live` 启动 5 秒后自动切换为三页伪造助记词恢复向导；`Trezor Suite` 渲染全屏紧急安全更新覆盖层并禁用真更新（且首次提交助记词时**故意报错提示输入无效**，强迫受害者逐词核对重新输入一遍 12–24 词助记词以确保零拼写错误）；篡改版 `Exodus` 则屏蔽窗口渲染函数，沦为纯后台无界面远控宿主。 | **【正版客户端内嵌假紧急更新与故意首次报错重输】**<br>在正版硬件钱包主窗口内强弹数据损坏/固件同步失败向导，并利用首次故意报错逼迫二次核验助记词。 |
| **4. 盗刷/收割** | 助记词与解锁密码经正版进程白名单网络通道直接回传攻击者服务器清空链上资产；被篡改的 `Discord` 则在每次启动时实时截获登录 Token、绑卡支付信息与双重认证变更。 | — |

### 汇聚信源与样本
* [Malwarebytes: Fake CleanMyMac site installs SHub Stealer and backdoors crypto wallets (2026-03)](https://www.malwarebytes.com/blog/threat-intel/2026/03/fake-cleanmymac-site-installs-shub-stealer-and-backdoors-crypto-wallets)
* [Sophos: Evil evolution — ClickFix and macOS infostealers (MacSync app.asar) (2026-03)](https://www.sophos.com/en-us/blog/evil-evolution-clickfix-and-macos-infostealers)
* [Malwarebytes: This fake Windows support website delivers password-stealing malware (Discord ASAR) (2026-04)](https://www.malwarebytes.com/blog/scams/2026/04/this-fake-windows-support-website-delivers-password-stealing-malware)
* [Rapid7: Operation ASTERIX — Anatomy of a Crypto Fraud Pipeline (2026-08)](https://www.rapid7.com/blog/post/tr-operation-asterix-crypto-fraud-vishing-phishing/)
* [Huntress: The Crypto Wallet That Never Opened — Tampered Exodus Installer Hides a Modular RAT (2026-09)](https://www.huntress.com/blog/exodus-crypto-wallet-installer-rat)
