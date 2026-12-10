# [事件] MacSync窃密木马伪装常用桌面工具下发定制背景磁盘映像图文引导放行并骗取密码案

* **攻击类型**：高危权限诱导 · macOS 窃密木马与持久化后门（定制 DMG 背景图右键绕过引导、已签名公证 Swift 下载器、`osascript` 仿系统管理员密码弹窗、假损坏提示掩护及伪装 Finder 后门）
* **活跃时间与地区**：2024–2025 年以 AMOS 窃密器变体初现，2025 年 12 月 Jamf 披露其向已签名 Swift 原生载荷演进，2026 年 9 月 Kaspersky 披露其升级为双组件窃密与后门链 · 面向全球 macOS 用户传播 · 2025-12 签名版磁盘映像通过塞入无关 PDF 将体积膨胀至 **25.5 MB**，上传至 VirusTotal 时初期仅被 **1 至 13 家**引擎检出，且携带有效苹果公证票据（直至 Jamf 通报苹果后吊销）
* **涉事软件与样本**：
  * **恶意家族**：`MacSync` / `MacSync Stealer`（部分引擎曾归类为 `coins` 或 `ooiid` 下载器）
  * **伪装应用与载体**：`zk-Call & Messenger`（`zk-call-messenger-installer-3.9.2-lts.dmg` / `Installer.app` v1.0.1 / Bundle ID `co.runtime.helper.b3f9a2` / 内置通用 Mach-O `runtimectl`）；文件共享应用、加密货币钱包应用；2026-09 关联本地实样 `Wavel.dmg`；后门组件伪装为系统 **Finder** 应用，并可替换 **Ledger** 钱包应用与浏览器扩展
  * **签名与开发者信息**：2025-12 样本采用 Apple Developer Team ID `GNJLS3UYZ4`（证书名 `OKAN ATAKOL`，开启 Hardening `26.1.0`、未启用 App Sandbox、附带 `Granted — Stapled Ticket` 苹果公证票据，后被苹果吊销）
  * **分发域与 C2 基础设施**：分发站 `https://zkcall.net/download`；二阶段拉取 URL `https[:]//gatemaden.space/curl/985683bd660c0c47c6be513a2d1f0a554d52d241714bb17fb18ab0d0f8cc2dc6`（User-Agent `UserSyncWorker/1.0 (macOS)`）；解码脚本外联域 `focusgroovy[.]com`；2026-09 变体部分通过公开 iCloud 日历 `*.ics` 条目托管恶意下载链接
  * **关联本地实样**：`MacSync`（`Wavel.dmg`，2026-09-22 捕获，无签名未公证 DMG，体积 861,854 字节，解压后 1,796,096 字节，内含定制背景图）SHA-256：`8c5586bda2bbdf63db30a0e3113ccd78bb1c0943a225d575c9eef1d992aa8254`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（伪装常用桌面软件分发站与 iCloud 日历诱饵）

* **行为序列与强迫交互**：
  1. **早期投递模式演进**：早期 `MacSync Stealer` 主要采用两种用户手动触发手法——诱导用户将脚本文件拖入 Terminal（drag-to-terminal），或以 ClickFix 话术诱骗受害者将 `base64` 编码命令复制粘贴至终端执行（经 `base64 -D` 与 `gunzip` 解压后 `eval` 执行并 `curl` 拉取二阶段载荷）。
  2. **2025-12 伪装官网与大体积 DMG 投递**：2025 年底起，攻击者搭设仿冒常用桌面软件的下载网站（如 `https://zkcall.net/download`），伪装成通信工具 `zk-Call & Messenger`、文档共享软件或加密货币钱包应用，诱导用户下载安装盘镜像 `zk-call-messenger-installer-3.9.2-lts.dmg`。
  3. **诱饵文件膨胀规避检测**：攻击者在应用包内特意塞入与 LibreOffice 相关的两份大体积 PDF 诱饵文件，将磁盘映像膨胀至 **25.5 MB**，使其体量更贴近正规桌面安装包。
  4. **2026-09 iCloud 日历寄生投递**：在 Kaspersky 于 2026 年 9 月发现的新变体中，部分攻击链还将后续恶意下载任务托管于公开的 Apple iCloud 日历条目（`*.ics` 格式）中。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段下载落地页或 iCloud 日历条目的具体正文话术。

#### 阶段 2：诱导进入与 DMG 定制背景图文引导放行

* **行为序列与强迫交互**：
  1. 受害者双击挂载下载好的 `.dmg` 磁盘映像后，Finder 弹出带有专门设计的定制背景图的安装窗口。
  2. **2025-12 `zk-Call & Messenger` 挂载窗**：尽管该版本 `Installer.app` 已经过 `GNJLS3UYZ4`（`OKAN ATAKOL`）正式签名并取得苹果公证票据（无需用户手动绕过未签名提示即可直接双击打开），其 DMG 背景图依然保留了引导绕过 Gatekeeper 拦截的两步图文提示，指导用户对 `Installer.app` 点击鼠标右键并选择「打开（Open）」。
  3. **2026-09 `Wavel.dmg` 挂载窗（本地实样）**：在无签名未公证的 `Wavel.dmg` 实样中，定制背景图印有 `"Wavel"` 与 `"Installer for macOS"` 字样，并通过蓝色步骤标签明确引导用户先双击图标，再按快捷键 `⌘+R` 或点击工具栏中的 `Run` 按钮以启动运行。
