# [事件] Electron 桌面钱包与 Discord 客户端 app.asar 篡改覆盖层（SHub、MacSync、Operation ASTERIX 与伪装 Exodus RAT）

* **攻击类型**：密码框诱导（Electron 桌面应用 `app.asar` 本地篡改与仿冒安装器、伪造系统密码弹窗及客户端内嵌助记词恢复覆盖层）
* **活跃时间与地区**：2025 年 11 月–2026 年 9 月 · 全球桌面端（macOS 与 Windows 加密货币持有者、开发者及企业办公终端；`MacSync` 重点波及比利时、印度及南北美洲，`WindowsUpdate` 钓鱼专攻法语区用户，`Operation ASTERIX` 筛查德国、香港、波兰、英国、美国、加拿大、保加利亚及 54 国线索库，`Exodus RAT` 于 2026 年 7 月底至 8 月中旬命中 4 家互不关联的受保护组织，其中 3 家在 8 月 18 日 85 分钟内集中中招） · 定量指标：`MacSync` 2025 年 12 月单波仿冒 GitHub 活动在 12 个域名上累计捕获 29,180 次复制点击（截至 2025-12-22，`mymachub[.]com` 10,807 次、`mymacsoft[.]com` 7,218 次、`mac-faster[.]com` 5,843 次）；`Operation ASTERIX` 服务器存有约 885,000 个手机号（含 316,002 个德国号并命中 43,066 个 Crypto.com 账户，命中率约 13.6%；Binance 线索面板待攻击目标 5,576 个）；伪造 `WindowsUpdate.exe`（69 款引擎 0 检出）与 `jn0101.msi`（76 款引擎 0 检出）在初测时均实现 VirusTotal 零检出。
* **涉事软件与样本**：
  * **被篡改/仿冒的 Electron 应用**：`Exodus`（v24.33.4）、`Atomic Wallet`、`Ledger Wallet`、`Ledger Live`、`Trezor Suite`（伪造 Bundle ID `com.electron.trezor-suite` v1.0.0）、`Discord`（通过 `WindowsUpdate.exe` 植入盗号模块）。
  * **诱饵站点与 C2 域名**：`cleanmymacos[.]org`（仿冒 CleanMyMac）、`res2erch-sl0ut[.]com`（SHub 主控）、`wallets-gate[.]io/api/injection`（SHub 钱包后门统一回传端）、`get-mactech[.]com` / `mymachub[.]com` / `jmpbowl.[top|xyz]`（MacSync）、`microsoft-update[.]support` / `datawebsync-lvmv[.]onrender[.]com` / `sync-service[.]system-telemetry[.]workers[.]dev` / `store8[.]gofile[.]io`（伪造 Windows 更新与 Discord 篡改链）、`macos-claude[.]com` / `36mcrypto[.]com` / `ledgerhelp[.]com` / `ledger[.]com[.]lv`（Operation ASTERIX）、`us05[.]org`（`35[.]212[.]159[.]20`，`search-ms:` WebDAV）、`lgapistorage123[.]table[.]core[.]windows[.]net` 与 `winapi[.]table[.]core[.]windows[.]net`（Exodus RAT Azure 死信箱 C2）。
  * **关键样本 SHA-256 与持久化标识**：
    * `Operation ASTERIX` 共享恶意 `app.asar`（~5.87 MB）：`ba9d459169a303067a4fe36c8b8582a5ea023b9c270dafe89613bab840501b19`；声明完整性校验值（不匹配）：`918fa540126b7db6424652d84a5ce7e968947136db3d6e3e0cab30ea309e25a2`；Windows `Trezor Suite.exe`：`961a398a5c71e837626b5fce68e44b14a5d220e3bd74a3d0ecd61a2762c38176`；macOS ARM64 启动器：`7073b2a3a34525c5969921dd17ef1fa5607af92be78b3fc6129cdea73216691a`；macOS x64 启动器：`0f2c7194f1f577e73460db9ec2e75fc0c7f845588cbd4246333b7a4fbec90d9f`；`kraken_checker`：`4bee9affff9fa718a2c94f02ebe6a75143d4d461d291c2df9b769920fc927bf8`。
    * 伪造 Windows 更新与 Discord 盗号链：`WindowsUpdate.exe`（`WindowsUpdate 1.0.0.msi` 释放的 Electron 外壳）：`13c97012b0df84e6491c1d8c4c5dc85f35ab110d067c05ea503a75488d63be60`；`AppLauncher.vbs`：`c94de13f548ce39911a1c55a5e0f43cddd681deb5a5a9c4de8a0dfe5b082f650`。
    * 伪造 Exodus RAT 安装器（`jn0101.msi`，210,767,872 字节，伪造厂商 `Apple Inc` / `Background Service`）：`c513a7346484ee69a2931c4a89956ee50aa63e4366ef989315e669d8f10d7485`；内存解密模块化 RAT 载荷：`8c3b41ea5a85778145a6e5772bfee2eb0f8b027d0af199fb71a76dfb8bb29e5a`（含 6 个内置 DLL：`Dll4_fileman.dll` `fdd376562aac4be64fb635546a61e1912ff2c353360db73d2c553dcbb5a44f54`、`Dll4_socks.dll` `2f47cfbb13f7a8a2d30d287f4ddd974fabea6762ad9781d438eb53da41b4582d`、`Dll4_cmd.dll` `84437d4239d2a3d90c4faad0a3c0630b2f61a40f7bbd12109bef74d7613b8756`、`Dll4_script.dll` `5274e93e35586a341d14b50cdf8413d59c51fd94f32bdc70bfdfb77198367603`、`Dll4_browser.dll` `7e74f6e2eb7a17a8d25bb322a14c392c9d92c6ab29fc66b50221da134a1bdba8`、`Dll4_vnc.dll` `5fe753945da0eaac2c2ef3845cba603dea6c3e8529fa581d7e0192f8af60391a`）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与精准筛选引流（ClickFix / SEO 广告 / 交易所验证 + 语音邮件联动）

