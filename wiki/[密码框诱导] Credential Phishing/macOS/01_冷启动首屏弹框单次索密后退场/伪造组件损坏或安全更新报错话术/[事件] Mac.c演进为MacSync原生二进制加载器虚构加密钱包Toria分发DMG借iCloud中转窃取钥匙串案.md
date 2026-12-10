# [事件] Mac.c演进为MacSync原生二进制加载器虚构加密钱包Toria分发DMG借iCloud中转窃取钥匙串案

* **攻击类型**：macOS 恶意软件即服务（MaaS）窃密木马与持久化后门（虚构加密钱包与破解应用分发恶意 DMG，结合滥用 iCloud 日历/附件中转载荷、伪造系统密码框及 PAM/钥匙串凭据窃取）
* **活跃时间与地区**：2025 年 7–8 月以早期家族名 `Mac.c` 在暗网公开募客并向 macOS 用户扩散；2026 年 9 月卡巴斯基捕获全面原生二进制化的 `MacSync` 新感染链 · 面向全球开发者、加密货币爱好者及 CleanMyMac 监测用户群体 · `Mac.c` 时期暗网订阅定价 1,500 美元/月（Trezor 助记词钓鱼模块另售 1,000 美元一次性买断）；X 伪装钱包账号 `@ToriaWallet` 积累超 5,223 名关注者，Telegram 推广帖浏览量超 1,097 次
* **涉事软件与样本**：
  * **恶意家族与开发者**：`Mac.c`（早期类似 `AMOS` 的 AppleScript 窃密器，开发者网名 `mentalpositive`）→ 更名演进为 `MacSync`（2026 年 9 月 Swift / Objective-C 编译 FAT Mach-O 加载器、窃密器与 `BLD-150` 后门，卡巴斯基检出名 `HEUR:Trojan.OSX.MacSync.*` / `Trojan-PSW` / `Trojan-Dropper` / `Trojan-Downloader`，借鉴 2026 年 7 月 `Pam Stealer` 的 PAM 密码验证技术）；
  * **伪装应用与载体**：虚构加密钱包 `Toria`（`Toria | Your Web3 Crypto Wallet`，X 账号 `@ToriaWallet`、`Toria.dmg`）、早期 `Mac.c` 伪装包 `Installer.dmg` / `Installer(1).dmg` / `Installer descrakeador adobe.dmg` 及假游戏 `Innocent Witches`；靶向窃取与替换目标涵盖 `Ledger Live`、`Trezor`、`MetaMask`、`Phantom`、`Binance Wallet`、`Electrum`、`Exodus`、`Coinomi`、`Atomic`、`Monero`、`Wasabi`、Telegram 及 Chrome/Brave/Edge/Yandex 浏览器；
  * **钓鱼、iCloud 中转与 C2 地址**：`hxxps://toria[.]app/`、`hxxps://warpcast[.]asia/Toria.dmg`、`hxxps://streamyard.appstore.com[.]mx/installer.sh`、`hxxps://slack.apple03cloudstore[.]com/installer.sh`、`hxxps://toria.apple03cloudstore[.]com/`、`hxxps://waaako.appstore.com[.]mx/installer.sh`、`innocentwitches[.]top`；载荷及 C2 地址 `hxxps://docsend.appstore[.]com[.]mx`（`/dcc737d157ef4271/stage2.enc`、`CoreUpdate.pkg.enc`、`Helper.pkg.enc`）与 `hxxps://toria.apple03cloudstore[.]com`（`/e3c1a6b00bc31e14/stage2.enc`）；iCloud 滥用链接 `hxxps://caldav.icloud[.]com/published/2/MTk1NDMwMDMzNTUxOTU0M1aHCZ-nMxiyGzBTzPiodOf44DtKJ6PpjftAG28_ui2NCYMpL_vu4pF4ddsJ8ysg0QI7pR0VEIEbZYdilVZRw08` 及 `gateway.icloud[.]com/.../Loader.app.tar.gz/...`；
  * **HTTP 鉴权与目标签名**：自定义头 `X-Upload-Token`（`b8b4b88205a8f594b95a841bc37342898f34cad8a5a9e4a22ce69a31a1208650`、`ff3ab9ef841630364818396f62e696b72aed162cf0b895b6643ef25dad79b51d`）；多阶段载荷采用 Ad-hoc 自签名并移除 `com.apple.quarantine`；
  * **样本 MD5 哈希清单（Securelist 披露，原文未附 SHA-256 及本地总库样本）**：
    * Stage 1 loader：`26a0f7cdb9f7dc5ace9a40af825b1538`、`2d69812584269699fade26622e6490c5`、`7df1049cbd56c0bfa4a3364a379b4c2c`、`9f15fe9c4415cd668334339f705b94d8`、`fb90887592655a8c989e443c640167aa`、`6791dad263cac6d63ebba6a4b57e7d71`
    * Stage 2 恶意日历：`3ded1d71a822b53b12c3b67bcaf633f5`
    * Stage 3 dropper：`781ce50001d4b449600afa347c9b0208`、`8e84b01d5ac9624f0b181ade0e737193`、`980e2134679bc0c609f7659882883d77`、`4203ec932bfcc0907f91732440d6d997`、`eb760d5c88f13f7ee0f8f86ba3407123`、`f9f70096aabb4d22a6657014f4853a53`
    * Stage 4 dropper：`3deeed48fd38f22e369f5c3092bd68a1`
    * Stage 5 script：`f97d24212fa6a21be0c4d211e10f044c`
    * Stage 6 script：`00d12d842596bf5ee1805effb4571d30`、`9a0043d900a9ac78c886c59c9a328fd0`
    * 辅助脚本 `.repair-run`：`7212229c85852c3bffaf9740002b2f39`
    * Infostealer：`c53d0ea45dbc622afb7f16ea3eec78bc`
    * Backdoor：`fc3ba5ed282d77127efd0b0f2403531b`
    * 辅助自启工具：`8dc8561349d144d4661bc66f2ec49f9f`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：虚构 Web3 钱包社媒矩阵造势与钓鱼官网引流