* **真实诱骗原话 / 界面文案**：

> **【zk-Call & Messenger DMG 挂载窗图文指引（报告实景截图 `macsync-install-instructions.webp`）】**
> * `"Current Release: 3.9.2 LTS"`（当前版本：3.9.2 LTS）
> * `"zk-Call & Messenger"`
> * `"1 STEP RIGHT CLICK"`（第 1 步 右键点击）
> * `"2 STEP CLICK \"OPEN\""`（第 2 步 点击「打开」）
>
> **【Wavel.dmg 挂载窗定制背景图指引（本地实样 `8c5586bda2bb` 实提画面）】**
> * `"Wavel"` / `"Installer for macOS"`
> * `"STEP 1 Double-click the icon"`（第 1 步 双击图标）
> * `"STEP 2 Press ⌘+R to run or click Run in toolbar"`（第 2 步 按 ⌘+R 运行或点击工具栏中的 Run）

![阶段 2 实景（报告原图）：MacSync 伪装 zk-Call & Messenger 的 DMG 挂载窗口背景图文引导右键打开](../../../../assets/report_screenshots/p1_perm/www-jamf-com-8ad4bfdd05_e3096f50.png)

![阶段 2 实景（本机实拍）：MacSync 关联实样 Wavel.dmg 提取的定制背景图分步运行引导](../../../../assets/samples/macos/8c5586bda2bb_dmg_background.png)

![阶段 2 实景（报告原图）：Installer.app 代码签名与苹果公证详情（Team ID GNJLS3UYZ4 / co.runtime.helper.b3f9a2）](../../../../assets/report_screenshots/p1_perm/www-jamf-com-8ad4bfdd05_382b7a44.png)

#### 阶段 3：端内强迫交互、高仿系统管理员密码弹窗与假损坏误导

* **行为序列与强迫交互**：
  1. **从挂载卷直接拉起 Swift 载荷**：受害者按图文引导右键打开 `Installer.app` 后，应用直接从 `/Volumes/` 挂载卷路径启动内置 Swift 二进制 `runtimectl`。该程序先完成联网探测与速率检查，再静默下载二阶段 zsh 脚本至 `/tmp/runner`，剥离 `com.apple.quarantine` 隔离属性后执行，全程无需受害者手工打开终端。
  2. **诱导输入管理员密码**：二阶段脚本执行后，通过 `osascript` 弹出高仿 macOS 系统认证弹窗（在 2026-09 新版中则表现为以用户所下载应用的外观启动并弹窗请求输入管理员账户密码），诱导受害者交出本机登录及提权凭据。
  3. **“应用已损坏”障眼法**：在 2026-09 新版 MacSync 中，受害者输入管理员密码后，恶意软件故意在屏幕上弹出一条伪造系统通知，提示该应用程序「已损坏（"is damaged"）」并建议将其「移到废纸篓（moving it to the bin）」，以此麻痹受害者误以为下载包无法打开、主动删除诱饵文件，实则掩护窃密器与后门已在后台完成部署。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * **管理员密码诱骗**：安装器或伪装应用启动后，通过系统风格对话框（`osascript` 弹窗）要求受害者输入管理员账户密码以继续。
> * **假应用损坏通知（2026-09 新版）**：输入密码后界面弹出伪造提醒，声称该应用 `"is damaged"`（已损坏），并建议用户将其移至废纸篓（`moving it to the bin`）。

#### 阶段 4：系统钥匙串与加密资产窃取及伪装 Finder 后门驻留

* **行为序列与强迫交互**：
  1. **敏感凭据与配置全量外传**：获取管理员凭据并解锁访问权限后，MacSync 窃密组件集中收割以下数据并外传：
     * Web 浏览器数据（浏览历史、Cookie、已保存账号密码）；
     * 加密货币钱包应用数据与 Telegram 即时通讯数据；
     * 设备登录用户名、开机密码及 macOS 钥匙串（Keychain）文件；
     * 已安装应用列表、设备型号与硬件信息，以及 SSH、ZSH 配置文件等。
  2. **安装伪装 Finder 的持久化后门（2026-09 新版）**：除窃密器外，新版 MacSync 同步植入伪装成 macOS 系统核心应用 **Finder** 的木马后门组件，赋予攻击者长期远程控制通道，具体可执行：
     * 向受害者浏览器远程部署篡改后的恶意扩展程序（报告指出极可能用于替换合法加密货币钱包扩展）；
     * 将设备上合法的 **Ledger** 加密货币钱包桌面应用直接替换为恶意克隆版本；
     * 持续采集指定系统信息或用户文件，并具备远程执行任意代码的能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面对受害者的额外诱骗话术（此阶段在后台静默完成窃密、替换钱包客户端/浏览器扩展与后门持久化）。

