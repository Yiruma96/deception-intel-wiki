# [事件] Atomic macOS Stealer伪装办公设计软件借原生系统设置密码框循环索密案

* **攻击类型**：高危权限诱导 · macOS 恶意广告/破解软件 DMG 侧载绕过 Gatekeeper、`osascript` 仿原生密码框循环索密与 TCC 自动化权限绕过
* **活跃时间与地区**：2023 年 4 月 9 日起于黑产频道开售（2023 年 5 月衍生 Variant B/C，2024 年持续分裂出 Banshee/Cthulu/Poseidon 等多款变种；关联仿 Safari DMG 实样捕获于 2024 年 12 月 17 日）· 全球 · Telegram 售卖频道订阅数超 300 人（月租 1,000 美元），广泛波及企业办公与个人 Mac 用户
* **涉事软件与样本**：
  * 恶意家族：`Atomic macOS Stealer`（`AMOS` 变种 A/B/C；2024 年衍生 `Banshee`、`Cthulu`、`Poseidon` / `RodrigoStealer` / `doshell`，苹果 XProtect 检出名 `MACOS_Soma_D` / `XProtect_MACOS_SOMA_E`）
  * 伪装应用与镜像名：`Tor Browser`、`Photoshop CC 2023`、`Notion`、`Microsoft Office`、`Obsidian`、`Game Installer`（`ALMV_launcher.dmg`）、`Setup` 磁盘映像；本地关联实样伪装为 `Safari_6.52.dmg`（10,695,965 字节，内含未签名双架构 Wails/WKWebView 应用）
  * Bundle ID 与特征标识：Variant A 沿用默认 Appify 标识 `Appify by Machine Box.My Go Application`（约 51.5 MB 通用二进制）；`Banshee` 构建路径残留 `/Users/ms116/` 与 `BuilderMAC`；Variant A/B 开发机用户名残留 `iluhaboltov` / `administrator`
  * C2 与关联网络：`amos-malware[.]ru/sendlog`、`94[.]142[.]138[.]177/sendlog`、`37[.]220[.]87[.]16:5000/sendlog`、`45[.]142[.]122[.]92`、`41[.]216[.]183[.]214`、`89[.]208[.]103[.]185`
  * 报告代表样本 SHA-1：Variant B `c70fdf4362eb56032793ab08e6aeb892f1bd4a9b`、`ALMV_launcher.dmg` `1f29b00c18bc0b7e1dfee5e79f8111da09f8fab8`、Variant C `84c981fec74942150120862ce1036f3147301e6b`（2024 秋季载荷）、`Banshee` `d52b66a041f73845f8545e8efd7b518a914de181`、`Cthulu` `465b1fa15758f758c583ce127c2b991aac5c9a98`、`Poseidon` `a748949cc08f4a68c2915a7bee03b59b1d4598a6`
  * 本地关联样本 SHA-256：`748581bf2586b76e9cbe550678dcbebde4ec56d1d9fa6bb8c3877878bc8a8fc2`（`Safari_6.52.dmg`，归档 SHA-256 `149a344e3004c1d36f5031d95de32ae06034b0769832800eb085641cd02b2b27`；本地路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/FakeSafari-DMG_748581bf2586_748581bf2586b76e9cbe550678dcbebde4ec56d1d9fa6bb8c3877878bc8a8fc2.zip` 及 `.../payloads/FakeSafari-DMG_748581bf2586b76e.dmg`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流

* **行为序列与强迫交互**：
  1. 开发者在 Telegram 频道 `"AMOS (MacOS Stealer)"` 以每月 1,000 美元出租含 Web 管理面板与 DMG 打包器的窃密套件（2024 年持续商业化迭代并衍生多个竞争分支）。
  2. 租用该套件的黑产团伙通过 Google Ads 恶意广告、假冒破解软件站点及 YouTube 频道（如 `@Crypto-ALMV` 宣传游戏内集成加密钱包）向 macOS 用户精准投递，伪装对象覆盖 `Tor Browser`、`Photoshop CC`、`Notion`、`Microsoft Office`、`Obsidian` 及苹果原生 `Safari` 更新。
* **真实诱骗原话 / 界面文案**：

> **【Telegram 黑产招商频道宣传原话】**
> * `"AMOS (MacOS Stealer)"` / `"ATOMIC MACOS STEALER"` / `"Current price: 1000$/month"`（AMOS macOS 窃密器 / 当前价格：1000 美元/月，列明支持窃取 Keychain、macOS 密码、Chrome/Firefox 等多款浏览器及 60 余款钱包插件）

![阶段 1 实景（报告原图）：AMOS 在 Telegram 频道的功能清单与月租 1000 美元招商广告](../../../../assets/report_screenshots/p1_perm/www-sentinelone-com-049140b99d_926322ac.png)

#### 阶段 2：诱导进入与下载/挂载绕过 Gatekeeper

* **行为序列与强迫交互**：
  1. 受害者下载并双击挂载伪装办公/设计软件（如 `Photoshop CC 2023`、`Setup`）或仿官方浏览器更新（本地实样 `Safari_6.52.dmg`）的 `.dmg` 磁盘映像。
  2. 由于内部 Mach-O 二进制完全未签名且未经过苹果公证，直接双击会被 macOS Gatekeeper 拦截；恶意 DMG 在挂载窗口背景大图中以图文分步指示，诱导受害者通过“右键点击应用图标 → 选择打开（Open）”或前往系统设置点击“仍要打开”手动绕过安全校验。
* **真实诱骗原话 / 界面文案**：

> **【Photoshop CC 2023 恶意 DMG 挂载背景引导文案（2023 报告原图）】**
> * `"1 Right click on the icon below"` / `"Photoshop CC 2023.app"` / `"2 Click Open"`（1 右键点击下方图标 / 2 点击打开）
>
> **【本地实样 Safari_6.52.dmg（748581bf2586）挂载背景引导文案】**
> * `"Safari"` / `"Blazing fast. Incredibly private."`（Safari / 极速。极致隐私。）
> * `"STEP 1 Right Click"` / `"STEP 2 Click “Open”"`（第一步 右键点击 / 第二步 点击“打开”）

![阶段 2 实景（报告原图）：Atomic Stealer 伪装 Photoshop CC 2023 DMG 窗口右键打开绕过 Gatekeeper 引导图](../../../../assets/report_screenshots/p1_perm/www-sentinelone-com-049140b99d_a5b6b0fd.png)

![阶段 2 实景（本机实拍）：本地关联实样 Safari_6.52.dmg 内嵌右键打开绕过 Gatekeeper 背景引导图](../../../../assets/samples/macos/748581bf2586_dmg_background.png)

#### 阶段 3：端内强迫交互与原生密码框循环索密 / TCC 绕过

* **行为序列与强迫交互**：
  1. **仿系统偏好设置密码框死循环索密（Variant A / C）**：恶意程序启动后并不包含任何真实办公软件功能，而是直接调用命令行工具 `osascript` 弹出带隐藏输入掩码（圆点显示）与系统设置齿轮图标的伪装原生密码框，以“macOS 需要访问系统偏好设置”及“密码错误”的话术诱导用户输入本机管理员密码。
  2. **拒绝重弹与本地验密闭环**：一旦用户点击 `"Cancel"`（取消），无限循环逻辑立即再次弹出同一密码框；用户点击 `"OK"` 后，后台随即调用 `/usr/bin/dscl`（`-authonly`）实时校验密码真伪，若输入错误则循环重弹直至获得有效开机密码。
  3. **自动化控制 Finder 绕过 TCC（2024 Banshee 变种）**：部分 2024 衍生变种（`RequestFinderAccess` 方法）通过 AppleScript 操纵 `System Events.app` 弹出请求控制 `Finder` 的系统确认框，仅需诱骗用户点击 `"OK"` 即可绕过 `tccutil` 限制读取受保护目录文件，无需用户输入密码或开启“完全磁盘访问权限”。
* **真实诱骗原话 / 界面文案**：

> **【osascript 伪造系统偏好设置密码框原话（含原生语法错误）】**
> * 标题：`"System Preferences"`（系统偏好设置）
> * 正文：`"MacOS wants to access System Preferences\n\nYou entered invalid password.\n\nPlease enter your password."`（macOS 想要访问系统偏好设置。您输入的密码无效。请输入您的密码。）

#### 阶段 4：窃密、外传与伪造报错退场

* **行为序列与强迫交互**：
  1. **多源凭据与钱包收割**：获取开机密码后，木马解锁登录钥匙串（Keychain），在内存中派生进程 `unix1` 或调用 `/usr/bin/security` 提取 Safari/Chrome 等浏览器凭据，并批量扫描 Chrome/Firefox 系浏览器 Cookie、自动填充、银行卡及多款桌面/插件加密钱包（`Atomic`、`Binance`、`Electrum`、`Exodus`、`Coinomi`、`MetaMask`、`Phantom` 等）与 Desktop/Documents 敏感文件（部分变种引入 `minizip` 压缩打包）回传至 C2 `/sendlog`。
  2. **无持久化“一击即走”与假报错退场**：为规避 macOS Ventura 引入的登录项通知告警，AMOS 不在本地写入启动项持久化；窃密外传完成后，向受害者弹出带有拼写错误（`occurred` 拼写失误）且异常附带 `"Cancel"` 按钮的假系统错误提示框随即退出。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 窃密完成后，程序故意向用户抛出一条带有 `"occurred"` 拼写错误且包含异常 `"Cancel"` 按钮的伪造错误提示框，随后自行退出以掩盖窃密行为。

---

### 真实样本静态逆向与代码对抗特征

* **高危行为概念与架构抽象**：
  * **凭据诱骗与系统校验闭环**：借助 `osascript` 的隐藏输入参数与系统核心图标资源（`ToolbarAdvanced.icns`）构造高仿原生授权框，配合本地目录服务校验（`dscl`）实现“假授权拒退 + 真密码放行”的强制交互机制。
  * **TCC 权限边界绕过**：2024 年衍生变种通过向 `System Events.app` 发起 Finder 自动化控制请求，以低门槛点击弹窗替代高感知的密码输入或完全磁盘访问权限申请。
  * **环境探测与载荷混淆演进**：Variant C 在 `sym._main.systeminfo` 中调用 `system_profiler` 检查 `"vmware"` 字符串以规避虚拟机分析；2024 年变种从早期 Go/C++ 明文类名（`Tools`、`Wallets`、`Browsers`、`GrabFolder`、`getPlugWallets`）演进为 Base32 编码及在 `ABV` 方法中使用 RC4 十六进制编码混淆二阶段 AppleScript 与 C2 地址，并在 DMG `.background` 隐藏目录混入多份无关应用副本混淆分析视线。
  * **本地 `Safari_6.52.dmg`（`748581bf2586`）实样特征**：10.7 MB DMG 内含双架构（x86_64/arm64）完全未签名无公证 Mach-O，基于 Wails + WKWebView 框架构建，导入 `WebKit`、`Security`、`AppKit` 等框架并包含 `WailsAlert`、`MessageDialog`、`startFullscreen` 与 `HideApplication` 等 ObjC 界面覆盖与宿主隐藏接口。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Atomic Stealer | Threat Actor Spawns Second Variant of macOS Malware Sold on Telegram - SentinelOne](https://www.sentinelone.com/blog/atomic-stealer-threat-actor-spawns-second-variant-of-macos-malware-sold-on-telegram)
  * [From Amos to Poseidon | A SOC Team's Guide to Detecting macOS Atomic Stealers 2024 - SentinelOne](https://www.sentinelone.com/blog/from-amos-to-poseidon-a-soc-teams-guide-to-detecting-macos-atomic-stealers-2024)
* **真实下载样本**：
  * 本地落盘实样（`MalwareBazaar_MacLocal`，`2024-12-17`）｜完整 SHA-256：`748581bf2586b76e9cbe550678dcbebde4ec56d1d9fa6bb8c3877878bc8a8fc2` ｜ 本地路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/FakeSafari-DMG_748581bf2586_748581bf2586b76e9cbe550678dcbebde4ec56d1d9fa6bb8c3877878bc8a8fc2.zip`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/FakeSafari-DMG_748581bf2586b76e.dmg`