* **行为序列与强迫交互**：
  1. **macOS ClickFix 与品牌仿冒（SHub / MacSync / ASTERIX）**：
     * `SHub`（2026-03）搭建仿冒 CleanMyMac 页面 `cleanmymacos[.]org`，以“高级用户安装选项”诱导访客打开终端粘贴命令执行（先打印合法官网链接掩人耳目，再解码执行远程脚本）；同时检测系统是否安装俄语键盘，若命中则上报 `cis_blocked` 并静默退出。
     * `MacSync`（2025-11 至 2026-02）通过 Google 竞价广告投放仿冒 OpenAI Atlas（`sites.google.com`）、甚至先将用户引导至**真实 `chatgpt.com` 公开分享对话**（如“如何清理 Mac”），再跳转至仿冒 GitHub 或 Apple 安装页，利用高信任域与奉承式文案诱导用户打开 Spotlight 搜索并运行终端命令，从而完全绕过 Gatekeeper、公证校验与 XProtect。
     * `Operation ASTERIX`（2026-08）还克隆 Anthropic 官方 Claude Code 文档站 `macos-claude[.]com`（保留真实字体与 `consent-banner.css` 并将 Windows/Homebrew 标签保留为真，仅替换 macOS 安装命令），在安装假 Ledger Live 后再调用官方 `claude.ai/install.sh` 掩护。
  2. **精确目标验证与双通道催促（Operation ASTERIX）**：攻击者先用 Go 脚本对约 885,000 个手机号批量调用交易所（如 Crypto.com `app.mona.co/api/passkeys/verify_option/`、Kraken）接口验证持币身份，随后通过 Flask 面板与 Aliyun DirectMail 发送仿冒 Crypto.com / Binance 客服邮件制造虚假工单号与验证码，再由 Asterisk / 3CX 自动外呼系统致电受害人报出邮件中的工单与验证码建立信任，诱导安装伪造 Trezor Suite、Ledger Live 或 Exodus。
  3. **Windows 伪造系统更新与双扩展名文档诱饵**：
     * 针对法语区大量历史泄露数据，`microsoft-update[.]support` 伪装微软支持页提供法语版 Windows 24H2 累积更新下载（`WindowsUpdate 1.0.0.msi`）。
     * `Exodus RAT`（2026-07 至 2026-08）则通过 `.pdf.js` 双扩展名文件（如伪装营销电子书或大学法学院法律简报，利用 Windows 默认隐藏已知扩展名，并在后台打开 Storyblok CDN 或 `law[.]georgetown[.]edu` 上的真实 PDF 作幌子）或压缩包 `Update_GS_7G0N-254V38L2350.zip` 投递；此外攻击者还在 `us05[.]org` 部署 `search-ms:` 重定向，诱发浏览器弹出 `"Open Windows Explorer?"` 挂载远程 WebDAV 共享目录。
* **真实诱骗原话 / 界面文案**：