---

### 真实样本静态逆向与代码对抗特征

1. **Swift 原生通用二进制 `runtimectl` 核心流程（Jamf Threat Labs 逆向分析）**：
   * **`_main` 环境建账与防沙箱探测**：
     * 调用 `_NSHomeDirectory()` 定位用户家目录，创建日志路径 `~/Library/Logs/UserSyncWorker.log` 与状态目录 `~/Library/Application Support/UserSyncWorker/`（包含用于记录执行时间戳与状态的文件 `last_up`、`gate`），并设定约 `3600` 秒的最小运行冷却间隔防止短时重复触发。
     * 调用 `checkInternet()` 检测外网连通性：若无网络访问权限则写入日志 `preflight: internet=false` 并调用 `_exit(1)` 安静退出，以此规避离线或隔离沙箱分析；若连通则记录 `Starting update...` 并进入 `runInstaller()`。
   * **`_runInstaller()` 二阶段下载、去隔离与自校验**：
     * 先检查 `~/Library/Application Support/UserSyncWorker/last_up` 时间戳是否满足冷却间隔，满足后再次调用 `checkInternet()` 并清理 `/tmp/runner` 残留文件。
     * 通过 `NSTask` 调用 `/bin/zsh -lc` 发起条件 HTTP 请求（目标 `https[:]//gatemaden.space/curl/985683bd660c0c47c6be513a2d1f0a554d52d241714bb17fb18ab0d0f8cc2dc6`，User-Agent 为 `UserSyncWorker/1.0 (macOS)`）。为规避命令行特征检测，攻击者特意将常见的 `curl -fsSL` 拆分为 `-fL` 与 `-sS` 并追加 `--noproxy` 参数，将响应体与响应头分别写入 `/tmp/runner` 与 `/tmp/runner.headers`。
     * 执行前调用 `removeQuarantine(at:)` 清除下载文件的 `com.apple.quarantine` 扩展属性，通过 `_NSFilePosixPermissions` 将文件权限设为 `750`；随后依次执行 `/usr/bin/file --mime-type -b /tmp/runner`（校验是否为 `text/x-shellscript`）、`/usr/bin/file -b`（校验是否包含 `Paul Falstad's zsh script text executable, ASCII text`）以及 `spctl -a -v` 校验是否通过策略检查。
     * 执行完毕后立即删除 `/tmp/runner` 并将最新时间戳写回 `~/Library/Application Support/UserSyncWorker/last_update`。二阶段脚本经 `base64 -D | gunzip` 解码后保留与早期 MacSync 一致的 `daemon_function()` 及 `focusgroovy[.]com` 外联域，最后拉起 `osascript` 弹窗。
2. **签名与容器诱饵对抗特征**：
   * 2025-12 `zk-Call & Messenger` 样本打包为 25.5 MB 体积膨胀 DMG（内含两份 LibreOffice 相关大体积 PDF 充当诱饵），内嵌通用架构（Apple Silicon + Intel 64-bit）`Installer.app`（`co.runtime.helper.b3f9a2`），签发证书为 `OKAN ATAKOL (GNJLS3UYZ4)` 且附带苹果公证票据。
   * 2026-09 关联本地实样 `Wavel.dmg`（SHA-256 `8c5586bda2bbdf63db30a0e3113ccd78bb1c0943a225d575c9eef1d992aa8254`）为 861,854 字节无代码签名未公证 DMG 容器，解压后体积为 1,796,096 字节，卷宗内嵌入定制图文背景图用于引导受害者交互放行。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MacSync Stealer Evolves: From ClickFix to Code-Signed Swift Malware - Jamf Threat Labs](https://www.jamf.com/blog/macsync-stealer-evolution-code-signed-swift-malware-analysis)
  * [Kaspersky discovers a new version of MacSync malware stealing credentials and crypto from macOS users](https://www.kaspersky.com/about/press-releases/kaspersky-discovers-a-new-version-of-macsync-malware-stealing-credentials-and-crypto-from-macos-users)
* **真实下载样本**：
  * `MacSync`（`Wavel.dmg`）：[MalwareBazaar](https://bazaar.abuse.ch/sample/8c5586bda2bbdf63db30a0e3113ccd78bb1c0943a225d575c9eef1d992aa8254/) | SHA-256 `8c5586bda2bbdf63db30a0e3113ccd78bb1c0943a225d575c9eef1d992aa8254` | 本地归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/MacSync_8c5586bda2bb_8c5586bda2bbdf63db30a0e3113ccd78bb1c0943a225d575c9eef1d992aa8254.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/MacSync_8c5586bda2bbdf63.dmg`