* **行为序列与强迫交互**：
  1. 2025 年早期版本 `Mac.c` 主要借钓鱼、恶意广告、虚假破解软件（如 `Installer descrakeador adobe.dmg`）及假游戏站（`innocentwitches[.]top`）投递；演进至 2026 年 9 月的 `MacSync` 战役中，运营者进一步凭空虚构不存在的跨链加密货币钱包品牌「Toria」。
  2. 攻击者成体系搭建蓝标认证 X 账号 `@ToriaWallet`（显示 5,223 名粉丝）、Telegram 推广频道「Toria | Your Web3 Crypto Wallet」与专属官网 `toria[.]app`，发布界面重构更新与网络维护公告营造真实产品假象，引导加密货币投资者与开发者点击官网下载桌面客户端。
* **真实诱骗原话 / 界面文案**：

> **【虚构钱包 Toria 官网及 X / Telegram 社媒宣传原话（实景截图提取）】**
> * `"Your ticket to Web3 and beyond. No limits."`（你通往 Web3 及更广阔世界的通行证。无拘无束。）
> * `"A multi-crypto wallet built for confidence, simplicity, and control"`（一款专为信任、简洁与自主掌控而打造的多链加密钱包）
> * `"Overnight network maintenance was carried out to restore stable access to Toria services following issues with an external network provider. Some users may have experienced brief service interruptions."`（已连夜开展网络维护，以在外部网络服务商故障后恢复对 Toria 服务的稳定访问。部分用户此前可能遭遇短暂服务中断。）

![阶段 1 实景（报告原图）：攻击者虚构加密钱包 Toria 的 Telegram 频道宣传贴、X 认证账号 @ToriaWallet 及 toria.app 官网首页](../../../../assets/report_screenshots/p1_perm/securelist-com-d5d8184ac3_412d398a.png)

#### 阶段 2：恶意 DMG 落地与 iCloud 隐蔽中转载荷拉取

* **行为序列与强迫交互**：
  1. 受害者从官网或分发域下载挂载恶意 DMG 镜像（如 `Toria.dmg`）并运行内置 `.APP` 通用二进制加载器（亦存在内嵌编译态 JXA 脚本的分支变体）。
  2. 一阶段加载器主动清除自身 `com.apple.quarantine` 隔离属性，从二进制末尾解密提取下阶段 URL——在至少一起在野样本中，该链接直接指向公开托管在 Apple 官方域 `caldav.icloud[.]com` 上的恶意日历文件，从而提取日历事件描述中的下载指令并从 `gateway.icloud[.]com` 拉取 `Loader.app.tar.gz`，借合法 iCloud 流量掩护规避边界与网络检测；随后逐级解密运行抗调试检查与阶段下载脚本，拉取 `pkgunpack`、Swift 窃密器与 Objective-C 后门。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：伪造系统密码弹窗诱骗与损坏假象掩护

* **行为序列与强迫交互**：
  1. 早期 `Mac.c` 变体借助 AppleScript 伪造系统弹窗（例如冒充游戏 `Innocent Witches` 请求权限保存文件），诱导用户输入 macOS 登录密码并明文留存供后续调用。
  2. 2026 年 9 月 `MacSync` Swift 窃密模块会根据当前冒充的目标应用动态适配弹窗样式，索取系统管理员密码并通过系统认证模块校验；在受害者输入密码后，随即弹出模仿 macOS 系统样式的「应用已损坏、建议移入废纸篓」伪造提示，掩盖后台仍在持续执行的窃密行为。
* **真实诱骗原话 / 界面文案**：