> **【SHub / MacSync 仿冒安装页 ClickFix 诱导文案】**
> * 终端伪装输出首行：`macOS-CleanMyMac-App: https://macpaw.com/cleanmymac/us/app`
> * `MacSync` 静态页面固定社会工程学指令：`"For experienced users"`（面向高级用户）、`"Enter your device password"`（输入您的设备密码）、`"paste the command"`（粘贴该命令）、`"Spotlight Search"`（聚焦搜索）、`"Type [\"']?Terminal[\"']? and press Return"`（输入 Terminal 并按回车）、`"Press Command"`、`"confirm the installation"`（确认安装）、`"How to open Terminal on Mac"`（如何在 Mac 上打开终端）
>
> **【Windows WebDAV 浏览器协议弹窗】**
> * `"Open Windows Explorer?"`（是否打开 Windows 资源管理器？）
>
> **【原文转述话术】**
> * `Operation ASTERIX` 语音/邮件双通道话术：攻击者先以 Binance / Crypto.com 客服名义发送含工单编号与验证码的邮件，随后在语音电话中准确报出受害人姓名、邮箱、所属交易所及邮件中的工单号与验证码，以“安全核验”或“保护账户资产（protecting their account）”为由引导受害人下载安装其提供的所谓钱包应用或进行安全检查。

---

#### 阶段 2：假系统密码弹窗 / 假不兼容报错与静默篡改 `app.asar`