> **【早期 Mac.c 假冒游戏权限弹窗原话】**
> * `"allow the game Innocent Witches to save its files."`（允许游戏 Innocent Witches 保存其文件。）
>
> **【原文转述话术】**
> * 2026 年 `MacSync` Swift 窃密模块按冒充应用界面定制弹窗索要管理员密码，并在密码提交后弹出模仿系统提示的假通知，谎称应用已损坏并诱导用户将其移入废纸篓。

#### 阶段 4：钥匙串与钱包资产收割及多维度持久化控制

* **行为序列与强迫交互**：
  1. 窃密模块全面搜刮浏览器数据（历史、Cookie、本地保存密码、Local State 及 MetaMask/Phantom/Binance Wallet 等扩展数据）、桌面加密钱包（Electrum、Exodus、Coinomi、Atomic、Monero、Wasabi、Ledger Live）、Telegram 数据、macOS 钥匙串（Keychain）、SSH/AWS/Kubernetes/Git 配置文件及 Shell 命令历史，暂存于 `/tmp/` 隐藏目录压缩为 `.TAR.GZ` 并以 90 MB 分块通过 HTTP `PUT` 回传 C2，随后清除日志与临时文件。
  2. 伪装为 Finder 的 Objective-C 后门同步在 `$HOME/Library/Application Support/System` 建立副本与持久化驻留，静默屏蔽系统后台任务新增通知，并持续轮询 C2 接收后继指令（包括注入浏览器扩展、替换正版 `Ledger Live` 钱包应用、二次采集及可能用于流量中间人劫持的 `sn_relay` 组件）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征
* **FAT Mach-O 原生加载与配置解析**：全部二进制均采用兼容 Apple Silicon 与 Intel 处理器的 FAT Mach-O 格式；阶段一加载器与后门将受 XOR 加密的配置附加于文件尾部（Overlay），通过逆向定位幻数 `SONOMAC1`（或后门配置标记 `AGNT1` / `BLD-150`）及长度字段解析远端地址与访问令牌。
* **iCloud 中转与 ECDH 会话解密**：利用公开的 `caldav.icloud.com` 日历条目及 `gateway.icloud.com` 附件中转二阶段打包应用；后续脚本调用内置工具 `pkgunpack`（基于 `curve25519_donna` 实现 ECDH 密钥交换及 `sn-dek-wrap-v1` 派生密钥进行 AES-GCM 解密）解包载荷，并在内存使用后即刻清零缓冲区以阻碍内存取证。
* **反虚拟化、反调试与持久化静默对抗**：阶段四加载器通过 `sysctl` 查询 `kern.hv_vmm_present` 与 `machdep.cpu.brand_string` 识别虚拟机，并以 `ptrace`（`PT_DENY_ATTACH`）阻止调试器附加；持久化阶段结合 `LaunchAgent`（`com.apple.finder.agent`）、`.zshrc`、全局 Git `pre-commit`/`post-checkout` 钩子与 `.repair-run` 自恢复机制（macOS 13.0 以下辅以 `CoreServices.framework` 登录项工具），并终止 `BTMNotificationAgent`、`NotificationCenter`、`BackgroundTaskManagementAgent` 抑制系统持久化弹窗告警。
* **PAM 密码校验与钥匙串访问尝试**：Swift 窃密器改用 Pluggable Authentication Modules（PAM）API 校验管理员密码以替代传统 `dscl`，并按密文长度派生密钥对内部敏感字符串实施 XOR 静态加密；内置尚处于禁用开发状态的 `_kc_grab_storage_item` 逻辑及对 `KcHelper` 的探测，旨在借助 `Security.framework` 尝试调整特定 Team ID（包括 `EQHXZ8M8AV` 对应 Chrome Safe Storage 与 `KL8N8XSYF4` 对应 Brave Safe Storage）的钥匙串条目访问属性。
* **C2 协议结构与远控指令集**：后门及上传脚本通过自定义请求头 `X-Upload-Token` 鉴权，围绕 `/v1/agent/ping`、`/v1/agent/refresh`、`/v1/asset/<upload_id>/init`（携带 `X-File-Size` 与 `X-File-Sha256`）、`PUT /v1/asset/<upload_id>` 及 `/v1/agent/<command_status>` 完成遥测与文件回传；支持下发封装在 `script_b64` 中的指令，涵盖 `deploy_ext`、`deploy_ledger`、`regrab`（归档至 `/tmp/osalogging.zip`）与 `live_browser`（拉取 `sn_relay`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [A New Version of the MacSync (ex-Mac.c) macOS Stealer Masquerades as Toria Crypto Wallet via DMG & iCloud - Securelist](https://securelist.com/macsync-new-version/121383)
  * [Moonlock Lab Investigation: Mac.c Stealer Targeting iCloud Keychain and Crypto Wallets](https://moonlock.com/new-mac-stealer-spreading)