* **行为序列与强迫交互**：
  1. **macOS 假系统设置密码框收割**：`SHub`（`payload.applescript`）与 `MacSync` 启动后立即关闭当前终端窗口，弹出高度仿冒 macOS 原生外观的密码框（带苹果挂锁图标），捕获密码后用 `dscl` 校验真伪，若输错则循环弹窗最多 10 次直至获取真实登录密码以解锁苹果钥匙串（Keychain）。
  2. **假系统报错麻痹受害者**：窃取浏览器（14 款 Chromium 系及 Firefox）、102 款钱包插件、本地桌面钱包数据、Telegram 会话、SSH/云凭证并打包回传后，`SHub` 与 `MacSync` 均弹出“Mac 不支持此应用程序”的虚假兼容性报错，诱使受害人误以为软件未能成功安装而放弃排查。
  3. **后台强杀进程并替换正版 Electron `app.asar`**：
     * `SHub` 与 `MacSync` 检索本地 `/Applications/` 下的 `Exodus`、`Atomic Wallet`、`Ledger Wallet`、`Ledger Live`、`Trezor Suite`，强行结束运行中进程，从 C2 拉取针对各款钱包架构定制的恶意 `app.asar`（`MacSync` 同步更新 `Info.plist` 校验和），剥离原签名并执行本地 Ad-hoc 重签名。
     * `WindowsUpdate.exe`（干净的 Electron 外壳经 `AppLauncher.vbs` 和 `_winhost.exe` 释放 Python 运行时）运行两段高度混淆 JS：其中约 1 MB 模块专门定位本地 Electron 版 `Discord`，修改其代码以在每次开启时拦截登录凭据与支付操作；另设 `SecurityHealth` 注册表启动项与 `Spotify.lnk` 伪装自启，并调用 `taskkill.exe` 超 200 次清理安全工具与浏览器文件锁。
     * `Operation ASTERIX` 则通过隐藏的 1×1 像素全透明 Electron 进程（`opacity: 0, frame: false, skipTaskbar: true`）每 5 秒轮询 `/Applications/` 进程列表，一旦发现受害人启动正版 `Trezor Suite`，即刻用 `kill -9` 强杀正版进程并用 AppleScript 将伪造窗口弹出到最前台完成“无缝顶替”。
     * `Exodus RAT`（`jn0101.msi`）在静默安装时将篡改后的 Exodus 24.33.4 释放至 `%APPDATA%\ExdBackupTool\` 并通过 `explorer.exe` 拉起，其中 `exodus_patch.js` 置空 `BrowserWindow.prototype.show/focus/center` 并自动拒绝所有权限请求，使假钱包**永远不显示任何界面窗口**，纯作后台远控宿主。
* **真实诱骗原话 / 界面文案**：

> **【SHub 假系统设置密码弹窗（标题：System Preferences）】**
> * `"Required Application Helper. Please enter password for continue."`（需要应用程序辅助工具。请输入密码以继续。——原文含 `"for continue"` 语法瑕疵）
>
> **【SHub 掩护退场的假兼容性报错弹窗】**
> * `"Your Mac does not support this application. Try reinstalling or downloading the version for your system."`（您的 Mac 不支持此应用程序。请尝试重新安装或下载适用于您系统的版本。）

---

#### 阶段 3：正版桌面客户端内嵌假向导与“首次故意报错”强迫核验助记词

* **行为序列与强迫交互**：
  1. **Exodus / Atomic Wallet（无感知静默窃密）**：`SHub` 篡改后的版本保留正常功能，在受害人每次解锁钱包时静默截获解锁密码与助记词（`Exodus` 仅添加一行规则绕过内置域名白名单，`Atomic Wallet` 因 CSP 本身允许外连无需绕过）。
  2. **Ledger Wallet / Ledger Live（5 秒延迟切换假恢复向导）**：`SHub` 篡改版本在启动时禁用 TLS 证书校验，并在应用启动 **5 秒后** 自动将正常界面替换为一套**三页式伪造助记词恢复向导**，要求受害人输入助记词。
  3. **Trezor Suite（全屏紧急更新覆盖层 + 首次故意报错强迫重输）**：
     * `SHub` 篡改的 `Trezor Suite` 渲染与官方风格一致的全屏“关键安全更新（critical security update）”覆盖层索要助记词，利用客户端内置的 `BIP39` 库在本地校验词表有效性，同时通过拦截 Redux store 彻底禁用应用自身升级机制以防被覆盖修复。
     * `Operation ASTERIX` 伪造 `Trezor Suite` 界面支持 12、18、20 或 24 词恢复短语及可选密码短语（Passphrase），且支持粘贴自动分词填充；在受害人**首次提交后**，故意展示伪造校验过程并返回一条**通用报错信息**，借此暗示用户可能输错单词，逼迫受害人放慢速度逐词核对并**重新输入一遍**，从而极大提高窃取助记词的完整率与准确率；窃密完成后自动跳转至正版 Trezor 官网以延后察觉。
  4. **Discord 客户端登录与支付截获**：被 `WindowsUpdate.exe` 篡改 `app.asar` 的 Discord 桌面客户端在受害人日常正常打开使用期间，实时拦截账号登录 Token、绑卡支付详情以及双因素认证（2FA）变更操作。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * **假 Ledger 恢复向导**：正版客户端启动 5 秒后切出三页式虚假恢复界面，要求受害人重新输入助记词恢复/核验钱包。
> * **假 Trezor Suite 紧急安全更新与故意报错**：全屏弹窗以“关键安全更新（critical security update）”名义要求用户输入 12/18/20/24 词 BIP39 恢复短语及 Passphrase；首次提交后提示通用错误（generic error）诱导重新仔细输入确认。

---

#### 阶段 4：白名单信道回传、链上洗劫与后台模块化远控驻留

* **行为序列与强迫交互**：
  1. **助记词与凭据集中回传**：`SHub` 篡改的 5 款钱包统一将窃取的助记词、密码及钱包来源标签（`exodus`、`atomic`、`ledger`、`ledger_live`、`trezor_suite`）发送至 `wallets-gate[.]io/api/injection`；`Operation ASTERIX` 则通过 `preload.js` 隔离暴露给渲染层的单点接口，经主进程查询 `api.ipify.org` 后打包为以 `TREZOR SECRET PHRASE` 开头的消息，直接 POST 至 `api.telegram.org`（操作员会话 ID `8017226744`）。
  2. **隐蔽持久化与全量远控（Exodus RAT / SHub / WindowsUpdate）**：
     * `SHub` 写入伪装 Google 更新器的 `~/Library/LaunchAgents/com.google.keystone.agent.plist`（每 60 秒唤醒隐藏脚本回传 `IOPlatformUUID` 接收远程命令）。
     * `Operation ASTERIX` 写入 `com.trezormovement.agent.plist`、`io.trezor.agent.plist`、`com.ledger.live.agent.plist`、`com.exodusmovement.agent.plist`，并在 Windows 版 Ledger Live 中附加剪贴板地址劫持。
     * `Exodus RAT` 在内存解密运行 10 MB PE32+ 模块化木马（互斥体 `ExodusHelper`），内嵌远程命令（`dll4_cmd.dll`）、文件管理（`dll4_fileman.dll`）、浏览器凭据与 Cookie 清除器（`dll4_browser.dll`）、SOCKS 代理（`dll4_socks.dll`）、隐藏第二桌面 VNC（`dll4_vnc.dll`）与 LuaJIT 执行引擎（`dll4_script.dll`），通过微软 `Azure Table Storage`（`lgapistorage123.table.core.windows.net`）作白名单死信箱通信；同时通过 COM 接口创建每小时启动的 `ExdBackupTool` 计划任务，并利用 `INetHealth` 计划任务定时清空企业 WinINet 代理配置以保证 C2 直连出网。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体面向受害者的文字话术。

---

### 真实样本静态逆向与代码对抗特征

* **Electron 无界面隐匿与窗口拦截特征（`Exodus RAT` `src/app/main/exodus_patch.js`）**：
  * 篡改包 `app.asar`（281,876,194 字节，共 1,973 个文件）仅修改 3 个文件：在 `src/app/main/index.js`（38,663,100 字节）顶部插入对 `./exodus_patch` 与 `../keyviewer/keystorage.js` 的引用并整包重混淆；`exodus_patch.js` 将 `BrowserWindow.prototype.show`、`focus`、`center` 均置为空函数（`function () {}`）并注册 `session.defaultSession.setPermissionRequestHandler` 恒返回 `false`，使正版钱包进程在 `%APPDATA%\ExdBackupTool\` 下由 `explorer.exe` 拉起后完全无窗、无任务栏图标且与正版 `fiat.a.exodus.io` 通信。
  * `Operation ASTERIX` 假 `Trezor Suite` 同样采用无边框单像素透明窗口（`BrowserWindow` 设置 `1×1`、`opacity: 0`、`frame: false`、`skipTaskbar: true`），并通过 `trezor-monitor.js` 每 5 秒扫描包含 `.app/` 与 `/Applications/` 的正版进程以触发 `kill -9` 替换并调用 `osascript` 激活自身窗口，再借助 `preload.js` 的 `contextBridge.exposeInMainWorld` 隔离网络上报逻辑。
* **极端代码膨胀与多层混淆对抗（`Exodus RAT` & `WindowsUpdate.exe`）**：
  * `Exodus RAT` 替换后的 `src/app/keyviewer/keystorage.js` 高达 50,123,905 字节，其中 50,106,956 字节为三层嵌套字符串数组与 16 字节对齐的加密十六进制载荷（AES-256-CBC，实际有效载荷仅 16,972 字节）；字符串按 5 字符切片打散，数组下标由多达 460–1,014 项十六进制算术表达式拼出，导致常规反混淆器及静态关键字扫描失效；内嵌 `koffi` FFI 模块用于内存加载 `.rdata` 中的 6 个插件 DLL（同时误打包了 38 MB 未裁剪的 macOS/Linux 二进制以及含构建路径 `C:\123\exodusUpdater` 的 `debug.log` 与 PDB 路径 `C:\Users\root\node_modules\@intelcorp\wmi-native-module\build\Release\wmi_native_module.pdb`）。
  * `WindowsUpdate.exe`（伪装微软签名外壳，实际为干净 `electron.exe`）内嵌经控制流平坦化与不透明谓词混淆的 7 MB 主窃密 JS 与 1 MB Discord 篡改 JS，使静态引擎无法直接检出恶意逻辑。
* **macOS 签名伪装与 `ElectronAsarIntegrity` 绕过特征**：
  * `MacSync` 与 `SHub` 在替换目标应用内的 `Contents/Resources/app.asar` 后，通过同步更新 `Info.plist` 校验字段及执行本地 Ad-hoc 重签名（`LSUIElement` 隐藏 Dock 图标）维持应用可运行状态；`Operation ASTERIX` 部分样本修改 `app.asar` 后未更新 `ElectronAsarIntegrity` 保险丝，导致声明哈希与实际哈希不匹配（`918fa540...` vs `ba9d4591...`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Malwarebytes: Fake CleanMyMac site installs SHub Stealer and backdoors crypto wallets (2026-03)](https://www.malwarebytes.com/blog/threat-intel/2026/03/fake-cleanmymac-site-installs-shub-stealer-and-backdoors-crypto-wallets)
  * [Sophos: Evil evolution — ClickFix and macOS infostealers (MacSync app.asar) (2026-03)](https://www.sophos.com/en-us/blog/evil-evolution-clickfix-and-macos-infostealers)
  * [Malwarebytes: This fake Windows support website delivers password-stealing malware (Discord ASAR) (2026-04)](https://www.malwarebytes.com/blog/scams/2026/04/this-fake-windows-support-website-delivers-password-stealing-malware)
  * [Rapid7: Operation ASTERIX — Anatomy of a Crypto Fraud Pipeline (2026-08)](https://www.rapid7.com/blog/post/tr-operation-asterix-crypto-fraud-vishing-phishing)
  * [Huntress: The Crypto Wallet That Never Opened — Tampered Exodus Installer Hides a Modular RAT (2026-09)](https://www.huntress.com/blog/exodus-crypto-wallet-installer-rat)
